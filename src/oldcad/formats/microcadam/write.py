"""Makes a Micro CADAM file from any drawing, or puts changes to one into the file that it came from.

The program finds a file by the list in its group's folder. `oldcad.formats.microcadam.group` puts it there.
"""

import itertools
import math
import struct
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.microcadam import document as raw
from oldcad.formats.microcadam import looks, own
from oldcad.formats.microcadam.build import VIEW, Builder
from oldcad.formats.microcadam.convert import (
    BOX,
    DOT,
    FURTHEST,
    GATHERED,
    HATCH_SPACING,
    HATCHED,
    HATCHED_BACK,
    HATCHING,
    HIDDEN_PART,
    INCH,
    SOLID,
    UNITS,
    convert,
)
from oldcad.formats.microcadam.curves import CONIC, ELLIPSE, SPLINE
from oldcad.formats.microcadam.document import Document
from oldcad.model.shapes import (
    Arc,
    Area,
    Bezier,
    BSpline,
    Colour,
    Conic,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Marker,
    Outline,
    Pen,
    Reference,
    Text,
)
from oldcad.shared import curves, native, ruling
from oldcad.shared.extent import millimetre
from oldcad.shared.simplify import Limits, simplify

WHITE = 0
TURN = 6.2831849  # a whole one, and the program doesn't show a circle that goes any further
GAP = 0.4  # between letters, in their widths
IN_MIDDLE = 0x22  # both ways
FROM_LEFT, FROM_MIDDLE, FROM_RIGHT = 0x13, 0x23, 0x33  # what the place of a note is, always halfway up
FEW_CORNERS = 5  # that are lines of their own. More of them are one multiline
MOST_SIDES = 1000  # in one element, which the program was seen to take
QUARTER = math.pi / 2
DEEPEST = 20  # details in details
# Letters that only have another place in the file, and ones whose place is used for something else.
SIGNS = {letter: sign for sign, letter in looks.LETTERS.items()} | {"º": "!", "⌀": "{", "ø": "{", "∆": "\x7f"}
NEAREST = {"!": ".", "$": "S", "[": "(", "]": ")", "{": "(", "}": ")", "\x7f": " "}
STYLES = {tuple(style): number for number, style in ((3, looks.DASHES[3]), (5, looks.DASHES[5]), (6, looks.DASHES[6]))}


def _keeps(shape):
    """Curves of up to the third degree can stay as they are, and so can a part of an ellipse."""
    if isinstance(shape, (Conic, Ellipse)):
        return True
    if isinstance(shape, Dimension):
        return isinstance(shape.style, own.Ours)
    return isinstance(shape, (Bezier, BSpline)) and shape.degree <= 3


LIMITS = Limits(
    program="Micro CADAM",
    unit="mm",  # or one of the others that it has
    shapes=(Line, Arc, Area, Text, Reference, Marker),
    styles=((), *STYLES),
    weights=(1, 2),
    fills=(
        Fill(),
        *(Fill(rules=ruling.ruled([(HATCHING[style], HATCH_SPACING)])) for style in (HATCHED, HATCHED_BACK)),
    ),
    palette=looks.PALETTE[: looks.PAPER + 1],
    paper=looks.PALETTE[looks.PAPER],
    layers=65535,
    layer_name=65535,
    hides_layers=False,
    text=240,
    letters="cp437",
    length_of=lambda text: len(text) * (1 + GAP) - GAP,
    slants=True,
    keeps=_keeps,
    holes=True,
    areas_on_top=True,
    even=True,
    furthest=FURTHEST,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold. Whatever hasn't changed is written just as it was."""
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source, tolerant=True) if source else None
    original = native.given_back(original, Document)
    if source and before == original:
        return source.to_bytes(), []
    if source and source.problem:
        raise FormatError("The file that it came from was damaged, so the rest of it can't be written")
    if source and (original.unit, original.paper) == (before.unit, before.paper):
        return _Changer(original, before).run()
    return _Writer(original).run()


