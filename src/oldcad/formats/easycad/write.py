"""Turns a general drawing into an EasyCAD file."""

import itertools
import math
import struct
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.easycad import dimensions, tables
from oldcad.formats.easycad import document as raw
from oldcad.formats.easycad.convert import SCREENFUL, convert
from oldcad.formats.easycad.document import Document, Entity, Table
from oldcad.formats.fastcad import document as other
from oldcad.formats.fastcad import strokes
from oldcad.formats.fastcad import tables as letters
from oldcad.formats.fastcad.convert import ARROWED, INCH
from oldcad.formats.fastcad.write import CLOSE, HOLLOW, MERGE, STANDARD, Writer, keeps, parts_of, tree_of, unchanged
from oldcad.formats.fastcad.write import LIMITS as OTHERS
from oldcad.model.shapes import (
    BY_LAYER,
    Area,
    BSpline,
    Dimension,
    Fill,
    Line,
    Lines,
    Outline,
    Pen,
    Reference,
    Text,
)
from oldcad.model.solids import SOLIDS
from oldcad.shared import native, ruling
from oldcad.shared.extent import millimetre
from oldcad.shared.ruling import Hatch
from oldcad.shared.simplify import at_real_size, simplify

HEADER = b"ECWin 4.50 Drawing File: Unlabeled drawing.".ljust(65) + b"\r\n\x1a\x0e"
HEADER = HEADER.ljust(raw.START - 1, b"\0") + b"\xff"
MOST_POINTS = 1000  # in a line, as an object has to be shorter than 8192 bytes
MOST_GROUPS = 16000  # as their table has to be shorter than 65536 bytes
MOST_NUMBERS = 0xFFFF
ROOM = 256  # bytes, which the table of groups grows by
ON_SCREEN = "screen"  # what a pen is called for a while if its pattern stays the same on the screen
ARROW = 0, 0.18, 0.08
# The numbers of a font, after its character set.
FONTS = {
    "Arial": (0x22, 500, 95, 53, 197, 197, 214, 214, 468, 529, 468, 531),
    letters.COURIER: (0x31, 499, 132, 59, 265, 265, 265, 265, 291, 383, 330, 414),
}


def _keeps(shape):
    """Whether a shape can stay as it is."""
    if isinstance(shape, Pen):
        return shape.name in (HOLLOW, ON_SCREEN)
    if isinstance(shape, Dimension):
        return isinstance(shape.style, dimensions.Ours)
    if isinstance(shape, Outline):
        return all(map(_keeps, shape.parts))
    if isinstance(shape, (Line, BSpline)) and len(shape.places) >= MOST_POINTS:
        return False
    return keeps(shape)


def _keeps_fill(fill):
    plain = not (fill.pattern or fill.shade or ruling.is_ruled(fill))
    return plain and (bytes(fill.dots) in tables.FILLS if fill.dots else fill.cover == 1 and not fill.back)


def _cover(dots):
    return sum(byte.bit_count() for byte in dots) / 64


LIMITS = replace(
    OTHERS,
    program="EasyCAD",
    shapes=tuple(shape for shape in OTHERS.shapes if shape is not Hatch),
    fills=(Fill(), *(Fill(cover=_cover(dots), dots=tuple(dots)) for dots in tables.FILLS[1:])),
    palette=tables.PALETTE,
    weights=tuple(range(1, 100)),
    styles=tuple(dict.fromkeys(dashes for line in range(len(tables.LINES)) if (dashes := tables.in_turn(line)))),
    layer_name=raw.LAYER - 13,
    points=MOST_POINTS,
    dashes=0,
    real_dashes=False,
    spacing=False,
    symbol_colours=True,
    keeps=_keeps,
    keeps_fill=_keeps_fill,
)


