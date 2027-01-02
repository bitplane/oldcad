"""Turns a general drawing into a file of MegaCAD's version 11, which all the later ones open.

Its dimensions are its own, and it works out how they look when it opens them. Hatching is in the file twice: what it
is, and all its lines.
"""

import itertools
import math
import struct
from dataclasses import dataclass, replace

from oldcad.formats.megacad import document as raw
from oldcad.formats.megacad import figures, letters, tables
from oldcad.formats.megacad.convert import PROGRAM, convert, size
from oldcad.formats.megacad.document import Document, Item, packed
from oldcad.model.shapes import Arc, Area, Dimension, Ellipse, Line, Lines, Marker, Outline, Pen, Text, named
from oldcad.shared import curves, dimensions, geometry, native, ruling
from oldcad.shared.extent import around, millimetre
from oldcad.shared.ruling import Hatch
from oldcad.shared.simplify import Limits, at_real_size, simplify

MOST_LETTERS = 78  # in a line of text, as the program doesn't draw any more
# More in one record spoils the program's letters, and then it crashes. 2000 lines or 2700 points are too many.
MOST_LINES = MOST_POINTS = 1000
MOST_RULES = 20000  # lines in one piece of hatching
MOST_WORK = 30_000_000  # of those, times the corners that each is compared with
ACROSS = 500  # how many lines fill an area that's as big as the whole drawing. They're wider than they're apart
SOLID = 3  # dots across those lines
ROUGH = 0.02  # millimetres on paper that short lines can be from a curve
LETTERS = 3.5  # millimetres on paper, for a dimension that doesn't say how tall its text is
NAME = 40  # letters in the name of a layer, a group or a symbol
TYPED, NO_FONT = 0x40, b"\xff\x00"
ABOVE, IN_GAP, BOTH_FEET, POINTS_OUT, TO_TEXT = 0x10, 0x90, 0x30, 2, 1  # bits of the switches of a dimension
HEADS = {
    "arrow": figures.FILLED,
    "open": figures.OPEN,
    "slash": figures.SLASH,
    "dot": figures.CIRCLE,
    "circle": figures.CIRCLE,
    "": figures.BAR,
}


def _keeps(shape):
    """What the program has that's odd: edges with arcs in them and its own dimensions."""
    if isinstance(shape, Dimension):
        return isinstance(shape.style, Ours)
    return isinstance(shape, Outline) and all(isinstance(part, (Arc, Line)) for part in shape.parts)


