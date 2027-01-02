"""Turns a general drawing into a TurboDraw drawing.

One that came from there keeps its header, and whatever hasn't changed keeps its records. Anything else goes on the
smallest sheet that has room for it, at a round scale if it's too big for all of them. Every place is at a whole
number of 400ths of an inch.
"""

import itertools
import math
from dataclasses import dataclass, replace

from oldcad.errors import FormatError
from oldcad.formats.turbodraw import document as raw
from oldcad.formats.turbodraw import tables
from oldcad.formats.turbodraw.convert import PROGRAM, convert
from oldcad.formats.turbodraw.document import Document, Element, Header
from oldcad.formats.turbodraw.letters import REGULAR, SIZES, SMALL, encoded
from oldcad.formats.turbodraw.tables import UNITS
from oldcad.model.shapes import Arc, Area, Bezier, Ellipse, Fill, Line, Pen, Text
from oldcad.shared import curves, geometry, lettering, ruling
from oldcad.shared.extent import points_of
from oldcad.shared.simplify import Limits, at_real_size, simplify, with_a_view

MOST_RECORDS = 24000  # that the program still opens. With many more it doesn't say anything, and shows nothing
FURTHEST = 32000  # units from the corner of the sheet
LETTERS = 250  # in one text
LONGEST_NAME = 11  # letters
LEAST = 2  # inches that a drawing can be across before it's made bigger
CLOSE = 1e-3
NOWHERE = len(tables.RGB)  # the number for the colour of the paper, which isn't one of the program's
WIDEST = 4 * tables.PRINTED  # units that a line can be across before it takes several to fill it
OUT = "colour-lost: Something that's the colour of the paper was left out"
LIKE_PAPER = 80  # how far from the colour of the paper that of an area can be, and not be seen
THIN = 40  # units across that an area can be and still be solid. What's on a bigger one has to show
SPARSE = 3  # rows of the screen from one line to the next in those
NEAR = 1.6  # times bigger or smaller that a text can become
SOLID = 0.95  # how much of an area has to be covered for it to be solid
MOST_SPACED = 64  # times further apart that the lines in an area can be, if there isn't room for them all
LIKE = str.maketrans({"°": "º", "±": "+/-", "µ": "u", "²": "2", "·": "."})  # for letters that it doesn't have
QUARTER = math.pi / 2
MOST_TURN = math.radians(280)  # of an arc, whose ends are too close together for its middle to be right past that


def _length_of(text):
    """How long a text is in the usual font, in widths of a letter."""
    font = lettering.KNOWN[REGULAR]
    return font.starts(text)[1] / font.width


