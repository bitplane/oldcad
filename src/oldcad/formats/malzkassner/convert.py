"""Turns what's in a Malz++Kassner CAD file into a general drawing.

Places in the file are millimetres on the sheet, from its middle. The drawing has them the way the program
shows them, from the origin of the coordinate system that's in use and at its scale.
"""

import itertools
import math
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.malzkassner import dimensions, tables
from oldcad.formats.malzkassner import document as raw
from oldcad.model import drawing
from oldcad.model.shapes import (
    Arc,
    Area,
    Bezier,
    Colour,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Lines,
    Marker,
    Outline,
    Pen,
    Place,
    Reference,
    named,
)
from oldcad.shared import curves

PROGRAM = "Malz++Kassner CAD"
KINDS = {
    "Line": "line",
    "Hatch": "hatching",
    "Circle": "circle",
    "CircArc": "arc",
    "CircSec": "sector",
    "CircSegm": "segment",
    "Zigzag": "zigzag",
    "Spline": "spline",
    "Curve": "curve",
    "Surface": "area",
    "Ellipse": "ellipse",
    "ElliArc": "elliptical arc",
    "ElliSec": "elliptical sector",
    "ElliSegm": "elliptical segment",
    "LineStr": "line with ends",
    "LineCurved": "arc with ends",
    "StdText": "text",
    "FrameText": "text in a frame",
    "Mark": "point",
    "GeoLine": "guide line",
    "GeoCircle": "guide circle",
    "GeoElli": "guide ellipse",
}
LEAST = {"Line": 2, "Zigzag": 2, "Spline": 2, "LineStr": 2, "Mark": 1, "GeoLine": 2, "GeoCircle": 2, "GeoElli": 3}
# The marks that only help to draw, with the name that each has in the file and how many points.
GUIDES = {"guide line": ("GeoLine", 2), "guide circle": ("GeoCircle", 2), "guide ellipse": ("GeoElli", 3)}
SYMBOL, COPY, DIMENSION = "symbol", "copy", "dimension"
WHITE = (255, 255, 255)
MOST_SCALE = 1e6  # of a copy
MOST_SYMBOLS = 5000  # with all the ways that they can look
DEEPEST = 20  # copies in copies that each say how things look
ZIGZAG = 30  # millimetres from one to the next
ZIGZAGS = (0, 0), (0.259, -0.966), (0.776, 0.966), (1.035, 0)  # the points of one


def convert(document):
    return _Converter(document).run()


