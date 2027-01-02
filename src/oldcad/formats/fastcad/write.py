"""Turns a general drawing into a FastCAD file."""

import itertools
import math
import ntpath
import struct
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.fastcad import dimensions, strokes, tables
from oldcad.formats.fastcad import document as raw
from oldcad.formats.fastcad.convert import ARROWED, INCH, convert
from oldcad.formats.fastcad.document import Document, Entity, Table
from oldcad.model import drawing
from oldcad.model.shapes import (
    BY_SYMBOL,
    Arc,
    Area,
    Bezier,
    BSpline,
    Colour,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Lines,
    Marker,
    Outline,
    Pen,
    Reference,
    Text,
)
from oldcad.model.solids import SOLIDS
from oldcad.shared import curves, native, ruling, textures
from oldcad.shared.extent import millimetre
from oldcad.shared.one_sheet import for_one
from oldcad.shared.ruling import Hatch
from oldcad.shared.sheets import one
from oldcad.shared.simplify import Limits, at_real_size, simplify

HEADER = b"FCW (FastCAD for Windows) 5.16 drawing file.\r\n\x1a\x15".ljust(raw.START - 1, b"\0") + b"\xff"
MOST_POINTS = 4000  # in a line
MOST_LETTERS = 250
MOST_ROWS = 4  # directions in a hatch
MOST_FAR = 1e15  # units from 0
FIRST = 256  # the number of the first layer, fill or style that a drawing adds
HOLLOW = "hollow"  # what the pen of a wide line with nothing in it is called for a while
MERGE, STANDARD = 0, 1  # the layers that every drawing has
LOOK = struct.Struct("<BBxHHHHfI")
CLOSE = 1e-6  # how nearly the same two lengths are, compared with either
ROUNDED = 2**-24  # how far off a number can be in the file, compared with it
HATCHED = ((0x11, 0x44), (0x55, 0xAA), (0xEE, 0xBB))  # rows of dots that cover a quarter, half and three quarters
# The numbers of a font that the program has when it starts, after its own number.
FONTS = {
    "Arial": (0x27, 500, 95, 52, 197, 197, 214, 214, 1204, 715, 1190, 767),
    tables.COURIER: (0x36, 499, 132, 59, 265, 265, 265, 265, 291, 383, 330, 414),
}


def _is_periodic(shape):
    return len(shape.places) > 5 and all(
        math.dist(a, b) <= CLOSE * (1 + math.hypot(*a))
        for a, b in zip(shape.places[:3], shape.places[-3:], strict=True)
    )


def keeps(shape):
    """Whether a shape can stay as it is."""
    if isinstance(shape, Pen):
        return shape.name == HOLLOW
    if isinstance(shape, Dimension):
        return isinstance(shape.style, dimensions.Ours)
    if isinstance(shape, Line):
        return len(shape.places) < MOST_POINTS
    if isinstance(shape, Outline):
        return all(map(keeps, shape.parts))
    if isinstance(shape, Bezier):
        return shape.degree == 3 and len(shape.places) % 3 == 1 and len(shape.places) > 3
    if isinstance(shape, BSpline):
        even = shape.degree == 3 and not shape.weights and not len(shape.knots)
        return even and 4 <= len(shape.places) < MOST_POINTS
    return isinstance(shape, (Arc, Ellipse))


NEEDS_PATH = (
    "picture-info: FastCAD may not find a picture if its name isn't a whole path, such as C:\\PICTURES\\TILE.BMP"
)


def _keeps_fill(fill):
    plain = not (fill.pattern or fill.shade or fill.back or ruling.is_ruled(fill))
    return plain and (len(fill.dots) == 8 or fill.cover == 1 and not fill.dots)


def _is_linked(shape):
    name = shape.fill.texture.name
    return isinstance(shape, Area) and name.isascii() and name.isprintable() and bool(name)


