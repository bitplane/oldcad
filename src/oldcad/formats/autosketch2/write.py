"""Turns a general drawing into an AutoSketch 2.0 file."""

import itertools
import math
import struct
from collections import Counter
from dataclasses import replace

from oldcad.formats.autosketch2 import dimensions, tables
from oldcad.formats.autosketch2 import document as raw
from oldcad.formats.autosketch2.convert import DEGREE, Style, convert, open_knots
from oldcad.formats.autosketch2.document import Document, Record, sealed
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Area, Bezier, BSpline, Dimension, Fill, Line, Marker, Outline, Pen, Text
from oldcad.shared import curves, geometry, lettering, triangles
from oldcad.shared.dimensions import ALIGNED, ANGULAR, ROTATED, THREE_POINT, measure_of, written
from oldcad.shared.fonts import autosketch
from oldcad.shared.simplify import Limits, at_real_size, nearest_style, simplify

LONGEST_TEXT = 255  # letters
MOST_POINTS = 2000  # in a line
MOST_CORNERS = 100  # of an area
MOST_IN_GROUP = 65535
SEGMENTS = 16  # to draw each part of a curve with
PAPER = 12, 9  # the size of a new drawing
TEXT = 0.3  # the height of its letters
STYLE_SIZE = 0.5  # the scale of its dashes
SCREEN = 640, 464  # dots that the drawing is shown on
WIDEST_PEN = 0.7  # millimetres
WHITE = (255, 255, 255)
# There's no white or grey, so what's nearest to one of these is black, or isn't there if it's the paper.
GREYS = (WHITE, (223, 223, 223), (191, 191, 191), (159, 159, 159), (127, 127, 127), (95, 95, 95), (63, 63, 63))

PALE = range(len(tables.COLOURS) + 1, len(tables.COLOURS) + 4)  # greys that a filled area is nothing like in black


def _keeps(thing):
    if isinstance(thing, Dimension):
        if (
            thing.pen.width
            or not isinstance(thing.style, Style)
            or not math.isfinite(thing.style.height)
            or thing.style.height <= 0
        ):
            return False
        ends = [thing.points[0], thing.points[-2]] if thing.kind != "angle" else [(0, 0), (1, 1)]
        return len(_dimension_text(thing)) <= dimensions.LONGEST and ends[0] != ends[1]
    return isinstance(thing, BSpline) and _sort(thing) is not None


def _length(text):
    """How long a text is in the standard font, in widths."""
    font = lettering.KNOWN[autosketch.STANDARD]
    return font.starts(text)[1] / font.width if text else 0


