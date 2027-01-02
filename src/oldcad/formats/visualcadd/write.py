"""Turns a general drawing into a Visual CADD file."""

import itertools
import math
import struct
from collections import Counter
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.visualcadd import dimensions, tables
from oldcad.formats.visualcadd import document as raw
from oldcad.formats.visualcadd.convert import (
    CLOSED,
    INCH,
    INSERT,
    LETTERS,
    LOOK,
    MEASURES,
    PATTERN,
    around,
    convert,
    in_turn,
    string,
)
from oldcad.formats.visualcadd.document import Document, Entity, Layer, LineType, Pattern, Property, Strokes, Symbol
from oldcad.model.shapes import (
    Arc,
    Area,
    Bezier,
    Colour,
    Dimension,
    Ellipse,
    Line,
    Marker,
    Outline,
    Reference,
    Text,
)
from oldcad.shared import curves, extent, hatching, native, ruling
from oldcad.shared.simplify import Limits, at_real_size, simplify

VERSION = b"2.0.4\0Visual CADD Drawing V \0\0\0\0"
SOLID = 17  # a property that every filled area has
ON_PAPER = 3  # the kind of a line type whose dashes are
LAYERS = 1024
MASK = LAYERS // 8  # bytes
MOST_POINTS = 4000  # in a line, as one entity only has 64 KB
MOST_LETTERS = 2000
MOST_WEIGHT = 15
WORDS = {raw.HATCH: 2, raw.CURVE: 2, raw.CONTOUR: 2}  # which are 1 for the others
ALIGNS = {"left": b"L", "centre": b"C", "right": b"R"}
SPACING = 0.2  # between the letters of a new text, in heights
UNIT_SETTINGS = bytes.fromhex("01000100000000000410000009000000000006000100")  # with four decimals, or sixteenths
CLOSE = 1e-6  # how nearly the same two lengths are, compared with either
# Where the parts of a new file are said to be, before it's put together.
_PLACES = (0x50, 0x70, 0x70, 900, 900, 910, 1000, 1100, 910, 850, 910, 910, 850, 874, 874, 918, 918, 920, 920, 1000)
TAIL = struct.pack("<16x2I126x", 0xFFFFFFFF, 1)  # which has the number for the next entity
NEXT = 20  # where that is


def _keeps(shape):
    """Whether a curve can stay as it is, or a dimension that's one of the program's."""
    if isinstance(shape, Dimension):
        return isinstance(shape.style, dimensions.Ours)
    if isinstance(shape, Outline):
        return all(isinstance(part, Line) or _keeps(part) for part in shape.parts)
    if isinstance(shape, Bezier):
        return shape.degree == 3 and 4 <= len(shape.places) <= MOST_POINTS and len(shape.places) % 3 == 1
    return isinstance(shape, (Arc, Ellipse))