class _Writer:
    """Makes a new file."""

    def __init__(self, original):
        self.lost_letters = 0
        self.original = self.letters(own.remade(original, self.same, INCH * millimetre(original)))
        self.unit = original.unit if original.unit in UNITS.values() else "mm"
        self.per_inch = next(size for size, name in UNITS.items() if name == self.unit)
        self.details = {}  # the numbers of the ones for symbols
        self.covered = {}  # the boxes of the areas in each view and detail

    def letters(self, original):
        """The same drawing with the letters that the file has for others."""

        def text(shape):
            if not isinstance(shape, Text) or not any(letter in SIGNS or letter in NEAREST for letter in shape.text):
                return shape
            return replace(shape, text="".join(map(self.plain, shape.text)))

        def item(old):
            if old.id in self.same:
                return old
            shapes = [text(shape) for shape in old.shapes]
            drawn = old.drawn and [text(shape) for shape in old.drawn]
            return replace(old, shapes=shapes, drawn=drawn, children=[item(child) for child in old.children])

        return replace(original, objects=list(map(item, original.objects)), symbols=list(map(item, original.symbols)))

    def plain(self, letter):
        if letter in SIGNS:
            return SIGNS[letter]
        self.lost_letters += letter in NEAREST
        return NEAREST.get(letter, letter)

    same = frozenset()

    def limits(self):
        # Its arrows are all the same size, so they only do for a drawing that's at its real size.
        scales = [layer.scale for layer in self.original.layers.values()] if not self.original.front else [2]
        return replace(LIMITS, unit=self.unit, ends=not any(scale and scale != 1 for scale in scales))

    def run(self):
        self.new = simplify(self.original, self.limits(), same=self.same)
        self.builder = self.start()
        for symbol in self.new.symbols:
            if symbol.id not in self.details:
                self.details[symbol.id] = self.builder.detail()
        for symbol in self.new.symbols:
            self.symbol(symbol)
        for item in self.new.objects:
            if item.id not in self.same:
                self.object(item, self.view_of(item))
        self.tell()
        self.builder.finish()
        return self.builder.document.to_bytes(), self.new.notes

    def start(self):
        return Builder.new(self.per_inch)

    def symbol(self, symbol):
        for item in symbol.children:
            self.object(item, self.details[symbol.id], True)

    def view_of(self, item):
        return VIEW

    def tell(self):
        if self.lost_letters:
            self.new.note("text-lost: Micro CADAM doesn't have some of the letters")
        if len({item.layer for item in self.new.everything() if item.shapes and item.id not in self.same}) > 1:
            self.new.note("layer-changed: Micro CADAM doesn't have layers, so everything is together")

    # Everything below makes elements.

    def object(self, item, owner, in_symbol=False):
        for shape in item.shapes:
            box = self.box(shape)
            if self.fills(shape):
                self.covered.setdefault(owner, []).append(box)
            elif any(_meet(box, other) for other in self.covered.get(owner, ())):
                self.new.note("fill-info: Micro CADAM shows areas over all lines and texts, so some of them are hidden")
            getattr(self, type(shape).__name__.lower())(shape, owner, item.layer, in_symbol)

    def children(self, number):
        return next((symbol.children for symbol in self.new.symbols if symbol.id == number), [])

    def fills(self, shape, deep=0):
        """Whether it hides what's behind it."""
        if isinstance(shape, Reference):
            inside = (part for item in self.children(shape.target) for part in item.shapes)
            return deep < DEEPEST and any(self.fills(part, deep + 1) for part in inside)
        return isinstance(shape, Area) and not ruling.pairs(shape.fill)

    def box(self, shape, deep=0):
        """The left, bottom, right and top of a shape, or a little more."""
        points = [(0, 0)]
        if isinstance(shape, Reference):
            for item in self.children(shape.target) if deep < DEEPEST else []:
                for part in item.shapes:
                    left, bottom, right, top = self.box(part, deep + 1)
                    points += [(left, bottom), (right, bottom), (right, top), (left, top)]
            points = [shape.place.point(point) for point in points[1:] or points]
        elif isinstance(shape, Area):
            boxes = [self.box(edge) if not isinstance(edge, list) else _box(edge) for edge in shape.boundaries]
            points = [point for box in boxes for point in (box[:2], box[2:])]
        elif isinstance(shape, Outline):
            points = [point for part in shape.parts for box in [self.box(part)] for point in (box[:2], box[2:])]
        elif isinstance(shape, (Arc, Ellipse)):
            (x, y, *_), size = shape.centre, shape.radius if isinstance(shape, Arc) else max(shape.radii)
            points = [(x - size, y - size), (x + size, y + size)]
        elif isinstance(shape, Conic):
            points = [shape.start, shape.corner, shape.end]
        elif isinstance(shape, Text):
            long, (x, y, *_) = len(shape.text) * shape.width * (1 + GAP), shape.position
            start = {"left": 0, "centre": -long / 2, "right": -long}[shape.align]
            cos, sin = math.cos(shape.angle), math.sin(shape.angle)
            corners = itertools.product((start, start + long), (0, shape.height))
            points = [(x + along * cos - up * sin, y + along * sin + up * cos) for along, up in corners]
        elif hasattr(shape, "points"):
            points = shape.places
        return _box(points)

    def colour(self, colour, layer, in_symbol):
        """Its number. What takes the colour of its symbol is white, as a coloured ditto goes over that."""
        if colour.by == "layer" and layer in self.new.layers:
            colour = self.new.layers[layer].colour
        if colour.by or colour.number is None:
            return WHITE
        return colour.number

    def look(self, pen, layer, in_symbol):
        style = STYLES.get(_nearest(pen.dashes), 0) if any(pen.dashes) else 0
        heavy = pen.weight > 1.5
        if style in (0, looks.DASHED) and heavy:
            style = looks.HEAVY_DASHED if style else looks.HEAVY
        return {"style": style, "colour": self.colour(pen.colour, layer, in_symbol)}

    def line(self, shape, owner, layer, in_symbol):
        points = [point[:2] for point in shape.places]
        if shape.closed and points[0] != points[-1]:
            points.append(points[0])
        looks_ = self.look(shape.pen, layer, in_symbol)
        points = [point for point, before in zip(points, [None, *points], strict=False) if point != before]
        if len(points) < 2:
            self.builder.add(raw.POINT, struct.pack("<2f", *points[0]), owner, colour=looks_["colour"])
            return
        if len(points) > FEW_CORNERS and not any(shape.ends):
            for start in range(0, len(points) - 1, MOST_SIDES):
                part = points[start : start + MOST_SIDES + 1]
                self.builder.add(raw.MULTILINE, _floats(len(part), *itertools.chain(*part)), owner, **looks_)
            return
        last = len(points) - 2
        for number, (start, end) in enumerate(itertools.pairwise(points)):
            ends = {}
            if number == 0 and shape.ends[0]:
                ends["start"] = _mark(shape, 0, self.per_inch)
            if number == last and shape.ends[1]:
                ends["end"] = _mark(shape, 1, self.per_inch)
            self.builder.add(raw.LINE, _floats(*_line(start, end)), owner, **looks_, **ends)

    def arc(self, shape, owner, layer, in_symbol):
        start, end = shape.start, shape.end
        ends = [_mark(shape, place, self.per_inch) if name else 0 for place, name in enumerate(shape.ends)]
        if end < start:
            start, end, ends = end, start, ends[::-1]
        turn = end - start
        start = math.remainder(start, math.tau)
        if turn >= math.tau - 1e-6:
            start, turn = 0, TURN
        numbers = _floats(*shape.centre[:2], shape.radius, start, start + turn)
        looks_ = self.look(shape.pen, layer, in_symbol)
        self.builder.add(raw.CIRCLE, numbers, owner, start=ends[0], end=ends[1], **looks_)

    def ellipse(self, shape, owner, layer, in_symbol):
        turn = shape.end - shape.start
        whole = abs(turn) >= math.tau - 1e-6
        count = 4 if whole else max(1, math.ceil(abs(turn) / QUARTER - 1e-9))
        start = 0 if whole else shape.start
        step = (math.tau if whole else turn) / count
        cos, sin = math.cos(shape.angle), math.sin(shape.angle)

        def at(angle, size=1):
            x, y = math.cos(angle) * shape.radii[0] * size, math.sin(angle) * shape.radii[1] * size
            return shape.centre[0] + x * cos - y * sin, shape.centre[1] + x * sin + y * cos

        weight = math.cos(step / 2)
        pieces = [
            _square(at(start + n * step), at(start + (n + 0.5) * step, 1 / weight), at(start + (n + 1) * step), weight)
            for n in range(count)
        ]
        self.pieces(pieces, ELLIPSE if whole else SPLINE, shape, owner, layer, in_symbol)

    def conic(self, shape, owner, layer, in_symbol):
        piece = _square(shape.start[:2], shape.corner[:2], shape.end[:2], shape.weight)
        self.pieces([piece], CONIC, shape, owner, layer, in_symbol)

    def bezier(self, shape, owner, layer, in_symbol):
        points, degree = [(*point[:2], 1) for point in shape.places], shape.degree
        pieces = [_cubic(points[at : at + degree + 1]) for at in range(0, len(points) - degree, degree)]
        self.pieces(pieces, SPLINE, shape, owner, layer, in_symbol)

    def bspline(self, shape, owner, layer, in_symbol):
        self.pieces([_cubic(piece) for piece in _apart(shape)], SPLINE, shape, owner, layer, in_symbol)

    def pieces(self, pieces, sort, shape, owner, layer, in_symbol):
        """A curve, from the four corners of each of its pieces."""
        if not pieces:
            return
        numbers = [1, 0, len(pieces), 1, *(value / pieces[0][0][2] for value in pieces[0][0][:2])]
        for a, b, c, d in pieces:
            leaves, arrives = _slope(a, b, a), _slope(c, d, d)
            numbers += [*leaves, a[2], 3 * (b[2] - a[2]), d[2], 3 * (d[2] - c[2]), *arrives, d[0] / d[2], d[1] / d[2]]
        self.builder.add(raw.CURVE, _floats(*numbers), owner, sort, **self.look(shape.pen, layer, in_symbol))

    def text(self, shape, owner, layer, in_symbol):
        letters = shape.text.encode("cp437", "replace")
        if not letters.strip():
            return
        letters += b" " * (-len(letters) % 4)
        cos, sin = math.cos(shape.angle), math.sin(shape.angle)
        along, how = {
            "left": (shape.width / 2, FROM_LEFT),
            "centre": (0, FROM_MIDDLE),
            "right": (-shape.width / 2, FROM_RIGHT),
        }[shape.align]
        up = shape.height / 2
        x, y = shape.position[0] + along * cos - up * sin, shape.position[1] + along * sin + up * cos
        angle, slant = (_tenths(value) for value in (shape.angle, shape.slant))
        gap = shape.width * GAP
        head = shape.height, angle, how, x, y, shape.width, slant, 0, gap, shape.height / 2, 0
        colour = self.colour(shape.pen.colour, layer, in_symbol)
        self.builder.add(raw.TEXT, struct.pack("<fhHfffhHffI", *head) + letters, owner, colour=colour)

    def dimension(self, shape, owner, layer, in_symbol):
        """The lines and the note of one, and the element that keeps them together."""
        ours, points = shape.style, [point[:2] for point in shape.places]
        colour = self.colour(shape.pen.colour, layer, in_symbol)
        whole = self.builder.add(raw.DIMENSION, bytes(24), owner, ours.sort)
        group = {"owner": owner, "group_note": (1, whole.number)}
        value, *ends = ours.value
        numbers = {}
        for part in ours.parts:
            count = 3 if part.arc else 2
            (start, *rest), points = points[:count], points[count:]
            if part.arc:
                ways = [math.atan2(y - start[1], x - start[0]) for x, y in rest]
                ways[1] = ways[0] + (ways[1] - ways[0]) % math.tau
                data = _floats(*start, math.dist(start, rest[0]), *ways)
                if part.sort == own.TO:
                    ends = [ways[0], ways[0] + math.radians(value)]
            else:
                line = _line(start, *rest)
                data = _floats(*line)
                if part.sort == own.TO and not ends:
                    ends = [line[3], line[3] + value]
            look = {"style": looks.LIGHT, "colour": colour, "start": part.start, "end": part.end}
            if not part.shown:
                look |= {"colour": HIDDEN_PART, "flags": raw.SHOWN}
            kind = raw.CIRCLE if part.arc else raw.LINE
            numbers[part.sort] = self.builder.add(kind, data, sort=part.sort, **look, **group).number
        middle, along, up = points
        long, height = math.dist(middle, along), math.dist(middle, up)
        letters = "".join(map(self.plain, ours.text)).encode("cp437", "replace")
        width = long / (len(letters) * (1 + GAP) - GAP)
        letters = looks.ANY_NUMBER + letters + looks.ANY_NUMBER
        letters += b" " * (-len(letters) % 4)
        angle = _tenths(math.atan2(along[1] - middle[1], along[0] - middle[0]))
        head = height, angle, IN_MIDDLE, *middle, width, 0, 0, width * GAP, height / 2, 0
        data = struct.pack("<fhHfffhHffI", *head) + letters
        text = self.builder.add(raw.TEXT, data, sort=own.SECOND, colour=colour, **group).number
        data = _floats(value, 0, *ends)
        known = self.builder.add(raw.VALUE, data, flags=raw.SHOWN, **group).number
        order = own.TO, own.FROM, own.FIRST, own.SECOND
        listed = [known, *(numbers[sort] for sort in order if sort in numbers), text]
        whole.data = struct.pack("<12H", len(listed), *listed, *[0] * (11 - len(listed)))

    def area(self, shape, owner, layer, in_symbol):
        """A filled symbol if it's simple, or a ditto of a new detail that has the edges."""
        style = SOLID
        if ruling.pairs(shape.fill):
            back = math.sin(2 * ruling.pairs(shape.fill)[0][0]) < 0
            style = HATCHED_BACK if back else HATCHED
        look = {"style": style, "colour": self.colour(shape.fill.colour, layer, in_symbol)}
        edge = shape.boundaries[0] if len(shape.boundaries) == 1 else None
        if isinstance(edge, Arc) and abs(edge.end - edge.start) >= math.tau - 1e-6:
            numbers = *edge.centre[:2], edge.radius, 0, TURN
            self.builder.add(raw.SYMBOL, _floats(*numbers), owner, DOT, **look)
            return
        if isinstance(edge, list) and len(edge) <= MOST_SIDES:
            points = [point[:2] for point in edge]
            points += points[:1] if points[0] != points[-1] else []
            numbers = _floats(len(points) - 1, *itertools.chain(*points))
            self.builder.add(raw.SYMBOL, numbers, owner, BOX, **look)
            return
        detail = self.builder.detail()
        pen = Pen(colour=Colour(WHITE))
        for edge in shape.boundaries:
            if isinstance(edge, Outline):
                edge = curves.flatten(edge, self.fine(edge))
            edge = replace(edge, pen=pen) if not isinstance(edge, list) else Line(edge, pen, True)
            getattr(self, type(edge).__name__.lower())(edge, detail, None, True)
        self.builder.add(raw.DITTO, struct.pack("<5f2H", 0, 0, 1, 0, 1, 0, detail), owner, **look)

    def fine(self, edge):
        points = curves.flatten(edge, math.inf)
        return max(1e-6, max(math.dist(points[0], point) for point in points) / 2000)

    def reference(self, shape, owner, layer, in_symbol):
        place, colour = shape.place, self.colour(shape.colour, layer, in_symbol)
        if colour != WHITE and self.colours(shape.target):
            self.new.note(
                "colour-changed: What takes its colour from a copy of a symbol is white, as the rest has other colours"
            )
            colour = WHITE
        numbers = *place.origin[:2], math.cos(place.angle), math.sin(place.angle), place.scale[0]
        data = struct.pack("<5f2H", *numbers, place.mirrored, self.details[shape.target])
        self.builder.add(raw.DITTO, data, owner, colour=colour)

    def colours(self, number, deep=0):
        """Whether anything in a symbol has a colour of its own."""
        symbol = next((symbol for symbol in self.new.symbols if symbol.id == number), None)
        for item in symbol.children if symbol and deep < DEEPEST else []:
            for shape in item.shapes:
                look = getattr(shape, "fill", None) or getattr(shape, "pen", None) or shape
                if isinstance(shape, Reference) and self.colours(shape.target, deep + 1):
                    return True
                if hasattr(look, "colour") and look.colour.by != "symbol":
                    return True
        return False

    def marker(self, shape, owner, layer, in_symbol):
        if shape.kind == "origin" and len(shape.places) > 1:
            (x, y), (x1, y1) = shape.places[0][:2], shape.places[1][:2]
            long = math.dist((x, y), (x1, y1)) or 1
            self.builder.add(raw.ORIGIN, _floats(x, y, (x1 - x) / long, (y1 - y) / long, 1), owner)
        elif shape.kind == "point":
            self.builder.add(raw.POINT, _floats(*shape.places[0][:2]), owner)
        else:
            self.new.note("marker-lost: A mark for the screen was left out")


