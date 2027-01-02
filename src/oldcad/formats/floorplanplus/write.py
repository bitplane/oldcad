"""Turns a general drawing into a FloorPlan Plus file.

Whatever hasn't changed since it was read keeps its record, and something that was only moved or put on another level
does too, with new places in it. So walls, doors and stairs are still that.
"""

import math
import struct
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.floorplanplus import document as raw
from oldcad.formats.floorplanplus import own, tables
from oldcad.formats.floorplanplus.convert import PROGRAM, Look, convert
from oldcad.formats.floorplanplus.document import Document, Record
from oldcad.model import drawing
from oldcad.model.shapes import BY_LAYER, Area, Colour, Dimension, Line, Place, Reference, Text
from oldcad.shared import native
from oldcad.shared.arial import width  # of the letters of Arial
from oldcad.shared.simplify import Limits, at_real_size, simplify

FONTS = "Arial", "Courier New", "Times New Roman"
WIDER = 1.2  # times longer than it should be that a text can get before its letters have to be smaller
BLACK = 0  # in the palette
SIZES = [feet * 12 for feet in (325, 650, 1300, 2600, 5200)]  # that the program lets a drawing have
CLOSE = 1e-4
DEFAULT_ARROW = 3


def keeps(thing):
    """Whether something can stay that not every drawing has, which is the program's own dimensions."""
    if not isinstance(thing, Dimension) or not isinstance(thing.style, Look) or len(thing.places) != 2:
        return False
    return not isinstance(thing.style, own.Ours) or thing.style.fits(thing.places)