class _Converter:
    def __init__(self, document):
        self.document = document
        self.numbers = itertools.count(1)
        self.blocks = {}  # by name
        self.symbols = {}  # by name and by what a copy says about how they look
        self.handed = ()  # what the copy that's being read says

    def run(self):
        document = self.document
        self.new = drawing.Drawing(PROGRAM, [], "mm", WHITE, source=document)
        self.new.problem = document.problem
        self.scale, self.size, self.origin, self.inside = 1, 1, (0, 0), Place()
        self.pens = self.trying(self.looks, "PEN") or {}
        self.layer_looks = self.trying(self.looks, "LAYER") or {}
        self.patterns = self.trying(self.dashes) or {}
        self.trying(self.system)
        self.trying(self.layers)
        for record in document.records(raw.BLOCKS):
            self.blocks.setdefault(self.name(record), record)
        for name in self.blocks:
            self.symbol(name)
        self.inside = Place.at(self.origin, (1 / self.size, 1 / self.size))
        self.new.objects = [self.object(record) for record in document.records(raw.OBJECTS)]
        if self.new.views:
            for item in self.new.objects:
                item.view = 1
        for item in self.new.everything():
            if item.layer is not None and item.layer not in self.new.layers:
                self.new.layers[item.layer] = drawing.Layer(item.layer, Colour(rgb=(0, 0, 0)), scale=self.scale)
        return self.new

    def trying(self, work, *given):
        """Do some of the work. If the file is damaged there, that's written down and the rest can go on."""
        try:
            return work(*given)
        except (ArithmeticError, IndexError, ValueError) as error:
            problem = str(error) if isinstance(error, FormatError) else "Something is missing"
            self.new.problem = self.new.problem or problem
            return None

    def system(self):
        """The sheet, and the origin, scale and unit of the coordinate system that the program shows."""
        page = next(iter(self.document.rows("PAGE")), ())
        size = tuple(raw.number(field) for field in page[2:4]) if len(page) > 3 else (210, 297)
        self.new.sheets = [drawing.Sheet("", size, "mm")]
        corner = tuple(-length / 2 for length in size)
        windows = self.document.rows("WINDOW")
        # The second is the one that the program opens a drawing in.
        number = raw.whole(windows[2][0]) if len(windows) > 2 else 0
        systems = self.document.rows("SYSTEM")
        row = next((row for name, row in _pairs(systems[1:]) if raw.whole(name[1]) == number), None) if number else None
        if row:
            scale, unit = abs(raw.number(row[2])), raw.whole(row[7])
            if not 1e-9 < scale < 1e9:
                raise FormatError("A coordinate system doesn't have a scale")
            corner = raw.number(row[5]), raw.number(row[6])
            self.new.unit = tables.NAMES.get(unit, "mm")
            self.scale, self.size = 1 / scale, scale * drawing.UNITS[self.new.unit]
        self.origin = tuple(-length / self.size for length in corner)
        if any(abs(place + length / 2) > 1e-6 for place, length in zip(corner, size, strict=True)):
            origin = tuple((place + length / 2) / self.size for place, length in zip(corner, size, strict=True))
            self.new.views[1] = drawing.View(scale=self.scale, ratio=self.scale, origin=origin)

    def looks(self, name):
        """The rows of a pen or a layer that say how things look on the screen, by its number."""
        found = {}
        rows = self.document.rows(name)
        for title, look in _pairs(rows[1:]) if rows else ():
            if number := self.trying(raw.whole, title[1]):
                found[number] = look
        return found

    def dashes(self):
        """The dashes and gaps of each kind of line, in widths of that."""
        rows = self.document.rows("LINE")
        return {
            raw.whole(row[1]): tuple(abs(raw.number(field)) / 100 for field in row[4:]) for row in rows[1:] if row[1:]
        }

    def layers(self):
        rows = self.document.rows("LAYER")
        for title, look in _pairs(rows[1:]):
            number = raw.whole(title[1])
            seen = bool(raw.whole(look[-1]) & tables.SHOWN)
            name = raw.letters(title[0])
            self.new.layers[number] = drawing.Layer(number, Colour(rgb=(0, 0, 0)), name, seen, seen, self.scale)

    def name(self, record):
        return self.trying(lambda: raw.letters(record.rows[0][11])) or ""

    def symbol(self, name, handed=()):
        """The number of a symbol. There's another one for copies that say how what's in it looks."""
        known = self.symbols.get((name, handed))
        if known is None and len(self.symbols) >= MOST_SYMBOLS:
            known = self.symbols.get((name, ()))
        if known is not None:
            return known
        plain = self.symbol(name) if handed else None
        record = self.blocks[name]
        number = self.symbols[name, handed] = next(self.numbers)
        item = drawing.Object(number, SYMBOL, name=name, source=None if handed else record)
        self.new.symbols.append(item)
        before = self.inside, self.handed
        self.inside, self.handed = Place.at((0, 0), (1 / self.size, 1 / self.size)), handed
        self.trying(self.attributes, item, record.rows)
        item.children = [self.object(member) for member in record.members]
        self.inside, self.handed = before
        if handed and _alike(item, next(one for one in self.new.symbols if one.id == plain)):
            # Everything in it has its own look, whatever the copy says.
            self.new.symbols.remove(item)
            self.symbols[name, handed] = plain
            return plain
        return number

    def attributes(self, item, rows):
        for row in rows:
            if raw.tag(row) in (tables.VALUE, tables.ANOTHER_VALUE):
                item.attributes[raw.letters(row[4]).rstrip(":")] = drawing.Attribute(raw.letters(row[5]))

    def object(self, record):
        item = drawing.Object(next(self.numbers), KINDS.get(record.kind, ""), source=record)
        found = self.trying(self.copy if record.kind == raw.INSERT else self.shapes, item, record)
        item.shapes = found or []
        return item

    def copy(self, item, record):
        item.word = COPY
        look, *others = record.rows
        item.layer = raw.whole(look[10])
        library, name = raw.letters(look[11]), raw.letters(look[12])
        a, b, c, d = raw.finite(*look[13:17], most=MOST_SCALE)
        x, y = raw.finite(*look[17:19])
        self.attributes(item, others)
        target = None
        if library == "*" and name in self.blocks:
            flags = raw.whole(look[2]) & tables.ALL
            own = ((flags, tuple(look[4:9])),) if flags else ()
            target = self.symbol(name, self.handed + own if len(self.handed) < DEEPEST else self.handed)
        else:
            self.new.note("symbol-lost: A symbol isn't in the file")
        small = Place.at((0, 0), (self.size, self.size))
        place = small.inside(Place((x, y, 0), (a, b, 0), (c, d, 0))).inside(self.inside)
        return [Reference(name, place, target)]

    def shapes(self, item, record):
        """What an object is. It's worked out on the sheet, and then put where it goes."""
        parts = raw.Parts(record.rows)
        item.layer = parts.layer
        make = getattr(self, "make_" + record.kind.lower(), None)
        if record.kind in dimensions.KINDS:
            item.word = DIMENSION
            made = self.dimension(parts, record.kind)
        elif make and len(parts.points) < LEAST.get(record.kind, 0):
            raise FormatError("An object doesn't have all of its points")
        elif make:
            made = make(parts, _Look(self, parts.look, parts.layer))
        else:
            self.new.note("object-lost: There's something that oldcad doesn't know")
            return []
        shapes, drawn = made if isinstance(made, tuple) else (made, None)
        if drawn is not None:
            item.drawn, item.worked_out = self.placed(drawn), True
        return self.placed(shapes)

    def placed(self, shapes):
        return [curves.moved(shape, self.inside, 1e-3) for shape in shapes]

    def make_line(self, parts, look):
        return _seen([Line(parts.points[:2], look.pen)], look)

    def make_zigzag(self, parts, look):
        (a, b), at = parts.points[:2], []
        length = math.dist(a, b)
        if not length:
            return self.make_line(parts, look)
        x, y = ((q - p) / length for p, q in zip(a, b, strict=True))
        count = min(max(1, round(length / ZIGZAG)), 1000)
        for number in range(count):
            middle = ZIGZAG * (number + 0.5) if length >= ZIGZAG else length / 2
            at += [(middle + along, up) for along, up in ZIGZAGS]
        points = [a, *((a[0] + along * x - up * y, a[1] + along * y + up * x) for along, up in at), b]
        shapes = [Line([a, b], look.pen)]
        return shapes, [] if look.unseen else [Line(points, look.pen)]

    def make_linestr(self, parts, look):
        line = Line(parts.points, replace(look.pen, dashes=look.pen.dashes))
        heads = parts.row(tables.ARROWS)[4:8]
        return self.with_ends(line, heads, look, *dimensions.ends(parts.points, heads, look.pen))

    def make_linecurved(self, parts, look):
        arc = _arc(parts, look.pen)
        heads = parts.row(tables.ARROWS)[4:8]
        return self.with_ends(arc, heads, look, *dimensions.arc_ends(arc, heads, look.pen))

    def with_ends(self, line, heads, look, longer, drawn):
        kinds = [raw.whole(field) for field in heads[::2]]
        names = {tables.NOTHING: "", tables.DOT: "bullet", tables.CIRCLE: "bullet", tables.SLASH: ""}
        head = tables.HEAD * max(look.pen.width, tables.THINNEST)
        line.ends = tuple(names.get(kind, "arrow") for kind in kinds)
        line.end_sizes = tuple(head if name == "arrow" else head * 0.3 if name else 0 for name in line.ends)
        return [line], [] if look.unseen else [longer, *drawn]

    def make_circle(self, parts, look):
        centre, edge = parts.points[:2]
        return _filled([Arc(centre, math.dist(centre, edge), 0, math.tau, look.pen)], look)

    def make_circarc(self, parts, look):
        return _seen([_arc(parts, look.pen)], look)

    def make_circsec(self, parts, look):
        return _filled([_wedge(_arc(parts, look.pen))], look)

    def make_circsegm(self, parts, look):
        return _filled([Outline([_arc(parts, look.pen)], look.pen, closed=True)], look)

    def make_ellipse(self, parts, look):
        return _filled([_ellipse(parts, look.pen)], look)

    def make_elliarc(self, parts, look):
        return _seen([_ellipse(parts, look.pen)], look)

    def make_ellisec(self, parts, look):
        return _filled([_wedge(_ellipse(parts, look.pen))], look)

    def make_ellisegm(self, parts, look):
        return _filled([Outline([_ellipse(parts, look.pen)], look.pen, closed=True)], look)

    def make_spline(self, parts, look):
        points = [point for point, _ in itertools.groupby(parts.points)]
        if len(points) < 3:
            return _seen([Line(points, look.pen)], look)
        return _seen([Bezier(spline(points), look.pen, degree=4)], look)

    def make_curve(self, parts, look):
        return _seen([_path(contour, look.pen, False) for contour in _contours(parts) if len(contour) > 1], look)

    def make_surface(self, parts, look):
        return _filled([_path(contour, look.pen, True) for contour in _contours(parts) if len(contour) > 1], look)

    def make_hatch(self, parts, look):
        points = [point for tag, point in parts.tagged if tag in (tables.START, tables.END)]
        return _seen([Lines([list(pair) for pair in zip(points[::2], points[1::2], strict=False)], look.pen)], look)

    def make_mark(self, parts, look):
        return [Marker("point", parts.points[:1])]

    def make_geoline(self, parts, look):
        return [Marker("guide line", parts.points[:2])]

    def make_geocircle(self, parts, look):
        return [Marker("guide circle", parts.points[:2])]

    def make_geoelli(self, parts, look):
        return [Marker("guide ellipse", parts.points[:3])]

    def make_stdtext(self, parts, look):
        own = _Look(self, parts.style, parts.layer)
        a, b, c, d, x, y = raw.finite(*parts.style[9:15])
        spacing, _, between, align = (*parts.style[15:], "", "", "", "")[:4]
        style = dimensions.Lettering(parts.font, own.text_colour, (a, b), (c, d))
        words = parts.texts[0].replace(raw.NEW_LINE, "\n")
        align = tables.ALIGNS.get(raw.whole(align), "left")
        text = style.text((x, y), words, align, raw.number(spacing), raw.number(between))
        return [text] if text else []

    def make_frametext(self, parts, look):
        """Text that fills a frame, from its top left corner. The program works out where each row ends."""
        own = _Look(self, parts.style, parts.layer)
        size, spacing = raw.number(parts.style[9]), raw.number(parts.style[10])
        between, align = (*parts.style[12:], "", "")[:2]
        between = raw.number(between)
        start, across, down = parts.points[:3]
        wide, high = math.dist(start, across), math.dist(start, down)
        if not (wide and high and size > 0):
            return []
        x, y = ((q - p) / wide for p, q in zip(start, across, strict=True))
        up = tuple((p - q) / high for p, q in zip(start, down, strict=True))
        style = dimensions.Lettering(parts.font, own.text_colour, (x * size, y * size), (up[0] * size, up[1] * size))
        words = "\n".join(_wrapped(parts.texts[0].replace(raw.NEW_LINE, "\n"), wide / size, spacing))
        align = tables.ALIGNS.get(raw.whole(align), "left")
        along = {"left": 0, "centre": wide / 2, "right": wide}[align]
        place = tuple(
            corner + along * a - tables.RISE * size * b for corner, a, b in zip(start, (x, y), up, strict=True)
        )
        text = style.text(place, words, align, spacing, between)
        return [text] if text else []

    def dimension(self, parts, kind):
        look = _Look(self, parts.look, parts.layer)
        own = _Look(self, parts.style, parts.layer)
        found = dimensions.Measure(kind, parts, look.pen, own.text_colour)
        name, points, roles, radius = found.meaning()
        text = "".join(parts.texts[:3])
        shape = Dimension(name, named(roles, points), radius, text, look.pen)
        return [shape], [] if look.unseen else found.picture()