class _Changer(_Writer):
    """Puts the changes into the file that a drawing came from."""

    def __init__(self, original, before):
        self.before = before
        old, new = ({item.id: item for item in drawing.everything()} for drawing in (before, original))
        self.old = old
        self.same = {number for number, item in new.items() if old.get(number) == item}
        self.gone = [number for number in old if number not in self.same]
        super().__init__(original)
        self.unit, self.per_inch = before.unit or "in", original.source.per_inch
        self.kept = {symbol.id for symbol in original.symbols}

    def limits(self):
        palette, paper = self.before.palette[: looks.PAPER + 1], self.before.paper
        limits = replace(super().limits(), palette=palette, paper=paper)
        return limits if self.before.unit else replace(limits, unit="")

    def start(self):
        builder = Builder(self.original.source.copy())
        for item in self.before.objects:
            if item.id in self.same:
                areas = [shape for shape in item.picture if self.fills(shape)]
                self.covered.setdefault(item.view, []).extend(map(self.box, areas))
        for symbol in self.before.symbols:
            if symbol.id in self.kept:
                self.details[symbol.id] = symbol.id
        symbols = {symbol.id for symbol in self.before.symbols}
        for number in self.gone:
            if number in symbols:
                continue
            element = builder.document.elements.get(number)
            if element and element.kind in GATHERED:
                for part in element.listed():
                    known = builder.document.elements.get(part)
                    if known and known.group_note and known.group_note[1] == number:
                        builder.remove(part)
            if element:
                builder.remove(number)
        for number in symbols - self.kept:
            if builder.document.elements[number].kind == raw.DETAIL:
                builder.remove_detail(number)
        self.groups(builder)
        return builder

    def groups(self, builder):
        """Leave out what's gone from the sets, and the sets that are gone."""
        wanted = [(group.name, group.members) for group in self.original.groups]
        for element in builder.document.kind(raw.SET):
            words = element.words()
            members = [number for number in words[2 : words[0] + 1] if number in builder.document.elements]
            numbers = [len(members) + 1, words[1], *members]
            element.data = struct.pack(f"<{len(words)}H", *numbers, *[0] * (len(words) - len(numbers)))
        known = [(group.name, group.members) for group in self.before.groups]
        if known != wanted:
            self.new.note("group-lost: Changes to the groups were left out")
        self.new.notes = [note for note in self.new.notes if note.text != "The groups were left out"]

    def symbol(self, symbol):
        for item in symbol.children:
            if item.id not in self.same:
                self.object(item, self.details[symbol.id], True)

    def view_of(self, item):
        old = self.old.get(item.id)
        return old.view if old and old.view in self.builder.rings else min(self.before.views, default=VIEW)


