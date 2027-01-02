"""Turns a general drawing into an OCAD map.

OCAD has no colours, widths or styles of an object's own, so everything that looks the same on a layer shares a
symbol. Something with other looks on the same layer gets another symbol with the same name.
"""

import itertools
import math
import re
import struct
from dataclasses import dataclass, field, replace

from oldcad.formats.ocad import document as raw
from oldcad.formats.ocad import look, words
from oldcad.formats.ocad.convert import ALIGNS, Maker, convert, rgb_of
from oldcad.formats.ocad.document import Document, Item
from oldcad.formats.ocad.stacking import Rows
from oldcad.model import drawing
from oldcad.model.shapes import (
    BY_LAYER,
    Arc,
    Area,
    Bezier,
    Ellipse,
    Fill,
    Line,
    Lines,
    Outline,
    Place,
    Reference,
    Text,
)
from oldcad.shared import arial, curves, extent, geometry, ruling, typefaces
from oldcad.shared.ruling import Hatch
from oldcad.shared.simplify import DOT, Limits, at_real_size, simplify

PAPER = 400  # millimetres, for a drawing that doesn't have a scale
NAME = 31  # letters
POINTS = 2000  # in an object, where the file could have 8000
DASHES = 6
BROAD = 60  # hundredths of a millimetre, for a line that hides what's under it
NEAR = 0.02  # how far off the space between the lines of a hatching can be, for its size
NUMBER = re.compile(r"(\d{1,4})\.(\d) ?(.*)", re.DOTALL)
MOST_SYMBOL = 300  # points in a symbol
LARGEST_SYMBOL = 10000  # hundredths of a millimetre from its middle. It can only be turned by tenths of a degree
TURN_OFF = 2  # hundredths of a millimetre that the edge of a turned symbol can be off
LAST_NUMBER = 32760  # of a symbol
# The settings of a new map: where they are, and what's there.
SETTINGS = (
    *(("d", 8, 10), ("4h", 16, 12, 6, 12, -1), ("d", 56, 250), ("i", 72, 200000)),
    *(("h", 342, 300), ("d", 556, 10000), ("d", 564, 10000), ("h", 838, 300)),
    *(("4i", 864, -1280000, -1280000, 1280000, 1280000), ("2h", 884, 1000, 1000), ("d", 888, 10000)),
)
SMALLEST_SCALE = 1  # OCAD takes a map with less than that for one of 1:10000
SCREEN = 220, 160  # millimetres that fit in the program's window without any zoom, on a screen of 1024 by 768
SCREENS = 1500, 150, 1500, 750, 1500, 0, 1500, 450  # lines to the inch and angles for printing in four colours


def _arcs(parts):
    return [part for part in parts if isinstance(part, (Arc, Ellipse))]


def fits(shape):
    """Whether it can be a line with curves."""
    if isinstance(shape, Bezier):
        return shape.degree == 3 and len(shape.places) % 3 == 1 and 3 < len(shape.places) < POINTS
    if isinstance(shape, (Arc, Ellipse)):
        return True
    if not isinstance(shape, Outline):
        return False
    plain = all(isinstance(part, Line) or not isinstance(part, Outline) and fits(part) for part in shape.parts)
    return plain and len(shape.parts) > 0 and sum(len(getattr(part, "points", "1234567")) for part in shape.parts) < 900


def fits_fill(fill):
    """A plain colour, or lines that are all as far apart."""
    if fill.texture or ruling.marks(fill):
        return False
    spaces = {round(space, 9) for _, space in ruling.pairs(fill)}
    return len(ruling.pairs(fill)) <= 2 and len(spaces) < 2


LIMITS = Limits(
    program="OCAD",
    unit="m",
    shapes=(Area, Hatch, Line, Reference, Text),
    styles=None,
    weights=tuple(range(1, 21)),
    fills=(Fill(),),
    paper=(255, 255, 255),
    layers=3000,
    layer_name=NAME + 6,  # as the number of the symbol is in front of it
    letters="cp1252",
    length_of=lambda text: arial.width(text) / arial.LETTER,
    line_spacing=True,
    points=POINTS,
    degree=3,
    slants=(0, arial.SLANT),
    bold=True,
    wide_pens=True,
    wide_lines=True,
    nested=False,
    spacing=True,
    keeps=fits,
    keeps_fill=fits_fill,
    dashes=DASHES,
    holes=True,
    repeats=True,
)


