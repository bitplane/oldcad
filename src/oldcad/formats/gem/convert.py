"""Turns the calls in a GEM metafile into a general drawing.

The header says which numbers the corners of the page have, and how big it is. Here everything's from the
bottom left corner. Easy-Draw marks which calls make up one figure, and there they're put back together.
"""

import itertools
import math
from dataclasses import dataclass, field, replace

from oldcad.errors import FormatError
from oldcad.formats.gem import document as raw
from oldcad.formats.gem import tables
from oldcad.model.drawing import DEEPEST, UNITS, Drawing, Object, Sheet, View
from oldcad.model.shapes import Arc, Area, Colour, Ellipse, Fill, Line, Lines, Outline, Pen, Place, Reference, Text
from oldcad.shared import atari, curves, parts

PAGE = 1  # the number of the one view
REPLACE, SEE_THROUGH = 1, 2  # writing modes
SQUARE, ARROW, ROUND = 0, 1, 2  # ends of lines
ARROW_LENGTH, ARROW_HALF = 3, 1.5  # in widths of the line, which counts as three pixels if it's thinner
LEAST_ARROW = 3
LONGEST_NAME = 128  # letters of a picture's
# DynaCADD starts its files like this, and has the page in the header upside down.
UPSIDE_DOWN = [raw.LINE_COLOUR, raw.INTERIOR, raw.STYLE, raw.AREA_COLOUR, raw.CLIP]
KINDS = {
    raw.BAR: "rectangle",
    raw.ARC: "arc",
    raw.PIE: "sector",
    raw.CIRCLE: "circle",
    raw.ELLIPSE: "ellipse",
    raw.ELLIPSE_ARC: "arc",
    raw.ELLIPSE_PIE: "sector",
    raw.ROUNDED: "rounded rectangle",
    raw.FILLED_ROUNDED: "rounded rectangle",
}


@dataclass
class Figure:
    """Where an object came from: its calls, and the settings that counted when they started."""

    records: list
    settings: dict = field(repr=False)


def convert(document, tolerant=False):
    return _Converter(document, tolerant).run()


