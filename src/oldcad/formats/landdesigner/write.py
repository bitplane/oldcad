"""Turns a general drawing into a LandDesigner file.

Whatever hasn't changed since it was read keeps its item, and something that was only moved does too, with a new place
in it. Anything else becomes what comes nearest to it in a garden: lines are the program's marker lines, walls are
stone walls, areas are the surface with the nearest colour, and texts are notes without an arrow.
"""

import base64
import itertools
import math
import struct
import zlib
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.landdesigner import document as raw
from oldcad.formats.landdesigner import own, tables
from oldcad.formats.landdesigner.convert import EDGE, LEADING, LOT, PROGRAM, convert, dot_of
from oldcad.formats.landdesigner.document import Document, Geometry, Item
from oldcad.model.buildings import Wall
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Arc, Area, Dimension, Ellipse, Fill, Line, Place, Text
from oldcad.shared import arial, native
from oldcad.shared.gardens import WALL, corners_of, pairs, round_corners, start_of, with_walls
from oldcad.shared.simplify import Limits, at_real_size, simplify

MOST_POINTS = 200  # in an item of ours, which the program is known to open
MOST_WORDS = 300
MOST_ITEMS = 0xFFFF
SMALLEST, BIGGEST = 5, 1000  # feet, that the program lets a side of the lot be
WALL_HEIGHT = 3
ARIAL = b"Arial".ljust(32, b"\0")
TAPE_LETTERS = 10  # dots
TAPE_LIMITS = struct.pack("<7f", *[1 / 12, 0] * 3, 0)
SIZES = 0.01, 1e5  # what an item of ours can be made into with the mouse
CLOSE = 1e-6
NUMBER = 320  # of the first material of an item
USUAL = [(key, bytes(4)) for key in (0x7DD, 0x7D3, 0x7D4, 0x7E1)]
SURFACES = [surface for surface in tables.SURFACES if surface.material]
LINES = {title: rgb for title, rgb in tables.LINES.items() if not title.startswith("Fences/")}
ALWAYS = "BTWCamera", "BTWCompass"  # which every file has

# A new lot, as the program makes it.
SETTINGS = [
    (0x7D5, bytes.fromhex("0000640000000000")),
    (0x7E5, struct.pack("<I", 4)),
    (0x7E6, struct.pack("<f", 20)),
    (0x7ED, bytes.fromhex("815510c2cef499c0")),
    (0x7EE, bytes.fromhex("c8539240c8539240")),
    (0x7F0, struct.pack("<f", 38)),
]
MIDDLE = struct.pack("<IIHII20x", 1, 0, 0, 1, 3)
WALK = struct.pack("<3f8I", 8, 1 / 6, 5000, 0, 1, 1, 0x3F800000, 0x41200000, 0, 0, 0)
SOIL = "Materials/Exterior/Ground/Default Ground/Dirt 03"
# How the program's tabs and buttons were left.
REST = zlib.decompress(
    base64.b85decode(
        "c-pO#K@!3s3`IkVm8Ba`;JV`#?9DuiH*NWfW1v4Q7&DW?yoTgY0wS<e_G|W=eC&~ZlG;L9w`?tcl6ZA^FAolA6Q^a5busbC8wu~`55N3Y"
        "Cq6BI>yAf`nwPS-b<x8_`0T`=NAxGI|9j@{^m-ZKVK7fmKZ{p~PY#a*b#bB9%;%qV?LXF^L^v*lGA_sYdZy*ghH74~wRI($=6W7GCjKLm"
    )
)


def keeps(thing):
    """Whether something odd can stay: a tape measure, or a whole circle or ellipse, which becomes a line with many
    sides."""
    if isinstance(thing, Dimension):
        return isinstance(thing.style, own.Tape) and thing.style.fits(thing.places)
    return isinstance(thing, (Arc, Ellipse)) and abs(thing.end - thing.start) >= math.tau - 1e-9