class _Look:
    """How something looks, once its pen, its layer and the copy of the symbol that it's in have had their say."""

    def __init__(self, converter, row, layer):
        own = (*row, *[""] * 7)[:7]
        kept, fields = raw.whole(own[0]), list(own[2:])
        handed = [(~0, converter.pens.get(raw.whole(own[1])))]
        if other := converter.layer_looks.get(layer):
            handed.append((raw.whole(other[0]), other[2:]))
        for flags, other in (*handed, *converter.handed):
            for place, field in enumerate(other[:5] if other else ()):
                bit = tables.OWN_MODE << place
                if flags & bit and not kept & bit:
                    fields[place] = field
        self.mode = raw.whole(fields[0])
        self.fill, colour = Colour(rgb=raw.colour(fields[1])), Colour(rgb=raw.colour(fields[2]))
        width, pattern = abs(raw.number(fields[3])), converter.patterns.get(raw.whole(fields[4]), ())
        dashes = tuple(length * max(width, tables.THINNEST) for length in pattern)
        self.pen = Pen(width=width, dashes=dashes, on_paper=True, colour=colour)
        self.unseen = self.mode in (tables.FILLED, tables.ERASER)
        self.text_colour = self.fill if self.mode in (tables.FILLED, tables.BOTH) else colour