class _Converter:
    def __init__(self, document, tolerant):
        self.document = document
        self.tolerant = tolerant
        self.numbers = itertools.count(1)
        self.settings = {}  # the last record that set each thing
        self.sized = raw.POINTS  # which of the two ways to say how big letters are came last
        self.palette = list(atari.PENS)
        self.shapes = []  # of the figure that's being put together
        self.ends = {}  # what's on the ends of its lines, by the numbers of the shapes
        self.last = None  # the edge that was filled or drawn last
        self.kind = ""
        self.slice = False

    def run(self):
        document = self.document
        extras = {record.extra for record in document.records}
        self.ours = bool(extras & {raw.KIND, raw.PAGE})
        program = "Easy-Draw" if self.ours else "GEM metafile"
        self.new = Drawing(program, [], paper=atari.WHITE, problem=document.problem, source=document)
        self.page("in" if raw.INCHES in extras else "mm")
        self.objects = self.new.objects
        self.depth = {}  # how many groups are inside each group
        self.read(document.records)
        self.new.palette = tuple(self.palette)
        return self.new

    def page(self, unit):
        """The size of the page, and what its corners are called."""
        header = self.document.header
        size = header[8:10]
        if size == tables.WRONG_SIZE and header[12] == tables.PAGES[5][1][0]:
            size = tables.PAGES[5][0]
        wide, high = (length / 10 for length in size)
        left, bottom, right, top = header[10:14]
        calls = [record.call for record in self.document.records[: len(UPSIDE_DOWN)]]
        if calls == UPSIDE_DOWN and top > bottom:
            self.new.note("place-changed: The page is upside down in the file, and was turned over")
            bottom, top = top, bottom
        if wide > 0 and high > 0 and left != right and bottom != top:
            self.new.unit = unit
            self.new.sheets = [Sheet("", (wide, high), "mm")]
            self.new.views[PAGE] = View()
            self.millimetre = 1 / UNITS[unit]
            across, up = wide / (right - left) * self.millimetre, high / (top - bottom) * self.millimetre
            self.start, self.size = (left, bottom), (across, up)
            return
        self.start, self.size = (0, 0), (1, 1 if header[3] == raw.AWAY_FROM_BOTTOM else -1)
        # Nobody knows how big it is, so a pixel is one of its units.
        self.millimetre = 1 / atari.PIXEL

    def read(self, records):
        """Go through the calls. What's outside of a figure becomes an object of its own."""
        started, block, open_groups = None, False, []
        for place, record in enumerate(records):
            extra = record.extra
            if record.call in raw.SETTINGS:
                self.settings = {**self.settings, record.call: record}
                if record.call in (raw.POINTS, raw.LETTER_HEIGHT):
                    self.sized = record.call
            elif record.call == raw.COLOUR:
                self.attempt(_Converter.mix, record)
            elif extra in (raw.FIGURE, raw.BLOCK):
                self.finish(records, started, place)
                started, before, block = place, self.settings, extra == raw.BLOCK
            elif extra in (raw.FIGURE_END, raw.BLOCK_END) and started is not None:
                self.finish(records, started, place + 1, before, "text" if block else "")
                started = None
            elif extra == raw.SLICE:
                self.slice = True
            elif extra == raw.GROUP and len(record.values) > 1:
                self.group(record.values[1])
            elif extra == raw.GROUP_START:
                open_groups.append(len(self.objects))
            elif extra == raw.GROUP_END and open_groups:
                self.group(len(self.objects) - open_groups.pop())
            elif extra == raw.SHADOW_END and started is None and self.objects and self.objects[-1].source:
                self.objects[-1].source.records.append(record)
            elif record.call in DRAWN and (record.call != raw.ESCAPE or record.sub in (raw.IMAGE, raw.NEW_IMAGE)):
                alone = started is None
                self.attempt(DRAWN[record.call], record)
                if alone:
                    self.finish(records, place, place + 1, self.settings)
        if started is not None:
            self.finish(records, started, len(records), before, "text" if block else "")

    def attempt(self, make, record):
        """Do something with a record, which may not have all the numbers that it should."""
        try:
            make(self, record)
        except (IndexError, ValueError) as error:
            text = f"A call doesn't have the numbers it needs: {record.call}"
            if not self.tolerant:
                raise FormatError(text) from error
            self.new.problem = self.new.problem or text

    def finish(self, records, start, end, before=None, kind=""):
        """Make an object of the shapes so far."""
        shapes, ends = self.shapes, self.ends
        kind = kind or self.kind
        self.shapes, self.ends, self.last, self.kind, self.slice = [], {}, None, "", False
        if start is None or not shapes:
            return
        item = Object(next(self.numbers), kind, view=PAGE if self.new.front else None, shapes=shapes)
        item.source = Figure(records[start:end], before or {})
        if ends:
            item.worked_out = True
            item.drawn = []
            for place, shape in enumerate(shapes):
                item.drawn += self.with_ends(shape, ends[place]) if place in ends else [shape]
        self.objects.append(item)

    def group(self, count):
        """Put the last few objects in a group."""
        members = self.objects[-count:] if count > 0 else []
        depth = 1 + max((self.depth.get(item.id, 0) for item in members), default=0)
        if not members or depth >= DEEPEST / 2:
            return
        del self.objects[-count:]
        view = PAGE if self.new.front else None
        item = Object(next(self.numbers), "group", view=view, children=members)
        self.depth[item.id] = depth
        self.objects.append(item)

    # Settings.

    def value(self, call, usual=1, place=0):
        record = self.settings.get(call)
        return record.values[place] if record and len(record.values) > place else usual

    def mix(self, record):
        number, *levels = record.values[:4]
        if not 0 <= number < 256:
            return
        self.palette += [atari.BLACK] * (number + 1 - len(self.palette))
        red, green, blue = (round(min(max(level, 0), 1000) * 255 / 1000) for level in levels)
        self.palette[number] = red, green, blue

    def colour(self, number):
        """Any number that there isn't a colour for is black."""
        return Colour(number, self.palette[number] if 0 <= number < len(self.palette) else atari.BLACK)

    def width(self):
        """How wide lines are in the drawing, or 0 if they're as thin as they can be."""
        record = self.settings.get(raw.LINE_WIDTH)
        width = record.points[0][0] if record and record.points else 1
        return width * abs(self.size[0]) if width > 1 else 0

    def pen(self):
        width, colour = self.width(), self.colour(self.value(raw.LINE_COLOUR))
        kind = self.value(raw.LINE_TYPE)
        mask = self.value(raw.USER_LINE, -1) if kind == atari.OWN_LINE else atari.LINES.get(kind, 0xFFFF)
        # Wide lines never have gaps.
        dashes = () if width > atari.PIXEL * self.millimetre else atari.dashes(mask)
        dashes = tuple(length * self.millimetre for length in dashes)
        return Pen(width=width, dashes=dashes, colour=colour)

    def fill(self):
        """What areas are filled with, or None if it's nothing."""
        mode, interior = self.value(raw.MODE), self.value(raw.INTERIOR, atari.HOLLOW)
        if mode not in (REPLACE, SEE_THROUGH):
            self.new.note(
                "order-changed: Something is drawn as if it only covers what's behind it, and the program mixed them"
            )
        back = self.colour(0) if mode == REPLACE else None
        if interior == atari.HOLLOW:
            return back and Fill(back)
        own = self.settings.get(raw.USER_PATTERN)
        own = own.values[:16] if own else None
        return atari.fill(interior, self.value(raw.STYLE), self.colour(self.value(raw.AREA_COLOUR)), back, own)

    # Places.

    def at(self, point):
        return tuple((value - start) * size for value, start, size in zip(point, self.start, self.size, strict=True))

    def long(self, pair):
        return tuple(abs(value * size) for value, size in zip(pair, self.size, strict=True))

    # Shapes. Each is kept with a key, so that a line around what was filled just before can join it.

    def filled(self, key, edge):
        fill = self.fill()
        if fill:
            pen = (
                Pen(colour=self.colour(self.value(raw.AREA_COLOUR))) if self.value(raw.EDGE) and not self.ours else None
            )
            self.shapes.append(Area([edge], fill, pen))
            self.last = key

    def drawn(self, key, stroke):
        """A line, or the edge of what's just been filled."""
        ends = self.value(raw.ENDS, 0), self.value(raw.ENDS, 0, 1)
        joined = self.last == key and isinstance(self.shapes[-1], Area) and not self.shapes[-1].pen
        self.last = key
        closed = not isinstance(stroke, (Line, Arc, Ellipse, Outline)) or _is_closed(stroke)
        wide = self.width() > atari.PIXEL * self.millimetre
        special = not closed and (ARROW in ends or wide and ROUND in ends)
        if joined and not special:
            area = self.shapes[-1]
            self.shapes[-1] = replace(area, pen=stroke.pen, open=not closed)
            return
        if special:
            self.ends[len(self.shapes)] = ends
            length = self.arrow()[0]
            if ARROW in ends and isinstance(stroke, (Line, Arc)):
                stroke.ends = tuple("arrow" if end == ARROW else "" for end in ends)
                stroke.end_sizes = tuple(length if end == ARROW else 0 for end in ends)
        self.shapes.append(stroke)

    def line(self, record):
        points = record.points
        if len(points) < 2:
            return
        shape = self.shapes[-1] if self.shapes else None
        if len(points) == 3 and self.last == ("arc", points[1]) and self.slice:
            # The straight sides of a slice.
            self.kind = "sector"
            if isinstance(shape, (Arc, Ellipse)):
                self.ends.pop(len(self.shapes) - 1, None)
                self.shapes[-1] = parts.wedge(_as_ellipse(shape))
            return
        closed = len(points) > 3 and points[0] == points[-1]
        corners = points[:-1] if closed else points
        key = _key(points)
        self.kind = self.kind or ("rectangle" if key[0] == "box" else "line" if len(points) == 2 else "polyline")
        self.drawn(key, Line([self.at(point) for point in corners], self.pen(), closed))

    def area(self, record):
        points = record.points
        self.kind = self.kind or "polyline"
        corners = points[:-1] if points[0] == points[-1] else points
        if len(corners) > 2:
            self.filled(_key(points), [self.at(point) for point in corners])

    def box(self, record):
        self.kind = "rectangle"
        box = left, high, right, low = _box(record.points[:2])
        self.filled(
            ("box", box), [self.at(point) for point in ((left, low), (right, low), (right, high), (left, high))]
        )

    def shape(self, record):
        kind, points, values = record.sub, record.points, record.values
        if kind == raw.SPACED:
            self.spaced(record)
            return
        if kind not in KINDS:
            self.new.note("object-lost: There's a kind of shape that nobody knows, so it isn't shown")
            return
        if kind == raw.BAR:
            self.box(record)
            return
        if kind in (raw.ROUNDED, raw.FILLED_ROUNDED):
            box = _box(points[:2])
            corners = self.at(box[:2]), self.at(box[2:])
            low, high = (tuple(map(way, zip(*corners, strict=True))) for way in (min, max))
            radius = tables.CORNER * self.millimetre
            pen = self.pen()
            edge = parts.rounded((*low, *high), radius, radius, pen)
            if not all(a < b for a, b in zip(low, high, strict=True)):
                edge = Line([low, (high[0], low[1]), high, (low[0], high[1])], pen, True)
            self.kind = self.kind or KINDS[kind]
            if kind == raw.FILLED_ROUNDED:
                self.filled(("rounded", box), edge.points if isinstance(edge, Line) else edge)
            else:
                self.drawn(("rounded", box), edge)
            return
        self.round(record, kind, points[0], points, values)

    def round(self, record, kind, middle, points, values):
        """A circle or ellipse, or part of one. Angles are in tenths of a degree and go anticlockwise."""
        if kind in (raw.ARC, raw.PIE, raw.CIRCLE):
            size = points[2 if kind == raw.CIRCLE else 3][0]
            radii = (abs(size * self.size[0]),) * 2
        else:
            radii = self.long(points[1])
        whole = kind in (raw.CIRCLE, raw.ELLIPSE)
        start, end = (0, 3600) if whole else values[:2]
        turn = (end - start) % 3600 or (3600 if start != end or whole else 0)
        whole = turn == 3600
        first = 0 if whole else math.radians(start % 3600 / 10)
        pen, centre = self.pen(), self.at(middle)
        round_one = math.isclose(*radii, rel_tol=2e-3)
        angles = first, first + (math.tau if whole else math.radians(turn / 10))
        if round_one:
            edge = Arc(centre, radii[0], *angles, pen)
        else:
            edge = Ellipse(centre, radii, 0, *angles, pen)
        name = ("circle" if round_one else "ellipse") if whole else KINDS[kind]
        self.kind = self.kind if self.kind == "sector" else name
        key = "round", middle, radii, angles
        if kind in (raw.CIRCLE, raw.ELLIPSE):
            self.filled(key, edge)
        elif kind in (raw.PIE, raw.ELLIPSE_PIE):
            self.slice = True
            self.filled(key, parts.wedge(_as_ellipse(edge)))
        elif self.last == key and self.slice:
            self.shapes[-1] = replace(self.shapes[-1], pen=pen)
            self.last = "arc", middle
        else:
            self.drawn(key, edge)
            if not whole:
                self.last = "arc", middle

    def marker(self, record):
        kind = self.value(raw.MARKER_TYPE)
        height = self.settings.get(raw.MARKER_HEIGHT)
        height = height.points[0][1] * abs(self.size[1]) if height and height.points else 0
        half = max(height, 2 * LEAST_ARROW * atari.PIXEL * self.millimetre) / 2
        pen = Pen(colour=self.colour(self.value(raw.MARKER_COLOUR)))
        self.kind = "marker"
        for point in record.points:
            x, y = self.at(point)
            lines = [[(x + a * half, y + b * half) for a, b in line] for line in MARKERS.get(kind, MARKERS[3])]
            self.shapes.append(Lines(lines, pen))

    def text(self, record):
        self.letters(record.points[0], atari.decode(record.values), 0)

    def spaced(self, record):
        """Text that's made as long as it says, with room between the letters."""
        self.letters(record.points[0], atari.decode(record.values[2:]), abs(record.points[1][0] * self.size[0]))

    def letters(self, point, text, length):
        self.kind = "text"
        if not text.strip():
            return
        points = self.settings.get(raw.POINTS)
        height = self.settings.get(raw.LETTER_HEIGHT)
        size = (points.values[0] if points and points.values else 10) * 25.4 / 72 * self.millimetre
        if height and height.points and self.sized == raw.LETTER_HEIGHT:
            size = abs(height.points[0][1] * self.size[1]) / tables.CAPITALS
        if size <= 0:
            return
        font, look = self.value(raw.FONT), self.value(raw.EFFECTS, 0)
        usual = tables.width(text, font) * size
        width = usual / len(text)
        gap = (length - usual) / (len(text) - 1) if length and len(text) > 1 else 0
        if abs(gap) < 0.25 * width:
            gap = 0
        across, up = self.value(raw.ALIGN, 0), self.value(raw.ALIGN, 0, 1)
        capital = tables.CAPITALS * size
        down = {1: capital / 2, 2: capital, 3: -tables.UNDER * size, 4: -tables.UNDER * size, 5: capital}.get(up, 0)
        angle = math.radians(self.value(raw.LETTER_ANGLE, 0) / 10)
        x, y = self.at(point)
        self.shapes.append(
            Text(
                (x + down * math.sin(angle), y - down * math.cos(angle)),
                text,
                font_name(font, look),
                capital,
                width,
                angle,
                tables.SLANT if look & atari.ITALIC else 0,
                {1: "centre", 2: "right"}.get(across, "left"),
                letter_spacing=gap / width,
                line_spacing=tables.STEP / tables.CAPITALS,
                underlined=bool(look & atari.UNDERLINED),
                bold=bool(look & atari.BOLD),
                pen=Pen(colour=self.colour(self.value(raw.TEXT_COLOUR))),
                length=length or usual,
            )
        )

    def picture(self, record):
        """A picture in another file, whose name is all there is."""
        self.kind = "image"
        name = atari.decode(record.values[5 if record.sub == raw.IMAGE else 8 :][:LONGEST_NAME])
        left, high, right, low = _box(record.points[:2])
        corners = self.at((left, high)), self.at((right, low))
        (x, y), (right, top) = (tuple(map(way, zip(*corners, strict=True))) for way in (min, max))
        self.shapes.append(Reference(name, Place((x, y, 0), (right - x, 0, 0), (0, top - y, 0))))

    def cells(self, record):
        self.new.note("picture-lost: A picture made of dots isn't shown")

    # The ends of lines.

    def arrow(self):
        """The length and half the width of an arrowhead."""
        pixel = atari.PIXEL * self.millimetre
        wide = max(self.width(), LEAST_ARROW * pixel)
        return ARROW_LENGTH * wide + pixel, ARROW_HALF * wide + pixel

    def with_ends(self, shape, ends):
        """What the program draws for a line with something on its ends."""
        pen = shape.pen
        flat = curves.strokes(
            replace(shape, ends=("", "")) if hasattr(shape, "ends") else shape, 0.01 * self.millimetre
        )
        if not flat or len(flat[0]) < 2:
            return [shape]
        points, extra = flat[0], []
        wide = max(pen.width, LEAST_ARROW * atari.PIXEL * self.millimetre)
        length, half = (size * wide + atari.PIXEL * self.millimetre for size in (ARROW_LENGTH, ARROW_HALF))
        plain = Pen(colour=pen.colour)
        for end in ends:
            tip = points[0]
            if end == ROUND and pen.width:
                extra.append(Area([Arc(tip, pen.width / 2, 0, math.tau, plain)], Fill(pen.colour)))
            elif end == ARROW:
                place = next((n for n, point in enumerate(points) if math.dist(point, tip) >= length), len(points) - 1)
                tail = points[place]
                angle = math.atan2(tail[1] - tip[1], tail[0] - tip[0])
                extra.append(parts.arrow(tip, angle, length, half, "delta", plain))
                inside = min(length, math.dist(tip, tail)) / 2
                points = [(tip[0] + inside * math.cos(angle), tip[1] + inside * math.sin(angle)), *points[place:]]
            points = points[::-1]
        return [Line(points, pen), *extra]


