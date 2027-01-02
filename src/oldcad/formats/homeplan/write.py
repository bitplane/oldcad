"""Turns a general drawing into a Home Plan Pro file.

Whatever hasn't changed since it was read keeps its record, and something that was only moved or put on another layer
does too, with new places in it. So walls, doors and windows are still that.
"""

import itertools
import math
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.homeplan import document as raw
from oldcad.formats.homeplan import labels, own, tables
from oldcad.formats.homeplan.convert import PROGRAM, Look, convert, extent, symbol_of, zoom_of
from oldcad.formats.homeplan.document import Document, Record
from oldcad.formats.homeplan.figures import Figure, numbers_of
from oldcad.model.shapes import (
    Arc,
    Area,
    Bezier,
    Colour,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Pen,
    Picture,
    Place,
    Reference,
    Text,
)
from oldcad.shared import curves, native, pixels, ruling
from oldcad.shared.arial import width  # of the letters of Arial
from oldcad.shared.simplify import Limits, at_real_size, simplify

LAYER_NAME = "Base Layer"  # the program's own first one
DAY = 40222  # since the end of 1899, that a new drawing says it's from. It doesn't matter to the program
PICTURES = ".bmp", ".jpg", ".jpeg", ".gif", ".wmf", ".emf", ".ico", ".png"
FONTS = "Arial", "Courier New", "MS Sans Serif", "MS Serif", "Tahoma", "Times New Roman", "Verdana"
WIDER = 1.2  # times longer than it should be that a text can get before its letters have to be smaller
MOST_WEIGHT = 20
WHITE = Colour(rgb=tables.WHITE)
CLOSE = 1e-6
MARGIN = 24  # dots, that the program leaves before a drawing


def keeps(thing):
    """Whether something odd can stay: a whole ellipse, a picture, or the program's own dimensions and figures."""
    if isinstance(thing, Ellipse):
        return _whole(thing) and _is_whole_number(math.degrees(thing.angle))
    if isinstance(thing, Reference):
        return thing.target is None and bool(numbers_of(thing.name)) and _figure_numbers(thing.place) is not None
    if isinstance(thing, Picture):
        return pixels.is_upright(thing) and thing.name.lower().endswith(PICTURES)
    if not isinstance(thing, Dimension) or not isinstance(thing.style, Look) or len(thing.points) != 2:
        return False
    return not isinstance(thing.style, own.Ours) or thing.style.fits(thing.places)


def keeps_fill(fill):
    return bool(fill.back) and fill.dots in tables.DOTS


def _whole(curve):
    return abs(curve.end - curve.start) >= math.tau - 1e-9


def _is_whole_number(value):
    return abs(value - round(value)) < 0.01