def write(original):
    """The bytes of a map, and notes on what it couldn't hold.

    Whatever was read from a map and hasn't changed is written just as it was.
    """
    source, kept = original.source, {}
    if isinstance(source, Document):
        before = convert(source)
        if before == original:
            return source.to_bytes(), []
        kept = _kept(source, before, original)
    original = at_real_size(original)
    size = _paper_size(original, source if kept else None)
    unit = drawing.UNITS.get(original.unit, 1) * 100
    limits = replace(LIMITS, keeps_copy=lambda target, place: _can_copy(target, place, unit / size))
    same = [*kept, *(symbol.id for symbol in original.symbols)] if kept else []
    new = simplify(original, limits, same=same)
    data = _Writer(new, size, kept, source if kept else None, original).run()
    return data, new.notes


def _paper_size(original, source):
    """The scale of the map."""
    if source:
        return source.scale or 1
    # What's still in views is as big as on their sheet, which is easiest to measure after it's done.
    original = simplify(original, LIMITS) if original.views else original
    millimetre = drawing.UNITS.get(original.unit, 1)
    box = _box(original)
    wide = max(box[2] - box[0], box[3] - box[1]) * millimetre
    furthest = max(map(abs, box)) * millimetre
    for scale in sorted({max(layer.scale, SMALLEST_SCALE) for layer in original.layers.values() if layer.scale}):
        if furthest / scale < raw.FURTHEST / 200 and wide / scale > PAPER / 100:
            return scale
    return max(_round_scale(max(wide / PAPER, furthest / (raw.FURTHEST / 200))), SMALLEST_SCALE)


def _box(original):
    points = []
    for found in original.walk(hidden=True):
        corners = extent.points_of(found.shape)
        points += [found.place.point(point)[:2] for point in corners] if found.place else corners
    points = [point for point in points if all(map(math.isfinite, point[:2]))]
    if not points:
        return 0, 0, 0, 0
    xs, ys = [point[0] for point in points], [point[1] for point in points]
    return min(xs), min(ys), max(xs), max(ys)


def _round_scale(size):
    """A scale such as 50 or 2000 that's at least this much."""
    if size <= 0:
        return 1
    ten = 10 ** math.floor(math.log10(size))
    return next(step * ten for step in (1, 2, 5, 10) if step * ten >= size * (1 - 1e-9))


def _can_copy(target, place, size):
    """Whether a copy of a symbol can be one of OCAD's, which have no texts, patterns or dashes."""
    if not place.even or not any(place.x):
        return False
    size *= math.hypot(*place.x[:2])
    count, reach = 0, 0
    for item in _all(target):
        for shape in item.picture:
            pen, fill = getattr(shape, "pen", None), getattr(shape, "fill", None)
            if not isinstance(shape, (Area, Line)) and not fits(shape) or item.place or fill and ruling.spacing(fill):
                return False
            if pen and (any(pen.dashes) or any(pen.dots)) or isinstance(shape, Area) and pen:
                return False
            corners = extent.points_of(shape)
            count += len(corners)
            reach = max([reach, *(math.hypot(*point[:2]) * size for point in corners)])
    turn = math.degrees(math.atan2(place.x[1], place.x[0])) * 10
    off = math.radians(abs(turn - round(turn)) / 10) * reach
    return 0 < count <= MOST_SYMBOL and reach < LARGEST_SYMBOL and off < TURN_OFF


def _all(item):
    yield item
    for child in item.children:
        yield from _all(child)


def _kept(source, before, original):
    """The objects that can be written as they were or with their own symbols, as the file would have them."""
    if (before.unit, before.symbols, before.colour_order) != (original.unit, original.symbols, original.colour_order):
        return {}
    layers = {number for number, layer in original.layers.items() if _same_layer(before.layers.get(number), layer)}
    were = {item.id: item for item in before.objects}
    maker = Maker(source)
    maker.run()
    numbers = {number: symbol for symbol, number in maker.symbols.values()}
    found = {}
    for item in original.objects:
        if item.layer not in layers or not item.visible:
            continue
        if item == were.get(item.id) and isinstance(item.source, Item):
            found[item.id] = item.source
            continue
        new = _again(item, numbers.get(item.layer), maker)
        if new:
            found[item.id] = new
    return found


def _same_layer(old, new):
    return old is not None and (old.scale, old.colour) == (new.scale, new.colour)