def _alike(one, other):
    """Whether two symbols from the same block have the same in them."""
    looks = ([(item.layer, item.shapes, item.drawn) for item in symbol.children] for symbol in (one, other))
    return next(looks) == next(looks)


def _pairs(rows):
    """The fields of rows such as `"name",1,` that have more rows before the semicolon, with the name apart."""
    for row in rows:
        if row[0].startswith('"') and len(row) > 2:
            yield row[:2], row[2:]


def _seen(shapes, look):
    """Lines, which don't show if they're only filled."""
    return (shapes, []) if look.unseen else shapes


def _filled(shapes, look):
    """Shapes with an inside. Where several of them overlap, it's outside again."""
    if look.mode not in tables.FILLS:
        return shapes
    # An eraser is a fill that's the colour of the paper.
    colour = Colour(rgb=WHITE) if look.mode in (tables.ERASER, tables.RUBBED) else look.fill
    pen = look.pen if look.mode in tables.OUTLINES else None
    return [Area([_boundary(shape) for shape in shapes], Fill(colour), pen)]


def _boundary(shape):
    return shape.places if isinstance(shape, Line) else shape


def _arc(parts, pen):
    """An arc on a circle, between the directions of two more points."""
    centre, edge, start, end = parts.points[:4]
    start, end = _turns(centre, start, end, parts.ways[0] if parts.ways else 1)
    return Arc(centre, math.dist(centre, edge), start, end, pen)