LIMITS = Limits(
    program="AutoSketch 2.0",
    unit="",
    shapes=(Arc, Area, Bezier, Line, Marker, Text),
    styles=tables.STYLES,
    fills=(Fill(),),
    palette=tables.COLOURS + GREYS,
    paper=WHITE,
    layers=tables.LAYERS,
    layer_name=0,
    text=LONGEST_TEXT // 3,  # as a sign takes three letters in the file
    letters="latin-1",
    aligns=("left",),
    length_of=_length,
    points=MOST_POINTS,
    degree=DEGREE,
    slants=True,
    underlines=True,
    several=True,
    groups=True,
    furthest=1e9,
    keeps=_keeps,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was.
    """
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source, tolerant=True) if source else None
    if before and before == original:
        return source.to_bytes(), []
    whole = before and len(source.head) == raw.START
    same = []
    if whole and original.unit == before.unit:
        were = {item.id: item for item in before.everything()}
        same = [
            item.id
            for item in original.everything()
            if were.get(item.id) == item and item.layer in range(1, tables.LAYERS + 1)
        ]
    placed = at_real_size(original)
    if not placed.sheet:
        placed = replace(placed, objects=[_with_dimensions(item, set(same)) for item in placed.objects])
    thinner = replace(
        placed,
        objects=[_thinner(item, set(same)) for item in placed.objects],
        symbols=[_thinner(item, set(same)) for item in placed.symbols],
    )
    new = simplify(thinner, LIMITS, same=same)
    if (thinner.objects, thinner.symbols) != (placed.objects, placed.symbols):
        new.note("width-changed: A line has the width of the plotter's pen")
    return _Writer(new, before if whole else None, set(same)).run().to_bytes(), new.notes


def _thinner(item, same):
    """An object without the widths that any pen has on paper, as lines don't have one. A wide line stays a filled area."""
    if item.id in same:
        return item

    def thin(shape):
        pen = getattr(shape, "pen", None)
        if pen and pen.on_paper and 0 < pen.width <= WIDEST_PEN:
            return replace(shape, pen=replace(pen, width=0))
        return replace(shape, parts=[thin(part) for part in shape.parts]) if isinstance(shape, Outline) else shape

    drawn = None if item.drawn is None else [thin(shape) for shape in item.drawn]
    children = [_thinner(child, same) for child in item.children]
    return replace(item, shapes=[thin(shape) for shape in item.shapes], drawn=drawn, children=children)


def _with_dimensions(item, same):
    """An object whose dimensions are ones that this program has, if they can be, whatever it came from."""
    if item.place or item.id in same:
        return item
    children = [_with_dimensions(child, same) for child in item.children]
    texts = [shape for shape in item.drawn or () if isinstance(shape, Text) and not shape.on_paper]
    if len(item.shapes) == 1 and isinstance(item.shapes[0], Dimension) and texts and texts[0].height > 0:
        found = _as_ours(item.shapes[0], texts[0])
        if found and _keeps(found) and _looks_like(found, texts[0], item.drawn):
            return replace(item, shapes=[found], drawn=None, children=children)
    return replace(item, children=children) if children else item


def _as_ours(shape, text):
    if isinstance(shape.style, Style):
        return None
    measure = measure_of(shape)
    if not measure or len(text.text.splitlines()) != 1:
        return None
    points = {code: point[:2] for code, point in measure.points.items()}
    style = Style(text.height, "txt")
    if measure.type == ALIGNED:
        kind, points = "aligned", [points[code] for code in (13, 14, 10)]
    elif measure.type == ROTATED:
        # One that's at another angle isn't there.
        level, upright = abs(math.sin(measure.angle)) < 1e-6, abs(math.cos(measure.angle)) < 1e-6
        if not (level or upright):
            return None
        kind, points = "horizontal" if level else "vertical", [points[code] for code in (13, 14, 10)]
    elif measure.type in (ANGULAR, THREE_POINT):
        centre, start, end = measure.arc
        on = points[10] if measure.type == THREE_POINT else points.get(16, points[14])
        if end - start > math.pi - 1e-6:
            return None
        far = [(centre[0] + math.cos(angle), centre[1] + math.sin(angle)) for angle in (start, end)]
        radius = math.dist(centre, on)
        far = [tuple(c + (p - c) * radius for c, p in zip(centre, point, strict=True)) for point in far]
        kind, points = "angle", [centre, far[1], centre, far[0], on]
    else:
        return None
    pen = Pen(colour=shape.pen.colour)
    return Dimension(kind, points, 0, text.text or written(measure), pen, style, layer=shape.layer)


def _looks_like(shape, text, drawn):
    """Whether a dimension would be where it was drawn, as programs differ in what its points are for."""
    data, _ = dimensions.record(shape, _dimension_text(shape))
    tips = [struct.unpack_from("<2f", data, place) for place in (98, 106)]
    points = []
    for part in drawn:
        if isinstance(part, Arc):
            points += [curves.flatten(part, abs(part.radius) or 1)[end] for end in (0, -1)]
        elif isinstance(part, (Line, Area)):
            points += part.points if isinstance(part, Line) else [p for b in part.boundaries for p in b]
    points = [point[:2] for point in points if len(point) > 1]
    near = all(any(math.dist(tip, point) < text.height / 10 for point in points) for tip in tips)
    middle = [sum(values) / 2 for values in zip(*tips, strict=True)]
    return near and math.dist(middle, text.position[:2]) < math.dist(*tips) / 2 + 5 * text.height


def _dimension_text(shape):
    text = tables.coded(shape.text)
    # The sign for a degree is what makes it an angle.
    return text + b"%%d" if shape.kind == "angle" and not text.endswith(b"%%d") else text


def _sort(shape):
    """The sort of path that a curve is, or None if the program doesn't have any like it."""
    points = shape.points
    if shape.degree != DEGREE or shape.weights:
        return None
    if not shape.knots:
        return raw.CLOSED_CURVE if len(points) > 5 and points[:DEGREE] == points[-DEGREE:] else None
    if len(points) < 4 or len(shape.knots) != len(points) + DEGREE + 1:
        return None
    first, last = shape.knots[0], shape.knots[-1]
    size = (last - first) / (len(points) - DEGREE)
    wanted = [first + knot * size for knot in open_knots(len(points))]
    alike = all(math.isclose(a, b, abs_tol=1e-6 * (last - first)) for a, b in zip(shape.knots, wanted, strict=True))
    return raw.CURVE if alike and last > first else None


class _Writer:
    def __init__(self, new, before, same):
        self.new, self.before, self.same = new, before, same
        self.source = before.source if before else None
        self.curved = False
        self.across = 0

    def run(self):
        self.size = self.style_size()
        self.records = [record for item in self.new.objects for record in self.object(item)]
        return Document(self.header(), self.records)

    # The header

    def header(self):
        head = bytearray(self.source.head if self.source else _empty_head())
        box = _around([_box(record) for record in self.records]) if self.records else (0, 0, *PAPER)
        struct.pack_into("<I", head, raw.COUNT, len(self.records))
        struct.pack_into("<4f", head, raw.EXTENT, *box)
        struct.pack_into("<f", head, raw.STYLE_SIZE, self.size)
        shown = 0xFFFF
        for number, layer in self.new.layers.items():
            shown &= ~(0 if layer.visible else 1 << number)
        old = self.source.number(raw.LAYERS_SHOWN) if self.source else None
        every = sum(1 << number for number in range(1, tables.LAYERS + 1))
        if old is None or old & every != shown & every:
            head[raw.LAYERS_SHOWN : raw.LAYERS_SHOWN + 2] = struct.pack("<H", shown)
        if not self.source or self.new.unit != self.before.unit:
            self.unit(head)
        if not self.source:
            self.paper(head, box)
            if self.curved:
                struct.pack_into("<H", head, raw.SEGMENTS, SEGMENTS)
        struct.pack_into("<I", head, raw.START - raw.CHECK, raw.checksum(head[raw.CHECKED : raw.START - raw.CHECK]))
        return bytes(head)

    def unit(self, head):
        """The unit only shows after what new dimensions say."""
        unit = self.new.unit if self.new.unit in drawing.UNITS else ""
        struct.pack_into("<I", head, raw.UNITS, 0)
        head[raw.SUFFIX : raw.SUFFIX + 4] = unit.encode().ljust(4, b"\0")

    def paper(self, head, box):
        """Make room for all of it, at the usual size or some round number of times more or less."""
        left, bottom, right, top = min(0, box[0]), min(0, box[1]), max(0, box[2]), max(0, box[3])
        if left < 0 and right <= PAPER[0] / 1000:
            right = 0
        need = max((right - left) / PAPER[0], (top - bottom) / PAPER[1])
        size = _round_up(need) if need > 1 or 0 < need < 0.3 else 1
        # Whole steps from zero, so that the corner is somewhere round.
        left, bottom = (math.floor(edge / size) * size for edge in (left, bottom))
        across, up = PAPER[0] * size, PAPER[1] * size
        while left + across < right or bottom + up < top:
            across, up = across + PAPER[0] * size / 4, up + PAPER[1] * size / 4
        struct.pack_into("<4f", head, raw.LIMITS, left, bottom, left + across, bottom + up)
        high = max(up, across * SCREEN[1] / SCREEN[0])
        view = left + high * SCREEN[0] / SCREEN[1] / 2, bottom + high / 2, high
        struct.pack_into("<3f", head, raw.VIEW, *view)
        struct.pack_into("<f", head, raw.VIEW_DOT, high / SCREEN[1])
        head[raw.TEXT_HEIGHT : raw.TEXT_HEIGHT + 8] = raw.double(TEXT * size)

    # The objects

    def object(self, item, inside=False):
        """The records for an object, which are a group if there are more than one."""
        if item.id in self.same:
            return [_marked(item.source, inside)]
        found = []
        for shape in item.shapes:
            layer = item.layer if shape.layer is None else shape.layer
            found += self.shape(shape, layer if layer in self.new.layers else next(iter(self.new.layers)))
        # The lines round an area go over it. The program saves them in this order too.
        found.sort(key=lambda record: record.kind != raw.FILL)
        found += [record for child in item.children for record in self.object(child, True)]
        if len(found) < 2 and not (item.word == "group" and found):
            return [_marked(record, inside) for record in found]
        groups = [found[start : start + MOST_IN_GROUP] for start in range(0, len(found), MOST_IN_GROUP)]
        return [_group(group, inside) for group in groups]

    def shape(self, shape, layer):
        if isinstance(shape, Marker):
            if shape.kind in ("plot box", "clip box"):
                self.new.note("object-lost: A plot or clip box was left out")
                return []
            look = self.look(self.new.layers[layer].colour, layer)
            return [_record(raw.POINT, (*p[:2], *p[:2]), look, _floats(0, *p[:2])) for p in shape.points]
        if isinstance(shape, Area):
            return self.area(shape, layer)
        colour = shape.pen.colour
        if self.is_paper(colour, layer):
            self.new.note("colour-lost: Something that's the colour of the paper was left out")
            return []
        if isinstance(shape, Text):
            return self.text(shape, layer)
        if isinstance(shape, Dimension):
            data, box = dimensions.record(shape, _dimension_text(shape))
            return [_record(raw.DIMENSION, box, self.look(colour, layer), bytes(data[raw.SORT :]))]
        look = self.look(colour, layer, shape.pen.dashes)
        if isinstance(shape, Arc):
            return self.arc(shape, look)
        points = [point[:2] for point in shape.points]
        if isinstance(shape, (Bezier, BSpline)):
            self.curved = True
            sort = raw.CURVE if isinstance(shape, Bezier) else _sort(shape)
            return [_path(points[:-DEGREE] if sort == raw.CLOSED_CURVE else points, sort, look)]
        if len(points) == 2:
            return [_line(*points, look)]
        return [_path(points, raw.CLOSED if shape.closed else raw.OPEN, look)]

    def arc(self, shape, look):
        start, end = sorted((shape.start, shape.end))
        x, y = shape.centre[:2]
        radius = abs(shape.radius)
        if not radius:
            return []
        if end - start >= math.tau * (1 - 1e-9):
            box = x - radius, y - radius, x + radius, y + radius
            return [_record(raw.CIRCLE, box, look, _floats(0, x, y, radius))]
        turns = range(math.ceil(start / (math.pi / 2)), math.floor(end / (math.pi / 2)) + 1)
        angles = [start, end, *(turn * math.pi / 2 for turn in turns)]
        points = [(x + radius * math.cos(angle), y + radius * math.sin(angle)) for angle in angles]
        if struct.pack("<4f", *points[0], *points[1]) == struct.pack("<4f", *points[0], *points[0]):
            # With both ends at one place it would be a whole circle.
            return (
                [_line(*points[:2], look)]
                if end - start < math.pi
                else self.arc(replace(shape, end=start + math.tau, start=start), look)
            )
        box = _around([(*point, *point) for point in points])
        return [_record(raw.ARC, box, look, _floats(0, x, y, radius, start % math.tau, end % math.tau))]

    def area(self, shape, layer):
        found, pen = [], shape.pen
        if self.is_paper(shape.fill.colour, layer):
            self.new.note("fill-info: An area that's the colour of the paper doesn't hide what's behind it")
        elif self.number(shape.fill.colour, layer) in PALE:
            self.new.note("colour-lost: A pale grey area was left out, as it could only be black")
        else:
            look = self.look(shape.fill.colour, layer)
            for corners in self.corners(shape):
                found.append(_fill(corners, look))
        for edge in shape.boundaries if pen else ():
            line = Line(edge, pen, not shape.open) if isinstance(edge, list) else replace(edge, pen=pen)
            found += self.shape(line, layer)
        return found

    def corners(self, shape):
        """The corners of an area, as several lists if there are too many of them."""
        edge = shape.boundaries[0]
        if not isinstance(edge, list):
            self.new.note(
                "fill-changed: A filled curve has corners, as AutoSketch 2.0 only fills between straight lines"
            )
            xs, ys = zip(*(point[:2] for point in curves.flatten(edge, math.inf)), strict=True)
            size = max(max(xs) - min(xs), max(ys) - min(ys), getattr(edge, "radius", 0))
            edge = curves.boundaries(replace(shape, boundaries=[edge]), size / 1000)[0]
        points = [point[:2] for point in edge]
        points = [point for point, last in zip(points, [points[-1], *points], strict=False) if point != last]
        if len(points) < 3:
            return []
        few = len(points) <= MOST_CORNERS
        if few and not _meets_itself(points):
            return [points]
        if not few:
            self.new.note(f"fill-changed: An area with more than {MOST_CORNERS} corners was cut up")
        # Halving one with dents or holes would leave slits, which are drawn as lines. The program can fill
        # something that meets itself, but only its edges are in the DXF that it writes.
        pieces = None if _is_convex(points) else triangles.pieces([points])
        return pieces or [piece for piece in geometry.cut_up(points, MOST_CORNERS) if len(piece) > 2]

    def text(self, shape, layer):
        if not shape.text.strip() or not shape.height:
            return []
        known = shape.font in autosketch.FONTS.values()
        name = shape.font if known else autosketch.STANDARD
        font = lettering.KNOWN.get(name)
        letters = tables.coded(shape.text, shape.underlined)
        if letters.count(b"?") > shape.text.count("?"):
            self.new.note("text-lost: AutoSketch 2.0 doesn't have some of the letters")
        height = abs(shape.height)
        own = font.starts(shape.text)[1] / font.height if font else len(shape.text) * tables.LETTER
        own *= height
        factor = shape.length / own if own and shape.length else 1
        x, y = shape.position[:2]
        cos, sin = math.cos(shape.angle), math.sin(shape.angle)
        level = replace(shape, position=(0, 0), angle=0, font=name, length=own * factor, underlined=False)
        points = [(0, 0), (own * factor, height)]
        if font:
            points = [point for stroke in lettering.lines(level).lines for point in stroke] or [(0, 0)]
        # The program has the end of what's drawn here, and a box that's turned with the text.
        left, bottom, right, top = _around([(*point, *point) for point in points])
        corners = [(x + a * cos - b * sin, y + a * sin + b * cos) for a in (left, right) for b in (bottom, top)]
        end = x + right * cos, y + right * sin
        data = bytearray(raw.LETTERS - raw.SORT)
        struct.pack_into("<8f", data, 2, x, y, *end, height, shape.angle, factor, shape.slant)
        code = next(code for code, long in autosketch.FONTS.items() if long == name).encode()
        data[50 : 50 + len(code)] = code
        struct.pack_into("<I", data, raw.TEXT_LENGTH - raw.SORT, len(letters))
        box = _around([(*corner, *corner) for corner in corners])
        return [_record(raw.TEXT, box, self.look(shape.pen.colour, layer), bytes(data) + letters)]

    # How things look

    def number(self, colour, layer):
        colour = self.new.layers[layer].colour if colour.number is None else colour
        return tables.BLACK if colour.number is None else colour.number

    def is_paper(self, colour, layer):
        return self.number(colour, layer) == len(tables.COLOURS)

    def look(self, colour, layer, dashes=()):
        """The layer, colour and style of a record."""
        number = self.number(colour, layer)
        number = number if 0 < number < len(tables.COLOURS) else tables.BLACK
        style = 0
        if any(dashes):
            style, size = min(_styles(dashes), key=lambda pair: abs(pair[1] - self.size))
            if not math.isclose(size, self.size, rel_tol=0.01):
                self.new.note("dash-changed: All the dashes in a drawing are at one scale")
        return layer, number, style

    def style_size(self):
        """How big the styles of lines are, which goes for the whole drawing."""
        if self.source:
            return self.source.float(raw.STYLE_SIZE)
        sizes = Counter(
            round(size, 9)
            for item in self.new.everything()
            for shape in item.shapes
            if getattr(shape, "pen", None) and any(shape.pen.dashes)
            for _, size in _styles(shape.pen.dashes)
        )
        most = max(sizes.values(), default=0)
        likely = [size for size, count in sizes.items() if count == most]
        return min(likely, key=lambda size: abs(math.log(size / STYLE_SIZE)), default=STYLE_SIZE)


def _styles(dashes):
    """The styles that some dashes can be, as pairs of a number and how big it has to be. Some only differ in size."""
    near = nearest_style(dashes, tables.STYLES)
    found = []
    for number, style in enumerate(tables.STYLES):
        if len(style) == len(near) and style:
            size = sum(near) / sum(style)
            if all(math.isclose(a, b * size, abs_tol=1e-9) for a, b in zip(near, style, strict=True)):
                found.append((number, sum(dashes) / sum(style)))
    return found


def _empty_head():
    """The header of a new drawing, with the program's usual settings."""
    head = bytearray(raw.START)
    head[: len(raw.MAGIC)] = raw.MAGIC
    for place, kind, *values in tables.SETTINGS:
        if kind == "d":
            for number, value in enumerate(values):
                head[place + 8 * number : place + 8 * number + 8] = raw.double(value)
        else:
            struct.pack_into(f"<{len(values)}{kind}", head, place, *values)
    head[raw.FONT : raw.FONT + 3] = b"txt"
    return head


def _round_up(size):
    """The first of 1, 2, 5, 10 and so on, or of 0.5, 0.2 and 0.1, that's no less than a size."""
    power = 10.0 ** math.floor(math.log10(size))
    return next(step * power for step in (1, 2, 5, 10) if step * power >= size * (1 - 1e-9))


def _floats(sort, *values):
    return struct.pack(f"<H{len(values)}f", sort, *values)


def _meets_itself(points):
    """Whether an area crosses or touches itself, as one does that goes round a hole."""
    if _is_convex(points):
        return False
    edges = list(zip(points, [*points[1:], points[0]], strict=True))

    def side(a, b, c):
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])

    def boxes_meet(a, b, c, d):
        return all(max(a[i], b[i]) >= min(c[i], d[i]) and max(c[i], d[i]) >= min(a[i], b[i]) for i in (0, 1))

    return any(
        boxes_meet(a, b, c, d) and side(a, b, c) * side(a, b, d) <= 0 and side(c, d, a) * side(c, d, b) <= 0
        for number, (a, b) in enumerate(edges)
        for c, d in edges[number + 2 : len(edges) - (number == 0)]
    )