LIMITS = Limits(
    program=PROGRAM,
    unit="",
    shapes=(Line, Lines, Arc, Ellipse, Area, Hatch, Text, Marker),
    styles=tables.STYLES,
    in_dots=True,
    weights=tuple(map(tables.weight, range(1, tables.WIDEST + 1))),
    palette=(*tables.COLOURS[1:], tables.BLACK),
    paper=tables.BLACK,
    layers=raw.MOST,
    first_layer=0,
    layer_name=NAME,
    text=MOST_LETTERS,
    letters="utf-8",
    aligns=("left",),
    length_of=lambda text: letters.length(len(text)),
    line_spacing=True,
    slants=True,
    underlines=True,
    bold=True,
    spacing=True,
    holes=True,
    several=True,
    groups=True,
    keeps=_keeps,
    keeps_fill=lambda fill: not fill.pattern or ruling.is_ruled(fill),
    furthest=raw.FURTHEST,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was.
    """
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    original = native.given_back(original, Document)
    if before and before == replace(original, format=before.format):
        return source.to_bytes(), []
    return _Writer(original, source, before).run()


@dataclass(frozen=True)
class Ours:
    """How the program draws a dimension. All the lengths are in the unit of the drawing."""

    kind: int
    heads: tuple  # the kinds of its two ends
    sizes: tuple  # of an arrow's length and width, a slash, a circle and the line to a text
    switches: tuple  # where the text is, what's drawn, and whether there's a pointer
    past: float  # how far the lines from what's measured go past the other
    value: float
    text: Text


class _Writer:
    def __init__(self, original, source, before):
        newest = source and source.version == raw.NEWEST
        self.source = source if newest else None
        self.original, self.same = original, {}
        if newest and before.unit == original.unit and before.sheets == original.sheets:
            were = {item.id: item for item in before.objects}
            self.same = {item.id: item for item in original.objects if item.source and were.get(item.id) == item}
        units = tables.UNITS[: tables.OWN]
        self.unit = units.index(original.unit) if original.unit in units else raw.MILLIMETRES
        self.size = 1 / size(replace(source, head=source.head)) if source and before.unit == original.unit else None
        if self.size is None:
            self.size = 1 / size(Document(raw.NEWEST, _head(self.unit)))
        else:
            self.unit = source.unit
        self.groups, self.group_names = {}, {}
        # A font of Windows says how wide its letters are too, and that isn't the same as how long the text gets.
        self.widths = {
            (found.shape.text, found.shape.position): found.shape.width
            for found in original.walk()
            if original.program == PROGRAM and isinstance(found.shape, Text)
        }

    def run(self):
        original = self.original
        usual = LETTERS * millimetre(original)
        plain = dimensions.remade(original, self.same, lambda item: _dimension(original, item, usual), placed=False)
        real = at_real_size(plain)
        self.new = new = simplify(real, LIMITS, ROUGH * millimetre(real), same=self.same)
        wide = {
            item.id
            for item in original.objects
            for shape in item.shapes
            if isinstance(shape, Dimension) and shape.pen.width
        }
        if any(item.id in wide for item in new.objects for shape in item.shapes if isinstance(shape, Dimension)):
            new.note("width-lost: The lines of a dimension became thin")
        self.find_groups()
        # Only a symbol can have things written about it.
        self.written_about = {item.id: item.attributes for item in original.everything() if item.attributes}
        if self.written_about.keys() <= self.same.keys() | {item.id for item in new.objects if item.children}:
            new.notes = [note for note in new.notes if note.text != "Things written about an object were left out"]
        left, bottom, right, top = around(new)
        self.across = math.hypot(right - left, top - bottom) * self.size or 1
        self.items = []
        for item in new.objects:
            self.item(item)
        head = self.head((left, bottom, right, top) if self.items else (0, 0, 0, 0))
        return Document(raw.NEWEST, head, self.items).to_bytes(), new.notes

    def head(self, box):
        """What's before the records: settings, the box round everything, and the names of layers and groups."""
        head = bytearray(self.source.head[: raw.NAMES] if self.source else _head(self.unit))
        struct.pack_into("<4d", head, raw.BOX, *(value * self.size for value in box))
        shown = [True] * raw.MOST
        for number, layer in self.new.layers.items():
            if number in range(raw.MOST):
                shown[number] = layer.visible
        head[raw.LAYERS_SHOWN : raw.LAYERS_SHOWN + raw.MOST // 8] = _bits(shown)
        layers = {
            number: layer.name
            for number, layer in self.new.layers.items()
            if layer.name and layer.name != str(number) and number in range(raw.MOST)
        }
        return bytes(head) + _names(layers) + _names(self.group_names)

    def find_groups(self):
        """Give each group a number. An object can only be in one."""
        known = {name: number for number, name in self.source.names[1].items()} if self.source else {}
        taken, lost = set(known.values()), False
        for group in self.original.groups:
            name = group.name
            number = known.get(name, int(name) if name.isdigit() and 0 < int(name) < raw.MOST else 0)
            if not number or number in self.group_names:
                free = [
                    number for number in range(1, raw.MOST) if number not in taken and number not in self.group_names
                ]
                number = free[0] if free else 0
            if not number:
                lost = True
                continue
            taken.add(number)
            self.group_names[number] = name
            for member in group.members:
                lost = lost or member in self.groups
                self.groups.setdefault(member, number)
        self.new.notes = [note for note in self.new.notes if note.text != "The groups were left out"]
        if lost:
            self.new.note("group-lost: Something was in more groups than one, and is only in the first")
        self.group_names = {number: name for number, name in self.group_names.items() if name != str(number)}

    def at(self, points):
        """Some points in millimetres, one number after another."""
        return [value * self.size for point in points for value in point[:2]]

    # Objects.

    def item(self, item, symbol=None):
        if item.id in self.same:
            self.keep(item)
            return
        group, start = self.groups.get(item.id, 0), len(self.items)
        if item.children and symbol is None:
            self.symbol(item, group)
            return
        for shape in item.shapes:
            self.shape(shape, item.layer if shape.layer is None else shape.layer, group)
        for child in item.children:
            self.item(child, symbol=item)
        if symbol is not None:
            self.items[start:] = [_placed(one) for one in self.items[start:]]

    def keep(self, item):
        self.items += item.source
        for child in item.children:
            self.keep(child)

    def symbol(self, item, group):
        """A copy of a symbol, which has its name and then all its shapes."""
        place = len(self.items)
        for shape in item.shapes:
            self.shape(shape, item.layer if shape.layer is None else shape.layer, group)
        for child in item.children:
            self.item(child, symbol=item)
        inside = [_placed(one) for one in self.items[place:]]
        del self.items[place:]
        if not inside:
            return
        x, y, *_ = around(replace(self.new, objects=[item]))
        texts = [(item.name or "SYMBOL")[:NAME] + ".MAC"]
        texts += [f"{name}:{found.value}" for name, found in self.written_about.get(item.id, {}).items()] or [""]
        said = b"".join(letters.packed(text) + b"\0" for text in texts)
        numbers = packed(1, 0, x * self.size, y * self.size)
        self.add(raw.SYMBOL | raw.PLACED, Pen(), item.layer, group, numbers + bytes(80) + _short(len(said)) + said)
        self.items += inside

    def add(self, kind, pen, layer, group, data):
        """A record, from what comes after its look."""
        layer = layer if layer in range(raw.MOST) else 0
        width = min((pen.weight + 1) // 2, tables.WIDEST)
        style = tables.STYLES.index(pen.dots) + 1 if pen.dots in tables.STYLES else 1
        look = bytes((style, max(width, 1) << 4 | self.ink(pen.colour, layer), layer, group))
        self.items.append(Item(_short(kind) + look + data, raw.NEWEST))

    def ink(self, colour, layer):
        if colour.by and layer in self.new.layers:
            colour = self.new.layers[layer].colour
        # The places in the palette start from 0, and black is the last of them.
        return colour.number + 1 if colour.number in range(tables.WHITE) else tables.WHITE

    # Shapes.

    def shape(self, shape, layer, group):
        where = layer, group
        if isinstance(shape, Dimension):
            self.dimension(shape, *where)
        elif isinstance(shape, Marker):
            if shape.kind != "point":
                self.new.note("marker-lost: A mark for the screen was left out")
            for point in shape.places if shape.kind == "point" else ():
                self.add(raw.POINT, Pen(), *where, packed(*self.at([point])))
        elif isinstance(shape, Area):
            self.area(shape, *where)
        elif self.is_paper(shape.pen.colour, layer):
            self.new.note("colour-lost: Something black was left out, as the paper is black")
        elif isinstance(shape, Hatch):
            self.hatch(shape.boundaries, shape.spacing, shape.angle, shape.pen, *where)
        elif isinstance(shape, Text):
            self.text(shape, *where)
        elif isinstance(shape, Arc):
            self.arc(shape, *where)
        elif isinstance(shape, Ellipse):
            self.ellipse(shape, *where)
        elif isinstance(shape, Outline):
            self.outline([shape], shape.pen, *where)
        elif isinstance(shape, Lines):
            pairs = [pair for points in shape.lines for pair in itertools.pairwise(points)]
            self.lines(pairs, shape.pen, *where)
        else:
            self.line(shape, *where)

    def line(self, shape, layer, group):
        points = [tuple(point[:2]) for point in shape.places]
        points = [a for a, b in zip(points, [None, *points], strict=False) if a != b]
        if shape.closed and len(points) > 2 and points[0] != points[-1]:
            points.append(points[0])
        if len(points) > 2:
            self.outline([points], shape.pen, layer, group)
        elif points:
            self.add(raw.LINE, shape.pen, layer, group, packed(*self.at([points[0], points[-1]])))

    def lines(self, pairs, pen, layer, group):
        for some in _batches(pairs, MOST_LINES):
            if len(some) == 1:
                self.add(raw.LINE, pen, layer, group, packed(*self.at(some[0])))
                continue
            data = b"".join(packed(*self.at(pair)) for pair in some)
            self.add(raw.LINES, pen, layer, group, _short(len(some)) + data)

    def arc(self, shape, layer, group):
        start, end = sorted((shape.start, shape.end))
        x, y = self.at([shape.centre])
        radius = shape.radius * self.size
        if not radius or start == end:
            return
        if end - start > math.tau - 1e-6:
            self.add(raw.CIRCLE, shape.pen, layer, group, packed(x, y, radius))
        else:
            self.add(raw.ARC, shape.pen, layer, group, packed(x, y, radius, start % math.tau, end % math.tau))

    def ellipse(self, shape, layer, group):
        start, end = sorted((shape.start, shape.end))
        x, y = self.at([shape.centre])
        numbers = x, y, *(radius * self.size for radius in shape.radii), shape.angle
        if end - start > math.tau - 1e-6:
            self.add(raw.ELLIPSE, shape.pen, layer, group, packed(*numbers))
        else:
            ends = start % math.tau, end % math.tau
            self.add(raw.ELLIPSE_PART, shape.pen, layer, group, packed(*numbers, *ends))

    def outline(self, edges, pen, layer, group):
        """Lines and arcs that are joined up."""
        for edge in edges:
            if isinstance(edge, Arc):
                self.arc(replace(edge, pen=pen), layer, group)
                continue
            points = _bulges(edge)
            for start in range(0, max(len(points) - 1, 0), MOST_POINTS - 1):
                part = points[start : start + MOST_POINTS]
                self.add(raw.OUTLINE, pen, layer, group, _short(len(part)) + self.edge(part))

    def edge(self, points):
        """The points of an edge. Each has how high the arc is that goes there."""
        data = raw.NEW_EDGE + packed(*self.at([points[0][1]]))
        return data + b"".join(packed(high * self.size, *self.at([point])) for high, point in points[1:])

    def edges(self, boundaries):
        """How many points the edges of an area have, and all of them."""
        count, data = 0, b""
        for edge in boundaries:
            points = _bulges(edge)
            if points and math.dist(points[0][1], points[-1][1]) > 1e-9:
                points.append((0, points[0][1]))
            if len(points) < 3:
                continue
            count += len(points)
            data += self.edge(points)
        return count, data

    def hatch(self, boundaries, spacing, angle, pen, layer, group):
        """A pattern of plain lines, and the lines themselves."""
        corners = [[point[:2] for point in edge] for edge in curves.boundaries(Area(boundaries, None), self.fine())]
        corners = [edge for edge in corners if len(edge) > 2]
        count, data = self.edges(boundaries)
        if not corners or not count or not spacing:
            return
        xs, ys = ([point[axis] for edge in corners for point in edge] for axis in (0, 1))
        box = self.at([(min(xs), min(ys)), (max(xs), max(ys))])
        across = abs((max(xs) - min(xs)) * math.sin(angle)) + abs((max(ys) - min(ys)) * math.cos(angle))
        if across / spacing > MOST_RULES:
            self.new.note("fill-changed: Hatching with very many lines has fewer")
            spacing = across / MOST_RULES
        ((turn,), apart) = tables.RULED[tables.ONE]
        scale = spacing * self.size / apart
        name = tables.ONE.encode().ljust(8, b"\0")
        numbers = packed(*box, 0, 0, scale, (math.degrees(angle) - turn) % 360)
        pairs = [pair for pair in geometry.hatch_lines(corners, spacing, angle, MOST_WORK) if math.dist(*pair) > 0]
        if not pairs:
            if across > spacing:
                self.new.note("fill-lost: An area with too many corners is empty")
            return
        pen = replace(pen, dots=())
        if count > MOST_POINTS:
            self.new.note("fill-changed: Hatching became lines")
            self.lines(pairs, pen, layer, group)
            return
        self.add(raw.HATCH, pen, layer, group, numbers + name + _short(count) + data)
        data = b"".join(packed(*self.at(pair)) for pair in pairs[:MOST_LINES])
        self.add(raw.LINES, pen, layer, group, _short(len(pairs[:MOST_LINES])) + data)
        self.lines(pairs[MOST_LINES:], pen, layer, group)

    def fine(self):
        return self.across / self.size / 20000

    def area(self, shape, layer, group):
        fill, pen = shape.fill, shape.pen
        if ruling.marks(fill) and not ruling.pairs(fill):
            self.new.note("fill-changed: A pattern became lines")
            edges = [[point[:2] for point in edge] for edge in curves.boundaries(shape, self.fine())]
            real = millimetre(self.new)
            pairs = [
                pair
                for points in geometry.repeated_marks(edges, ruling.marks(fill), real, geometry.MOST_CORNERS)
                for pair in itertools.pairwise(points)
            ]
            self.lines(pairs, Pen(colour=fill.colour), layer, group)
        elif ruling.pairs(fill):
            real = millimetre(self.new)
            for angle, spacing in ruling.pairs(fill):
                self.hatch(shape.boundaries, spacing * real, angle, Pen(colour=fill.colour), layer, group)
        elif self.is_paper(fill.colour, layer):
            self.new.note("fill-info: Black areas don't hide what's behind them")
        else:
            self.new.note("fill-changed: A filled area has lines that are close together")
            spacing = self.across / self.size / ACROSS / max(fill.cover * (0.5 if fill.shade else 1), 0.05)
            self.hatch(shape.boundaries, spacing, 0, Pen(SOLID, colour=fill.colour), layer, group)
            pen = pen or Pen(colour=fill.colour)
        if pen and self.is_paper(pen.colour, layer):
            return
        if pen and not shape.open:
            self.outline([_closed(edge) for edge in shape.boundaries], pen, layer, group)
        elif pen:
            self.outline(shape.boundaries, pen, layer, group)

    def is_paper(self, colour, layer):
        if colour.by and layer in self.new.layers:
            colour = self.new.layers[layer].colour
        return colour.number == tables.WHITE

    # Texts.

    def text(self, shape, layer, group):
        lines = shape.text.split("\n")
        if not shape.text.strip() or not shape.height or shape.height <= 0:
            return
        said = [self.said(line) for line in lines]
        font, bits = self.font(shape)
        data = font + _short(bits) + self.words(shape, max(map(len, lines)), lines)
        length = b"".join(line + b"\0" for line in said)
        data += struct.pack("<3H", max(map(len, lines)), len(lines), len(length)) + length
        self.add(raw.BLOCK if len(lines) > 1 else raw.TEXT, replace(shape.pen, dots=()), layer, group, data)

    def said(self, line):
        """A line of text as the file has it."""
        if not all(map(letters.has, letters.plain(line))):
            self.new.note("text-lost: MegaCAD doesn't have some of the letters")
        return letters.packed(line)

    def font(self, shape):
        """The name of a font as the file has it, and the bits of how it looks."""
        own = shape.font.lower()
        bits = raw.UNDERLINED * shape.underlined
        if own.endswith(".vft") and own in letters.KNOWN:
            name = own
        elif self.original.program == PROGRAM and shape.font:
            return shape.font.encode("cp852", "replace")[:31].ljust(
                32, b"\0"
            ) + NO_WINDOWS, bits | raw.BOLD * shape.bold
        else:
            if shape.bold:
                self.new.note("text-changed: A bold text became an ordinary one")
            name = letters.WITH_UMLAUTS if set(shape.text) & set(letters.UMLAUTS) else letters.FONT
        return name.encode().ljust(32, b"\0") + NO_FONT, bits | 1

    def words(self, shape, longest, lines, past=None):
        """The twelve numbers that say where a text is and how big."""
        own = shape.font.lower().endswith(".vft") or self.original.program != PROGRAM
        high, wide = shape.height * self.size, (shape.width or shape.height * 0.7) * self.size
        if not own:
            wide = self.widths.get((shape.text, shape.position), shape.height * 0.7) * self.size
        gap = wide * shape.letter_spacing + (wide * letters.GAP / letters.ACROSS if own else 0)
        if own and shape.length:
            wide = shape.length * self.size / (longest + (longest - 1) * (gap / wide))
            gap = gap / (shape.width or shape.height * 0.7) * wide / self.size
        long = longest * wide + (longest - 1) * gap if own else shape.length * self.size
        cos, sin = math.cos(shape.angle), math.sin(shape.angle)
        x, y = self.at([shape.position])
        x, y = x + letters.UNDER * high * sin, y - letters.UNDER * high * cos
        between = shape.line_spacing / 1.6 if len(lines) > 1 else 1
        up = 1.6 * high * between
        if past is not None:
            between = max(past * self.size, high / 1000)  # as 0 would be the usual
        return packed(
            *(math.pi / 2 - shape.slant, shape.angle, wide, high, gap, between, x, y),
            *(long * cos, long * sin, -up * sin, up * cos),
        )

    # Dimensions.

    def dimension(self, shape, layer, group):
        ours = shape.style
        text = ours.text
        said = self.said(text.text[:MOST_LETTERS]) + b"\0\0\0"
        font, bits = self.font(text)
        data = packed(*self.at(shape.places), *(value * self.size for value in ours.sizes), ours.value)
        data += font + _short(bits) + self.words(text, len(text.text), [text.text], ours.past)
        above, drawn, pointer = ours.switches
        ink = 0x10 | self.ink(text.pen.colour, layer)
        data += bytes((ink, above, ours.heads[0] | ours.heads[1] << 3, drawn, pointer, 0)) + _short(len(said)) + said
        self.add(ours.kind, replace(shape.pen, dots=()), layer, group, data)


NO_WINDOWS = b"\x00\x22"  # what comes after the name of a font of Windows


def _dimension(original, item, usual):
    """An object with a dimension that the program has, or None if it has to be lines."""
    shape = item.shapes[0]
    look = dimensions.look_of(item, usual)
    if not look or dimensions.has_another_size(original, item) or "\n" in look.text:
        return None
    measure, high = look.measure, look.height
    first, second = (point[:2] for point in measure.tips)
    arrow = max((long for kind, long in look.heads if kind in ("arrow", "open")), default=0) or high
    slash = max((long for kind, long in look.heads if kind == "slash"), default=0) or 0.6 * high
    across = max((long for kind, long in look.heads if kind in ("dot", "circle")), default=0) or 0.6 * high
    heads = tuple(HEADS[kind] for kind, _ in look.heads)
    wide = look.length / letters.length(len(look.text)) if look.text else high * 0.7
    cos, sin = math.cos(look.angle), math.sin(look.angle)
    x, y = look.middle[:2]
    x, y = x - look.length / 2 * cos + high / 2 * sin, y - look.length / 2 * sin - high / 2 * cos
    # A line that's wide becomes an area, and the ones of a dimension can't.
    thin = replace(shape.pen, width=0)
    ink = replace(thin, colour=look.colour)
    text = Text((x, y), look.text, look.font, high, wide, look.angle, length=look.length, pen=ink)
    pointer, arrow_line, value = 0, 5 * high, measure.value
    if measure.type in (dimensions.RADIUS, dimensions.DIAMETER):
        kind, points, pointer, arrow_line = _across(measure, look)
        if kind == raw.RADIUS:
            heads = heads[1], heads[1]
    elif look.straight:
        points = [*(measure.points[code][:2] for code in (13, 14)), first, second]
        flat, upright = abs(first[1] - second[1]), abs(first[0] - second[0])
        near = 1e-6 * math.dist(first, second)
        kind = raw.ACROSS if flat <= near else raw.UP if upright <= near else raw.ALONG
    else:
        centre, start, end = measure.arc
        value = math.degrees(end - start)
        points, kind = [*_sides(measure, centre, first, second), first, centre], raw.ANGLE
    on_line = bool(pointer) or _from_line(measure, look, points) < high * 0.6
    drawn = figures.INSIDE | BOTH_FEET
    if look.straight and not any(look.extensions):
        drawn |= figures.NO_FEET
    if kind == raw.RADIUS:
        drawn = drawn & ~figures.INSIDE | POINTS_OUT if pointer else drawn | POINTS_OUT
    said = look.text.replace("°", "").strip()
    if not figures.says(said, value):
        drawn |= TYPED
    past = look.past if look.straight else figures.PAST * high
    sizes = arrow, arrow * look.thin, slash, across / 2, arrow_line
    style = Ours(kind, heads, sizes, (IN_GAP if on_line else ABOVE, drawn, pointer), past, value, text)
    made = Dimension(shape.kind, named((), points), text=look.text, pen=thin, style=style, layer=shape.layer)
    return replace(item, shapes=[made], drawn=None, worked_out=False)


def _across(measure, look):
    """The kind, the points and the pointer of a radius or a diameter."""
    far, edge = (point[:2] for point in measure.tips)
    long = math.dist(far, edge)
    cos, sin = (edge[0] - far[0]) / long, (edge[1] - far[1]) / long
    x, y = look.middle[0] - edge[0], look.middle[1] - edge[1]
    along, off = x * cos + y * sin, abs(y * cos - x * sin)
    half = look.length / 2 + look.height / 2
    if along < 0 and off < 2 * look.height:
        if measure.type == dimensions.DIAMETER:
            return raw.DIAMETER, [far, edge, far, edge], 0, 5 * look.height
        return raw.RADIUS, [far, edge, far, edge], 0, long
    # A line from the edge to the nearer end of the text, which is in line with its last part.
    side = -1 if x > 0 else 1
    turn = math.cos(look.angle), math.sin(look.angle)
    near, end = (
        (look.middle[0] + way * half * turn[0], look.middle[1] + way * half * turn[1]) for way in (side, -side)
    )
    return raw.RADIUS, [far, edge, near, end], TO_TEXT, 5 * look.height


def _sides(measure, centre, *tips):
    """What an angle is between: for each side a point that was measured, or the end of the arc if that isn't on it."""
    points = [point[:2] for code, point in measure.points.items() if code in (13, 14, 15, 10)]
    for tip in tips:
        way, far = math.atan2(tip[1] - centre[1], tip[0] - centre[0]), math.dist(centre, tip)
        on = [
            point
            for point in points
            if math.dist(centre, point) > far * 1e-6
            and abs(math.remainder(math.atan2(point[1] - centre[1], point[0] - centre[0]) - way, math.tau)) < 1e-6
        ]
        yield max(on, key=lambda point: math.dist(centre, point), default=tip)


def _from_line(measure, look, points):
    """How far the middle of the text is from the line of a dimension."""
    x, y = look.middle[:2]
    if look.straight or len(points) == 4 and measure.type in (dimensions.RADIUS, dimensions.DIAMETER):
        (ax, ay), (bx, by) = measure.tips[0][:2], measure.tips[1][:2]
        return abs((bx - ax) * (y - ay) - (by - ay) * (x - ax)) / math.hypot(bx - ax, by - ay)
    centre = measure.arc[0]
    return abs(math.dist(centre, (x, y)) - math.dist(centre, measure.tips[0][:2]))


def _bulges(edge):
    """The points of an edge, each with how high the arc is that goes to it. That's above 0 if it goes clockwise."""
    if isinstance(edge, list):
        points = [(0, tuple(point[:2])) for point in edge]
        return [one for one, last in zip(points, [None, *points], strict=False) if one != last]
    parts = edge.parts if isinstance(edge, Outline) else [edge]
    found = []
    for part in parts:
        if isinstance(part, Arc):
            turn = part.end - part.start
            steps = 2 if abs(turn) > math.pi * 1.5 else 1
            high = part.radius * (1 - math.cos(turn / steps / 2)) * (-1 if turn > 0 else 1)
            angles = [part.start + turn * step / steps for step in range(steps + 1)]
            points = [_on(part, angle) for angle in angles]
            found += [(0, points[0]), *((high, point) for point in points[1:])]
        else:
            found += [(0, tuple(point[:2])) for point in part.points]
    near = 1e-7 * max((math.dist(a[1], b[1]) for a, b in itertools.pairwise(found)), default=0)
    joined = found[:1]
    for high, point in found[1:]:
        if high or math.dist(point, joined[-1][1]) > near:
            joined.append((high, point))
    return joined


def _on(arc, angle):
    return arc.centre[0] + arc.radius * math.cos(angle), arc.centre[1] + arc.radius * math.sin(angle)


def _closed(edge):
    """An edge that ends where it starts."""
    if isinstance(edge, list) and edge and edge[0] != edge[-1]:
        return [*edge, edge[0]]
    return edge


def _batches(things, most):
    return [things[start : start + most] for start in range(0, len(things), most)]


def _placed(item):
    """A record as a part of a symbol."""
    return Item(_short(item.code | raw.PLACED) + item.data[2:], raw.NEWEST)


def _short(value):
    return struct.pack("<H", value)


def _bits(shown):
    return bytes(sum(on << place for place, on in enumerate(shown[at : at + 8])) for at in range(0, len(shown), 8))


def _names(names):
    """A list of names, each after its number."""
    data = b"".join(
        bytes((number,)) + name.encode("cp852", "replace").replace(b"\0", b" ") + b"\0"
        for number, name in sorted(names.items())
    )
    return _short(len(data)) + data


def _head(unit):
    """What an empty drawing starts with, without its names."""
    head = bytearray(raw.NAMES)
    head[:12] = raw.MAGIC + b"%d\0" % raw.NEWEST + _short(raw.SETTINGS)
    for place, value in tables.HEAD:
        head[place : place + len(value)] = value
    head[raw.UNIT] = unit
    head[raw.LAYERS_SHOWN : raw.NAMES] = b"\xff" * (raw.NAMES - raw.LAYERS_SHOWN)
    return bytes(head)