def _turns(centre, start, end, way):
    start, end = (math.atan2(y - centre[1], x - centre[0]) for x, y in (start, end))
    return start, _after(start, end, way)


def _after(start, end, way):
    """The angle of an end, on the way that it goes round from the start."""
    turn = (end - start) % math.tau if way >= 0 else -((start - end) % math.tau)
    return start + turn


def _ellipse(parts, pen):
    """An ellipse from its middle and the ends of two half axes, which don't have to be square to each other."""
    centre, a, b, *ends = parts.points[:5]
    a, b = ((x - centre[0], y - centre[1]) for x, y in (a, b))
    across = Place((*centre, 0), (*a, 0), (*b, 0))
    size = a[0] * b[1] - a[1] * b[0]
    if not size:
        return Line(
            [(centre[0] - a[0] - b[0], centre[1] - a[1] - b[1]), (centre[0] + a[0] + b[0], centre[1] + a[1] + b[1])],
            pen,
        )
    start, end = 0, math.tau
    if len(ends) == 2:
        on = [
            ((x * b[1] - y * b[0]) / size, (y * a[0] - x * a[1]) / size)
            for x, y in ((x - centre[0], y - centre[1]) for x, y in ends)
        ]
        way = (parts.ways[0] if parts.ways else 1) * (1 if size > 0 else -1)
        start, end = _turns((0, 0), *on, way)
    return curves.moved(Ellipse((0, 0), (1, 1), 0, start, end, pen), across, 0)