def _paper(original):
    return min(tables.PALETTE, key=lambda colour: math.dist(colour, original.paper))


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was.
    """
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source, tolerant=True) if source else None
    original = native.given_back(original, Document)
    if before and before == original:
        return source.to_bytes(), []
    solid = any(isinstance(shape, SOLIDS) for item in original.everything() for shape in item.shapes)
    if source and (source.problem or before.unit != original.unit or solid or not source.is_whole):
        source = before = None
    same = unchanged(before, original) if source else set()
    sources = {item.id: item.source for item in original.everything()} if source else {}
    marked = replace(
        original,
        objects=[_marked(item, same, sources) for item in original.objects],
        symbols=[_marked(item, same, sources) for item in original.symbols],
        groups=[],
    )
    # If it can't have the same paper, what's drawn still has to show on the nearest one.
    paper = None if tuple(original.paper) in tables.PALETTE else _paper(original)
    real = at_real_size(_coloured(marked, same))
    plain = dimensions.remade(real, same, millimetre(real))
    new = simplify(plain, replace(LIMITS, paper=paper), same=same)
    if paper:
        new.note("colour-changed: The paper has the nearest colour there is")
    left = {item.id for item in new.objects}
    groups = [[number for number in group.members if number in left] for group in original.groups]
    old = [[number for number in group.members if number in left] for group in before.groups] if before else []
    try:
        return _Writer(new, source, same, sources, groups, groups == old).run(), new.notes
    except (OverflowError, struct.error) as error:
        raise FormatError("There's a number that's too big for the file") from error


def _marked(item, same, sources):
    """An object without what the program will draw itself, and with names for the pens that mustn't become others."""
    if item.id in same:
        return item
    was, shapes = sources.get(item.id), item.shapes
    if isinstance(was, Entity) and was.kind == raw.TEXT:
        shapes = [shape for shape in shapes if not isinstance(shape, Lines)] or shapes
    elif isinstance(was, Entity) and was.kind in ARROWED and was.flags & (other.AT_START | other.AT_END):
        shapes = shapes[:1]  # which is what the arrowheads are on
    children = [_marked(child, same, sources) for child in item.children]
    return replace(item, shapes=[_named(shape) for shape in shapes], children=children)


def _named(shape):
    pen = getattr(shape, "pen", None)
    if not pen or isinstance(shape, Text):
        return shape
    if pen.width and not pen.filled:
        return replace(shape, pen=replace(pen, filled=True, name=HOLLOW))
    if pen.on_paper and not pen.width and math.isclose(sum(pen.dashes), SCREENFUL * INCH, rel_tol=0.01):
        return replace(shape, pen=replace(pen, name=ON_SCREEN))
    return shape


def _coloured(original, same):
    """The same with another symbol for each colour that one is used in, as a copy can't have its own."""
    known = {symbol.id: symbol for symbol in original.symbols}
    needy = {number for number, symbol in known.items() if any(map(_has_own, tree_of(symbol.children)))}
    if not needy:
        return original
    numbers = itertools.count(max((item.id for item in original.everything()), default=0) + 1)
    made, order = {}, []

    def variant(number, colour):
        if (number, colour) not in made:
            made[number, colour] = next(numbers)
            children = [paint(child, colour) for child in known[number].children]
            order.append(replace(known[number], id=made[number, colour], children=children))
        return made[number, colour]

    def paint(item, colour, layer=None):
        """An object in a symbol, or one that isn't in any if there's no colour."""
        if item.id in same:
            return item
        layer = item.layer if item.layer is not None else layer
        shapes = [tint(shape, colour, layer if shape.layer is None else shape.layer) for shape in item.shapes]
        drawn = item.drawn and [
            tint(shape, colour, layer if shape.layer is None else shape.layer) for shape in item.drawn
        ]
        children = [paint(child, colour, layer) for child in item.children]
        return replace(item, id=next(numbers) if colour else item.id, shapes=shapes, drawn=drawn, children=children)

    def tint(shape, colour, layer):
        if isinstance(shape, Reference):
            own = _own(shape.colour, colour)
            if shape.target not in needy:
                return replace(shape, colour=own)
            on = original.layers.get(layer)
            own = on.colour if own.by and on else own
            return replace(shape, colour=own, target=variant(shape.target, own))
        looks = {}
        for name in ("pen", "fill"):
            if look := getattr(shape, name, None):
                back = {"back": _own(look.back, colour)} if name == "fill" and look.back else {}
                looks[name] = replace(look, colour=_own(look.colour, colour), **back)
        return replace(shape, **looks) if looks else shape

    symbols = [replace(symbol, children=[paint(child, None) for child in symbol.children])
               for number, symbol in known.items() if number not in needy]  # fmt: skip
    objects = [paint(item, None) for item in original.objects]
    used = {number for number, _ in made}
    for number in needy - used:
        variant(number, BY_LAYER)
    return replace(original, objects=objects, symbols=symbols + order)


def _has_own(item):
    """Whether something in a symbol has the colour of the copy."""
    looks = []
    for shape in item.shapes + (item.drawn or []):
        looks += (
            [shape] if isinstance(shape, Reference) else [getattr(shape, "pen", None), getattr(shape, "fill", None)]
        )
    return any(look and look.colour.by == "symbol" for look in looks)