LIMITS = Limits(
    program=PROGRAM,
    unit="in",
    shapes=(Arc, Area, Bezier, Line, Reference, Text),
    styles=tables.DASHES,
    in_dots=True,
    weights=tuple(range(1, MOST_WEIGHT + 1)),
    fills=(
        Fill(),
        *(tables.hatch(row, Colour()) for row in range(len(tables.HATCHES))),
        *(tables.dotted(number, Colour(), WHITE) for number in range(len(tables.DOTS))),
    ),
    paper=tables.WHITE,
    layers=1000,
    layer_name=raw.MOST_LAYER,
    hides_layers=False,
    text=raw.MOST_WORDS,
    letters="cp1252",
    length_of=lambda text: width(text) / tables.LETTER,
    points=raw.MOST_POINTS + 1,  # with the first one again at the end
    degree=3,
    slants=(0, tables.SLANT),
    underlines=True,
    bold=True,
    furthest=2**24 / labels.STEPS,  # the program throws away a line that is much further
    keeps=keeps,
    keeps_fill=keeps_fill,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    original = native.given_back(original, Document)
    if before and before == original:
        return source.to_bytes(), []
    if source and original.unit != before.unit:
        source = before = None
    kept = _kept(before, original) if before else {}
    same = {*kept, *(symbol.id for symbol in original.symbols if before and symbol in before.symbols)}
    metric = original.unit in ("mm", "cm", "m", "km")
    figures = {symbol.id: symbol.source for symbol in original.symbols if _is_figure(symbol, metric)}

    def keeps_copy(target, place):
        return target.id in figures and _figure_numbers(place) is not None

    limits = replace(LIMITS, unit="mm" if metric else "in", keeps_copy=keeps_copy)
    real = at_real_size(original)

    def written(original):
        new = simplify(original, limits, same=same)
        writer = _Writer(original, new, source, kept, figures, metric)
        return writer, writer.run(), new.notes

    writer, data, notes = written(real)
    changed = own.remade(real, same, metric, writer.dot)
    if changed.objects != real.objects or changed.symbols != real.symbols:
        _, data, notes = written(changed)
    return data, notes


def _kept(before, original):
    """The records of the objects that are as they were in the file, or have only been moved."""
    were, found = {item.id: item for item in before.objects}, {}
    steps = 1 if before.unit == "mm" else labels.STEPS
    for item in original.objects:
        old = were.get(item.id)
        if old is None or old.source is None:
            continue
        record, place = old.source, item.place
        if place is not None:
            across, up, _ = (value * steps for value in place.origin)
            if replace(place, origin=(0, 0, 0)) != Place() or not (_is_whole_number(across) and _is_whole_number(up)):
                continue
            (left, top), (right, bottom) = record.ends
            corners = left + round(across), top - round(up), right + round(across), bottom - round(up)
            if max(map(abs, corners)) >= 2**31:
                continue
            record = record.changed(*zip((1, 5, 9, 13), corners, strict=True))
        if replace(item, place=None, layer=old.layer) == old:
            found[item.id] = record
    return found


def _is_figure(symbol, metric):
    """Whether a symbol is still one that the program has."""
    return isinstance(symbol.source, Figure) and symbol == symbol_of(symbol.source, symbol.id, metric)


def _figure_numbers(place):
    """How many percent a figure is across and down, and how many degrees it's turned, or None if it can't be."""
    numbers = *(size * 100 for size in place.scale), -math.degrees(place.angle)
    if place.mirrored or not all(map(_is_whole_number, numbers)) or not all(map(round, numbers[:2])):
        return None
    across, down, turn = map(round, numbers)
    return across, down, turn % 360


class _Writer:
    def __init__(self, original, new, source, kept, figures, metric):
        self.original, self.new, self.source = original, new, source
        self.kept, self.figures = kept, figures
        self.library = {(figure.page, figure.number): figure for figure in figures.values()}
        self.steps = 1 if metric else labels.STEPS  # in a unit
        self.inch = 25 if metric else labels.STEPS
        self.header = source.header if source else _new_header(metric)
        self.names = self.layer_names()
        self.lost = {}  # notes, with how far something is from its place at most

    def run(self):
        # How big a text is depends on the zoom that the program will open the drawing at, and that on what's in it.
        zoom, document = tables.USUAL_ZOOM, None
        for _ in range(3):
            self.dot = zoom * self.inch / labels.STEPS  # steps
            self.lost = {}
            document = Document(self.header, self.on_the_page(self.records(), zoom), figures=self.library)
            if zoom_of(document) == zoom:
                break
            zoom = zoom_of(document)
        if len(document.records) >= raw.MOST_RECORDS:
            raise FormatError(f"That's too many objects for {PROGRAM}: {len(document.records)}")
        for text, error in self.lost.items():
            self.new.note(text, error)
        return document.to_bytes()

    def on_the_page(self, records, zoom):
        """The same records, moved to where the program's rulers start if some would be before that.

        The program moves them there itself, but it first opens such a drawing at some other zoom, with wrong text sizes.
        """
        least = _least(records, self.library)
        if self.source:
            least = [
                0 if now >= was else now
                for now, was in zip(least, _least(self.source.records, self.source.figures), strict=True)
            ]
        across, down = (MARGIN * zoom - value if value < 0 else 0 for value in least)
        if not across and not down:
            return records
        self.lose("place-changed: Everything was moved to the start of the page")
        moved = []
        for record in records:
            (left, top), (right, bottom) = record.ends
            corners = left + across, top + down, right + across, bottom + down
            moved.append(record.changed(*zip((1, 5, 9, 13), corners, strict=True)))
        return moved

    def lose(self, text, error=0):
        self.lost[text] = max(error, self.lost.get(text, 0))

    def layer_names(self):
        names, used = {}, {layer.name for layer in self.new.layers.values()}
        for number, layer in self.new.layers.items():
            name = layer.name
            if not name and not self.source:
                name = LAYER_NAME if LAYER_NAME not in used else f"Layer {number}"
                used.add(name)
            names[number] = name.encode("cp1252", "replace")
        return names

    def records(self):
        found = []
        for item in self.new.objects:
            if item.id in self.kept:
                record, name = self.kept[item.id], self.names.get(item.layer, b"")
                if record.layer != name[: raw.MOST_LAYER]:
                    record = record.changed((raw.LAYER, raw.letters(name, raw.MOST_LAYER)))
                found.append(record)
                continue
            self.layer = item.layer if item.layer in self.names else min(self.new.layers)
            for shape in item.shapes:
                found += self.shape(shape)
        return found

    # Places and looks.

    def at(self, point):
        """A place in steps, whose y goes down."""
        exact = point[0] * self.steps, -point[1] * self.steps
        near = tuple(map(round, exact))
        error = math.dist(exact, near)
        if error > 1e-3:
            step = "millimetre" if self.steps == 1 else "32nd of an inch"
            self.lose(f"scale-changed: Everything is at the nearest whole {step}", error / self.steps)
        return near

    def rgb(self, colour):
        colour = self.new.layers[self.layer].colour if colour.by else colour
        return bytes(self.new.rgb(colour) or tables.BLACK)

    def record(self, kind, start, end, pen=None, points=(), fill=b"\xff\xff\xff", pattern=-1, changes=()):
        weight = max(1, round(pen.weight)) if pen else 1
        style = tables.DASHES.index(pen.dots) if pen and pen.dots in tables.DASHES else 0
        if style and weight > 1:
            self.lose("width-changed: A wide line with dashes is a thin one")
            weight = 1
        places = [value for point in points for value in (point[0] - start[0], point[1] - start[1])]
        return Record(bytes((kind, *bytes(raw.SIZE - 1)))).changed(
            *zip((1, 5, 9, 13), (*start, *end), strict=True),
            (raw.WEIGHT, weight),
            (raw.STYLE, bytes((style, 4))),
            (raw.COLOUR, self.rgb(pen.colour) if pen else bytes(3)),
            (raw.EXTRA + 4, 1),
            (raw.LAYER, raw.letters(self.names[self.layer], raw.MOST_LAYER)),
            (raw.FILL, fill),
            (raw.PATTERN, pattern),
            (raw.TRUE_COLOUR, b"\1"),
            *((raw.POINTS + 4 * number, value) for number, value in enumerate(places)),
            (raw.COUNT, bytes((len(points),))),
            *changes,
        )

    # Shapes.

    def shape(self, shape):
        match shape:
            case Line():
                return self.line(shape)
            case Arc():
                return [self.round(shape, shape.pen)] if _whole(shape) else [self.arc(shape)]
            case Ellipse():
                return [self.round(shape, shape.pen)]
            case Bezier():
                first, leaves, arrives, last = map(self.at, shape.places)
                return [self.record(raw.BEZIER, first, last, shape.pen, (first, last, leaves, arrives))]
            case Area():
                return self.area(shape)
            case Text():
                return self.text(shape)
            case Dimension():
                changes = [(raw.SLANTED, int(shape.style.slanted))]
                ends = [self.at(point) for point in shape.places]
                if isinstance(shape.style, own.Ours):
                    ends = own.nearest(ends, shape.style.length)
                return [self.record(raw.DIMENSION, *ends, shape.pen, changes=changes)]
            case Reference():
                return [self.reference(shape)]
            case Picture():
                return [self.picture(shape)]
        self.lose(f"object-lost: A {type(shape).__name__.lower()} was left out")
        return []

    def polygon(self, kind, points, pen, **fields):
        """A record with some corners. Its own place is the last of them."""
        return self.record(kind, points[-1], points[-1], pen, points, **fields)

    def line(self, line):
        points = [self.at(point) for point in line.points]
        if not line.closed or not 2 < len(points) <= raw.MOST_POINTS:
            points += points[:1] if line.closed else []
            pairs = list(itertools.pairwise(points))
            pairs = [pair for pair in pairs if pair[0] != pair[1]]  # the program throws those away
            if not pairs:
                self.lose("line-lost: A line too short for the program was left out")
            return [self.record(raw.LINE, a, b, line.pen) for a, b in pairs]
        (left, top), (right, bottom) = points[0], points[2]
        if points == [(left, top), (right, top), (right, bottom), (left, bottom)]:
            return [self.record(raw.RECTANGLE, points[0], points[2], line.pen, points)]
        return [self.polygon(raw.POLYGON, points, line.pen)]

    def arc(self, arc):
        def at(angle):
            x, y = arc.centre[:2]
            return self.at((x + arc.radius * math.cos(angle), y + arc.radius * math.sin(angle)))

        points = at(arc.start), at(arc.end), at((arc.start + arc.end) / 2)
        return self.record(raw.ARC, *points[:2], arc.pen, points)

    def round(self, curve, pen, **fields):
        """A whole circle or ellipse."""
        radii = (curve.radius, curve.radius) if isinstance(curve, Arc) else curve.radii
        sizes = [max(1, round(radius * self.steps)) for radius in radii]
        turn = 0 if isinstance(curve, Arc) else round(-math.degrees(curve.angle)) % 360
        if turn and pen.dots:
            self.lose("dash-lost: A turned ellipse lost its dashes")
        centre = self.at(curve.centre)
        corner = centre[0] + sizes[0], centre[1] + sizes[1]
        changes = [(raw.RADII, sizes[0]), (raw.RADII + 4, sizes[1]), (raw.TURN, turn), (raw.COUNT, b"\1")]
        return self.record(raw.ELLIPSE, centre, corner, pen, changes=changes, **fields)

    def area(self, area):
        (edge,), fill, pen = area.boundaries, area.fill, area.pen
        outline = []
        if fill.dots and (pen is None or self.rgb(pen.colour) != self.rgb(fill.colour)) or area.open and pen:
            # The dots are the colour of the line round them, so that needs a record of its own.
            outline = self.shape(Line(edge, pen, not area.open) if isinstance(edge, list) else edge) if pen else []
            pen = None
        look = {"fill": self.rgb(fill.colour), "pattern": tables.SOLID}
        if fill.dots:
            number = tables.DOTS.index(fill.dots)
            look = {"fill": self.rgb(fill.back or WHITE), "pattern": tables.FIRST_DOTS + number}
        elif ruling.pairs(fill):
            look["pattern"] = self.hatch(fill)
        plain = replace(pen, colour=fill.colour) if pen and fill.dots else pen
        if isinstance(edge, (Arc, Ellipse)) and _whole(edge) and pen and not fill.dots:
            return [self.round(edge, pen, **look)]
        points = [self.at(point) for point in self.corners(edge)]
        if len(points) < 3:
            return outline
        line = plain or Pen(colour=fill.colour)
        changes = [] if pen else [(raw.EXTRA, raw.NO_OUTLINE)]
        return [self.polygon(raw.FILLED, points, line, changes=changes, **look), *outline]

    def corners(self, edge):
        """The corners of an area, with few enough for a curve."""
        if isinstance(edge, list):
            return edge
        size = 1 / self.steps
        while True:
            points = curves.flatten(edge, size)
            points = points[:-1] if math.dist(points[0], points[-1]) < CLOSE else points
            if len(points) <= raw.MOST_POINTS:
                self.lose("fill-changed: The edge of an area became short lines", size)
                return points
            size *= 1.5

    def hatch(self, fill):
        angles = {round(math.degrees(angle)) % 180 for angle, _ in ruling.pairs(fill)}
        rows = [{round(math.degrees(angle)) for angle in some} for some in tables.HATCHES]
        rgb = tuple(self.rgb(fill.colour))
        near = min(range(len(tables.PLAIN)), key=lambda place: math.dist(tables.PLAIN[place], rgb))
        if tables.PLAIN[near] != rgb:
            self.lose("fill-changed: Hatching has the nearest colour that there is for it")
        return tables.FIRST_HATCH + rows.index(angles) * len(tables.PLAIN) + near

    def text(self, text):
        if not text.text.strip() or not text.height:
            return []
        dot = self.dot / self.steps  # in the drawing's unit
        height = text.height / tables.CAPITAL / dot
        long, usual = (text.length or 0) / dot, width(text.text, text.bold) * height
        if long and usual > long * WIDER:
            # The letters can't be squeezed, so a narrower text has to be smaller to fit.
            self.lose("text-changed: A text is smaller, as the letters are wider")
            height *= long / usual
        points = max(1, round(height * 0.75))
        size = round(points * 96 / 72)
        if not math.isclose(size, height, rel_tol=0.02):
            self.lose("text-changed: The letters of a text are the nearest size there is")
        long = width(text.text, text.bold) * size
        share = {"left": 0, "centre": 0.5, "right": 1}[text.align]
        cos, sin = math.cos(text.angle), math.sin(text.angle)
        back, up = share * long * dot, tables.ABOVE * size * dot
        x, y = text.position[:2]
        left, top = corner = self.at((x - cos * back - sin * up, y - sin * back + cos * up))
        end = left + round(long * self.dot), top - round(size * self.dot)
        font = text.font
        if self.original.program != PROGRAM and font not in FONTS:
            self.lose("text-changed: The letters are in another font, as Windows doesn't have theirs")
            font = FONTS[0]
        name = font.encode("cp1252", "replace")[: raw.MOST_FONT]
        colour, turn = self.rgb(text.pen.colour) + b"\0", round(math.degrees(text.angle) * 10) % 3600
        looks = bytes((int(text.bold), int(text.slant > 0), int(text.underlined), 0))
        changes = [
            (raw.FILL, -size),
            (raw.PATTERN, raw.IN_RGB),
            (raw.TRUE_COLOUR, b"\0"),
            (raw.FONT, raw.letters(name, raw.MOST_FONT)),
            (raw.TEXT_COLOUR, colour * 2),
            (raw.TEXT_SIZE, points),
            (raw.TEXT_TURN, turn),
            (raw.TEXT_LOOKS, looks),
            (raw.WORDS, raw.letters(text.text.encode("cp1252", "replace"), 0)),
        ]
        return [self.record(raw.TEXT, corner, end, changes=changes)]

    def picture(self, shape):
        """Only the name of its file, which is all that the program keeps."""
        self.new.note("picture-info: The pictures are in files of their own, which the drawing only has the names of")
        (x, y), (across, up) = shape.place.origin[:2], shape.place.scale
        name = shape.name.encode("cp1252", "replace")[: raw.MOST_WORDS]
        changes = [(raw.SCALES, 100), (raw.SCALES + 4, 100), (raw.WORDS, raw.letters(name, 0))]
        return self.record(raw.PICTURE, self.at((x, y + up)), self.at((x + across, y)), changes=changes)

    def reference(self, shape):
        place = shape.place
        numbers = numbers_of(shape.name) if shape.target is None else None
        if not numbers:
            figure = self.figures[shape.target]
            numbers = figure.page, figure.number
        middle, numbers = self.at(place.origin[:2]), (*numbers, *_figure_numbers(place))
        changes = [(raw.PAGE + 4 * at, value) for at, value in enumerate(numbers)]
        return self.record(raw.FIGURE, middle, middle, Pen(colour=shape.colour), changes=changes)


def _least(records, figures):
    """The smallest x and y of what's in a drawing."""
    points = [point for record in records for point in extent(record, figures)]
    return [min(values) for values in zip(*points, strict=True)] or [0, 0]


def _new_header(metric):
    return Record(bytes((raw.HEADER, *bytes(raw.SIZE - 1)))).changed(
        (1, raw.MARK),
        (5, raw.MARKS),
        (9, 1),
        (13, DAY),
        (raw.METRIC, int(metric)),
        (raw.NAME, raw.letters(b"HPP v4.5", 0)),
        (raw.ZOOM, tables.USUAL_ZOOM),
        (74, 1),
    )