LIMITS = Limits(
    program=PROGRAM,
    unit="in",
    shapes=(Line, Arc, Ellipse, Bezier, Area, Text),
    styles=((), *tables.DOTTED),
    in_dots=True,
    weights=(1, 2, 3),
    palette=(*tables.RGB, tables.BLACK),
    paper=tables.BLACK,
    first_layer=0,
    layers=65536,  # which only matter for their colours
    layer_name=0,
    hides_layers=False,
    text=LETTERS,
    letters="cp437",
    length_of=_length_of,
    degree=3,
    wide_lines=True,
    several=True,
    groups=True,
    keeps=lambda thing: isinstance(thing, (Line, Arc, Ellipse)) or isinstance(thing, Bezier) and thing.degree == 3,
    holes=True,
    own_fills=True,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    source, same = original.source if isinstance(original.source, Document) else None, {}
    if source:
        before = convert(source)
        if before == original and not source.problem:
            return source.to_bytes(), []
        looks = [(one.unit, one.paper, one.front, one.views, one.palette) for one in (before, original)]
        if source.problem or looks[0] != looks[1]:
            source = None
        else:
            were = {item.id: item for item in before.objects}
            same = {item.id: item.source for item in original.objects if were.get(item.id) == item}
    plain = at_real_size(original) if source or not original.front else with_a_view(original)
    new = simplify(plain, LIMITS, same=same)
    objects = [item for item in new.objects if item.id not in same]
    boxes = [box for item in objects for shape in _shapes(item) if (box := _reach(shape))]
    page = _Page(source.header) if source else _fitted(original, new, boxes)
    names = {item.id: item.name for item in original.everything() if item.name}
    spaced, faint = 1, False
    while True:
        builder = _Builder(original, new, page, spaced, faint)
        elements = builder.elements(same, names)
        if not elements and OUT in builder.notes and not faint:
            # All of it was nearly the colour of the paper, and there'd be nothing left.
            faint = True
            continue
        count = sum(len(element.data) // raw.DATA for element in elements)
        if count <= MOST_RECORDS or not builder.filled or spaced >= MOST_SPACED:
            break
        spaced *= 2
    if count > MOST_RECORDS:
        raise FormatError(f"{PROGRAM} can only have {MOST_RECORDS} records, and this needs {count}")
    for text, error in builder.notes.items():
        new.note(text, error)
    return Document(page.header, elements).to_bytes(), new.notes


def _shapes(item):
    yield from item.shapes
    for child in item.children:
        yield from _shapes(child)


def _reach(shape):
    """The left, bottom, right and top of a shape, or None if it has nothing in it."""
    if isinstance(shape, Text):
        points = points_of(shape)
        points += [(x, y + shape.height) for x, y in points]
    else:
        points = [point for line in curves.strokes(shape, math.inf) for point in line]
    points = [point for point in points if all(map(math.isfinite, point))]
    if not points:
        return None
    xs, ys = zip(*points, strict=True)
    return min(xs), min(ys), max(xs), max(ys)


@dataclass
class _Page:
    """The sheet, and where things go on it."""

    header: Header
    size: float = 1  # how many times bigger things are on it
    move: tuple = (0, 0)  # inches that are added after that

    def at(self, point):
        """Where a point goes, in units from the top left corner of what can be printed."""
        x, y = (value * self.size + move for value, move in zip(point[:2], self.move, strict=True))
        return x * UNITS, (tables.SHEETS[self.header.sheet].room[1] - y) * UNITS

    def long(self, length):
        return length * self.size * UNITS


def _header(number):
    steps = Header.steps if number not in tables.HALF_SIZE else tuple((step + 1) // 2 for step in Header.steps)
    return Header(number, steps=steps, height=tables.SHEETS[number].height)


def _fitted(original, new, boxes):
    """The page for a new drawing."""
    if original.front:
        wanted = [length / 25.4 for length in original.millimetres]
        for number, sheet in enumerate(tables.SHEETS):
            if all(abs(a - b) < 0.05 for a, b in zip(sheet.size, wanted, strict=True)):
                return _Page(_header(number), move=tuple(-margin for margin in sheet.margins))
    if not boxes:
        return _Page(_header(0))
    left, bottom, right, top = geometry.without_strays(boxes)[0]
    scale = 1
    if not original.front:
        known = {thing.scale for thing in (*original.layers.values(), *original.everything()) if thing.scale}
        scale = known.pop() if len(known) == 1 else 1
        whole = max(right - left, top - bottom)
        if scale == 1 and 0 < whole < LEAST:
            scale = 1 / _round_size(LEAST / whole)
    wide, high = right - left, top - bottom
    number = _room_for(wide / scale, high / scale)
    if number is None:
        # It's something big at its real size, so a small sheet will do, unless it says what scale it has.
        number = 0 if wide >= high else 6
        if original.front or scale != 1:
            number = 4 if wide >= high else 10
        room = tables.SHEETS[number].room
        scale = _round_size(max(wide / room[0], high / room[1]))
    room = tables.SHEETS[number].room
    if scale != 1:
        new.note(
            f"scale-changed: It's at 1:{scale:g} on the sheet"
            if scale > 1
            else f"scale-changed: It's {1 / scale:g} times bigger on the sheet"
        )
    inside = all(-CLOSE <= a and b <= c + CLOSE for a, b, c in zip((left, bottom), (right, top), room, strict=True))
    if scale == 1 and inside:
        return _Page(_header(number))
    move = tuple((c - (a + b) / scale) / 2 for a, b, c in zip((left, bottom), (right, top), room, strict=True))
    new.note("place-changed: It was moved to the middle of the sheet")
    return _Page(_header(number), 1 / scale, move)


def _room_for(wide, high):
    """The number of the smallest sheet with room for something, or None."""
    fits = [
        (sheet.size[0] * sheet.size[1], number)
        for number, sheet in enumerate(tables.SHEETS)
        if wide <= sheet.room[0] + CLOSE and high <= sheet.room[1] + CLOSE
    ]
    return min(fits)[1] if fits else None


def _round_size(size):
    """The next number up that's 1, 2 or 5 and noughts."""
    ten = 10.0 ** math.floor(math.log10(size))
    return next(ten * times for times in (1, 2, 5, 10) if ten * times >= size * (1 - 1e-9))


class _TooFarError(Exception):
    """A place doesn't fit in the numbers of a file."""


def _width(edges):
    """About how wide an area is the narrow way."""
    size = around = 0
    for points in edges:
        sides = list(zip(points, [*points[1:], points[0]], strict=True))
        whole = sum(ax * by - bx * ay for (ax, ay), (bx, by) in sides) / 2
        size = abs(size - abs(whole))
        around += sum(math.dist(a, b) for a, b in sides)
    return 2 * size / around if around else 0


class _Builder:
    """Makes the records of a file."""

    def __init__(self, original, new, page, spaced, faint):
        self.original, self.new, self.page = original, new, page
        self.faint = faint  # whether things that are the colour of the paper are white
        self.spaced = spaced  # how many times further apart the lines in an area are than they should be
        self.filled = False  # whether there are any of those
        self.notes = {}

    def note(self, text, error=0):
        self.notes[text] = max(error, self.notes.get(text, 0))

    def elements(self, same, names):
        found = []
        for item in self.new.objects:
            if item.id in same:
                found += same[item.id]
                continue
            made = []
            for shape in _shapes(item):
                try:
                    made += self.shape(shape, item.layer if shape.layer is None else shape.layer)
                except _TooFarError:
                    self.note(f"object-lost: Something that's too far away for {PROGRAM} was left out")
            if made and names.get(item.id):
                name = encoded(names[item.id].replace("\n", " "))
                if len(name) > LONGEST_NAME:
                    self.note(f"name-lost: The name of an object was cut to {LONGEST_NAME} letters")
                made.insert(0, Element.new(raw.NAME, letters=name[:LONGEST_NAME]))
            for place, element in enumerate(made):
                element.first = not place
            found += made
        return found

    # Places and looks.

    def put(self, point):
        exact = self.page.at(point)
        found = tuple(math.floor(value + 0.5) for value in exact)
        if max(map(abs, found)) > FURTHEST:
            raise _TooFarError
        off = math.dist(exact, found)
        if off > CLOSE:
            self.note("place-changed: Things moved to the nearest 400th of an inch", off / self.page.long(1))
        return found

    def colour(self, look, layer):
        """The number of a colour, or NOWHERE for something that can't be seen."""
        colour = look.colour
        if colour.by:
            colour = self.new.layers[layer].colour if layer in self.new.layers else tables.COLOURS[0]
        number = min(colour.number or 0, NOWHERE)
        return 0 if number == NOWHERE and self.faint else number

    def fill_colour(self, fill, layer):
        """The same for an area, which still has the colour that it had. One that's nearly the paper's isn't seen."""
        rgb = self.original.rgb(fill.colour) if not fill.colour.by else None
        if rgb is None:
            return self.colour(fill, layer)
        if math.dist(rgb, self.original.paper) < LIKE_PAPER and not self.faint:
            return NOWHERE
        near = min(range(len(LIMITS.palette)), key=lambda number: math.dist(LIMITS.palette[number], rgb))
        return 0 if near == NOWHERE else near

    def style(self, pen, layer, curve=False):
        """The style of a line, or None if it's the colour of the paper."""
        number = self.colour(pen, layer)
        if number == NOWHERE:
            self.note(OUT)
            return None
        dots = pen.dots if any(pen.dots) else ()
        weight = pen.weight
        if pen.width:
            weight = max(1, min(3, round(self.page.long(pen.width) / tables.PRINTED)))
        if dots and weight > 1:
            self.note("width-changed: A wide line with dashes is thin")
        elif curve and weight > 1:
            self.note("width-changed: A curve is always thin")
        look = tables.LINES.index((1, dots)) if dots else 0 if curve else round(weight) - 1
        return number << 3 | look

    # Shapes.

    def shape(self, shape, layer):
        """The elements for a shape."""
        if isinstance(shape, Text):
            return self.text(shape, layer)
        if isinstance(shape, Area):
            return self.area(shape, layer)
        if shape.pen.width and self.page.long(shape.pen.width) > WIDEST:
            return self.wide(shape, layer)
        curved = not isinstance(shape, Line)
        style = self.style(shape.pen, layer, curved)
        if style is None:
            return []
        return self.curve(shape, style) if curved else self.line(curves.flatten(shape, 0), style)

    def line(self, points, style):
        places = [self.put(point) for point in points]
        return [Element.new(raw.LINE, (*a, *b), style=style) for a, b in itertools.pairwise(places) if a != b]

    def curve(self, shape, style):
        if isinstance(shape, Bezier):
            runs = range(0, len(shape.places) - 3, 3)
            return [found for start in runs for found in self.bezier(shape.places[start : start + 4], style)]
        radii = (shape.radius, shape.radius) if isinstance(shape, Arc) else tuple(map(abs, shape.radii))
        if not all(radii):
            return self.line(curves.flatten(shape, 1 / UNITS), style)
        turn = max(-math.tau, min(math.tau, shape.end - shape.start))
        whole = abs(turn) > math.tau - CLOSE
        even = math.isclose(*radii)
        if whole and isinstance(shape, Arc) and math.isclose(self.page.long(radii[0]), tables.RING, abs_tol=0.01):
            return [Element.new(raw.RING, self.put(shape.centre), style=style & ~7)]
        quarters = 0 if even else getattr(shape, "angle", 0) / QUARTER
        if whole and abs(quarters - round(quarters)) < CLOSE:
            wide, high = radii[:: -1 if round(quarters) % 2 else 1]
            x, y = shape.centre[:2]
            ends = self.put((x - wide, y + high)), self.put((x + wide, y - high))
            if ends[0][0] == ends[1][0] or ends[0][1] == ends[1][1]:
                return self.line([(x - wide, y - high), (x + wide, y + high)], style)
            return [Element.new(raw.ELLIPSE, (*ends[0], *ends[1]), style=style)]
        steps = math.ceil(abs(turn) / (MOST_TURN if even else QUARTER) - CLOSE) or 1
        starts = [shape.start + turn * step / steps for step in range(steps)]
        part = self.arc if even else self.part
        return [found for start in starts for found in part(shape, radii, start, turn / steps, style)]

    @staticmethod
    def on(shape, radii, angle):
        """A point on a circle or an ellipse, and which way is on from there."""
        lean = getattr(shape, "angle", 0)
        cos, sin = math.cos(lean), math.sin(lean)
        x, y = radii[0] * math.cos(angle), radii[1] * math.sin(angle)
        across, up = -radii[0] * math.sin(angle), radii[1] * math.cos(angle)
        place = shape.centre[0] + x * cos - y * sin, shape.centre[1] + x * sin + y * cos
        return place, (across * cos - up * sin, across * sin + up * cos)

    def arc(self, shape, radii, start, turn, style):
        """Part of a circle that isn't nearly all of it."""
        ends = [self.on(shape, radii, angle)[0] for angle in (start, start + turn)]
        sweep = round(math.tan(turn / 4) * tables.HALF_TURN)
        places = [self.put(point) for point in ends]
        if not sweep or places[0] == places[1]:
            return self.line(ends, style)
        return [Element.new(raw.ARC, (*places[0], *places[1], sweep), style=style)]

    def part(self, shape, radii, start, turn, style):
        """Up to a quarter of an ellipse."""
        (a, way), (b, back) = (self.on(shape, radii, angle) for angle in (start, start + turn))
        reach = 4 / 3 * math.tan(turn / 4)
        first = a[0] + way[0] * reach, a[1] + way[1] * reach
        second = b[0] - back[0] * reach, b[1] - back[1] * reach
        return self.bezier([a, first, second, b], style)

    def bezier(self, points, style):
        places = [self.put(point) for point in points]
        if len(set(places)) == 1:
            return []
        return [Element.new(raw.BEZIER, [value for place in places for value in place], style=style)]

    # Letters.

    def text(self, shape, layer):
        said = shape.text.translate(LIKE).rstrip()
        number = self.colour(shape.pen, layer)
        if not said or not shape.height > 0:
            return []
        if number == NOWHERE:
            self.note(OUT)
            return []
        tall = self.page.long(shape.height) / tables.DOWN
        long = self.page.long(shape.length or _length_of(said) * shape.width) / tables.ACROSS
        sizes = []
        for place, size in enumerate(SIZES):
            font = lettering.KNOWN[size.name]
            ours = font.starts(said)[1]
            higher, longer = abs(math.log(tall / font.height)), abs(math.log((long or ours) / ours))
            sizes.append((max(higher, longer), place))
        off, place = min(sizes)
        code = encoded(said)
        if "?" in code.decode("cp437") and code.count(b"?") > said.count("?"):
            self.note(f"text-lost: {PROGRAM} doesn't have some of the letters")
        if abs(math.remainder(shape.angle, math.tau)) > CLOSE or off > math.log(NEAR):
            self.note("text-changed: A text at an angle, or of a size that the program doesn't have, became lines")
            return self.stroked(replace(shape, text=said), number)
        if off > 0.02:
            self.note("text-changed: A text has the nearest size there is")
        size = SIZES[place]
        x, y = self.page.at(shape.position)
        back = {"left": 0, "centre": 0.5, "right": 1}[shape.align]
        x -= back * lettering.KNOWN[size.name].starts(said)[1] * tables.ACROSS
        y -= size.under * tables.DOWN
        corner = self.put(self.back((x, y)))
        return [self.lettered(corner, code, number << 3 | place)]

    def back(self, place):
        """The point in the drawing that's at a place on the page."""
        (x, y), (across, up) = place, self.page.move
        height = tables.SHEETS[self.page.header.sheet].room[1]
        return (x / UNITS - across) / self.page.size, (height - y / UNITS - up) / self.page.size

    @staticmethod
    def lettered(corner, code, style):
        element = Element.new(raw.TEXT, corner, code + b"\0", style)
        # Only the first record has the font, as the program writes them.
        element.styles = (0,) * (len(element.data) // raw.DATA - 1)
        return element

    def stroked(self, shape, number):
        """The lines of the smallest letters, which are the plainest, at any size."""
        known = lettering.KNOWN[SMALL].letters
        said = "".join(letter if letter in known or letter == " " else "?" for letter in shape.text)
        length = shape.length or _length_of(said) * shape.width
        found = []
        for points in lettering.lines(replace(shape, text=said, font=SMALL, length=length)).lines:
            if points[0] == points[-1]:
                # A full stop is a dot, and the program doesn't draw a line without a length.
                x, y = points[0][:2]
                points = [(x, y), (x + 2 / self.page.long(1), y)]
            found += self.line(points, number << 3)
        return found

    # Areas.

    def wide(self, shape, layer):
        """A line that's too wide for the program, as lines all over it."""
        pen, found = shape.pen, []
        number = self.colour(pen, layer)
        for points in curves.strokes(shape, 1 / self.page.long(1)):
            edge = geometry.widen([point[:2] for point in points], pen.width)
            if edge:
                thin = Pen(colour=pen.colour)
                found += self.area(Area([edge[:-1]], Fill(pen.colour), thin), layer, number)
        return found

    def area(self, shape, layer, number=None):
        """The edge of an area, and lines all over it. The program only fills things once it's registered."""
        fill, page = shape.fill, self.page
        if dot := self.dot(shape, layer):
            return dot
        number = self.fill_colour(fill, layer) if number is None else number
        pen = shape.pen or Pen(colour=tables.COLOURS[number % NOWHERE])
        found = []
        if shape.pen or number != NOWHERE:
            for edge in shape.boundaries:
                edge = Line(edge, pen, not shape.open) if isinstance(edge, list) else replace(edge, pen=pen)
                for part in getattr(edge, "parts", [edge]):
                    found += self.shape(replace(part, pen=pen), layer)
        if number == NOWHERE:
            self.note("fill-info: An area that's the colour of the paper doesn't hide what's behind it")
            return found
        unit = 1 / page.long(1)
        edges = [edge for edge in curves.boundaries(shape, unit) if len(edge) > 2]
        if not edges:
            return found
        style, lines = number << 3, []
        if ruling.is_ruled(fill):
            size = UNITS / 25.4 * unit * self.spaced
            for angle, spacing in ruling.pairs(fill):
                lines += geometry.hatch_lines(edges, spacing * size, angle, geometry.MOST_CORNERS)
            if ruling.marks(fill):
                lines += geometry.repeated_marks(edges, ruling.marks(fill), size, geometry.MOST_CORNERS)
        else:
            cover = 0.5 if fill.shade else fill.cover
            solid = cover >= SOLID and _width(edges) * page.long(1) < THIN
            # The widest lines are next to each other when they're printed, and a little over each other on the screen.
            spacing = 3 * tables.PRINTED if solid else SPARSE * tables.DOWN / max(0.3, cover)
            style += 2 if solid else 0
            lines = geometry.hatch_lines(edges, spacing * unit * self.spaced, 0, geometry.MOST_CORNERS)
        self.note("fill-changed: A filled area became lines")
        self.filled = self.filled or bool(lines)
        return found + [element for points in lines for element in self.line(points, style)]

    def dot(self, shape, layer):
        """The program's own dot, if that's what an area is, or None."""
        edge, *more = shape.boundaries or [None]
        if more or not isinstance(edge, Arc) or abs(edge.end - edge.start) < math.tau - CLOSE:
            return None
        number = self.fill_colour(shape.fill, layer)
        if number == NOWHERE or not math.isclose(self.page.long(edge.radius), tables.DOT, abs_tol=0.01):
            return None
        return [Element.new(raw.DOT, self.put(edge.centre), style=number << 3)]
