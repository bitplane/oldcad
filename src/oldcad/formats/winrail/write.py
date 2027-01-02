"""Turns a general drawing into a WinRail file.

Whatever came from one and hasn't changed keeps its records, so tracks stay tracks. Everything else becomes the lines,
areas, texts and dimensions that the program can have without one of its libraries.
"""

import itertools
import math
import struct
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.winrail import document as raw
from oldcad.formats.winrail import own, tables
from oldcad.formats.winrail.convert import GROUND, Style, convert
from oldcad.formats.winrail.document import Builder, Document, Ground
from oldcad.model.shapes import BY_LAYER, Arc, Area, Dimension, Fill, Line, Lines, Marker, Pen, Picture, Place, Text
from oldcad.shared import curves, geometry, native, parts, pixels
from oldcad.shared.extent import around
from oldcad.shared.simplify import Limits, at_real_size, simplify

BOARD = 4000, 2000  # millimetres, for a new plan
MARGIN = 100  # from its corner to a new drawing
LARGEST = 20000  # millimetres that a new drawing can go
COARSE = 500  # one with areas or texts that's smaller is made bigger, as those are in whole millimetres
LEAST = 1000  # and this is how big
FINE = 0.5  # millimetres that short lines can be from a curve
MOST_ELEMENTS = 100000
MOST_DASHES = 20000  # in one line
MOST_STROKES = 1000  # in one element
STEPS = [step * 10**power for power in range(30) for step in (1, 2, 5)]
MOST_BIGGER = 15  # of those steps
FURTHEST = 1 << 30  # that a whole number can be
LAYER_AT = 16  # where an element has its layer


def keeps(thing):
    """Whether something odd can stay: a picture, or one of the program's own dimensions."""
    if isinstance(thing, Picture):
        return pixels.is_upright(thing) and pixels.as_one_of(thing.data, ("bmp",)) is not None
    if not isinstance(thing, Dimension) or not isinstance(thing.style, Style) or len(thing.points) != 2:
        return False
    return not isinstance(thing.style, own.Ours) or thing.style.fits(thing.places)