def _wedge(curve):
    """A curve, and the lines from its ends to its middle."""
    if isinstance(curve, Line):
        return curve
    ends = curves.flatten(replace(curve), 1e9)
    return Outline([curve, Line([ends[-1], curve.centre, ends[0]], curve.pen)], curve.pen, closed=True)


def spline(points):
    """The curve that the program draws through points, as Bézier curves with five points each.

    Through any three points in a row there's a curve of two cubics that's straight at its ends. Between two points
    the program goes from the curve round the first to the one round the second, bit by bit.
    """
    lengths = [math.dist(a, b) for a, b in itertools.pairwise(points)]

    def middle(place):
        """How fast the curve round a point goes through it, for each unit of length."""
        before, after = lengths[place - 1], lengths[place]
        return tuple(
            ((q - p) / before * after + (r - q) / after * before) / (before + after)
            for p, q, r in zip(points[place - 1], points[place], points[place + 1], strict=True)
        )

    found = [points[0]]
    for place, (a, b) in enumerate(itertools.pairwise(points)):
        length, halves = lengths[place], []
        if place:
            # The second half of the curve round the start, which is straight at its end.
            leave = tuple(p + slope * length / 3 for p, slope in zip(a, middle(place), strict=True))
            halves.append((a, leave, tuple((p + q) / 2 for p, q in zip(leave, b, strict=True)), b))
        if place < len(points) - 2:
            arrive = tuple(q - slope * length / 3 for q, slope in zip(b, middle(place + 1), strict=True))
            halves.append((a, tuple((p + q) / 2 for p, q in zip(a, arrive, strict=True)), arrive, b))
        first, last = halves[0], halves[-1]
        # The first times (1 - t) and the last times t, which is one degree higher.
        for step in range(1, 5):
            before = last[step - 1]
            after = first[step] if step < 4 else (0, 0)
            found.append(tuple((p * step + q * (4 - step)) / 4 for p, q in zip(before, after, strict=True)))
    return found


def _contours(parts):
    """The lines and curves of each edge of an area, as a kind and its points."""
    found, pending = [], []
    bends = iter(parts.bends)
    for tag, point in parts.tagged:
        if tag == tables.START or not found:
            found.append([point])
        elif tag in (tables.LEAVE, tables.ARRIVE):
            pending.append(point)
            continue
        elif tag == tables.ARC:
            found[-1].append(("arc", point, next(bends, (1, 0))))
        elif len(pending) == 2:
            found[-1].append(("curve", *pending, point))
        else:
            found[-1].append(("line", point))
        pending = []
    return found


def _path(contour, pen, closed):
    """One edge, as a line if it's straight all along."""
    start, *steps = contour
    if all(step[0] == "line" for step in steps):
        return Line([start, *(step[1] for step in steps)], pen, closed=closed)
    parts, last = [], start
    for step in steps:
        if step[0] == "line":
            if parts and isinstance(parts[-1], Line):
                parts[-1].points.append(step[1])
            else:
                parts.append(Line([last, step[1]], pen))
            last = step[1]
        elif step[0] == "curve":
            parts.append(Bezier([last, *step[1:]], pen))
            last = step[-1]
        else:
            parts.append(_bend(last, step[1], *step[2], pen))
            last = step[1]
    if len(parts) == 1 and not closed:
        return parts[0]
    return Outline(parts, pen, closed)


def _bend(start, end, way, height, pen):
    """An arc from one point to another, given how far to the left of the line between them its middle is."""
    x, y = end[0] - start[0], end[1] - start[1]
    centre = (start[0] + end[0]) / 2 - height * y, (start[1] + end[1]) / 2 + height * x
    if not (x or y):
        return Line([start, end], pen)
    return Arc(centre, math.dist(centre, start), *_turns(centre, start, end, way), pen)


def _wrapped(text, wide, spacing):
    """The rows of a text that fit in a frame, whose width is in sizes of the font."""
    for line in text.split("\n"):
        row = ""
        for word in line.split(" "):
            longer = f"{row} {word}" if row else word
            if row and tables.length_of(longer) + spacing * len(longer) > wide:
                yield row
                row = word
            else:
                row = longer
        yield row