def _again(item, symbol, maker):
    """An object that has changed, if the symbol of its layer still gives the same when it's read again."""
    if not symbol or item.children or item.place or len(item.shapes) != 1 or item.drawn and not item.worked_out:
        return None
    shape, size = item.shapes[0], maker.size
    text, angle = None, 0
    if isinstance(shape, Reference):
        points, kind = [(*_rounded(shape.place.origin, size), 0)], raw.POINT
        angle = round(math.degrees(math.atan2(shape.place.x[1], shape.place.x[0])) * 10)
    elif isinstance(shape, Text) and symbol.kind == raw.TEXT:
        points, kind, text = [(*_rounded(shape.position, size), 0)], raw.TEXT, shape.text
        angle = round(math.degrees(shape.angle) * 10)
    elif isinstance(shape, (Line, Outline, Bezier)) and symbol.kind == raw.LINE and not symbol.words_on_line:
        points, kind = path_points(shape, size), raw.LINE
    elif isinstance(shape, Area) and symbol.kind == raw.AREA:
        points, kind = area_points(shape.boundaries, size), raw.AREA
    else:
        return None
    if not points or len(points) > POINTS * 4:
        return None
    new = Item.made(symbol.number, kind, points, (angle + 1800) % 3600 - 1800, text)
    if text is not None:
        new = _with_corners(new, symbol, text, angle)
    made = maker.object(new)
    if not _alike(made.shapes, item.shapes, 1.5 * size):
        return None
    return replace(new, box=_box_of(new.points, 0 if kind == raw.TEXT else symbol.extent))


def _alike(a, b, near):
    """Whether two things from the model are the same but for the last digits of their numbers."""
    if isinstance(a, float) or isinstance(b, float):
        return isinstance(a, (int, float)) and isinstance(b, (int, float)) and abs(a - b) <= near
    if isinstance(a, (list, tuple)):
        same = isinstance(b, (list, tuple)) and len(a) == len(b)
        return same and all(_alike(p, q, near) for p, q in zip(a, b, strict=True))
    if hasattr(a, "__dataclass_fields__"):
        return type(a) is type(b) and all(_alike(getattr(a, n), getattr(b, n), near) for n in a.__dataclass_fields__)
    return a == b


def _rounded(point, size):
    return round(point[0] / size), round(point[1] / size)


def path_points(shape, size, hole=False):
    """The points of a line or of a closed edge, in hundredths of a millimetre and with their marks."""
    pieces = _pieces(shape)
    if not pieces:
        return []
    found = [(*_rounded(pieces[0][0], size), raw.HOLE if hole else 0)]
    for piece in pieces:
        if math.dist(piece[0], pieces[0][0]) > 0 and _rounded(piece[0], size) != found[-1][:2]:
            found.append((*_rounded(piece[0], size), 0))
        marks = (raw.FIRST_HANDLE, raw.SECOND_HANDLE, 0) if len(piece) == 4 else (0,)
        found += [(*_rounded(point, size), mark) for point, mark in zip(piece[1:], marks, strict=True)]
    return found


def area_points(boundaries, size):
    """The edges of an area in one list, where a hole begins with a mark."""
    found = []
    for boundary in boundaries:
        found += path_points(Line(boundary) if isinstance(boundary, list) else boundary, size, bool(found))
    return found


def _pieces(shape):
    """A shape as straight pieces and Bézier curves."""
    if isinstance(shape, Line):
        points = [point[:2] for point in shape.places]
        points = [*points, points[0]] if shape.closed and points else points
        return [list(pair) for pair in itertools.pairwise(points)]
    if isinstance(shape, Bezier):
        points = [point[:2] for point in shape.places]
        return [points[start : start + 4] for start in range(0, len(points) - 3, 3)]
    if isinstance(shape, Arc):
        shape = Ellipse(shape.centre, (shape.radius, shape.radius), 0, shape.start, shape.end)
    if isinstance(shape, Ellipse):
        return _bends(shape)
    found = [piece for part in shape.parts for piece in _pieces(part)]
    if shape.closed and found and found[0][0] != found[-1][-1]:
        found.append([found[-1][-1], found[0][0]])
    return found


def _bends(shape):
    """Part of an ellipse as Bézier curves, each up to a quarter of it."""
    turn = shape.end - shape.start
    steps = max(1, math.ceil(abs(turn) / (math.pi / 2) - 1e-9))
    step = turn / steps
    reach = 4 / 3 * math.tan(step / 4)
    place = Place.at(shape.centre[:2], shape.radii, shape.angle)
    found = []
    for number in range(steps):
        a, b = shape.start + step * number, shape.start + step * (number + 1)
        corners = [
            (math.cos(a), math.sin(a)),
            (math.cos(a) - reach * math.sin(a), math.sin(a) + reach * math.cos(a)),
            (math.cos(b) + reach * math.sin(b), math.sin(b) - reach * math.cos(b)),
            (math.cos(b), math.sin(b)),
        ]
        found.append([place.point(corner)[:2] for corner in corners])
    return found


def _box_of(points, extent):
    xs, ys = [point[0] for point in points], [point[1] for point in points]
    found = min(xs) - extent, min(ys) - extent, max(xs) + extent, max(ys) + extent
    return tuple(min(max(value, -raw.FURTHEST), raw.FURTHEST) for value in found)