def _box(points):
    across, up = [point[0] for point in points], [point[1] for point in points]
    return min(across), min(up), max(across), max(up)


def _meet(one, other):
    return one[0] < other[2] and other[0] < one[2] and one[1] < other[3] and other[1] < one[3]


def _floats(*numbers):
    try:
        return struct.pack(f"<{len(numbers)}f", *numbers)
    except OverflowError as error:
        raise FormatError("Something is too far away for Micro CADAM") from error


def _line(start, end):
    """A line's direction, its distance from the origin, and where it starts and ends."""
    long = math.dist(start, end)
    a, b = (start[1] - end[1]) / long, (end[0] - start[0]) / long
    return a, b, a * start[0] + b * start[1], b * start[0] - a * start[1], b * end[0] - a * end[1]


def _mark(shape, place, per_inch):
    """The number for what's at the end of a line, of the kind that's nearest in size."""
    name, size = shape.ends[place], shape.end_sizes[place] / per_inch
    marks = [mark for mark, (kind, *_) in looks.ENDS.items() if kind == name] or [1]
    return min(marks, key=lambda mark: abs(looks.END_SIZES[mark] - (size or looks.END_SIZES[marks[0]])))


def _tenths(angle):
    """An angle in tenths of a degree, between -1800 and 1800."""
    return round(math.degrees(math.remainder(angle, math.tau)) * 10)