LIMITS = Limits(
    program=PROGRAM,
    unit="ft",
    shapes=(Area, Line, Text),
    fills=(Fill(),),
    paper=tables.SOIL,
    layers=1,
    layer_name=0,
    hides_layers=False,
    text=MOST_WORDS,
    letters="cp1252",
    aligns=("left",),
    length_of=lambda text: arial.width(text) / arial.LETTER,
    line_spacing=True,
    bold=True,
    underlines=True,
    slants=(0, arial.SLANT),
    turned_text=False,
    wide_lines=True,
    points=MOST_POINTS,
    furthest=1e5,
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
    walls = {item.id: item.trade for item in original.everything() if isinstance(item.trade, Wall)}
    flat = own.remade(at_real_size(original), kept)
    flat = replace(flat, objects=[with_walls(item, kept) for item in flat.objects])
    new = simplify(flat, LIMITS, same=kept)
    return _Writer(original, new, source, kept, walls).run(), new.notes


def _kept(before, original):
    """The items of the objects that are as they were in the file, or have only been moved."""
    found = {}
    for old, item in pairs(before.objects, original.objects):
        if old.source is None:
            if item == old:
                found[item.id] = None  # the lot
            continue
        same = _same(old, item)
        if same is not None:
            found[item.id] = same
    return found


def _same(old, item, outer=(0, 0)):
    """The item for an object, with everything in it. It's None if more than its place has changed."""
    across, up = outer
    if item.place is not None:
        if replace(item.place, origin=(0, 0, 0)) != Place() or item.place.origin[2]:
            return None
        across, up = across + item.place.origin[0], up + item.place.origin[1]
    if replace(item, place=None, children=old.children) != old:
        return None
    both = pairs(old.children, item.children)
    if len(both) != len(item.children):
        return None
    inner = [_same(was, now, (across, up)) for was, now in both]
    if None in inner:
        return None
    source = old.source
    if across or up:
        x, z, y = source.geometry.centre
        source = replace(source, geometry=replace(source.geometry, centre=(x + across, z, y - up)))
    if inner == source.members:
        return source
    settings = [(key, value) for key, value in source.items if not isinstance(value, Item)]
    if len(inner) != len(source.members):
        # The number of things in a group is at the end of this one.
        settings = [
            (key, value[:-4] + struct.pack("<I", len(inner)) if key == raw.COUNT else value) for key, value in settings
        ]
    return replace(source, items=[*settings, *((raw.MEMBER, member) for member in inner)])


class _Writer:
    def __init__(self, original, new, source, kept, walls):
        self.original, self.new, self.source = original, new, source
        self.kept, self.walls = kept, walls
        self.move = 0, 0
        self.size = 100, 100

    def run(self):
        objects = [item for item in self.new.objects if self.kept.get(item.id, True) is not None]
        objects = [item for item in objects if self.original.program != PROGRAM or item.word not in (LOT, "compass")
                   or item.id in self.kept]  # fmt: skip
        if self.source:
            self.size = self.source.size
        elif not self.old_lot():
            self.place(objects)
        found = self.source or self.empty()
        self.dot = dot_of(found)
        items = []
        for item in objects:
            if item.id in self.kept:
                items.append(self.kept[item.id])
                continue
            for shape in item.shapes:
                items += self.shape(shape, item.word)
        there = {item.kind for item in items}
        items += [item for item in found.items if item.kind in ALWAYS and item.kind not in there]
        if len(items) > MOST_ITEMS:
            raise FormatError(f"That's too many items for {PROGRAM}: {len(items)}")
        return replace(found, lists=(items, [])).to_bytes()

    # The lot.

    def empty(self):
        """A file with only a lot, and what's always on one."""
        wide, deep = self.size
        ground = Item(raw.GROUND, "Ground", materials=[(NUMBER, SOIL)], settings=_surface_settings(), usual=5)
        limits = struct.pack("<7f", 0, -1, -1, -1, -1, -1, 0)
        ground.geometry = Geometry(
            "BTWGrobj", size=(0, 0, 0), drawn=(0, 0, 0), limits=limits, rest=bytes(12) + b"\2\0", shown=(0, 0, 0)
        )
        ground.numbers = struct.pack("<30xI", 1)
        small = min(1, max(wide, deep) / 100)
        size = 9 * small, 0.01, 6 * small
        camera = _fixed("BTWCamera", "Camera", (wide / 2, 5, deep), size, -math.pi, (3, 2))
        size = 12 * small, 0.01, 18 * small
        compass = _fixed("BTWCompass", "Compass", (wide, 0, deep), size, math.pi, (2, 3))
        return Document(
            settings=SETTINGS,
            size=self.size,
            middle=MIDDLE,
            picture="tropical.jpg",
            sound="Foot Steps",
            walk=WALK,
            ground=ground,
            profile=[(0, 0), (wide / 2, 0), (wide, 0)],
            lists=([camera, compass], []),
            rest=REST,
        )

    def old_lot(self):
        """Whether the drawing came from the program, and still has the lot, even if nothing else is left of its file."""
        for item in self.original.objects if self.original.program == PROGRAM else ():
            if item.word == LOT and item.shapes and isinstance(item.shapes[0], Area):
                xs, ys = zip(*item.shapes[0].boundaries[0], strict=True)
                if max(xs) > 0 and max(ys) > 0:
                    self.size = max(xs), max(ys)
                    return True
        return False

    def place(self, objects):
        """Make a lot that everything fits on, which starts at 0."""
        points = [point for item in objects for shape in item.shapes for point in corners_of(shape)]
        if not points:
            return
        xs, ys = zip(*points, strict=True)
        left, low, right, high = min(xs), min(ys), max(xs), max(ys)
        self.move, free = start_of((left, low, right, high))
        if any(self.move):
            self.new.note("place-changed: Everything was moved to the corner of a lot")
        self.size = tuple(
            max(SMALLEST, math.ceil(most + by + free)) for most, by in zip((right, high), self.move, strict=True)
        )
        if max(self.size) > BIGGEST:
            self.new.note(f"scale-info: The program itself doesn't make a lot longer than {BIGGEST} feet")

    def at(self, point):
        """A place on the lot, whose y goes down."""
        return point[0] + self.move[0], self.size[1] - point[1] - self.move[1]

    # Items.

    def shape(self, shape, kind):
        match shape:
            case Line():
                return self.line(shape, kind)
            case Arc() | Ellipse():
                return self.line(Line(round_corners(shape), shape.pen, True), kind)
            case Area():
                return self.area(shape, kind)
            case Text():
                return self.text(shape)
            case Dimension():
                return self.tape(shape)
        self.new.note(f"object-lost: A {type(shape).__name__.lower()} was left out")
        return []

    def rgb(self, colour):
        return self.new.rgb(colour, next(iter(self.new.layers))) or tables.BLACK

    def line(self, line, kind):
        points = [self.at(point) for point in line.points]
        points += points[:1] if line.closed else []
        points = [
            point for place, point in enumerate(points) if not place or math.dist(point, points[place - 1]) > CLOSE
        ]
        if len(points) < 2:
            self.new.note("line-lost: A line too short for the program was left out")
            return []
        wide = line.pen.width or self.dot * max(1, line.pen.weight)
        wall = self.walls.get(int(kind.removeprefix(WALL))) if kind.startswith(WALL) else None
        if wall:
            self.new.note("building-changed: The walls are garden walls")
            high = (wall.height or WALL_HEIGHT) * UNITS.get(self.original.unit, 1) / UNITS["ft"]
            material = [(NUMBER, "Materials/Exterior/Surface/Stone/Ashlar Stone")]
            return [
                Item(
                    "BTWWallExt",
                    "Walls/Exterior/Ashlar Stone Wall",
                    _outline(raw.POINTS[0], points, high, wide, (1, 12, 0)),
                    material,
                    _surface_settings(),
                    usual=5,
                )
            ]
        self.new.note("colour-changed: Lines have the nearest colour of the program's marker lines")
        rgb = self.rgb(line.pen.colour)
        title = min(LINES, key=lambda title: math.dist(LINES[title], rgb))
        shown = (1, 21, 0) if title.startswith("Plumbing/") else (64, 19, 0)
        return [Item("BTWMarkerLine", title, _outline(raw.POINTS[0], points, 0.01, wide, shown), settings=USUAL)]

    def area(self, area, kind):
        (edge,) = area.boundaries
        rgb = self.rgb(area.fill.colour)
        if rgb in (tables.WHITE, tables.SOIL):
            self.new.note("fill-info: Areas with the colour of the paper don't hide what's behind them")
            around = Line(edge, area.pen, not area.open) if area.pen and isinstance(edge, list) else edge
            return self.shape(around, kind) if area.pen else []
        points = [self.at(point) for point in (edge if isinstance(edge, list) else round_corners(edge))]
        near = min(SURFACES, key=lambda surface: math.dist(surface.rgb, rgb))
        self.new.note("fill-changed: Areas are the surface with the nearest colour, and its own line round it")
        geometry = _outline(raw.POINTS[1], [*points, points[0]], near.height, None, near.shown)
        return [Item(raw.GROUND, near.title, geometry, [(NUMBER, near.material)], _surface_settings(), usual=5)]

    def text(self, text):
        words = text.text.replace("\t", " ").rstrip()
        if not words.strip() or not text.height:
            return []
        self.new.note("text-changed: Texts are notes, which have one size on the screen and hide what's behind them")
        lines = words.split("\n")
        dots = self.dots(text.height)
        size = dots * self.dot
        x, y = self.at(text.position)
        x, y = x - EDGE * self.dot, y + size * (LEADING * len(lines) - 1) + EDGE * self.dot / 2
        looks = bytes([255 * bool(text.slant), text.underlined, 0, 0, 3, 2, 1, 0x22])
        font = struct.pack("<5i", -dots, 0, 0, 0, 700 if text.bold else 400) + looks + ARIAL
        font += bytes([*self.rgb(text.pen.colour), 0, *tables.SOIL, 0, 0, 0, 0, 0, 0])
        data = "\r\n".join(lines).encode("cp1252", "replace") + b"\0"
        settings = [(raw.TEXT, data), (raw.ARROW, bytes(4)), (raw.FONT, font), *USUAL]
        # The place of a note is the end of its arrow, even if that isn't drawn.
        geometry = _outline(raw.POINTS[0], [(x - 20 * self.dot, y), (x, y)], 1, 1, (32, 0, 0))
        return [Item("BTWMeasurementObject", "Label/No Arrow", geometry, settings=settings, usual=7)]

    def dots(self, height):
        """The size of letters on the screen."""
        return max(1, round(height / arial.CAPITAL / self.dot))

    def tape(self, shape):
        """A tape measure, which the program writes the length on."""
        points = [self.at(point) for point in shape.places]
        geometry = replace(_outline(raw.POINTS[0], points, 0.01, 0.01, (32, 0, 0)), limits=TAPE_LIMITS)
        dots = self.dots(shape.style.height)
        # The program's own are always the same size, and smaller ones are hard to read.
        font = struct.pack("<5i8x", -max(dots, min(TAPE_LETTERS, 2 * dots)), 0, 0, 0, 0) + ARIAL
        font += bytes([*self.rgb(shape.pen.colour), 0, *tables.WHITE, 0, 0, 0, 0, 0])
        return [
            Item("BTWMeasurementObject", "Label/Tape Measure", geometry, settings=[(raw.FONT, font), *USUAL], usual=5)
        ]


def _surface_settings():
    return [(raw.MATERIALS, struct.pack("<3I", 1, NUMBER, 1)), *USUAL]


def _fixed(kind, title, centre, size, angle, drawn):
    """Something that's always on the plan."""
    wide, deep = drawn
    limits = struct.pack("<6fI", wide, wide, 0.083333, 0, deep, deep, 1)
    first = struct.pack("<2x3fx", wide, 0, deep)
    geometry = Geometry(raw.PLAIN[0], centre, size, angle, limits, first, (wide, 0, deep), rest=bytes(14))
    geometry.shown = 16, 0, 0
    settings = [(key, struct.pack("<I", key == 0x7D4)) for key, _ in USUAL]
    return Item(kind, title, geometry, settings=settings)


def _outline(kind, points, high, wide, shown):
    """The geometry of a line with a width, or of an area if it has none."""
    xs, ys = zip(*points, strict=True)
    x, y = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    size = max(max(xs) - min(xs), SIZES[0]), high, wide or max(max(ys) - min(ys), SIZES[0])
    parts = [("BTWLineSegment", [(a - x, b - y), (c - x, d - y)]) for (a, b), (c, d) in itertools.pairwise(points)]
    limits = struct.pack("<7f", *SIZES * 3, 0)
    return Geometry(kind, (x, high / 2, y), size, 0, limits, drawn=size, parts=parts, shown=shown)