def _own(colour, copy):
    return copy if copy and colour.by == "symbol" else colour


class _Writer(Writer):
    kept = Entity

    def __init__(self, new, source, same, sources, groups, same_groups):
        self.new = new
        self.source = source
        self.same = same
        self.sources = sources  # what each object was in the file that it came from
        self.tables = {block.kind: block.data for block in source.blocks if isinstance(block, Table)} if source else {}
        self.styles = {style.number: style for style in source.styles} if source else {}
        self.fonts = dict(source.fonts) if source else {}
        self.measures = list(source.dimension_styles) if source else []
        self.added = {raw.STYLES: [], raw.FONTS: [], raw.DIMENSION_STYLES: []}
        self.known = {}  # styles by how they look
        for number, style in self.styles.items():
            self.known.setdefault(_look_of(style), number)
        self.add_style("Solid Line", raw.OUTLINED)
        self.add_style("Solid Fill", raw.OUTLINED | raw.FILLED)
        self.parents = dict(source.groups) if source else {}  # the group that each group is in
        self.groups, self.same_groups = groups, same_groups
        self.boxes = {}  # around each symbol
        self.names = {}
        self.layer = STANDARD

    def run(self):
        new = self.new
        self.layer_numbers()
        self.inch()
        taken = set()
        for symbol in sorted(new.symbols, key=lambda symbol: symbol.id not in self.same):
            self.names[symbol.id] = self.name(symbol.name, taken)
        symbols = [self.symbol(symbol) for symbol in self.inner_first()]
        entities = {item.id: self.entities(item) for item in new.objects}
        if not self.same_groups:
            self.regroup(entities)
        for number, found in entities.items() if self.same_groups else ():
            was = self.sources.get(number)
            if number not in self.same and isinstance(was, Entity) and was.group:
                _put(found, was.group, self.parents)
        box = other.corners([corner for item in new.objects for corner in self.reach(item)])
        self.check(box)
        blocks = [*self.finish(box), *symbols, *itertools.chain(*entities.values())]
        header, end = (self.source.header, self.source.end) if self.source else (HEADER, b"\0\0")
        return Document(header, blocks, end).to_bytes()

    def name(self, name, taken):
        """The program only has capitals in the names of symbols."""
        return super().name(name.upper(), taken)

    def layer_numbers(self):
        super().layer_numbers()
        known = {layer.number for layer in self.source.layers} if self.source else {MERGE, STANDARD}
        free = (number for number in itertools.count(max(known, default=STANDARD) + 1))
        for number, at in self.layers.items():
            if at not in known:
                self.layers[number] = next(free)

    def symbol(self, symbol):
        points = [point for child in symbol.children for point in self.reach(child)]
        self.boxes[symbol.id] = other.corners(points) or (0, 0, 0, 0)
        if symbol.id in self.same:
            return symbol.source
        items = [entity for child in symbol.children for entity in self.entities(child, inside=True)]
        self.layer = STANDARD
        look = self.look(self.new_ink())
        body = struct.pack("<12f", 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0) + bytes([raw.DEFINITION])
        entity = self.entity(raw.SYMBOL, body + self.names[symbol.id].encode("cp1252") + b"\0", look, items=items)
        entity.end = struct.pack("<HB", 3 + len(entity.head), raw.END) + entity.head
        return entity

    def copy(self, shape):
        place, name = shape.place, self.names.get(shape.target, shape.name.upper())
        origin = (*place.origin, 0)[:3]
        rows = [value for axis in range(3) for value in (place.x[axis], place.y[axis], place.z[axis], origin[axis])]
        body = struct.pack("<12fB", *rows, 2) + name.encode("cp1252", "replace") + b"\0"
        return [self.entity(raw.SYMBOL, body, self.look(shape.colour))]

    def untouched(self, item):
        return item.source

    def group(self, items):
        """The same objects, which now say that they're in a group together."""
        number = self.new_group()
        if number:
            _put(items, number, self.parents)
        return items

    def new_group(self):
        number = max(self.parents, default=0) + 1
        if number > MOST_GROUPS:
            self.new.note(f"group-changed: {LIMITS.program} only has {MOST_GROUPS} groups, so some came apart")
            return 0
        self.parents[number] = 0
        return number

    def regroup(self, entities):
        """Put objects in the groups that the drawing has. The biggest are first, as others can be in those."""
        for number, found in entities.items():
            if number in self.same:
                entities[number] = [_in_group(entity, 0) for entity in found]
        inner = {}  # the last group that each object was put in
        for members in sorted(self.groups, key=len, reverse=True):
            outer = {inner.get(member, 0) for member in members}
            if not members:
                continue
            if len(outer) > 1:
                self.new.note("group-lost: Some groups share only part of what's in them, so one was left out")
                continue
            if number := self.new_group():
                self.parents[number] = outer.pop()
                inner |= dict.fromkeys(members, number)
        for number, group in inner.items():
            _put(entities[number], group, self.parents)

    def dimension(self, shape):
        """One of the program's own, which needs a style that looks like it."""
        font, _ = self.font(shape.style.font, shape.style.proportional)
        wanted = dimensions.style_of(shape, font)
        number = next((known.number for known in self.measures if replace(known, number=0) == wanted), None)
        if number is None:
            number = max((known.number for known in self.measures), default=-1) + 1
            if (len(self.measures) + 1) * raw.DIMENSION_STYLE + 8 > MOST_NUMBERS:
                raise FormatError("There are too many kinds of dimension")
            self.measures.append(replace(wanted, number=number))
            self.added[raw.DIMENSION_STYLES].append(dimensions.packed(self.measures[-1]))
        kind, body = dimensions.entity(shape, number)
        return [self.entity(kind, body, self.pen(shape.pen))]

    def strokes(self, shape, was=None):
        parts, pen = parts_of(shape), shape.pen
        was = was if was and len(parts) == 1 else None
        flags = was.flags & (other.AT_START | other.AT_END) if was else 0
        look, found = self.pen(pen, was=was, flags=flags), []
        for part in parts:
            if not pen.width:
                kind, body = self.stroke(part)
                if flags and kind == raw.LINE:
                    kind, body = self.path(other.STRAIGHT, part.points, False)  # as only that can have arrows
                found.append(self.entity(kind, body, look))
                continue
            if not isinstance(part, Line):
                self.new.note("width-changed: A wide curve became short lines")
            closed = strokes.is_closed(part)
            points = [point[:2] for point in strokes.flat([part])[0]]
            points = points[:-1] if closed and points[0] == points[-1] else points
            for start in range(0, max(1, len(points) - 1), MOST_POINTS - 1):
                piece = points[start : start + MOST_POINTS]
                whole = closed and len(piece) == len(points)
                if closed and not whole and start + MOST_POINTS > len(points):
                    piece.append(points[0])
                body = struct.pack("<fHBB", pen.width, len(piece), other.CLOSED if whole else 0, 0)
                found.append(self.entity(raw.WIDE, body + self.pack(*piece), look))
        return found

    def area(self, shape):
        fill, pen = shape.fill, shape.pen
        joined = bool(pen) and not pen.width and not shape.open
        joined = joined and self.colour(pen.colour) == self.colour(fill.colour)
        found, back = [], fill.back
        paper = tables.PALETTE[self.colour(back)] == self.paper() if back else False
        if back and not paper:
            # Behind the dots there can only be the paper, so the other colour goes under it.
            found += self.area(Area(shape.boundaries, Fill(back), layer=shape.layer, rule=shape.rule))
        dots = tables.FILLS.index(bytes(fill.dots)) if fill.dots else 0
        flags = raw.FILLED | (raw.OUTLINED if joined else 0) | (raw.SEE_THROUGH if dots and not paper else 0)
        look = self.pen(pen if joined else Pen(colour=fill.colour), fill=(flags, dots))
        found.append(self.filled(shape.boundaries, look))
        for edge in shape.boundaries if pen and not joined else []:
            found += self.strokes(Line(edge, pen, not shape.open) if isinstance(edge, list) else replace(edge, pen=pen))
        return found

    def paper(self):
        return _paper(self.new)

    def pen(self, pen, fill=None, flags=0, was=None):
        """How an object looks. All of it but the colour is a style."""
        was = self.styles.get(was.style) if was else None
        line, length = self.pattern(pen.dashes)
        about, dots, arrow = 0, 0, ARROW
        if pen.width and line:
            self.new.note("dash-lost: A wide line lost its dashes")
            line, length = 0, 1
        if fill:
            about, dots = fill
        elif was:
            about, dots = was.flags & ~raw.ON_PAPER, was.fill
            arrow = was.arrow, was.arrow_length, was.arrow_height
        if not fill and pen.width and pen.name != HOLLOW and not about & raw.FILLED:
            about, dots = raw.FILLED, 0
        elif not about:
            about = raw.OUTLINED
        about |= raw.ON_PAPER if pen.name == ON_SCREEN else 0
        style = self.add_style("", about, line, max(1, round(pen.weight)), length, dots, arrow)
        return self.look(pen.colour, style, flags=flags)

    def pattern(self, dashes):
        """The number of a line pattern, and how long it is."""
        whole = sum(dashes)
        for line in range(1, len(tables.LINES)) if whole else ():
            parts = tables.in_turn(line)
            alike = len(parts) == len(dashes)
            if alike and all(abs(a / whole - b / sum(parts)) < CLOSE for a, b in zip(dashes, parts, strict=True)):
                return line, whole / sum(parts)
        return 0, 1

    def add_style(self, name, flags, line=0, weight=1, length=1, fill=0, arrow=ARROW):
        """The number of the style that looks like this, which is a new one if there isn't one yet."""
        length = _rounded(length)
        look = flags, line, weight, length, fill, arrow[0], *map(_rounded, arrow[1:])
        if look in self.known:
            return self.known[look]
        number = max(self.styles, default=-1) + 1
        if number > MOST_NUMBERS or (number + 1) * raw.STYLE + 8 > MOST_NUMBERS:
            raise FormatError("There are too many kinds of line and fill")
        name = name or f"Style {number}"
        self.known[look] = number
        self.styles[number] = raw.Style(number, *look, name)
        self.added[raw.STYLES].append(
            struct.pack("<5HfHH2f32s", raw.STYLE, number, flags, line, weight, length, fill, *arrow, name.encode())
        )
        return number

    def add_font(self, name):
        number = len(self.fonts)
        self.fonts[number] = name
        self.added[raw.FONTS].append(struct.pack("<BB11H32s", 0, *FONTS[name], name.encode()))
        return number

    def is_struck(self, was):
        return bool(raw.letters(was.body)[0].style & other.STRUCK)

    def letters(self, text):
        values = text.font, *text.position, text.height, text.stretch, text.angle, text.spacing
        words = text.text.encode("cp1252", "replace") + b"\0"
        return struct.pack("<H6fBBB", *values, text.style, 0, text.place) + words

    def colour(self, colour, only=False):
        if colour.by:
            colour = self.new.layers[self.layer].colour if self.layer in self.new.layers else self.new_ink()
        return colour.number if colour.number in range(len(tables.PALETTE)) else self.new_ink().number

    def look(self, colour, style=0, fill=0, width=0, flags=0, keep=False):
        return self.colour(colour), self.layers.get(self.layer, STANDARD), style, flags

    def entity(self, kind, body, look, items=None):
        colour, layer, style, flags = look
        head = raw.HEAD.pack(colour, layer, style, 0)
        if kind == raw.SHAPE:
            numbers = {part: number for number, part in raw.KINDS_OF_PART.items()}
            parts = []
            for item in items:
                kind_of, inner = item.kind, item.body
                if kind_of == raw.LINE:
                    ends = struct.unpack("<4f", inner)
                    kind_of, inner = self.path(other.STRAIGHT, [ends[:2], ends[2:]], False)
                parts.append(Entity(raw.PART, bytes([numbers[kind_of]]), inner))
            return Entity(kind, head, struct.pack("<HB", len(parts), 0), parts)
        return Entity(kind, head + bytes([flags] if kind in raw.WITH_FLAGS else []), body, items or [])

    def finish(self, box):
        """The tables, with what's new in them."""
        paper = tables.PALETTE.index(self.paper())
        settings = bytearray(self.tables.get(raw.SETTINGS) or _settings())
        settings[20] = paper
        left, bottom, right, top = box or (0, 0, 10, 7.5)
        struct.pack_into("<6f", settings, 24, left, bottom, 0, right, top, 0)
        struct.pack_into("<f", settings, 52, self.inches)
        self.tables[raw.SETTINGS] = bytes(settings)
        self.tables[raw.LAYERS] = self.layer_table()
        tables_now = {raw.STYLES: self.styles, raw.FONTS: self.fonts, raw.DIMENSION_STYLES: self.measures}
        for kind, known in tables_now.items():
            if self.added[kind]:
                self.tables[kind] = _table(
                    kind, self.tables.get(kind, b"")[8:] + b"".join(self.added[kind]), len(known)
                )
        if self.parents:
            last = max(self.parents)
            rows = b"".join(struct.pack("<2H", 1, self.parents.get(number, 0)) for number in range(1, last + 1))
            if last > len(self.source.groups if self.source else ()) or not self.same_groups:
                # The program wants to know how much room to make for it, and crashes if that's too little.
                room = (6 + len(rows)) // ROOM * ROOM + ROOM - 2
                room += ROOM * (room < 6 + len(rows))
                self.tables[raw.GROUPS] = struct.pack("<HBBH", 6 + len(rows), 0, raw.GROUPS, room) + rows
        if not self.source:
            self.tables[raw.VIEWS] = _views(left, bottom, right, top)
            return [Table(self.tables[kind]) for kind in sorted(self.tables)]
        blocks = [block for block in self.source.blocks if isinstance(block, Table)]
        kinds = [block.kind for block in blocks]
        order = [*dict.fromkeys(kinds), *sorted(set(self.tables) - set(kinds))]
        extra = [block for at, block in enumerate(blocks) if block.kind in kinds[:at]]
        return [*(Table(self.tables[kind]) for kind in order), *extra]

    def layer_table(self):
        known = {layer.number: layer for layer in self.source.layers} if self.source else {}
        if not known:
            known = {MERGE: other.Layer(MERGE, 0, "Merge"), STANDARD: other.Layer(STANDARD, 0, "Standard")}
        layers = dict(known)
        for number, layer in self.new.layers.items():
            at = self.layers[number]
            flags = known[at].flags & ~other.HIDDEN if at in known else 0
            name = layer.name or (known[at].name if at in known else f"Layer {number}")
            layers[at] = other.Layer(at, flags | (0 if layer.visible else other.HIDDEN), name)
        was = {number: self.tables[raw.LAYERS][8 + at * raw.LAYER :][: raw.LAYER] for at, number in enumerate(known)} \
            if self.source and self.source.layers else {}  # fmt: skip
        entries = [
            was[layer.number]
            if known.get(layer.number) == layer and layer.number in was
            else struct.pack("<IHHI28s", 0, layer.number, layer.flags, 0, _cut(layer.name, raw.LAYER - 13))
            for layer in layers.values()
        ]
        return _table(raw.LAYERS, b"".join(entries), len(entries))