LIMITS = Limits(
    program="WinRail",
    unit="mm",
    shapes=(Arc, Area, Line, Lines, Marker, Text),
    styles=None,
    weights=tuple(range(1, 101)),
    fills=(Fill(BY_LAYER),),
    paper=tables.WHITE,
    first_layer=0,
    layers=raw.LAYERS,
    layer_name=40,
    text=1000,
    letters="cp1252",
    aligns=("left",),
    length_of=lambda text: tables.width(text) / tables.LETTER,
    line_spacing=tables.STEP / tables.CAPITAL,
    slants=(0, tables.SLANT),
    underlines=True,
    bold=True,
    wide_lines=True,
    several=True,
    keeps=keeps,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    original = native.given_back(original, Document)
    if before and before == original and not source.problem:
        return source.to_bytes(), []
    if before and before.unit != original.unit:
        source = before = None
    were = {item.id: item for item in before.objects if not _broken(item)} if before else {}
    # Something that's only on another layer is the same too.
    same = {item.id for item in original.objects if item.id in were and _as_it_was(item, were[item.id])}
    real = at_real_size(original)
    new = simplify(own.remade(real, same), LIMITS, same=same)
    if not source and _size(new)[0] != 1:  # as a dimension says how long it is on the board
        new = simplify(real, LIMITS, same=same)
    return _Writer(new, source, were, same).run(), new.notes


def _broken(item):
    return bool(getattr(item.source, "problem", ""))


def _as_it_was(item, old):
    return item == old or item.layer is not None and item == replace(old, layer=item.layer)


def _whole(value):
    if not abs(value) < FURTHEST:
        raise FormatError("Something is too far away for WinRail")
    return math.floor(value + 0.5)


def _with_boxes(item):
    """An object with lines round its texts, as the letters have to be on the board too."""
    boxes = []
    for shape in item.shapes:
        if isinstance(shape, Text):
            size = shape.height / tables.CAPITAL
            rows = shape.text.split("\n")
            long = size * max(map(tables.width, rows))
            low = -(len(rows) - 1) * shape.line_spacing * shape.height - 0.25 * size
            place = Place.at(shape.position[:2], angle=shape.angle)
            corners = [(0, low), (long, low), (long, size), (0, size)]
            boxes.append(Line([place.point(corner) for corner in corners], Pen()))
    return replace(item, shapes=[*item.shapes, *boxes]) if boxes else item


def _size(new):
    """How big a new drawing gets on the board, in times its own size, and where it is before that."""
    if not new.objects:
        return 1, None
    edges = around(replace(new, objects=[_with_boxes(item) for item in new.objects]))
    left, bottom, right, top = edges
    long = max(right - left, top - bottom)
    rough = any(isinstance(shape, (Area, Picture, Text)) for item in new.objects for shape in item.shapes)
    if long > LARGEST:
        return 1 / next((step for step in STEPS if long <= LARGEST * step), STEPS[-1]), edges
    if rough and 0 < long < COARSE:
        return next((step for step in STEPS[:MOST_BIGGER] if long * step >= LEAST), STEPS[MOST_BIGGER]), edges
    return 1, edges


class _Writer:
    def __init__(self, new, source, were, same):
        self.new, self.source, self.were, self.same = new, source, were, same
        self.elements = []
        self.fills = False
        used = [element.number for element in source.elements] if source else []
        self.next = max([1, *(number for number in used if number < FURTHEST)]) + 1

    def run(self):
        if not self.source:
            self.fit()
        moved, ground = {}, None
        for item in self.new.objects:
            if item.id not in self.same:
                if item.id in self.were and isinstance(self.were[item.id].source, raw.Element):
                    lost = self.were[item.id].source
                    if lost.kind in raw.TRACKS:
                        self.new.note("line-changed: A track that was changed is only lines now")
                    elif lost.solids:
                        self.new.note("solid-changed: Something that was changed is flat now")
                self.add(item)
            elif item.word == GROUND:
                ground = item.source
            else:
                moved[item.id - 1] = len(self.elements)
                self.elements.append(self.on_layer(item.source, item.layer))
            if len(self.elements) > MOST_ELEMENTS:
                raise FormatError(f"WinRail would need more than {MOST_ELEMENTS} things on the board for this")
        found = self.document(ground)
        found.elements = self.elements
        return found.to_bytes(moved)

    def on_layer(self, element, layer):
        if element.layer == layer:
            return element
        data = bytearray(element.data)
        struct.pack_into("<I", data, LAYER_AT, layer)
        return replace(element, data=bytes(data), layer=layer)

    def document(self, ground):
        if self.source:
            names = list(self.source.names)
            settings = bytearray(self.source.settings)
            wide, high = self.source.size
            found = replace(self.source, problem="")
            if not found.after:
                found.after = raw.AFTER
        else:
            names = [b"%03d" % number for number in range(raw.LAYERS)]
            wide, high = self.board
            settings = bytearray(raw.NEW_SETTINGS)
            struct.pack_into("<2I", settings, raw.SIZE, wide, high)
            found = Document(b"", [], after=raw.AFTER)
        # Without this the program doesn't show any printer, and asks Windows for the usual one.
        found.printer = found.printer or raw.NO_PRINTER
        found.before_ground = found.before_ground if any(found.before_ground) else raw.BEFORE
        flat = found.ground and not any(map(any, found.ground.heights))
        found.ground = ground or (found.ground if flat else Ground.flat(wide, high))
        for number, layer in self.new.layers.items():
            if layer.name:
                names[number] = layer.name.encode("cp1252", "replace")
            byte, bit = raw.SHOWN + number // 8, 1 << number % 8
            settings[byte] = settings[byte] | bit if layer.visible else settings[byte] & ~bit
        if self.fills:
            if self.source and not (settings[raw.FILLED] and settings[raw.DISPLAY] == raw.FULL):
                self.new.note(
                    "building-changed: Tracks have their beds and sleepers now, as the areas don't show without those"
                )
            settings[raw.FILLED], settings[raw.DISPLAY] = 1, raw.FULL
        found.settings, found.names = bytes(settings), names
        return found

    def fit(self):
        """Move a new drawing onto the board, which is below 0, and make the board big enough for it."""
        self.board = BOARD
        if not self.new.objects:
            return
        size, (left, bottom, right, top) = _size(self.new)
        if size < 1:
            self.new.note(f"scale-changed: It's {1 / size:g} times smaller, to fit on the board")
        elif size > 1:
            self.new.note(
                f"scale-changed: It's {size:g} times bigger, as WinRail only has whole millimetres for some things"
            )
        place = Place.at((MARGIN - left * size, -MARGIN - top * size), (size, size))
        for item in self.new.objects:
            item.shapes = [curves.moved(shape, place, FINE) for shape in item.shapes]
        needs = ((right - left) * size + 2 * MARGIN, (top - bottom) * size + 2 * MARGIN)
        self.board = tuple(max(least, math.ceil(need / 100) * 100) for least, need in zip(BOARD, needs, strict=True))

    # What goes on it.

    def add(self, item):
        """The elements for an object. Lines that look alike are in one."""
        self.layer, self.look, self.strokes, self.patches = item.layer, None, [], []
        for shape in item.shapes:
            layer = item.layer if shape.layer is None else shape.layer
            if layer != self.layer:
                self.finish()
                self.layer = layer
            if isinstance(shape, Area):
                self.finish()
                self.area(shape)
            elif isinstance(shape, Text):
                self.finish()
                self.text(shape)
            elif isinstance(shape, Dimension):
                self.finish()
                self.dimension(shape)
            elif isinstance(shape, Picture):
                self.finish()
                self.picture(shape)
            elif isinstance(shape, Marker):
                if shape.kind == "point":
                    self.line(Line(shape.places[:1] * 2, Pen()))
                else:
                    self.new.note("marker-lost: A mark for the screen was left out")
            else:
                self.line(shape)
        self.finish()

    def rgb(self, colour):
        layer = self.layer if self.layer in self.new.layers else min(self.new.layers)
        return tables.stored(self.new.rgb(colour, layer) or tables.BLACK)

    def width(self, pen):
        """In whole millimetres, or 0 for the thinnest that the screen has."""
        if pen.width:
            return max(1, _whole(pen.width))
        return _whole(pen.weight * tables.PIXEL * tables.ZOOM) if pen.weight > 1 else 0

    def line(self, shape):
        look = self.rgb(shape.pen.colour), self.width(shape.pen)
        if look != self.look and self.strokes:
            self.finish()
        self.look = look
        if isinstance(shape, Arc) and not any(shape.pen.dashes):
            self.arc(parts.untilted(shape))
            return
        for points in self.dashes(curves.strokes(shape, FINE), shape.pen.dashes):
            places = [point[:2] for point in points]
            if len(places) == 1:
                places *= 2
            for a, b in itertools.pairwise(places):
                if a != b or len(places) == 2:
                    self.strokes.append((raw.LINE, a, b, 0, 0, 0))
                if len(self.strokes) >= MOST_STROKES:
                    self.finish()
                    self.look = look

    def dashes(self, lines, pattern):
        """The lines themselves, or all their dashes, as the program doesn't have any."""
        if not any(pattern):
            return lines
        length = sum(math.dist(a[:2], b[:2]) for points in lines for a, b in itertools.pairwise(points))
        if length / sum(pattern) * len(pattern) > MOST_DASHES:
            self.new.note("dash-lost: A line with too many dashes doesn't have any")
            return lines
        return geometry.split_dashes(lines, pattern, MOST_DASHES)

    def arc(self, shape):
        x, y = shape.centre[:2]
        # The program doesn't draw one that goes clockwise as it should.
        start, end = sorted((shape.start, shape.end))
        sweep = end - start
        if not (shape.radius > 0 and sweep):
            return
        if abs(sweep) >= math.tau * (1 - 1e-9):
            self.strokes.append((raw.CIRCLE, (x, y), (0, 0), 0, shape.radius, 0))
            return
        ends = [(x + shape.radius * math.cos(angle), y + shape.radius * math.sin(angle)) for angle in (start, end)]
        heading = math.remainder(start + math.pi / 2, math.tau)
        self.strokes.append((raw.ARC, *ends, sweep, shape.radius, heading))

    def area(self, shape):
        colour = self.rgb(shape.fill.colour)
        edge = shape.boundaries[0] if len(shape.boundaries) == 1 else None
        if isinstance(edge, Arc) and abs(edge.end - edge.start) >= math.tau * (1 - 1e-9):
            self.patches.append((raw.DISC, colour, [edge.centre[:2]], edge.radius))
        else:
            for points in curves.boundaries(shape, FINE):
                if len(points) > 2:
                    self.patches.append((raw.POLYGON, colour, [point[:2] for point in points], 0))
        self.fills = self.fills or bool(self.patches)
        # The program only shows an area if its element has lines too, which say how big that is.
        pen = shape.pen or Pen(colour=shape.fill.colour)
        for edge in shape.boundaries:
            closed = not (shape.pen and shape.open)
            self.line(Line(edge, pen, closed) if isinstance(edge, list) else replace(edge, pen=pen))
        self.finish()

    def finish(self):
        """Make an element of the lines and areas there are so far."""
        if not self.strokes and not self.patches:
            return
        colour, width = self.look or (0, 0)
        plain = not self.patches and all(stroke[0] == raw.LINE for stroke in self.strokes)
        at = self.strokes[0][1] if self.strokes else self.patches[0][2][0]
        with self.element(raw.WIRE if plain else raw.HOUSE, at, colour, width) as made:
            if plain:
                made.add("I", 0)
        self.look, self.strokes, self.patches = None, [], []

    def element(self, kind, at, colour=0, width=0):
        return _Element(self, kind, at, colour, width)

    def picture(self, shape):
        if pixels.has_gaps(shape.data):
            self.new.note("picture-changed: What was see-through in a picture is white")
        data, _ = pixels.as_one_of(shape.data, ("bmp",))
        name = (shape.name or "picture.bmp").encode("cp1252", "replace")
        size = [max(1, _whole(length)) for length in shape.place.scale]
        low, left = shape.place.origin[1], shape.place.origin[0]
        with self.element(raw.PICTURE, (left, low + size[1])) as made:
            made.add("2i3B", size[0], -size[1], 1, 1, 1)
            for part in (name, data):
                made.add("I", len(part))
                made.data += part

    def text(self, shape):
        if not shape.text.strip() or not shape.height:
            return
        size = max(1, _whole(shape.height / tables.CAPITAL))
        angle = shape.angle
        up = size * tables.ABOVE
        at = shape.position[0] - math.sin(angle) * up, shape.position[1] + math.cos(angle) * up
        name = shape.font
        italic = " Italic" in name or bool(shape.slant)
        name = name.replace(" Italic", "").strip() or "Arial"
        name = name.encode("cp1252", "replace")[:31]
        turn = round(-math.degrees(angle) * 10) % 3600
        words = shape.text.replace("\n", "\r\n").encode("cp1252", "replace")
        with self.element(raw.TEXT, at) as made:
            weight = 700 if shape.bold else 400
            made.add("5i2B6x32s", -size, 0, turn, 0, weight, italic, shape.underlined, name)
            made.add("2I", self.rgb(shape.pen.colour), len(words))
            made.data += words

    def dimension(self, shape):
        a, b = (point[:2] for point in shape.places)
        self.strokes = [(raw.LINE, a, b, 0, 0, 0)]
        with self.element(raw.DIMENSION, a, self.rgb(shape.pen.colour), self.width(shape.pen)) as made:
            made.add(f"{raw.DIMENSION_END - 1}xB", shape.style.flipped)
        self.strokes = []


class _Element:
    """An element with the lines and areas that the writer has, to add what only its kind has."""

    def __init__(self, writer, kind, at, colour, width):
        self.writer, self.kind, self.at, self.colour, self.width = writer, kind, at, colour, width

    def __enter__(self):
        made = self.made = Builder()
        self.whole = made.record(self.kind)
        self.whole.__enter__()
        writer = self.writer
        made.add("H3I", raw.VERSION, writer.next, self.width, writer.layer or 0)
        writer.next += 1
        made.reals(*self.at)
        made.count(len(writer.strokes))
        for stroke in writer.strokes:
            self.stroke(*stroke)
        made.reals(0)
        made.label(0, " ")
        made.label(1, " ", False)
        made.reals(0)
        made.add("2I", 0, self.colour)
        with made.record(raw.NOTHING):
            made.count(0)
        made.add("B", 1)
        with made.record(raw.AREAS):
            made.count(len(writer.patches))
            for patch in writer.patches:
                self.patch(*patch)
        made.add("IB2I", 0, 1, 1, 0)
        made.reals(0)
        made.label(2, "0")
        made.add("2I", 1, 0)
        return made

    def __exit__(self, *problem):
        self.whole.__exit__(*problem)
        if not problem[0]:
            self.writer.elements.append(self.made.element())

    def place(self, point):
        return point[0] - self.at[0], point[1] - self.at[1]

    def stroke(self, kind, start, end, sweep, radius, heading):
        made = self.made
        with made.record(kind):
            made.add("H", 1)
            made.reals(*self.place(start), *(end if kind == raw.CIRCLE else self.place(end)))
            made.add("B", 0)
            if kind != raw.LINE:
                made.reals(sweep, radius, heading)

    def patch(self, kind, colour, points, radius):
        made = self.made
        points = [tuple(map(_whole, self.place(point))) for point in points]
        with made.record(kind):
            made.add("HI", 1, colour)
            if kind == raw.DISC:
                made.add("3i", *points[0], max(1, _whole(radius)))
                return
            with made.record(raw.POINTS):
                numbers = [value for point in points for value in point]
                made.count(len(numbers))
                made.add(f"{len(numbers)}i", *numbers)