def _with_corners(item, symbol, text, angle):
    """A text with the four corners round it that the program has after its point."""
    measures = words.Look(symbol.font)
    rows, _ = words.rows(symbol, text)
    left = min((row.x for row in rows), default=0)
    right = max((row.x + row.length for row in rows), default=0)
    bottom = min((row.y for row in rows), default=0) - measures.below
    x, y, _ = item.points[0]
    cos, sin = math.cos(math.radians(angle / 10)), math.sin(math.radians(angle / 10))
    corners = (left, bottom), (right, bottom), (right, measures.above), (left, measures.above)
    points = [(round(x + a * cos - b * sin), round(y + a * sin + b * cos), 0) for a, b in corners]
    return Item.made(item.symbol, raw.TEXT, [(x, y, 0), *points], item.angle, text)


@dataclass
class _Writer:
    new: drawing.Drawing
    scale: float
    kept: dict  # objects that the file has already, by their numbers
    source: Document | None
    original: drawing.Drawing
    symbols: list = field(default_factory=list)
    items: list = field(default_factory=list)

    def run(self):
        self.size = self.scale / 100000
        self.looks = {}  # the numbers of the symbols that were made, by what they're for
        self.colours = list(reversed(self.source.colours)) if self.source else []  # the lowest first
        self.rows = Rows(self.around(), raw.MOST_COLOURS)
        for colour in self.colours:
            self.rows.add(rgb_of(colour))
        if self.source:
            self.old_symbols()
        for item in self.new.objects:
            if item.id in self.kept:
                self.items.append(self.kept[item.id])
                self.cover(item)
                continue
            for shape in item.shapes:
                self.shape(shape, item.layer if item.layer in self.new.layers else next(iter(self.new.layers)))
        self.empty_layers()
        if self.rows.mixed:
            self.new.note("order-changed: Some things are under others that they should be on top of")
        if self.source:
            information, inks, head = self.source.information, self.source.inks, self.source.head
            settings = self.source.settings
        else:
            information, inks, head, settings = b"", self.no_inks(), self.head(), self.settings()
        table = list(reversed(self.colours))
        return Document(head, table, settings, information, self.symbols, self.items, inks).to_bytes()

    def around(self):
        """The box of everything in hundredths of a millimetre."""
        left, bottom, right, top = (value / self.size for value in _box(self.new))
        return left - 100, bottom - 100, right + 100, top + 100

    # What was in the file

    def old_symbols(self):
        """The symbols with what may have changed about their layers."""
        self.symbols = list(self.source.symbols)
        before = convert(self.source).layers
        for place, symbol in enumerate(self.symbols):
            old, new = before.get(place + 1), self.new.layers.get(place + 1)
            if not old or not new:
                continue
            data = bytearray(symbol.data)
            if new.visible != old.visible:
                data[11] = data[11] & ~raw.HIDDEN | raw.HIDDEN * (not new.visible)
            if new.name != old.name:
                found = NUMBER.match(new.name)
                data[52:84] = raw.string(found[3] if found else new.name, 32)
            self.symbols[place] = raw.Symbol(bytes(data))

    def cover(self, item):
        """Remember where the colours of something in the file are."""
        rows = {colour.number: row for row, colour in enumerate(self.colours)}
        known = {symbol.id: symbol for symbol in self.new.symbols}
        for shape in item.picture:
            place = None
            shapes = [shape]
            if isinstance(shape, Reference):
                place, shapes = shape.place, known[shape.target].picture if shape.target in known else []
            for one in shapes:
                colour = (getattr(one, "fill", None) or one.pen).colour
                if colour.number in rows:
                    points = [place.point(point)[:2] for point in extent.points_of(one)] if place else None
                    self.rows.put(rows[colour.number], self.cells(one, points), _is_broad(one))

    # Colours

    def cells(self, shape, points=None):
        if points or isinstance(shape, Text):
            points = points or self.corners(shape)
            ends = [(x / self.size, y / self.size) for x, y in points]
            xs, ys = [x for x, _ in ends], [y for _, y in ends]
            box = [(min(xs), min(ys)), (max(xs), max(ys))]
            return self.rows.cells([box, [(box[0][0], box[1][1]), (box[1][0], box[0][1])]], True)
        flat = curves.boundaries(shape, 50 * self.size) if isinstance(shape, (Area, Hatch)) else None
        flat = shape.lines if isinstance(shape, Lines) else flat or [curves.flatten(shape, 50 * self.size)]
        found = [[(point[0] / self.size, point[1] / self.size) for point in line] for line in flat if line]
        found = [[*line, line[0]] for line in found] if isinstance(shape, (Area, Hatch)) else found
        return self.rows.cells(found, isinstance(shape, (Area, Hatch)))

    def corners(self, text):
        long = max(typefaces.length_of(line) for line in text.text.splitlines() or [""]) * text.height * 1.4
        long = max(long, text.length)
        left = {"left": 0, "centre": -long / 2, "right": -long}[text.align]
        bottom = -text.height * (0.3 + text.line_spacing * text.text.count("\n"))
        cos, sin = math.cos(text.angle), math.sin(text.angle)
        ends = itertools.product((left, left + long), (bottom, text.height))
        return [(text.position[0] + x * cos - y * sin, text.position[1] + x * sin + y * cos) for x, y in ends]

    def rgb(self, colour, layer):
        return self.new.rgb(colour, layer) or (0, 0, 0)

    def colour(self, shape, colour, layer, lowest=0, points=None):
        """The number of a colour that's on top of what's under a shape already."""
        rgb = _shown(self.rgb(colour, layer))
        return self.number_of(self.rows.find(rgb, self.cells(shape, points), _is_broad(shape), lowest))

    def number_of(self, row):
        """The number of the colour in a row, which may be new."""
        while len(self.colours) < len(self.rows.colours):
            used = {colour.number for colour in self.colours}
            free = next(number for number in itertools.count() if number not in used)
            self.colours.append(_colour(free, self.rows.colours[len(self.colours)]))
        return self.colours[row].number

    # Symbols

    def symbol(self, key, kind, layer, colours, body, extent=0, words=False):
        """The number of the symbol for a look on a layer."""
        full = (layer, kind, key)
        if full not in self.looks:
            shown = self.new.layers[layer]
            found = NUMBER.match(shown.name)
            first = int(found[1]) * 10 + int(found[2]) if found else 0
            name = found[3] if found else shown.name
            number = self.number(first, kind)
            row = next((colour for colour in self.colours if colour.number == colours[0]), None) if colours else None
            rgb = rgb_of(row) if row else (0, 0, 0)
            self.looks[full] = number
            self.symbols.append(
                look.symbol(number, kind, name, colours, body, min(extent, 32767), not shown.visible, rgb, words)
            )
        return self.looks[full]

    def number(self, wanted, kind):
        """A free number, which begins with that of its kind as in OCAD's own maps."""
        used = {symbol.number for symbol in self.symbols}
        if 0 < wanted <= LAST_NUMBER and wanted not in used:
            return wanted
        numbers = itertools.chain(range(kind * 1000 + 10, (kind + 1) * 1000, 10), range(6000, LAST_NUMBER))
        found = next((number for number in numbers if number not in used), None)
        if found is None:
            raise drawing.FormatError("It has more kinds of lines and texts than OCAD can have symbols")
        return found

    def empty_layers(self):
        """A symbol for each layer with nothing on it."""
        used = {layer for layer, _, _ in self.looks} | {item.layer for item in self.new.objects}
        for number, layer in self.new.layers.items():
            old = self.source and number <= len(self.source.symbols)
            if number in used or old:
                continue
            rgb = _shown(self.rgb(layer.colour, number))
            colour = self.number_of(self.rows.find(rgb, 0, False))
            width = round(DOT * 100)
            self.symbol("empty", raw.LINE, number, [colour], look.line(colour, width), width // 2)

    # Objects

    def add(self, number, kind, points, angle=0, text=None, extent=0):
        angle = (round(angle) + 1800) % 3600 - 1800
        self.items.append(Item.made(number, kind, points, angle, text, _box_of(points, extent)))

    def shape(self, shape, layer):
        layer = shape.layer if shape.layer in self.new.layers else layer
        if isinstance(shape, Reference):
            self.copy(shape, layer)
        elif isinstance(shape, Text):
            self.text(shape, layer)
        elif isinstance(shape, Hatch):
            self.hatch(shape, layer)
        elif isinstance(shape, Area):
            self.area(shape, layer)
        else:
            self.line(shape, layer)

    def width(self, pen):
        if pen.width:
            return max(1, round(pen.width * 100 if pen.on_paper else pen.width / self.size))
        return max(1, round(pen.weight * DOT * 100))

    def line(self, shape, layer):
        points = path_points(shape, self.size)
        pen, width = shape.pen, min(self.width(shape.pen), 32767)
        if not points:
            return
        if all(point[:2] == points[0][:2] for point in points):
            # The program draws nothing for a line without a length, so it's a little longer.
            points = [points[0], (points[0][0] + 1, points[0][1], 0)]
        if pen.repeat:
            self.repeated(shape, points, width, layer)
            return
        dashes = [round(length * 100 if pen.on_paper else length / self.size) for length in pen.dashes]
        dashed = _dashes(dashes, width)
        if any(dashes) and not dashed:
            self.loose(shape, layer)
            return
        colour = self.colour(shape, pen.colour, layer)
        main, gap, count, apart, short = dashed or (0, 0, 0, 0, 0)
        parts = []
        if count:
            half = max(short, 2) / 2
            ends = ((math.floor(-half), 0, 0), (math.floor(-half) + max(short, 2), 0, 0))
            parts = [raw.Part(raw.STROKE, 0, colour, width, 0, ends)]
        key = colour, width, pen.round, *(dashed or ())
        body = look.line(colour, width, raw.ROUND if pen.round else raw.FLAT, main, gap, count, apart, parts)
        extent = (width + 1) // 2
        number = self.symbol(key, raw.LINE, layer, [colour], body, extent)
        self.add(number, raw.LINE, points, extent=extent)

    def repeated(self, shape, points, width, layer):
        """A line with a symbol along it."""
        pen, repeat = shape.pen, shape.pen.repeat
        target = next(symbol for symbol in self.new.symbols if symbol.id == repeat.target)
        here = Place.at((0, 0), (repeat.scale, repeat.scale))
        first = Place.at((points[0][0] * self.size, points[0][1] * self.size), here.scale)
        parts, colours, reach = self.parts(target, first, here, pen.colour, layer)
        step, start = (max(1, round(length / self.size)) for length in (repeat.step, repeat.start))
        gap = 0
        if len(pen.dashes) == 2 and not repeat.alone:
            gap = min(step - 1, round(pen.dashes[1] * 100 if pen.on_paper else pen.dashes[1] / self.size))
        colour = self.colour(shape, pen.colour, layer)
        ends, width = raw.ROUND if pen.round else raw.FLAT, 0 if repeat.alone else width
        body = look.line(colour, width, ends, step - gap, gap, 1, 0, parts, max(1, start - gap // 2))
        key = target.id, colour, width, ends, step, start, gap, round(repeat.scale, 9), tuple(colours)
        extent = max(reach, (width + 1) // 2)
        number = self.symbol(key, raw.LINE, layer, [colour, *colours], body, extent)
        self.add(number, raw.LINE, points, extent=extent)

    def loose(self, shape, layer):
        """A line with dashes that OCAD can't have, as a line for each."""
        pen = shape.pen
        dashes = pen.dashes if not pen.on_paper else tuple(length * 100 * self.size for length in pen.dashes)
        self.new.note("dash-changed: A line with a style that OCAD can't have became loose dashes")
        plain = replace(pen, dashes=(), dots=())
        strokes = curves.strokes(shape, self.size)
        for stroke in geometry.split_dashes(strokes, dashes, geometry.MOST_CORNERS) or strokes:
            self.line(Line([point[:2] for point in stroke], plain), layer)

    def area(self, shape, layer):
        points = area_points(shape.boundaries, self.size)
        fill = shape.fill
        edge = shape.pen
        if len(points) > 2:
            filled = fill.back if ruling.pairs(fill) else fill.colour
            number = hatch = None
            width = clear = 0
            angles = ()
            if filled:
                number = self.colour(shape, filled if ruling.pairs(fill) else self.mixed(fill, layer), layer)
            if ruling.pairs(fill):
                hatch = self.colour(shape, fill.colour, layer, self.row_of(number) + 1 if number is not None else 0)
                width = round(DOT * 100)
                clear = max(round(ruling.spacing(fill) * 100) - width, 1)
                angles = tuple(round(math.degrees(angle) * 10) % 1800 for angle, _ in ruling.pairs(fill))
            body = look.area(number, hatch, width, clear, angles or (0,))
            colours = [colour for colour in (number, hatch) if colour is not None]
            symbol = self.symbol(body, raw.AREA, layer, colours, body)
            self.add(symbol, raw.AREA, points)
        if edge:
            for boundary in shape.boundaries:
                closed = not shape.open
                line = Line(boundary, edge, closed) if isinstance(boundary, list) else replace(boundary, pen=edge)
                self.line(line, layer)

    def row_of(self, number):
        return next(row for row, colour in enumerate(self.colours) if colour.number == number)

    def mixed(self, fill, layer):
        """The colour of a fill that only covers part of the area, as a paler one."""
        cover = fill.cover
        if fill.dots:
            bits = sum(byte.bit_count() for byte in bytes(fill.dots))
            cover = bits / (8 * len(fill.dots))
        if cover >= 1 or fill.shade:
            cover = 0.5 if fill.shade else 1
        if cover >= 1:
            return fill.colour
        self.new.note("fill-changed: A pattern became an even colour")
        front = self.rgb(fill.colour, layer)
        back = self.rgb(fill.back, layer) if fill.back else self.new.paper
        mixed = (round(b + (a - b) * cover) for a, b in zip(front, back, strict=True))
        return replace(BY_LAYER, by="", number=None, rgb=tuple(mixed))

    def hatch(self, shape, layer):
        points = area_points(shape.boundaries, self.size)
        width = self.width(shape.pen)
        wanted = shape.spacing / self.size
        clear = round(wanted) - width
        if len(points) < 3:
            return
        if clear < 0 or abs(round(wanted) - wanted) > NEAR * wanted or wanted > 30000:
            self.new.note("fill-changed: Hatching became lines")
            for stroke in curves.strokes(shape, self.size):
                self.line(Line(stroke, shape.pen), layer)
            return
        colour = self.colour(shape, shape.pen.colour, layer)
        angle = round(math.degrees(shape.angle) * 10) % 1800
        body = look.area(None, colour, width, clear, (angle,))
        self.add(self.symbol(body, raw.AREA, layer, [colour], body), raw.AREA, points)

    def text(self, shape, layer):
        if not shape.text.strip():
            return
        name = shape.font
        face = typefaces.FACES.get(name.lower())
        if not face:
            self.new.note("text-changed: A text has another font")
            name, face = "Arial", typefaces.FACES["arial"]
        capital = face.capital / face.size
        size = max(1, min(round(shape.height / self.size / capital / words.POINT), 32767))
        colour = self.colour(shape, shape.pen.colour, layer)
        align = {word: number for number, word in ALIGNS.items()}.get(shape.align, raw.LEFT)
        font = raw.Font(name, colour, size, 700 if shape.bold else 400, shape.slant > 0, 0, 100, align)
        rows = shape.text.splitlines()
        # The space between the letters makes it as long as it should be.
        plain, wanted = words.Look(font), shape.length
        longest = max(rows, key=plain.length)
        if wanted and len(longest) > 1:
            more = (wanted / self.size - plain.length(longest)) / len(longest) / plain.width(" ") * 100
            if abs(more) >= 3:
                font = replace(font, letters=min(max(round(more), -90), 1000))
        line = round(shape.line_spacing * capital * 100) if len(rows) > 1 else 120
        body = look.text(font, min(max(line, 1), 32767))
        symbol = self.symbol(body, raw.TEXT, layer, [colour], body)
        angle = math.degrees(shape.angle) * 10
        made = Item.made(symbol, raw.TEXT, [(*_rounded(shape.position, self.size), 0)], round(angle), shape.text)
        known = next(one for one in reversed(self.symbols) if one.number == symbol)
        points = _with_corners(made, known, shape.text, round(angle)).points
        self.add(symbol, raw.TEXT, points, angle, shape.text)

    def copy(self, shape, layer):
        target = next(symbol for symbol in self.new.symbols if symbol.id == shape.target)
        place = shape.place
        turn = math.atan2(place.x[1], place.x[0])
        size = math.hypot(*place.x[:2])
        mirrored = place.x[0] * place.y[1] - place.x[1] * place.y[0] < 0
        here = Place.at((0, 0), (size, -size if mirrored else size))
        parts, colours, reach = self.parts(target, place, here, shape.colour, layer)
        if not parts:
            return
        key = target.id, round(size, 9), mirrored, tuple(colours)
        number = self.point_symbol(key, target.name, layer, colours, parts, reach)
        self.add(number, raw.POINT, [(*_rounded(place.origin, self.size), 0)], math.degrees(turn) * 10, extent=reach)

    def parts(self, target, place, here, ink, layer):
        """The parts of a symbol with their colours and how far they go, for one at a place. `here` has its size."""
        parts, colours, reach = [], [], 0
        size = here.scale[0]
        lowest = 0
        for item in _all(target):
            for one in item.shapes:
                one = replace(one, layer=None)
                flat = [place.point(point)[:2] for point in extent.points_of(one)]
                own = one.fill.colour if isinstance(one, Area) else one.pen.colour
                own = ink if own.by == "symbol" else own
                inner = item.layer if item.layer in self.new.layers and own.by == "layer" else layer
                colour = self.colour(one, self.mixed(one.fill, inner) if _is_pale(one) else own, inner, lowest, flat)
                lowest = self.row_of(colour) if _is_broad(one) or isinstance(one, Area) else lowest
                colours.append(colour)
                part = self.part(one, here, colour, size)
                parts.append(part)
                far = max(math.hypot(x, y) for x, y, _ in part.points)
                reach = max(reach, far + max(part.width, part.diameter) / 2)
        return parts, colours, math.ceil(reach)

    def point_symbol(self, key, name, layer, colours, parts, extent):
        """The symbols of a drawing have their own names, and are on the layer that's the first to have a copy."""
        number = self.symbol(key, raw.POINT, layer, colours, look.point(parts), extent)
        if name:
            place = next(n for n, one in enumerate(self.symbols) if one.number == number)
            data = self.symbols[place].data
            self.symbols[place] = raw.Symbol(data[:52] + raw.string(name, 32) + data[84:])
        return number

    def part(self, shape, place, colour, size):
        """A line, an area, a circle or a dot of a symbol."""
        area = isinstance(shape, Area)
        outline = shape.boundaries[0] if area and len(shape.boundaries) == 1 else shape
        whole = isinstance(outline, Arc) and abs(abs(outline.end - outline.start) - math.tau) < 1e-6
        if whole:
            centre = (*_rounded(place.point(outline.centre), self.size), 0)
            across = round(2 * outline.radius * size / self.size)
            width = 0 if area else self.width(shape.pen)
            return raw.Part(raw.DOT if area else raw.CIRCLE, 0, colour, width, across + width, (centre,))
        if area:
            edges = [Line(edge) if isinstance(edge, list) else edge for edge in shape.boundaries]
            moved = [curves.moved(edge, place, self.size) for edge in edges]
            return raw.Part(raw.FILLING, 0, colour, 0, 0, tuple(area_points(moved, self.size)))
        moved = curves.moved(shape, place, self.size)
        points = path_points(moved, self.size)
        return raw.Part(raw.STROKE, int(shape.pen.round), colour, self.width(moved.pen), 0, tuple(points))

    # A new file

    def head(self):
        head = struct.pack("<5H2x6IH2x8H", 0x0CAD, 0, raw.VERSION, 10, 0, *[0] * 6, 0, *SCREENS)
        return head[:8].ljust(48, b"\0") + struct.pack("<2H8H", 0, 0, *SCREENS) + b"\0" * 4

    def no_inks(self):
        ink = b"\0" * 20 + struct.pack("<2h", 1500, 0)
        return ink * 32

    def settings(self):
        found = bytearray(raw.SETTINGS_SIZE)
        for form, place, *values in SETTINGS:
            struct.pack_into("<" + form, found, place, *values)
        left, bottom, right, top = self.around()
        struct.pack_into("<2i", found, 0, round((left + right) / 2) << 8, round((bottom + top) / 2) << 8)
        for place in (raw.SCALE, 556, 564, 888):
            struct.pack_into("<d", found, place, self.scale)
        zoom = min(SCREEN[0] * 100 / max(right - left, 1), SCREEN[1] * 100 / max(top - bottom, 1))
        struct.pack_into("<d", found, raw.ZOOM, min(max(zoom, 0.25), 32))
        return bytes(found)


def _dashes(dashes, width):
    """A style as the long dash, the gap, and the short ones in that: how many, their distance and their length."""
    if not any(dashes):
        return None
    if len(dashes) % 2:
        dashes = dashes * 2
    if len(dashes) > DASHES or min(dashes[1::2]) <= 0:
        return None
    first = dashes.index(max(dashes[::2])) & ~1
    main, *rest = dashes[first:] + dashes[:first]
    if main <= 0:
        main = max(width, 2)  # a dot
    if len(rest) == 1:
        return main, rest[0], 0, 0, 0
    gaps, shorts = rest[::2], rest[1::2]
    if max(gaps) - min(gaps) > 1 or max(shorts) - min(shorts) > 1:
        return None
    short = shorts[0] or max(width, 2)
    return main, sum(gaps) + short * len(shorts), len(shorts), short + gaps[0], short


def _is_broad(shape):
    """Whether it can hide what's under it."""
    if isinstance(shape, (Area, Text)):
        return True
    pen = getattr(shape, "pen", None)
    return bool(pen and pen.width and (not pen.on_paper or pen.width * 100 > BROAD))


def _is_pale(shape):
    return isinstance(shape, Area) and bool(shape.fill.cover < 1 or shape.fill.shade or shape.fill.dots)


def _shown(rgb):
    """The nearest colour that there is, as it's kept in two hundredths."""
    return rgb_of(_colour(0, rgb))


def _colour(number, rgb):
    """A colour for the table, whose name is the one it has on web pages."""
    inks = [round((255 - part) / 255 * 200) for part in rgb]
    black = min(inks)
    name = "Black" if tuple(rgb) == (0, 0, 0) else "#{:02X}{:02X}{:02X}".format(*rgb)
    data = struct.pack("<H2x4B", number, *(ink - black for ink in inks), black) + raw.string(name, 32)
    return raw.Colour(data.ljust(raw.COLOUR, b"\xff"))