def _look_of(style):
    values = map(_rounded, (style.arrow_length, style.arrow_height))
    return style.flags, style.line, max(1, style.weight), _rounded(style.length), style.fill, style.arrow, *values


def _rounded(value):
    """A number as it will be in the file."""
    return struct.unpack("<f", struct.pack("<f", value))[0]


def _in_group(entity, group):
    return replace(entity, head=entity.head[:5] + struct.pack("<H", group) + entity.head[7:])


def _put(entities, group, parents):
    """Put entities in a group, along with the groups that some of them are in already."""
    for place, entity in enumerate(entities):
        outer, seen = entity.group, set()
        while parents.get(outer) and outer not in seen:
            seen.add(outer)
            outer = parents[outer]
        if not outer:
            entities[place] = _in_group(entity, group)
        elif outer != group:
            parents[outer] = group


def _cut(name, most):
    return name.encode("cp1252", "replace")[:most]


def _table(kind, data, count):
    size = 8 + len(data)
    return struct.pack("<HBBHH", size, 0, kind, size, count) + data


def _settings():
    """The first table of a new drawing."""
    data = bytearray(raw.LEAST)
    struct.pack_into("<HBBHHH", data, 0, len(data), 0, raw.SETTINGS, len(data), 4, 0)
    struct.pack_into("<BxHH", data, 10, 1, STANDARD, 0)
    struct.pack_into("<IfBBB", data, 48, 1, 1, 0, 5, 4)
    struct.pack_into("<3f", data, 66, 0.2, 1, letters.LINE * 100)
    return data


def _views(left, bottom, right, top):
    """What to show when it's opened."""
    size = max(right - left, (top - bottom) * 4 / 3, 1e-6 * max(1, abs(left), abs(top))) * 1.1
    view = struct.pack("<4f", size, size * 0.75, (left + right) / 2, (bottom + top) / 2)
    names = b"Startup", b"Last"
    entries = [struct.pack("<HH32s", 70, number, name) + view + bytes(18) for number, name in enumerate(names)]
    return _table(raw.VIEWS, b"".join(entries), len(entries))