DRAWN = {
    raw.LINE: _Converter.line,
    raw.MARKER: _Converter.marker,
    raw.TEXT: _Converter.text,
    raw.AREA: _Converter.area,
    raw.CELLS: _Converter.cells,
    raw.SHAPE: _Converter.shape,
    raw.BOX: _Converter.box,
    raw.ESCAPE: _Converter.picture,
}
_PLUS, _CROSS = [[(-1, 0), (1, 0)], [(0, -1), (0, 1)]], [[(-1, -1), (1, 1)], [(-1, 1), (1, -1)]]
MARKERS = {
    1: [[(0, 0), (0, 0)]],
    2: _PLUS,
    3: [*_PLUS, *_CROSS],
    4: [[(-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1)]],
    5: _CROSS,
    6: [[(-1, 0), (0, 1), (1, 0), (0, -1), (-1, 0)]],
}


def font_name(font, look=0):
    """The name of a font, with the looks that there's nowhere else for."""
    name = tables.FONTS.get(font, f"font {font}")
    looks = [word for bit, word in tables.NAMED.items() if look & bit]
    return f"{name}, {' '.join(looks)}" if looks else name


def _as_ellipse(edge):
    if isinstance(edge, Ellipse):
        return edge
    return Ellipse(edge.centre, (edge.radius, edge.radius), 0, edge.start, edge.end, edge.pen)


def _is_closed(stroke):
    if isinstance(stroke, (Line, Outline)):
        return stroke.closed
    return abs(stroke.end - stroke.start) >= math.tau


def _box(points):
    """The least and most of each number."""
    xs, ys = zip(*points, strict=True)
    return min(xs), min(ys), max(xs), max(ys)


def _key(points):
    """What to know an edge by. The four corners of an upright box can be in any order."""
    if len(points) == 5 and points[0] == points[4]:
        level = all(a[0] == b[0] or a[1] == b[1] for a, b in itertools.pairwise(points))
        if level and _box(points[:3:2]) == _box(points[1::2]) == _box(points):
            return "box", _box(points)
    return "points", points