LIMITS = Limits(
    program=PROGRAM,
    unit="in",
    shapes=(Area, Line, Reference, Text),
    styles=tables.STYLES[: tables.NO_OUTLINE],
    in_dots=True,
    fills=tuple(tables.fill(number, Colour()) for number in range(tables.SOLID + 1) if number != tables.HOLLOW),
    palette=tables.PALETTE,
    paper=tables.WHITE,
    layers=0x10000,
    layer_name=raw.MOST_LEVEL,
    hides_layers=False,
    text=raw.MOST_WORDS - 1,
    letters="cp1252",
    length_of=lambda text: width(text) * tables.EM / tables.LETTER,
    points=raw.MOST_POINTS,
    slants=(0, tables.SLANT),
    underlines=True,
    bold=True,
    nested=False,
    furthest=SIZES[-1] / 2,
    keeps=keeps,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    original = native.given_back(original, Document)
    if before and before == original:
        return source.to_bytes(), []
    if source and original.unit != before.unit:
        source = before = None
    kept = _kept(before, original) if before else {}
    # The program only shows the first level, so the layers of other drawings can't be levels.
    levels = {"layers": raw.LEVELS, "hides_layers": True} if original.program == PROGRAM else {}
    real = own.remade(at_real_size(original), kept)
    new = simplify(real, replace(LIMITS, **levels), same=kept)
    if not levels and len(new.layers) > 1:
        new.note(f"layer-changed: {PROGRAM} only shows one level of a building, so all the layers are on that")
    data = _Writer(original, new, source, kept).run()
    return data, new.notes


def _kept(before, original):
    """The records of the objects that are as they were in the file, or have only been moved."""
    were, found, walls = {item.id: item for item in before.objects}, {}, {}
    symbols = {symbol.id for symbol in original.symbols if symbol in before.symbols}
    for item in original.objects:
        old, move = were.get(item.id), (0, 0)
        if old is None or item.word in ("door", "window"):
            continue
        if item.place is not None:
            if replace(item.place, origin=(0, 0, 0)) != Place() or item.place.origin[2]:
                continue
            move = item.place.origin[:2]
        if any(isinstance(shape, Reference) and shape.target not in symbols for shape in item.shapes):
            continue
        if replace(item, place=None, layer=old.layer) == old:
            found[item.id] = old.source.moved(*move) if any(move) else old.source
            if item.word == "wall":
                walls[old.layer, old.source.number] = item.layer, item.place
    for item in original.objects:
        # A door is a place along its wall, so it goes where that does.
        old = were.get(item.id)
        if old is None or item.word not in ("door", "window"):
            continue
        place = walls.get((old.layer, old.source.whole(raw.IN_WALL)))
        if place == (item.layer, item.place) and replace(item, place=None, layer=old.layer) == old:
            found[item.id] = old.source
    return found


class _Writer:
    def __init__(self, original, new, source, kept):
        self.original, self.new, self.source, self.kept = original, new, source, kept
        self.symbols = {symbol.id: symbol for symbol in new.symbols}
        self.layer, self.ink = None, BY_LAYER  # of what's being written
        self.numbers = {}  # for the walls that have moved to another level, as each level counts its own

    def run(self):
        document = Document(self.source.settings if self.source else new_settings())
        count = 0
        for level, items in enumerate(self.level_items()):
            records = document.levels[level] = self.records(items)
            count += len(records)
        if count > raw.MOST_RECORDS:
            raise FormatError(f"That's too many objects for {PROGRAM}: {count}")
        document.settings = self.named(self.sized(document))
        return document.to_bytes()

    def level_numbers(self):
        """Which layer goes on each level."""
        return [number if number in self.new.layers else None for number in range(1, raw.LEVELS + 1)]

    def level_items(self):
        if self.original.program != PROGRAM:
            return [self.new.objects, *[[]] * (raw.LEVELS - 1)]
        levels = [[] for _ in range(raw.LEVELS)]
        for item in self.new.objects:
            levels[(item.layer or min(self.new.layers)) - 1].append(item)
        return levels

    def named(self, settings):
        """The settings with the names of the levels that have another now."""
        settings = bytearray(settings)
        for level, number in enumerate(self.level_numbers()):
            layer = self.new.layers.get(number)
            old = f"Level {level + 1}"
            if (
                layer
                and self.original.program == PROGRAM
                and layer.name not in ("", old, self.name_of(settings, level))
            ):
                place = raw.LEVEL_NAMES + raw.LEVEL_SIZE * level
                name = layer.name.encode("cp1252", "replace")[: raw.MOST_LEVEL]
                settings[place : place + raw.MOST_LEVEL + 1] = name.ljust(raw.MOST_LEVEL + 1, b"\0")
        return bytes(settings)

    def name_of(self, settings, level):
        return Document(bytes(settings)).level_name(level)

    def sized(self, document):
        """The settings with a greatest size that everything is inside, as the program can't show more."""
        reach = 0
        for level in document.levels:
            for record in level:
                reach = max([reach, *(abs(value) for point in record.places() for value in point)])
        settings = bytearray(document.settings)
        (most,) = struct.unpack_from("<f", settings, raw.LARGEST)
        if not 2 * reach <= most:
            size = next((size for size in SIZES if 2 * reach <= size), SIZES[-1])
            struct.pack_into("<f", settings, raw.LARGEST, size)
        return bytes(settings)

    def records(self, items):
        """The records of a level. The ones that were in the file keep their numbers if nothing else has them."""
        found, used, walls, loose = [], set(), {}, []
        for item in items:
            for record in [self.kept[item.id]] if item.id in self.kept else self.shapes(item):
                known = item.id in self.kept and record.number not in used
                if known:
                    used.add(record.number)
                else:
                    loose.append(len(found))
                found.append((record, item.layer, item.id))
        free = max(used, default=0) + 1
        for number, place in enumerate(loose, free):
            record, layer, name = found[place]
            if record.kind == raw.WALL:
                walls[self.came_from(name), record.number] = number
            found[place] = record.numbered(number), layer, name
        records = []
        for record, _, name in found:
            if record.kind in (raw.DOOR, raw.WINDOW):
                wall = self.came_from(name), record.whole(raw.IN_WALL)
                record = record.changed((raw.IN_WALL, struct.pack("<I", walls.get(wall, wall[1]))))
            records.append(record)
        return records

    def came_from(self, name):
        """The level that an object was on in the file."""
        if not self.numbers:
            for level, records in enumerate(self.source.levels):
                self.numbers |= {id(record): level for record in records}
            old = convert(self.source).objects
            self.numbers = {item.id: self.numbers[id(item.source)] for item in old}
        return self.numbers[name]

    # Shapes.

    def shapes(self, item):
        self.layer = item.layer or min(self.new.layers)
        return [record for shape in item.shapes for record in self.shape(shape)]

    def shape(self, shape):
        match shape:
            case Line():
                closed = shape.closed and len(shape.places) > 2
                points = shape.places + (shape.places[:1] if shape.closed and not closed else [])
                return [self.line(points, self.number(shape.pen.colour), self.style(shape.pen), closed=closed)]
            case Area():
                return self.area(shape)
            case Text():
                return self.text(shape)
            case Dimension():
                return [self.dimension(shape)]
            case Reference():
                return self.reference(shape)
        self.new.note(f"object-lost: A {type(shape).__name__.lower()} was left out")
        return []

    def number(self, colour):
        """The place of a colour in the palette."""
        rgb = self.new.rgb(colour, self.layer, self.ink) or tables.BLACK
        return tables.PALETTE.index(rgb) if rgb in tables.PALETTE else BLACK

    def style(self, pen):
        return tables.STYLES.index(pen.dots) if pen.dots in tables.STYLES else 0

    def line(self, points, colour, style, fill=tables.HOLLOW, closed=False):
        head = struct.pack("<BI4BH8x", raw.SHAPE, 0, colour, fill, style, closed, len(points))
        return Record(head + struct.pack(f"<{2 * len(points)}f", *(value for point in points for value in point[:2])))

    def area(self, area):
        (edge,), ink = area.boundaries, self.number(area.fill.colour)
        if len(edge) < 3:
            return []
        # The line round an area is always black, so one of another colour needs a record of its own.
        black = area.pen and not area.open and self.number(area.pen.colour) == BLACK
        style = self.style(area.pen) if black else tables.NO_OUTLINE
        found = [self.line(edge, ink, style, self.fill(area.fill), True)]
        if area.pen and not black:
            found += self.shape(Line(edge, area.pen, not area.open))
        return found

    def fill(self, fill):
        for number in range(tables.SOLID):
            known = tables.fill(number, fill.colour)
            if known and (known.rules, known.dots) == (fill.rules, fill.dots):
                return number
        return tables.SOLID

    def text(self, text):
        words = text.text.encode("cp1252", "replace")[: raw.MOST_WORDS - 1]
        if not words.strip() or not text.height:
            return []
        font = text.font
        height = text.height / tables.CAPITAL
        if self.original.program != PROGRAM and font not in FONTS:
            self.new.note("text-changed: The letters are in another font, as Windows doesn't have theirs")
            font = FONTS[0]
        across = width(text.text, text.bold) * tables.EM * tables.NARROWER.get(font, 1)
        if text.length and across * height > text.length * WIDER:
            # The letters can't be squeezed, so a narrower text has to be smaller to fit.
            self.new.note("text-changed: A text is smaller, as the letters are wider")
            height = text.length / across
        cos, sin = math.cos(text.angle), math.sin(text.angle)
        back = {"left": 0, "centre": 0.5, "right": 1}[text.align] * across * height
        down = tables.UNDER * height
        x, y = text.position[:2]
        corner = x - back * cos + down * sin, y - back * sin - down * cos
        name = font.encode("cp1252", "replace")[: raw.MOST_FONT - 1]
        looks = bytes((self.number(text.pen.colour), text.slant > 0, text.bold, text.underlined))
        record = Record(bytes((raw.TEXT,)).ljust(raw.SIZES[raw.TEXT], b"\0"))
        return [
            record.changed(
                (raw.T_WORDS, words),
                (raw.T_FONT, name),
                (raw.T_COLOUR, looks),
                (raw.T_HEIGHT, float(height)),
                (raw.T_FAMILY, b"\5" if font.startswith("Times") else b"\3"),
                (raw.T_PLACE, struct.pack("<3f", *corner, text.angle)),
            )
        ]

    def dimension(self, shape):
        look = shape.style
        record = Record(bytes((raw.DIMENSION,)).ljust(raw.SIZES[raw.DIMENSION], b"\0"))
        looks = self.number(shape.pen.colour), self.style(shape.pen), look.fill, look.arrow
        return record.changed(
            (raw.M_POINTS, struct.pack("<4f", *(value for point in shape.places for value in point[:2]))),
            (raw.M_COLOUR, bytes((*looks, look.italic, look.bold, look.underlined))),
            (raw.M_HEIGHT, float(look.height)),
            (raw.M_HEIGHT + 4, b"\3"),
        )

    def reference(self, shape):
        """A copy of a symbol, which has all its parts where they are in the drawing."""
        symbol = self.symbols[shape.target]
        place, layer, colour = shape.place, self.layer, self.number(shape.colour)
        items = [
            replace(part, layer=part.layer or layer, place=(part.place or Place()).inside(place))
            for part in symbol.children
        ]
        looks = {"layers": self.new.layers, "palette": tables.PALETTE, "paper": tables.WHITE}
        loose = drawing.Drawing(PROGRAM, items, "in", **looks)
        flat = simplify(loose, LIMITS)
        for note in flat.notes:
            self.new.note(note)
        self.ink = Colour(colour, tables.PALETTE[colour])
        parts = [record for item in flat.objects for record in self.shapes(item)]
        self.layer, self.ink = layer, BY_LAYER
        parts = [part for part in parts if part.kind in (raw.SHAPE, raw.TEXT)]
        points = [_back(place, point) for part in parts for point in part.places()]
        if not points:
            return []
        if len(parts) > raw.MOST_PARTS:
            self.new.note("symbol-changed: A symbol with too many parts became loose shapes")
            return parts
        xs, ys = zip(*points, strict=True)
        corners = (min(xs), max(ys)), (max(xs), max(ys)), (min(xs), min(ys))
        box = [place.point(corner)[:2] for corner in corners]
        # How big it is goes by the sides of the sheet, whichever way it's turned.
        xs, ys = zip(*(place.point((x, y))[:2] for x in (min(xs), max(xs)) for y in (min(ys), max(ys))), strict=True)
        sizes = max(xs) - min(xs), max(ys) - min(ys)
        name = (symbol.name or shape.name).encode("cp1252", "replace")[: raw.NAMED - 1]
        record = Record(bytes((raw.SYMBOL,)).ljust(raw.SIZES[raw.SYMBOL], b"\0"), tuple(parts))
        return [
            record.changed(
                (raw.COUNTS[raw.SYMBOL], struct.pack("<H", len(parts))),
                (raw.BOX, struct.pack("<6f", *(value for point in box for value in point))),
                (raw.P_COLOUR, _looks_of(parts)),
                (raw.P_WIDTH, struct.pack("<2f", *sizes)),
                (raw.NAMES[raw.SYMBOL], name),
            )
        ]


def _looks_of(parts):
    """The colour, line style and fill of a symbol, which are only its parts' own if they aren't all the same."""
    found = []
    for place in (raw.S_COLOUR, raw.S_LINE, raw.S_FILL):
        values = {part.data[place] for part in parts if part.kind == raw.SHAPE}
        found.append(values.pop() if len(values) == 1 else tables.OWN)
    return bytes((found[0], tables.OWN, *found[1:]))


def _back(place, point):
    """Where a point of a copy is in its symbol."""
    x, y = point[0] - place.origin[0], point[1] - place.origin[1]
    (a, b), (c, d) = place.x[:2], place.y[:2]
    size = a * d - b * c
    return (x * d - y * c) / size, (y * a - x * b) / size


def new_settings():
    """The start of a drawing that the program hasn't made. It has no styles of walls or doors to draw with."""
    settings = bytearray(raw.START)
    settings[: len(raw.MAGIC)] = raw.MAGIC
    settings[raw.VERSION] = 200
    for level in range(raw.LEVELS):
        place = raw.LEVEL_NAMES - 5 + raw.LEVEL_SIZE * level
        struct.pack_into("<Bf", settings, place, 1, 96)
        settings[place + raw.LEVEL_SIZE - 1] = 7
    struct.pack_into("<2f", settings, raw.GRID, 12, SIZES[0])
    return bytes(settings)