def _nearest(dashes):
    """Which of its own styles has these dashes, at any size."""
    whole = sum(dashes)

    def apart(style):
        if len(style) != len(dashes):
            return 10 + abs(len(style) - len(dashes))
        return sum(abs(a / whole - b / sum(style)) for a, b in zip(dashes, style, strict=True))

    return min(STYLES, key=apart)


def _square(start, corner, end, weight):
    """The four corners of a curve that has three, where the middle one has a weight."""
    x, y = corner
    return _cubic([(*start, 1), (x * weight, y * weight, weight), (*end, 1)])


def _cubic(corners):
    """The same piece of a curve with four corners, if it has fewer."""
    while len(corners) < 4:
        count = len(corners)
        between = [
            tuple((p * at + q * (count - at)) / count for p, q in zip(corners[at - 1], corners[at], strict=True))
            for at in range(1, count)
        ]
        corners = [corners[0], *between, corners[-1]]
    return corners


def _slope(a, b, at):
    """How fast a curve leaves or arrives at one of its corners, where both have weights in them."""
    x, y, weight = at
    faster = 3 * (b[2] - a[2])
    return (3 * (b[0] - a[0]) - x / weight * faster) / weight, (3 * (b[1] - a[1]) - y / weight * faster) / weight


def _apart(shape):
    """The pieces of a B-spline, each with corners of its own."""
    degree = shape.degree
    weights = shape.weights or [1] * len(shape.places)
    points = [(x * w, y * w, w) for (x, y, *_), w in zip(shape.places, weights, strict=True)]
    knots = list(shape.knots or range(len(points) + degree + 1))
    start, end = knots[degree], knots[len(points)]
    for knot in sorted({knot for knot in knots if start <= knot <= end}):
        while knots.count(knot) < degree:
            # Another of the same knot changes the points near it, and not the curve.
            place = max(at for at in range(degree, len(points)) if knots[at] <= knot)
            new = []
            for at in range(place - degree + 1, place + 1):
                wide = knots[at + degree] - knots[at]
                share = (knot - knots[at]) / wide if wide else 0
                new.append(tuple(p + (q - p) * share for p, q in zip(points[at - 1], points[at], strict=True)))
            points[place - degree + 1 : place] = new
            knots.insert(place + 1, knot)
    found = []
    for at in range(degree, len(points)):
        if knots[at] < knots[at + 1] and start <= knots[at] < end:
            found.append(points[at - degree : at + 1])
    return found