def _is_convex(points):
    around = zip(points, [*points[1:], points[0]], [*points[2:], *points[:2]], strict=True)
    turns = [(b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0]) for a, b, c in around]
    return min(turns) >= 0 or max(turns) <= 0


def _record(kind, box, look, data):
    """A record, given what's in it after the marks."""
    layer, colour, style = look
    return Record(kind, sealed(struct.pack("<I4f4I", kind, *box, layer, colour, style, 1) + data))


def _line(start, end, look):
    box = _around([(*start, *start), (*end, *end)])
    return _record(raw.LINE, box, look, _floats(0, *start, *end))


def _path(points, sort, look):
    around = [*points, points[0]] if sort & 1 else points
    length = sum(math.dist(a, b) for a, b in itertools.pairwise(around))
    data = struct.pack("<HHHfII", sort, sort, 0, length, len(points), 0)
    data += struct.pack(f"<{2 * len(points)}f", *itertools.chain(*points))
    return _record(raw.PATH, _around([(*point, *point) for point in points]), look, data)


def _fill(points, look):
    data = bytearray(raw.FILL_POINTS - raw.SORT)
    struct.pack_into("<HH", data, 0, 1, 1)
    data[raw.FILL_COUNT - 1 - raw.SORT : raw.FILL_COUNT + 1 - raw.SORT] = 1, len(points)
    data += struct.pack(f"<{2 * len(points)}f", *itertools.chain(*points))
    return _record(raw.FILL, _around([(*point, *point) for point in points]), look, bytes(data))


def _group(members, inside):
    """A group, whose own layer and colour don't count."""
    look = 1, tables.BLACK, 0
    data = struct.pack("<HHHI", len(members), len(members), 0, 0)
    group = _record(raw.GROUP, _around([_box(member) for member in members]), look, data)
    group.members = [_marked(member, True) for member in members]
    group.end = sealed(struct.pack("<I4f4IH", raw.END, 0, 0, 0, 0, *look, 0, 0))
    return _marked(group, inside)


def _marked(record, inside):
    """A record that says whether it's in a group."""
    flags = record.number(raw.FLAGS)
    wanted = flags | raw.IN_GROUP if inside else flags & ~raw.IN_GROUP
    if flags == wanted:
        return record
    data = bytearray(record.data[: -raw.CHECK])
    struct.pack_into("<H", data, raw.FLAGS, wanted)
    return replace(record, data=sealed(data))


def _box(record):
    return struct.unpack_from("<4f", record.data, raw.BOX)


def _around(boxes):
    lefts, bottoms, rights, tops = zip(*boxes, strict=True)
    return min(lefts), min(bottoms), max(rights), max(tops)