LIMITS = Limits(
    program="FastCAD",
    unit="",
    shapes=(Arc, Area, Bezier, Ellipse, Hatch, Line, Marker, Reference, Text),
    fills=(Fill(), *(Fill(cover=(place + 1) / 4, dots=rows * 4) for place, rows in enumerate(HATCHED))),
    palette=tables.PALETTE,
    layers=0x10000,
    first_layer=0,
    layer_name=31,
    text=MOST_LETTERS,
    letters="cp1252",
    length_of=lambda text: tables.length_of(text) / tables.LETTER,
    line_spacing=True,
    points=MOST_POINTS,
    degree=3,
    slants=(0, tables.ITALIC),
    underlines=True,
    bold=True,
    wide_lines=True,
    spacing=True,
    several=True,
    groups=True,
    dashes=16,
    real_dashes=True,
    holes=True,
    keeps=keeps,
    keeps_fill=_keeps_fill,
    furthest=MOST_FAR,
    textures=_is_linked,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was.
    """
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source, tolerant=True) if source else None
    original = native.given_back(original, Document)
    if before and before == original:
        return source.to_bytes(), []
    original, lost = _without_sheets(original, before)
    solid = any(isinstance(shape, SOLIDS) for item in original.everything() for shape in item.shapes)
    late = False
    if source and (
        source.problem or before.unit != original.unit or solid or source.start != raw.STARTS[HEADER[raw.VERSION]]
    ):
        late = source.start != raw.STARTS[HEADER[raw.VERSION]]
        source = before = None
    if source and not (len(source.table(raw.SETTINGS)) >= 112 and source.styles and source.fills):
        source = before = None  # as its tables are damaged
    same = unchanged(before, original) if source else set()
    # A line in 3D in a file of its own stays one, and doesn't turn the drawing.
    limits = replace(LIMITS, heights=bool(source))
    marked = replace(
        original,
        objects=[_marked(item, same, source) for item in original.objects],
        symbols=[_marked(item, same, source) for item in original.symbols],
    )
    real = at_real_size(marked)
    new = simplify(dimensions.remade(real, same, millimetre(real)), limits, same=same)
    if late:
        new.note("file-info: It's a file of an older version now, with only what that has")
    sources = {item.id: item.source for item in original.everything()} if source else {}
    try:
        return Writer(new, source, same, sources).run(), [*lost, *new.notes]
    except (OverflowError, struct.error) as error:
        raise FormatError("There's a number that's too big for the file") from error


def _without_sheets(original, before):
    """What's in the drawing itself, which has the sheets that came from such a file, if they're still the same.

    A new one can't be made, as its windows need the name of the file that the drawing is going to be in.
    """
    if not original.sheets:
        return original, []
    if before and (before.sheets, before.views) == (original.sheets, original.views):
        were = {item.id: item for item in before.objects if item.view is not None}
        if were == {item.id: item for item in original.objects if item.view is not None}:
            # What the windows show of other files isn't in this one.
            others = {symbol.id for symbol in before.symbols if symbol.source is None}
            symbols = [symbol for symbol in original.symbols if symbol.id not in others]
            itself = one(replace(original.on(None), symbols=symbols))
            used = {layer.number for layer in before.source.layers} | {item.layer for item in itself.everything()}
            added = before.layers.keys() - used
            return replace(
                itself, layers={key: layer for key, layer in original.layers.items() if key not in added}
            ), []
    objects = [
        item for item in original.objects if not (item.source and getattr(item.source, "kind", 0) == raw.ASSEMBLY)
    ]
    return for_one(replace(original, objects=objects), "FastCAD")


def unchanged(before, original):
    """The numbers of the objects and symbols that are as they were in the file."""
    were = {item.id: item for item in (*before.objects, *before.symbols)}
    known = {item.id: item.name for item in original.symbols}
    wanted = {item.id: item.name for item in before.symbols}
    return {
        item.id
        for item in (*original.objects, *original.symbols)
        if were.get(item.id) == item
        and all(
            shape.target is None or known.get(shape.target) == wanted.get(shape.target)
            for part in tree_of([item])
            for shape in part.shapes
            if isinstance(shape, Reference)
        )
    }


def _marked(item, same, source=None):
    """An object whose hollow wide lines have a name for that, so that they aren't turned into their edges.

    It doesn't have the lines that the program will draw itself.
    """
    if item.id in same:
        return item
    was = item.source if source and isinstance(item.source, Entity) else None
    fill = next((fill.type for fill in source.fills if fill.number == was.fill), None) if was else None
    shapes = [shape for shape in item.shapes if not isinstance(shape, Lines)]
    if not shapes or not was or was.kind != raw.TEXT and fill != raw.SYMBOLS:
        shapes = item.shapes
    if was and was.kind in ARROWED and was.flags & (raw.AT_START | raw.AT_END):
        shapes = shapes[:1]  # which is what the arrowheads are on
    shapes = [
        replace(shape, pen=replace(shape.pen, filled=True, name=HOLLOW))
        if getattr(shape, "pen", None) and shape.pen.width and not shape.pen.filled and not isinstance(shape, Text)
        else shape
        for shape in shapes
    ]
    return replace(item, shapes=shapes, children=[_marked(child, same, source) for child in item.children])


class Writer:
    """Other programs by the same makers only change some of this."""

    kept = Entity  # what an object that was in such a file came from

    def __init__(self, new, source, same, sources):
        self.new = new
        self.source = source
        self.same = same
        self.sources = sources  # what each object was in the file that it came from
        blocks = source.blocks if source else []
        self.tables = {block.kind: block.data for block in blocks if isinstance(block, Table)}
        self.styles = list(source.styles) if source else []
        self.fills = list(source.fills) if source else []
        self.fonts = dict(source.fonts) if source else {}
        self.added = {raw.STYLES: [], raw.FILLS: [], raw.FONTS: []}
        if not self.styles:
            self.add_style("Solid", 1, raw.DRAWN_FIRST | raw.FITTED | raw.ON_PAPER, (), 0)
        if not source:
            self.add_fill("Hollow", raw.DOTS, True, bytes(8))
            self.add_fill("Solid", raw.DOTS, True, b"\xff" * 8)
            self.add_font("Arial")
        self.number = max((entity.number for entity in _entities(blocks)), default=0) + 1
        self.boxes = {}  # around each symbol
        self.names = {}
        self.last = None  # the colour of what was written last
        self.colours = {}  # the same after each symbol
        self.layer = STANDARD

    def run(self):
        new = self.new
        self.layer_numbers()
        self.inch()
        taken = set()
        for symbol in sorted(new.symbols, key=lambda symbol: symbol.id not in self.same):
            self.names[symbol.id] = self.name(symbol.name, taken)
        symbols = [self.symbol(symbol) for symbol in self.inner_first()]
        self.last = None
        entities = [entity for item in new.objects for entity in self.entities(item)]
        box = raw.corners([corner for item in new.objects for corner in self.reach(item)])
        self.check(box)
        blocks = self.finish(box)
        document = Document(self.source.header if self.source else HEADER, [*blocks, *symbols, *entities])
        document.end = self.source.end if self.source else b""
        return document.to_bytes()

    def check(self, box):
        """Say so if the numbers of the file aren't fine enough for something this far out."""
        if box:
            error = max(map(abs, box)) * ROUNDED
            if error > max(box[2] - box[0], box[3] - box[1]) / strokes.FINE > 0:
                self.new.note("file-info: Its numbers are rounded, as they have only seven figures", error)

    def layer_numbers(self):
        """A number for each layer that the program would give it too."""
        layers = self.new.layers
        known = {layer.number: layer.name for layer in self.source.layers} if self.source else {}
        self.layers = {number: number for number in layers if number in known}
        if not known:
            names = {layer.name.upper(): number for number, layer in reversed(layers.items())}
            self.layers = {names[name]: at for at, name in enumerate(("MERGE", "STANDARD")) if name in names}
        free = (number for number in itertools.count(FIRST) if number not in known)
        for number in layers:
            if number not in self.layers:
                self.layers[number] = next(free)

    def inch(self):
        size = drawing.UNITS.get(self.new.unit)
        self.inches = size / INCH if size else self.source.settings.inches if self.source else 1
        if not size and not self.source:
            self.new.note("unit-info: Nobody knows what unit it's in, so it's taken to be inches")

    def name(self, name, taken):
        """A name for a symbol that no other has."""
        most = raw.NAME - 1
        plain = name.encode("cp1252", "replace").decode("cp1252").split("\0")[0][:most].strip() or "SYMBOL"
        found = plain
        for number in itertools.count(2):
            if found.lower() not in taken:
                taken.add(found.lower())
                return found
            found = f"{plain[: most - len(str(number))]}{number}"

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
                shapes = (shape for item in tree_of(symbol.children) for shape in item.shapes)
                inside = {shape.target for shape in shapes if isinstance(shape, Reference)}
                left += [(known[number], False) for number in sorted(inside & set(known))]
        return order

    def symbol(self, symbol):
        """A symbol. What has the colour of the copy goes first, as that's only known until another one is used."""
        points = [point for child in symbol.children for point in self.reach(child)]
        self.boxes[symbol.id] = box = raw.corners(points) or (0, 0, 0, 0)
        self.last = BY_SYMBOL
        if symbol.id in self.same:
            for part in _entities(symbol.source.items):
                if part.kind != raw.GROUP and part.colour != tables.SAME:
                    self.last = Colour(part.colour)
            self.colours[symbol.id] = self.last
            return symbol.source
        children = sorted(symbol.children, key=lambda child: not _in_its_colour(child))
        items = [entity for child in children for entity in self.entities(child, inside=True)]
        self.colours[symbol.id] = self.last
        body = struct.pack("<6fI32s", box[0], box[1], 0, box[2], box[3], 0, 0, self.names[symbol.id].encode("cp1252"))
        self.layer = STANDARD
        return self.entity(raw.SYMBOL, body, self.look(Colour(1), keep=True), items=items)

    def entities(self, item, inside=False):
        """The entities for an object that's been cut down to the shapes that there are."""
        if item.id in self.same:
            return [self.untouched(item)]
        was = self.sources.get(item.id)
        was = was if isinstance(was, self.kept) else None
        found, left = [], list(item.shapes)
        self.layer = item.layer if item.layer is not None else self.layer
        layer = self.layer
        hatches = [shape for shape in left if isinstance(shape, Hatch)]
        if hatches and was and was.fill:
            # The lines around it are part of the same object.
            around = [shape for shape in left if not isinstance(shape, Hatch)]
            pens = {(self.colour(shape.pen.colour, True), shape.pen.dashes) for shape in around}
            alone = len(pens) < 2 and pens <= {(self.colour(hatches[0].pen.colour, True), pen) for _, pen in pens}
            if alone and len(hatches) <= MOST_ROWS:
                left = []
                found.append(self.hatch(hatches, around[0].pen if around else None, was))
        while left:
            shape = left.pop(0)
            self.layer = layer if shape.layer is None else shape.layer
            if isinstance(shape, Hatch):
                together = [shape]
                while left and isinstance(left[0], Hatch) and len(together) < MOST_ROWS:
                    if left[0].boundaries != shape.boundaries or left[0].pen.colour != shape.pen.colour:
                        break
                    together.append(left.pop(0))
                found.append(self.hatch(together))
            else:
                found += self.shape(shape, was if len(item.shapes) == 1 else None)
        self.layer = layer
        for child in item.children:
            found += self.entities(child, inside=True)
            self.layer = layer
        if len(found) > 1 and (not inside or item.children):
            return self.group(found)
        return found

    def untouched(self, item):
        """An object as it was, unless its colour was that of the one before, which may have gone."""
        entity = item.source
        if entity.kind in (raw.SYMBOL, raw.GROUP):
            return entity
        colour = next((_colour(shape) for shape in item.shapes), None)
        if entity.colour == tables.SAME and colour and self.last != colour and colour.number is not None:
            head = entity.head[:1] + bytes([colour.number]) + entity.head[2:]
            entity = replace(entity, head=head)
        self.last = colour or self.last
        return entity

    def group(self, items):
        return [self.entity(raw.GROUP, b"", self.look(Colour(1), keep=True), items=items)]

    def shape(self, shape, was=None):
        if isinstance(shape, Text):
            return self.text(shape, was)
        if isinstance(shape, Reference):
            return self.copy(shape)
        if isinstance(shape, Marker):
            if shape.kind != "point":
                self.new.note("marker-lost: A mark for the screen was left out")
                return []
            pen = Pen(colour=self.new_ink())
            return [self.entity(raw.POINT, self.pack(point[:2]), self.pen(pen)) for point in shape.places]
        if isinstance(shape, Area):
            return self.area(shape)
        if isinstance(shape, Dimension):
            return self.dimension(shape)
        return self.strokes(shape, was)

    def dimension(self, shape):
        font, _ = self.font(shape.style.font, shape.style.proportional)
        kind, body = dimensions.entity(shape, font)
        return [self.entity(kind, body, self.pen(shape.pen))]

    def strokes(self, shape, was=None):
        """The entities for a line or a curve."""
        parts = parts_of(shape)
        flags, fill = 0, None
        if was and len(parts) == 1:
            # Its arrows, and what's in it if that's nothing that other programs have.
            flags = was.flags & (raw.AT_START | raw.AT_END)
            type_ = {known.number: known.type for known in self.fills}.get(was.fill)
            fill = was.fill if type_ in (raw.SYMBOLS, raw.PICTURE) else None
        look = self.pen(shape.pen, fill, flags)
        if was and len(parts) == 1 and was.width and shape.pen.width and was.style:
            look = (*look[:3], was.style, *look[4:])  # as a pen can't have dashes on paper and a width in the drawing
        return [self.entity(kind, body, look) for kind, body in (self.stroke(part) for part in parts)]

    def new_ink(self):
        """The colour for a point, which the model doesn't have one for."""
        paper = tuple(self.new.paper)
        return Colour(1) if tables.PALETTE[1] != paper else Colour(0)

    def pack(self, *points):
        values = [value for point in points for value in point]
        return struct.pack(f"<{len(values)}f", *values)

    def stroke(self, shape):
        """The kind and the body of a line or a curve."""
        if isinstance(shape, Arc):
            turn = shape.end - shape.start
            if abs(turn) >= math.tau * (1 - 1e-9):
                return raw.CIRCLE, self.pack(shape.centre[:2], [shape.radius])
            return raw.ARC, self.pack(shape.centre[:2], [shape.radius, shape.start, turn])
        if isinstance(shape, Ellipse):
            across, up = shape.radii
            body = self.pack(shape.centre[:2], [across, up / across, shape.angle])
            turn = shape.end - shape.start
            if abs(turn) >= math.tau * (1 - 1e-9):
                return raw.ELLIPSE, body
            start, end = (math.atan2(up * math.sin(at), across * math.cos(at)) for at in (shape.start, shape.end))
            around = (end - start) % math.tau
            return raw.ELLIPTIC, body + self.pack([start + shape.angle, around if turn > 0 else around - math.tau])
        if isinstance(shape, BSpline):
            if _is_periodic(shape):
                # The first piece starts by the point before the second one.
                return self.path(raw.B_SPLINE, shape.places[1:-2], True)
            points, count = shape.places, len(shape.places)
            ends = zip((points[0], points[-1]), (points[1:3], points[-2:-4:-1]), strict=True)
            if all(math.dist(end, strokes.past(b, a)) <= CLOSE * (1 + math.hypot(*end)) for end, (a, b) in ends):
                return self.path(raw.B_SPLINE, points[1:-1], False)
            return self.path(raw.B_SPLINE, points, False, 1, count - 2)
        if isinstance(shape, Bezier):
            return self.path(raw.BEZIER, shape.places, False)
        points = shape.places
        deep = len(points[0]) > 2
        if len(points) == 2 and not shape.closed:
            return raw.LINE_3D if deep else raw.LINE, self.pack(*points)
        return self.path(raw.STRAIGHT, points, shape.closed)

    def path(self, kind, points, closed, start=0, end=None):
        count = len(points)
        end = (count if closed else count - 1) if end is None else end
        deep = len(points[0]) > 2
        points = points if deep else [point[:2] for point in points]
        flags = raw.CLOSED if closed else 0
        body = struct.pack("<BBffHBB", kind, 8, start, end, count, flags, 0)[:14] + self.pack(*points)
        return raw.PATH_3D if deep else raw.PATH, body

    def area(self, shape):
        fill, pen = shape.fill, shape.pen
        dots = bytes(fill.dots) if fill.dots else b"\xff" * 8
        joined = bool(pen) and not pen.width and not shape.open
        joined = joined and self.colour(pen.colour, True) == self.colour(fill.colour, True)
        kind = raw.DOTS
        if fill.texture:
            joined = bool(pen) and not pen.width and not shape.open
            name = fill.texture.name
            kind, dots = raw.PICTURE, b"\1\0" + name.encode("ascii") + b"\0"
            self.new.note(textures.LINKED if ntpath.isabs(name) else NEEDS_PATH)
            if self.new.rgb(fill.colour) != textures.WHITE.rgb:
                self.new.note("colour-changed: A picture that had a colour over it has only its own")
            fill = replace(fill, colour=pen.colour if pen else self.new_ink())
        look = self.pen(pen if joined else Pen(colour=fill.colour), self.fill(kind, dots, joined))
        found = [self.filled(shape.boundaries, look)]
        if pen and not joined:
            for edge in shape.boundaries:
                edge = Line(edge, pen, not shape.open) if isinstance(edge, list) else edge
                look = self.pen(pen)
                found += [self.entity(*self.stroke(part), look) for part in parts_of(edge)]
        return found

    def filled(self, boundaries, look):
        """An object with something in it. One with several edges, or with corners in curved ones, is made of parts."""
        parts = []
        for edge in boundaries:
            parts += parts_of(Line(edge, Pen(), True) if isinstance(edge, list) else edge, whole=True)
        made = [self.stroke(part) for part in parts]
        if len(parts) == 1 and strokes.is_closed(parts[0]):
            return self.entity(*made[0], look)
        items = [self.entity(kind, body, look) for kind, body in made]
        return self.entity(raw.SHAPE, bytes(2), look, items=items)

    def hatch(self, shapes, around=None, was=None):
        """An object with a hatch in it, that has a line around it if there's a pen for that."""
        rows = []
        for shape in shapes:
            style = self.style(shape.pen)
            rows.append((style, shape.spacing, math.degrees(shape.angle) % 180, 0, 0))
        known = next((fill for fill in self.fills if was and fill.number == was.fill), None)
        if known and self.is_like(known, rows) and known.outlined == bool(around):
            number = known.number
        else:
            data = b"".join(struct.pack("<H4f", *row) for row in rows)
            number = self.fill(raw.HATCH, data.ljust(18 * MOST_ROWS, b"\0"), bool(around))
        return self.filled(shapes[0].boundaries, self.pen(around or Pen(colour=shapes[0].pen.colour), number))

    def is_like(self, fill, rows):
        """Whether a hatch in the file has these lines, wherever it starts."""
        if fill.type != raw.HATCH:
            return False
        found = [struct.unpack_from("<H4f", fill.data, at) for at in range(0, len(fill.data) - 17, 18)][:MOST_ROWS]
        found = [row for row in found if row[1]]
        return len(found) == len(rows) and all(
            old[0] == new[0]
            and math.isclose(abs(old[1]), new[1], rel_tol=CLOSE)
            and abs(math.remainder(strokes.corner_of(old[2], (0, 0, 0, 0))[0] - new[2], 180)) < 1e-4
            for old, new in zip(found, rows, strict=True)
        )

    def copy(self, shape):
        place, name = shape.place, self.names.get(shape.target, shape.name)
        origin = (*place.origin, 0)[:3]
        rows = [value for axis in range(3) for value in (place.x[axis], place.y[axis], place.z[axis], origin[axis])]
        box = raw.corners(self.around(shape)) or (*origin[:2], *origin[:2])
        name = name.encode("cp1252", "replace")[: raw.NAME - 1]
        body = struct.pack("<6f32sI12f", box[0], box[1], 0, box[2], box[3], 0, name, 0, *rows)
        look = self.look(shape.colour)
        after = self.colours.get(shape.target, BY_SYMBOL)
        self.last = after if not after.by else self.last
        return [self.entity(raw.COPY, body, look, items=[])]

    def text(self, shape, was=None):
        rows = shape.text.split("\n")
        name = shape.font
        style = self.is_struck(was) * raw.STRUCK if was and was.kind == raw.TEXT else 0
        if name.endswith(" Italic"):
            name, style = name.removesuffix(" Italic"), style | raw.ITALIC
        style |= raw.BOLD if shape.bold else 0
        style |= raw.ITALIC if shape.slant > 0 else 0
        style |= raw.UNDERLINED if shape.underlined else 0
        font, name = self.font(name, shape.proportional)
        fixed = name.lower() == tables.COURIER.lower()
        height = shape.height / (tables.COURIER_CAPITAL if fixed else tables.CAPITAL)
        if not height or not shape.text.strip():
            return []
        natural = max(tables.length_of(row, tables.COURIER if fixed else name) for row in rows) * height
        stretch = shape.width / ((tables.STEP * (1 - tables.BETWEEN) if fixed else tables.LETTER) * height)
        if shape.length and natural:
            stretch = shape.length / natural
        down = (len(rows) - 1) * shape.line_spacing * shape.height
        x = shape.position[0] + down * math.sin(shape.angle)
        y = shape.position[1] - down * math.cos(shape.angle)
        spacing = 100 * (shape.line_spacing * shape.height / height if len(rows) > 1 else tables.LINE)
        place = ("left", "centre", "right").index(shape.align)
        found = raw.Letters(font, (x, y), height, stretch, shape.angle, spacing, style, place, "\r\n".join(rows))
        return [self.entity(raw.TEXT, self.letters(found), self.look(shape.pen.colour))]

    def font(self, name, proportional=True):
        """The number of a font, and its name, which is another one if the program may not have it."""
        font = next((number for number, known in self.fonts.items() if known.lower() == name.lower()), None)
        if font is not None:
            return font, name
        wanted = tables.COURIER if not proportional else "Arial"
        wanted = next((known for known in FONTS if known.lower() == name.lower()), wanted)
        if wanted.lower() != name.lower():
            self.new.note("text-changed: A text has another font")
        font = next((number for number, known in self.fonts.items() if known == wanted), None)
        return self.add_font(wanted) if font is None else font, wanted

    def is_struck(self, was):
        return bool(raw.letters(was.body).style & raw.STRUCK)

    def letters(self, text):
        """The body of a text."""
        values = text.font, *text.position, text.height, text.stretch, text.angle, text.spacing, text.style, text.place
        return struct.pack("<H6fIBx", *values) + text.text.encode("cp1252", "replace") + b"\0"

    def entity(self, kind, body, look, items=None):
        flags, colour, layer, style, fill, width = look
        self.number += 1
        head = LOOK.pack(flags, colour, layer, style, 0, fill, width, self.number - 1)
        if items is not None:
            items = [_inner(item) for item in items]
            return Entity(kind, head, body, items, b"\4\0\0\0")
        return Entity(kind, head, body)

    def look(self, colour, style=0, fill=0, width=0, flags=0, keep=False):
        layer = self.layers.get(self.layer, STANDARD)
        return flags, colour.number if keep else self.colour(colour), layer, style, fill, width

    def pen(self, pen, fill=None, flags=0):
        width = pen.width
        if fill is None:
            fill = 1 if width and pen.name != HOLLOW else 0
        return self.look(pen.colour, self.style(pen), fill, width, flags)

    def colour(self, colour, only=False):
        """The number of a colour. If it's not only to compare it, that becomes the one that was used last."""
        if colour.by == "symbol":
            if not only and self.last != BY_SYMBOL:
                self.new.note("colour-changed: Something in a symbol may not have the colour of its copy")
            return tables.SAME
        if colour.by:
            colour = self.new.layers[self.layer].colour if self.layer in self.new.layers else self.new_ink()
        number = colour.number if colour.number in range(len(tables.PALETTE)) else self.new_ink().number
        number = number - (number == tables.SAME)  # the one before that looks the same
        if not only:
            self.last = Colour(number, tables.PALETTE[number])
        return number

    def style(self, pen):
        """The number of the line style with a pen's dashes, which is a new one if there isn't one yet."""
        if not any(pen.dashes):
            return 0
        dashes = [length / INCH for length in pen.dashes] if pen.on_paper else list(pen.dashes)
        dashes += [0] * (len(dashes) % 2)
        for known in self.styles:
            others = strokes.in_turn(known)
            if bool(known.flags & raw.ON_PAPER) != pen.on_paper or len(others) != len(dashes):
                continue
            if all(math.isclose(a, b, rel_tol=CLOSE, abs_tol=1e-9) for a, b in zip(others, dashes, strict=True)):
                return known.number
        flags, whole = raw.DRAWN_FIRST | (raw.ON_PAPER if pen.on_paper else 0), sum(dashes)
        return self.add_style("", whole, flags, tuple(length / whole for length in dashes))

    def fill(self, kind, data, outlined):
        for known in self.fills:
            if (known.type, known.outlined, known.data[: len(data)]) == (kind, outlined, data):
                return known.number
        return self.add_fill("", kind, outlined, data)

    def add_style(self, name, length, flags, parts, number=None):
        number = max(self.free(self.styles), FIRST + 1) if number is None else number
        name = name or f"Style {number}"
        entry = struct.pack("<H4xfHH32s", number, length, len(parts), flags, name.encode())
        entry += struct.pack(f"<{len(parts)}f", *parts)
        self.added[raw.STYLES].append(struct.pack("<I", len(entry) + 4) + entry)
        self.styles.append(raw.Style(number, struct.unpack("<f", struct.pack("<f", length))[0], flags, name, parts))
        return number

    def add_fill(self, name, kind, outlined, data):
        number = {"Hollow": 0, "Solid": 1}.get(name) if name else self.free(self.fills)
        name = name or f"Fill {number}"
        start = 9 + len(name) + 1
        entry = struct.pack("<IBBHB", start + len(data), kind, start, number, outlined) + name.encode() + b"\0" + data
        self.added[raw.FILLS].append(entry)
        self.fills.append(raw.Fill(number, kind, outlined, name, data))
        return number

    def free(self, known):
        number = max((FIRST - 1, *(one.number for one in known))) + 1
        if number > 0xFFFF:
            raise FormatError("There are too many kinds of line or fill")
        return number

    def add_font(self, name):
        number = max(self.fonts, default=-1) + 1
        pitch, *sizes = FONTS[name]
        self.fonts[number] = name
        self.added[raw.FONTS].append(struct.pack("<HBB11i32s", number, 0, pitch, *sizes, name.encode()))
        return number

    def reach(self, item):
        """Points that show how far an object goes."""
        found = []
        for shape in item.picture:
            if isinstance(shape, Reference):
                found += self.around(shape)
            elif isinstance(shape, Text):
                cos, sin = math.cos(shape.angle), math.sin(shape.angle)
                rows = shape.text.split("\n")
                length = shape.length or max(map(len, rows)) * shape.width
                left = {"left": 0, "centre": -length / 2, "right": -length}[shape.align]
                down = (len(rows) - 1) * shape.line_spacing * shape.height
                for x, y in itertools.product((left, left + length), (-down, shape.height)):
                    found.append((shape.position[0] + x * cos - y * sin, shape.position[1] + x * sin + y * cos))
            elif isinstance(shape, (Marker, Dimension)):
                found += [point[:2] for point in shape.places]
            elif isinstance(shape, (Area, Hatch)):
                for edge in shape.boundaries:
                    found += edge if isinstance(edge, list) else curves.flatten(edge, _coarse(edge))
            elif isinstance(shape, curves.CURVES):
                found += [point[:2] for point in curves.flatten(shape, _coarse(shape))]
            elif isinstance(shape, curves.STROKES):
                found += [point[:2] for line in curves.strokes(shape, math.inf) for point in line]
        for child in item.children:
            found += self.reach(child)
        return [tuple(point[:2]) for point in found]

    def around(self, reference):
        box = self.boxes.get(reference.target)
        if not box:
            return []
        return [reference.place.point(point)[:2] for point in itertools.product(box[::2], box[1::2])]

    def finish(self, box):
        """The tables, with what's new in them."""
        paper = min(range(len(tables.PALETTE)), key=lambda at: math.dist(tables.PALETTE[at], self.new.paper))
        if tables.PALETTE[paper] != tuple(self.new.paper):
            self.new.note("colour-changed: The paper has the nearest colour there is")
        settings = bytearray(self.tables.get(raw.SETTINGS) or _settings())
        paper_was = self.source and tables.PALETTE[self.source.settings.paper] == tuple(self.new.paper)
        settings[28] = settings[28] if paper_was else paper
        left, bottom, right, top = box or (0, 0, 10, 7.5)
        struct.pack_into("<6f", settings, 32, left, bottom, 0, right, top, 0)
        struct.pack_into("<f", settings, 60, self.inches)
        struct.pack_into("<I", settings, 108, self.number)
        self.tables[raw.SETTINGS] = bytes(settings)
        self.tables[raw.LAYERS] = self.layer_table()
        for kind, place, spare in ((raw.STYLES, 18, 152), (raw.FILLS, 16, 4)):
            entries, last = self.added[kind], {raw.STYLES: self.styles, raw.FILLS: self.fills}[kind][-1].number
            if entries:
                old = raw.entries(self.tables.get(kind, b""), place, 10)
                old = old[: len(self.styles) - len(entries)] if kind == raw.STYLES else old
                data = struct.pack("<2HH", 1, max(last + 1, FIRST + (kind == raw.STYLES)), len(self.styles))[
                    : place - 12
                ]
                self.tables[kind] = _table(kind, data + b"".join([*old, *entries]) + bytes(spare))
        if self.added[raw.FONTS]:
            old = self.tables.get(raw.FONTS, b"")[14:]
            old = old[: len(old) - len(old) % 80]
            data = struct.pack("<H", len(self.fonts)) + old + b"".join(self.added[raw.FONTS])
            self.tables[raw.FONTS] = _table(raw.FONTS, data)
        if self.source:
            kinds = [block.kind for block in self.source.blocks if isinstance(block, Table)]
            order = [*dict.fromkeys(kinds), *sorted(set(self.tables) - set(kinds))]
            extra = [block for at, block in enumerate(b for b in self.source.blocks if isinstance(b, Table))
                     if block.kind in kinds[:at]]  # fmt: skip
            return [*(Table(self.tables[kind]) for kind in order), *extra]
        self.views(left, bottom, right, top)
        return [Table(self.tables[kind]) for kind in sorted(self.tables)]

    def layer_table(self):
        known = {layer.number: layer for layer in self.source.layers} if self.source else {}
        if not known:
            known = {MERGE: raw.Layer(MERGE, 0, "MERGE"), STANDARD: raw.Layer(STANDARD, 0, "STANDARD")}
        layers = dict(known)
        for number, layer in self.new.layers.items():
            at = self.layers[number]
            flags = known[at].flags & ~raw.HIDDEN if at in known else 0
            name = layer.name or (known[at].name if at in known else f"LAYER {number}")
            layers[at] = raw.Layer(at, flags | (0 if layer.visible else raw.HIDDEN), name)
        entries = b""
        for layer in layers.values():
            name = layer.name.encode("cp1252", "replace") + b"\0"
            entries += struct.pack("<IHBxH", 10 + len(name), layer.number, layer.flags, 0xFFFF) + name
        return _table(raw.LAYERS, struct.pack("<2H", 1, max(FIRST, max(layers) + 1) & 0xFFFF) + entries + bytes(4))

    def views(self, left, bottom, right, top):
        """What to show when it's opened, and how to write a dimension if somebody makes one."""
        size = max(right - left, (top - bottom) * 4 / 3, 1e-6 * max(1, abs(left), abs(top))) * 1.1
        view = size, size * 0.75, (left + right) / 2, (bottom + top) / 2
        data = bytearray(126)
        struct.pack_into("<HHHI", data, 0, 0, 1, 0, 0x78)
        data[10:18] = b"unnamed\0"
        struct.pack_into("<H", data, 42, 1)
        struct.pack_into("<4f", data, 46, *view)
        struct.pack_into("<4fH", data, 78, 0.1, 0.1, 0.9, 0.9, 0x4000)
        data[98:111] = b"Unnamed view\0"
        self.tables[raw.VIEW_SETS] = _table(raw.VIEW_SETS, bytes(data))
        data = struct.pack("<I4f", 0, *view).ljust(44, b"\0") + struct.pack("<2f", 1, 1)
        self.tables[raw.VIEWS] = _table(raw.VIEWS, data.ljust(84, b"\0"))
        unit = size / 11
        data = struct.pack("<2I5f", 4, 0, *(unit * share for share in (0.25, 0.18, 0.0625, 0.18, 0.08)))
        data = data.ljust(36, b"\0") + struct.pack("<fB", 0.5, 3)
        data = data.ljust(74, b"\0") + b"Standard"
        self.tables[raw.DIMENSION_STYLES] = _table(raw.DIMENSION_STYLES, data.ljust(106, b"\0"))


def _settings():
    """The first table of a new drawing."""
    data = bytearray(116)
    struct.pack_into("<BBxxHBxH", data, 0, 4, HEADER[raw.VERSION], 0, 1, STANDARD)
    data[44:46] = b"\1\1"
    struct.pack_into("<BBB", data, 53, 5, 4, 0)
    struct.pack_into("<3f", data, 60, 0.2, 1, 150)
    struct.pack_into("<2f", data, 84, 0.18, 0.08)
    return bytearray(_table(raw.SETTINGS, bytes(data)))


def _table(kind, data):
    size = len(data) + 12
    again = 0 if kind in (raw.LAYERS, raw.VIEWS, raw.DIMENSION_STYLES) else size
    return struct.pack("<IBBHI", size, 0, kind, 0, again) + data


def _inner(entity):
    """An object that's in another one, which it says itself."""
    return replace(entity, head=bytes([entity.head[0] | raw.INSIDE]) + entity.head[1:])


def parts_of(shape, whole=False):
    """The lines and curves that a shape is made of, each of which can be an object. A whole one has to be closed."""
    if isinstance(shape, Outline):
        found = [part for inner in shape.parts for part in parts_of(inner)]
        if shape.closed or whole:
            first, last = curves.flatten(found[0], math.inf)[0], curves.flatten(found[-1], math.inf)[-1]
            if math.dist(first, last) > CLOSE * strokes.size_of(found):
                found.append(Line([last, first], shape.pen))
        return found
    if isinstance(shape, Bezier) and keeps(shape):
        return [replace(shape, points=shape.places[at : at + 4]) for at in range(0, len(shape.places) - 3, 3)]
    if isinstance(shape, Line) or keeps(shape):
        return [shape]
    return [Line(curves.flatten(shape, _coarse(shape) / 50), shape.pen, whole)]


def _coarse(shape):
    return (strokes.size_of([shape]) or 1) / 100


def _colour(shape):
    look = shape if isinstance(shape, Reference) else getattr(shape, "fill", None) or getattr(shape, "pen", None)
    return look.colour if look else None


def _in_its_colour(item):
    """Whether something in a symbol has the colour of the copy, and isn't a copy itself."""
    shapes = [shape for part in tree_of([item]) for shape in part.shapes]
    colours = [_colour(shape) for shape in shapes if not isinstance(shape, Reference)]
    return any(colour and colour.by == "symbol" for colour in colours)


def _entities(blocks):
    left = [block for block in reversed(blocks) if isinstance(block, Entity)]
    while left:
        entity = left.pop()
        yield entity
        left += [item for item in reversed(entity.items) if isinstance(item, Entity)]


def tree_of(objects):
    left = list(objects)
    while left:
        item = left.pop()
        yield item
        left += item.children