LIMITS = Limits(
    program="Visual CADD",
    unit="in",
    shapes=(Arc, Area, Ellipse, Line, Marker, Reference, Text),
    weights=tuple(range(1, MOST_WEIGHT + 1)),
    palette=tables.PALETTE,
    paper=tables.BLACK,
    layers=LAYERS,
    first_layer=0,
    layer_name=31,
    text=MOST_LETTERS,
    letters="cp1252",
    length_of=lambda text: tables.width(text, tables.USUAL_FONT) / tables.LETTER,
    line_spacing=True,
    points=MOST_POINTS,
    slants=True,
    wide_lines=True,
    several=True,
    dashes=raw.MOST_LENGTHS,
    real_dashes=True,
    holes=True,
    keeps=_keeps,
    keeps_fill=ruling.is_ruled,
    rules=True,
    furthest=raw.FURTHEST / 100,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was. A symbol
    file stays one, and anything else becomes a drawing.
    """
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    original = native.given_back(original, Document)
    if before and before == original:
        return source.to_bytes(), []
    if source and (source.problem or before.unit != original.unit or not source.header and source.version != VERSION):
        source = before = None
    limits = LIMITS
    if source and source.header:
        # It doesn't have any tables, so it can only use what every drawing has.
        kinds = tuple(kind for kind in limits.shapes if kind is not Reference)
        limits = replace(limits, shapes=kinds, dashes=0, rules=False, keeps_fill=None)
    same = _unchanged(before, original) if source else []
    unit = original.unit if original.unit in tables.INCHES else "in"
    real = at_real_size(original)
    plain = dimensions.remade(real, same, extent.millimetre(real))
    new = simplify(plain, replace(limits, unit=unit), same=same)
    return _Writer(new, source, same).run(), new.notes


def _unchanged(before, original):
    """The numbers of the objects and symbols that are as they were in the file."""
    were = {item.id: item for item in (*before.objects, *before.symbols)}
    known = {item.id for item in original.symbols}
    same = {item.id for item in (*original.objects, *original.symbols) if were.get(item.id) == item}
    return [
        item.id
        for item in (*original.objects, *original.symbols)
        if item.id in same
        and all(
            shape.target in known or shape.target is None
            for part in (item, *item.children)
            for shape in part.shapes
            if isinstance(shape, Reference)
        )
    ]


class _Writer:
    def __init__(self, new, source, same):
        self.new = new
        self.source = source
        self.same = set(same)
        self.size = tables.INCHES[new.unit]
        self.millimetre = extent.millimetre(new)
        if source:
            self.document = replace(
                source,
                settings=[replace(found) for found in source.settings],
                symbols=[],
                layers=[replace(layer, used=0) for layer in source.layers],
                line_types=list(source.line_types),
                patterns=list(source.patterns),
                entities=[],
            )
        else:
            solid = LineType(b"SOLID".ljust(raw.NAME, b"\0"), 0, ON_PAPER, 0, bytes(8 * raw.MOST_LENGTHS))
            tables_after = bytes(4) + TAIL
            self.document = Document(_PLACES, VERSION, line_types=[solid], rest=tables_after)
            self.document.layers = [Layer() for _ in range(LAYERS)]
        self.names = {}  # of the symbols, by their numbers
        self.layer = 0
        self.symbol_colour = Colour(0, tables.WHITE)
        numbers = [_look(entity)[1] for entity in _entities(source)] if source else []
        self.number = max(numbers, default=0)

    def run(self):
        new, document = self.new, self.document
        kept = set()
        for symbol in new.symbols:
            old = string(symbol.source.name) if symbol.id in self.same else ""
            # Two that came from the same one are still the same one.
            others = (string(other.source.name) for other in new.symbols if other.id in self.names)
            if old and (id(symbol.source) in kept or old.lower() not in map(str.lower, others)):
                kept.add(id(symbol.source))
                self.names[symbol.id] = old
        for symbol in new.symbols:
            if symbol.id not in self.names:
                self.names[symbol.id] = self.name(symbol.name)
        order = self.inner_first()
        self.copies(order)
        # Where each symbol is in the file, which its copies say too.
        names = dict.fromkeys(self.names[symbol.id].encode("cp1252", "replace") for symbol in order)
        self.places = {name: place for place, name in enumerate(names)}
        made = {self.names[symbol.id]: self.symbol(symbol) for symbol in order}
        document.symbols = list(made.values())
        entities = [entity for item in new.objects for entity in self.entities(item)]
        if self.source and self.source.header:
            document.symbols = [replace(self.source.symbols[0], entities=entities)]
            return document.to_bytes()
        document.entities = entities
        self.layers()
        self.settings()
        rest = bytearray(document.rest)
        if len(rest) >= len(TAIL):
            struct.pack_into("<I", rest, len(rest) - len(TAIL) + NEXT, self.number + 1)
        document.rest = bytes(rest)
        return document.to_bytes()

    def name(self, name):
        """A name for a symbol that no other has."""
        most = raw.NAME - 1
        plain = name.encode("cp1252", "replace").decode("cp1252").replace("\0", "")[:most].strip() or "SYMBOL"
        found = plain
        others = {other.lower() for other in self.names.values()}
        for number in itertools.count(2):
            if found.lower() not in others:
                return found
            found = f"{plain[: most - len(str(number))]}{number}"

    def copies(self, order):
        """Which symbols are all in the colour of each copy, and a colour for the parts of others that would be."""
        self.recoloured = set()
        for symbol in order:
            ways = set()
            for item in _tree(symbol.children):
                for shape in item.shapes:
                    ways.add(_colour(shape).by == "symbol")
                    if isinstance(shape, Reference) and shape.target in self.names:
                        ways.add(shape.target in self.recoloured)
            if ways == {True}:
                self.recoloured.add(symbol.id)
        self.colours = {}
        for symbol in (None, *reversed(order)):
            inside = self.new.objects if symbol is None else symbol.children
            for item in _tree(inside):
                for shape in item.shapes:
                    if not isinstance(shape, Reference):
                        continue
                    colour = shape.colour
                    whole = shape.target in self.recoloured
                    if whole and (symbol is None or symbol.id in self.recoloured and symbol.id not in self.colours):
                        # Each copy says it. That only works for the ones that aren't inside others.
                        continue
                    if colour.by == "symbol" and symbol:
                        colour = next(iter(self.colours.get(symbol.id, [])), Colour(0, tables.WHITE))
                    elif colour.by and item.layer in self.new.layers:
                        colour = self.new.layers[item.layer].colour
                    self.colours.setdefault(shape.target, []).append(colour)
        for symbol in order:
            shapes = [shape for item in _tree(symbol.children) for shape in item.shapes]
            fixed = any(_colour(shape).by == "symbol" for shape in shapes)
            if fixed and len({colour.number for colour in self.colours.get(symbol.id, [])}) > 1:
                self.new.note("colour-changed: Every copy of a symbol has the colour of the first one")

    def inner_first(self):
        """The symbols, with the ones that are inside others before them."""
        known = {symbol.id: symbol for symbol in self.new.symbols}
        done, order = set(), []
        left = [(symbol, False) for symbol in reversed(self.new.symbols)]
        while left:
            symbol, ready = left.pop()
            if ready:
                order.append(symbol)
            elif symbol.id not in done:
                done.add(symbol.id)
                left.append((symbol, True))
                shapes = (shape for item in _tree(symbol.children) for shape in item.shapes)
                inside = {shape.target for shape in shapes if isinstance(shape, Reference)}
                left += [(known[number], False) for number in sorted(inside & set(known))]
        return order

    def symbol(self, symbol):
        if symbol.id in self.same:
            return symbol.source
        self.symbol_colour = next(iter(self.colours.get(symbol.id, [])), Colour(0, tables.WHITE))
        entities = [entity for item in symbol.children for entity in self.entities(item)]
        return Symbol(self.names[symbol.id].encode("cp1252", "replace").ljust(raw.NAME, b"\0"), entities)

    def layers(self):
        layers = self.document.layers
        used = Counter(_look(entity)[0] for entity in _entities(self.document))
        for number, layer in enumerate(layers):
            layer.used = int(number in used)
            shown = self.new.layers.get(number)
            if shown:
                name = shown.name.encode("cp1252", "replace")
                if name.isdigit() and name != layer.name:
                    self.new.note("layer-lost: Visual CADD doesn't keep the name of a layer if it's only a number")
                layer.name, layer.shown = name, int(shown.visible)

    def settings(self):
        """The unit, what to show and the layers that are hidden, and the rest of them if the file had any."""
        document = self.document
        if not self.source:
            way = tables.MEASURES.index(self.new.unit) if self.new.unit != "ft" else 2
            units = bytearray(UNIT_SETTINGS)
            struct.pack_into("<H", units, 10, way)
            view = struct.pack("<2H4h4dH", 1, 42 + MASK, 0, 0, 1200, 800, *self.view(), 1)
            document.settings = [
                Property(MEASURES, 3, bytes(units)),
                Property(raw.VIEW, 1, struct.pack("<2H", 1, 128), view + bytes(MASK)),
            ]
        found = document.setting(raw.VIEW)
        if found and len(found.extra) >= MASK:
            mask = bytearray(b"\xff" * MASK)
            for number, layer in enumerate(document.layers[:LAYERS]):
                if not layer.shown:
                    mask[number // 8] &= ~(128 >> number % 8)
            start = len(found.extra) - MASK
            found.extra = found.extra[:start] + bytes(mask)

    def view(self):
        """A box around everything, in inches."""
        points = [point for entity in self.document.entities for point in _corners(entity)]
        if not points:
            return 0, 0, 12, 8
        xs, ys = zip(*points, strict=True)
        margin = max(max(xs) - min(xs), max(ys) - min(ys), 1e-3) / 20
        return min(xs) - margin, min(ys) - margin, max(xs) + margin, max(ys) + margin

    def entities(self, item):
        """The entities for an object that's been cut down to the shapes that there are."""
        if item.id in self.same:
            return [item.source]
        found = []
        for shape in item.shapes:
            layer = item.layer if shape.layer is None else shape.layer
            self.layer = layer if layer is not None else min(self.new.layers, default=0)
            found += self.shape(shape)
        for child in item.children:
            found += self.entities(child)
        return found

    def shape(self, shape):
        if isinstance(shape, Text):
            return self.text(shape)
        if isinstance(shape, Reference):
            return self.insert(shape)
        if isinstance(shape, Dimension):
            look = self.look(shape.pen.colour)
            kind, points, found = dimensions.entity(shape, self.size, look[0])
            return [self.entity(kind, points, look, *found)]
        if isinstance(shape, Marker):
            if shape.kind != "point":
                self.new.note("marker-lost: A mark for the screen was left out")
                return []
            return [self.entity(raw.POINT, [point], self.look(Colour(0, tables.WHITE))) for point in shape.places]
        if isinstance(shape, Area) and shape.fill.rules:
            return self.hatches(shape)
        if isinstance(shape, Area):
            look = self.look(shape.fill.colour)
            edges = self.loops(shape.boundaries, look)
            found = [self.filled(raw.FILL, edges, look, Property(SOLID, 1, struct.pack("<3Hx", 1, 1, look[0])))]
            pen = shape.pen
            if pen and (self.colour(pen.colour) != look[0] or pen.weight > 1 or any(pen.dashes)):
                look = self.pen(pen)
                found += [side for edge in shape.boundaries for side in self.sides(edge, look, closed=not shape.open)]
            return found
        return self.sides(shape, self.pen(shape.pen))

    def sides(self, shape, look, closed=None):
        """The lines and curves in a shape, or in one edge of an area."""
        if isinstance(shape, list):
            return self.line(shape, look, closed is not False)
        if isinstance(shape, Line):
            return self.line(shape.places, look, shape.closed)
        if isinstance(shape, Outline):
            found = [side for part in shape.parts for side in self.sides(part, look)]
            first, last = (curves.flatten(shape.parts[place], math.inf)[place] for place in (0, -1))
            if shape.closed and math.dist(first, last) > CLOSE * (1 + math.hypot(*first)):
                found += self.line([last, first], look, False)
            return found
        if isinstance(shape, Bezier):
            kind = raw.BEZIER if len(shape.places) == 4 else raw.CURVE
            return [self.entity(kind, shape.places, look, *[_closed(False)] * (kind == raw.CURVE))]
        return self.arc(shape, look)

    def line(self, points, look, closed):
        points = [point[:2] for point in points]
        if len(points) == 2:
            return [self.entity(raw.LINE, points, look)]
        return [self.entity(raw.CONTOUR, points, look, _closed(closed))] if points else []

    def arc(self, shape, look):
        radii = shape.radii if isinstance(shape, Ellipse) else (shape.radius, shape.radius)
        tilt = shape.angle if isinstance(shape, Ellipse) else 0
        turn = shape.end - shape.start
        if not all(radii) or not turn:
            return []
        cos, sin = math.cos(tilt), math.sin(tilt)

        def at(angle):
            x, y = radii[0] * math.cos(angle), radii[1] * math.sin(angle)
            return shape.centre[0] + x * cos - y * sin, shape.centre[1] + x * sin + y * cos

        whole = abs(turn) >= math.tau - 1e-9
        points = [] if whole else [at(shape.start + turn * part) for part in (0, 0.5, 1)]
        if isinstance(shape, Arc):
            if whole:
                return [self.entity(raw.CIRCLE, [shape.centre[:2], at(shape.start)], look)]
            return [self.entity(raw.ARC, points, look)]
        axes = [at(angle) for angle in (math.pi, 0, math.pi / 2, -math.pi / 2)]
        return [self.entity(raw.ELLIPSE if whole else raw.ELLIPTIC, axes + points, look)]

    def loops(self, edges, look):
        return [loop for loop in (self.sides(edge, look, closed=True) for edge in edges) if loop]

    def filled(self, kind, loops, look, pattern):
        entity = self.entity(kind, [], look, pattern)
        entity.loops = loops
        return entity

    def hatches(self, shape):
        """Hatches with patterns of their own in the file. The program always draws a line around each of them."""
        found, lots = [], {}
        fill, (corners, middle) = shape.fill, around(shape.boundaries)
        if fill.back:
            found += self.shape(replace(shape, fill=replace(fill, colour=fill.back, back=None, rules=()), pen=None))
        for rule in fill.rules:
            if rule.spacing > 0:
                lots.setdefault(ruling.pen_of(rule, fill).colour, []).append(rule)
        if lots and not shape.pen:
            self.new.note("fill-changed: A hatch has a line around it, as it always does in Visual CADD")
        for colour, rules in lots.items():
            pattern = self.pattern([self.strokes(rule, corners, middle) for rule in rules])
            look = self.look(colour)
            data = pattern.name + struct.pack("<2d3Hx", 0, 1, 1, 1, look[0])
            found.append(self.filled(raw.HATCH, self.loops(shape.boundaries, look), look, Property(PATTERN, 1, data)))
        if shape.pen:
            look = self.pen(shape.pen)
            found += [side for edge in shape.boundaries for side in self.sides(edge, look, closed=not shape.open)]
        return found

    def strokes(self, rule, corners, middle):
        """One set of lines in a pattern, whose place is measured from the middle of the area."""
        pen, placed = rule.pen, rule.origin is not None or rule.dashes
        if pen and pen.dashes and not rule.dashes:
            size = self.millimetre if pen.on_paper and not rule.on_paper else 1
            rule = replace(rule, dashes=tuple(length * size for length in pen.dashes))
        family = hatching.family_of(ruling.at_real_size(rule, corners, self.millimetre))
        lengths = [length * self.size for length in family.dashes]
        if len(lengths) > raw.MOST_LENGTHS:
            self.new.note("fill-changed: The lines of a pattern have fewer dashes")
            lengths = lengths[: raw.MOST_LENGTHS]
        start = tuple((a - b) * self.size for a, b in zip(family.start, middle, strict=True)) if placed else (0, 0)
        step = tuple(value * self.size for value in family.step)
        packed = struct.pack(f"<{len(lengths)}d", *lengths).ljust(8 * raw.MOST_LENGTHS, b"\0")
        return Strokes(family.angle, start, step, len(lengths), packed)

    def pattern(self, strokes):
        found = next((known for known in self.document.patterns if known.strokes == strokes), None)
        if not found:
            names = {string(known.name) for known in self.document.patterns}
            name = next(name for name in map("HATCH{}".format, itertools.count(1)) if name not in names)
            found = Pattern(name.encode().ljust(raw.NAME, b"\0"), strokes)
            self.document.patterns.append(found)
        return found

    def entity(self, kind, points, look, *properties):
        self.number += 1
        colour, layer, style, weight, width = look
        common = struct.pack("<4HIfx", colour, layer, style, weight, self.number, width)
        points = [(x * self.size, y * self.size) for x, y, *_ in points]
        return Entity(kind, points, [Property(LOOK, 1, common), *properties], word=WORDS.get(kind, 1))

    def look(self, colour, style=0, weight=0, width=0):
        return self.colour(colour), self.layer, style, weight, width

    def pen(self, pen):
        weight = 0 if pen.weight <= 1 or pen.width else min(MOST_WEIGHT, round(pen.weight))
        return self.look(pen.colour, self.style(pen), weight, pen.width * self.size)

    def colour(self, colour):
        if colour.by == "symbol":
            colour = self.symbol_colour
        if colour.by:
            colour = self.new.layers[self.layer].colour if self.layer in self.new.layers else Colour()
        return colour.number if colour.number in range(len(tables.PALETTE)) else 0

    def style(self, pen):
        """The number of the line type with a pen's dashes, which is a new one if there isn't one yet."""
        if not any(pen.dashes):
            return 0
        size = 1 / INCH if pen.on_paper else self.size
        dashes = [length * size for length in pen.dashes]
        known = {
            style.number: (style.dashes, style.kind == raw.REAL_SIZE)
            for style in self.document.line_types
            if style.number
        }
        for number, (lengths, real) in (tables.STYLES | known).items():
            others = in_turn(lengths, 1, not real)
            if real == pen.on_paper or len(others) != len(dashes):
                continue
            if all(math.isclose(a, b, rel_tol=CLOSE) for a, b in zip(others, dashes, strict=True)):
                if number not in known and not self.document.header:
                    self.add_style(number, lengths, real)
                return number
        number = max([*tables.STYLES, *known]) + 1
        if number > 0xFFFF:
            raise FormatError("There are too many kinds of dashed line")
        lengths = [-length if place % 2 else length for place, length in enumerate(dashes)]
        self.add_style(number, lengths, not pen.on_paper)
        return number

    def add_style(self, number, lengths, real):
        packed = struct.pack(f"<{len(lengths)}d", *lengths).ljust(8 * raw.MOST_LENGTHS, b"\0")
        name = f"TYPE{number}".encode().ljust(raw.NAME, b"\0")
        kind = raw.REAL_SIZE if real else ON_PAPER
        self.document.line_types.append(LineType(name, number, kind, len(lengths), packed))

    def insert(self, shape):
        place = shape.place
        across, up = place.scale
        name = self.names.get(shape.target, shape.name).encode("cp1252", "replace")[: raw.NAME - 1]
        scale = across, -up if place.mirrored else up
        flags = self.places.get(name, 0), shape.target in self.recoloured, 1, 0, 0, 0, 0
        data = struct.pack("<33s3dH6B", name, place.angle, *scale, *flags)
        return [self.entity(raw.INSERT, [place.origin], self.look(shape.colour), Property(INSERT, 1, data))]

    def text(self, shape):
        height = shape.height * self.size
        if not shape.text.strip() or not height:
            return []
        lines = shape.text.split("\n")
        font = shape.font
        spacing = shape.letter_spacing * tables.LETTER
        if font.upper() not in tables.WIDTHS:
            self.new.note("text-changed: A text has another font")
            font, spacing = tables.USUAL_FONT, SPACING
        natural = max(tables.width(line, font, spacing, shape.proportional) for line in lines) * height
        length = shape.length * self.size
        wide = length / natural if length and natural else shape.width / (tables.LETTER * shape.height)
        look = self.look(shape.pen.colour)
        # It's as heavy as any, with the program's usual settings for what a drawing doesn't say.
        data = struct.pack(
            "<4B4dHBxc32s2B2H2d2BBxfB4x",
            *(0, 0, 0, 1),
            *(height, wide, shape.angle, shape.slant),
            *(400, 0, ALIGNS[shape.align], font.encode()),
            *(0x18, 0, *look[:2]),
            *(spacing, shape.line_spacing),
            *(int(shape.proportional), 0, 0),
            *(1, 0),
        )
        letters = "\r\n".join(lines).encode("cp1252", "replace")
        extra = struct.pack("<2H", 1, len(letters)) + letters
        return [self.entity(raw.TEXT, [shape.position], look, Property(LETTERS, 2, data, extra))]


def _closed(closed):
    return Property(CLOSED, 2, struct.pack("<H", closed))


def _colour(shape):
    look = shape if isinstance(shape, Reference) else getattr(shape, "fill", None) or getattr(shape, "pen", None)
    return look.colour if look else Colour()


def _look(entity):
    """The layer and the number of an entity."""
    found = entity.find(LOOK)
    return found.unpack("2xH4xI") if found else (0, 0)


def _entities(document):
    """Every entity in a file."""
    left = [*document.entities, *(entity for symbol in document.symbols for entity in symbol.entities)]
    while left:
        entity = left.pop()
        yield entity
        left += [side for loop in entity.loops for side in loop]


def _tree(objects):
    left = list(objects)
    while left:
        item = left.pop()
        yield item
        left += item.children


def _corners(entity):
    return [*entity.points, *(point for loop in entity.loops for side in loop for point in side.points)]
