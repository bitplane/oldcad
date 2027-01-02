"""Turns a general drawing into a 3D Home Architect plan.

Whatever hasn't changed since it was read keeps its record, so the parts of a house are still that. In a new plan walls
are walls and texts are texts, and lines, arcs and circles become the symbols of furniture, as those are the only
things in the program that can have any shape.
"""

import itertools
import math
import struct
from collections import Counter
from dataclasses import replace

from oldcad.formats.homearchitect import document as raw
from oldcad.formats.homearchitect import own, tables
from oldcad.formats.homearchitect.convert import PROGRAM, SHOWN, SIXTEENTHS, convert, is_shown
from oldcad.formats.homearchitect.document import Document, Record
from oldcad.model.buildings import Storey, Wall
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import BY_LAYER, Arc, Dimension, Line, Lines, Place, Text
from oldcad.shared import curves, native
from oldcad.shared.arial import width  # of the letters of Arial
from oldcad.shared.extent import points_of
from oldcad.shared.simplify import Limits, at_real_size, simplify
from oldcad.shared.walls import joined

COLOURS = tables.PALETTE[3:]  # the ones that the program lets something have
MOST_PARTS = 1000  # bytes in one symbol, which is about as many as there are in the ones that come with the program
MANY = 200  # things that get a symbol each, before several share one
CLOSE = 0.01  # inches between the ends of two walls that meet
STEP = math.radians(15)  # the program only has walls at these angles
DRIFT = 0.1  # inches that the end of a wall can be away from such an angle
SAME_FLOOR = 48  # inches between the levels of two buildings on one plan
USUAL_HEIGHT, USUAL_DOOR = 96, 80  # of a wall, and of a door
ROOMY = 1.05  # how much room a text has, for how long it is
OTHER = {raw.FIXTURE: 0, raw.FURNITURE: 101}  # kinds of symbols that aren't anything special
USUAL_LEAF = 0x16  # how thick a door is, in sixteenths
EDGE = 0.5  # what a symbol with no size is given on each side
USUAL_SCALE = 2.164  # pixels to an inch
ROUND = math.tau * (1 - 1e-9)
USUAL_DEPTH, USUAL_TOP = 0x180, 0x240  # of furniture, in sixteenths


def keeps(thing):
    """Whether something can stay that not every drawing has, which is the program's own dimensions."""
    return isinstance(thing, Dimension) and isinstance(thing.style, own.Ours) and thing.style.fits(thing.places)


LIMITS = Limits(
    program=PROGRAM,
    unit="in",
    shapes=(Arc, Line, Lines, Text),
    palette=(*COLOURS, tables.WHITE),  # as what has the colour of the paper doesn't show
    paper=tables.WHITE,
    layers=0x10000,
    layer_name=0,
    hides_layers=False,
    text=200,
    letters="cp1252",
    aligns=("left", "centre", "right"),
    length_of=lambda text: width(text) * tables.EM / tables.LETTER,
    turned_text=(0,),
    several=True,
    furthest=30000,
    keeps=keeps,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    original = native.given_back(original, Document)
    if before and before == original and not source.problem:
        return source.to_bytes(), []
    if before and original.unit != before.unit:
        source = before = None
    kept = _kept(before, original) if before else {}
    real = at_real_size(original)
    levels = {}
    if not source:
        real = replace(real, objects=_level(real.objects, levels))
    walls = {} if source else _walls(real, levels)
    fittings = _fittings(real, walls, levels)
    seen = {number: layer.visible for number, layer in real.layers.items()}
    # The layers that it has by itself don't lose anything.
    real = replace(real, layers={number: _plain(layer) for number, layer in real.layers.items()})
    same = [*kept, *walls, *fittings]
    real, height = own.remade(real, same, source and source.number(raw.NUMBER_HEIGHT))
    new = simplify(real, LIMITS, same=same)
    return _Writer(new, source, before, kept, walls, fittings, seen, height).run(), new.notes


def _plain(layer):
    if layer.name != tables.LAYERS.get(layer.number):
        return layer
    usual = tables.colour(3) if layer.number in tables.SAME_COLOURS else layer.colour
    return replace(layer, name="", colour=usual)


def _kept(before, original):
    """The records of the objects that are as they were in the file, or have only been moved."""
    were, found = {item.id: item for item in before.objects}, {}
    symbols = {symbol.id for symbol in original.symbols if symbol in before.symbols}
    for item in original.objects:
        old = were.get(item.id)
        if old is None:
            continue
        if any(getattr(shape, "target", None) not in symbols | {None} for shape in item.shapes):
            continue
        record, *_ = _records(old)
        if item == old:
            found[item.id] = record
        elif item.place and record.kind in raw.MOVABLE and replace(item, place=old.place) == old:
            move = item.place.origin
            if replace(item.place, origin=(0, 0, 0)) == Place() and not move[2]:
                found[item.id] = record.moved(*move[:2])
    # What's in a wall goes with it.
    for item in before.objects:
        if isinstance(item.source, tuple) and item.id in found and item.id - item.source[1] not in found:
            del found[item.id]
    # The program can't open a plan where a dimension is for something that isn't there.
    walls = {record.whole(raw.W_NUMBER) + 1 for record in found.values() if record.kind == raw.WALL}
    holes = all(item.id in found for item in before.objects if isinstance(item.source, tuple))
    for number, record in list(found.items()):
        if record.kind == raw.DIMENSION:
            places = (raw.M_MARKS + raw.MARK * count + raw.M_TO for count in range(record.whole(raw.M_COUNT)))
            if not all(holes if to > raw.FIRST_HOLE else to in walls or not to for to in map(record.whole, places)):
                del found[number]
    return found


def _records(item):
    return item.source if isinstance(item.source, tuple) else (item.source,)


def _level(items, levels, above=None, floor=None):
    """Objects where walls and what's in them aren't inside anything, as a plan is one list of things.

    The level of the storey that each was in goes in `levels`, by the number of the object.
    """
    found = []
    for item in items:
        if above is not None:
            place = item.place.inside(above.place) if item.place and above.place else item.place or above.place
            layer = above.layer if item.layer is None else item.layer
            item = replace(item, place=place, layer=layer, visible=item.visible and above.visible)
        on = item.trade.level if isinstance(item.trade, Storey) else floor
        levels[item.id] = on
        if _has_walls(item):
            if item.shapes or not item.children:
                found.append(replace(item, children=[]))
            found += _level(item.children, levels, item, on)
        else:
            found.append(item)
    return found


def _has_walls(item):
    return isinstance(item.trade, Wall) or any(map(_has_walls, item.children))


def _walls(original, levels):
    """The walls of a drawing that can be the program's own, in inches. They're all on one floor, as a file is."""
    size = UNITS.get(original.unit, 1) / UNITS["in"]
    found, inches = {}, Place(x=(size, 0, 0), y=(0, size, 0), z=(0, 0, size))
    for item in original.objects:
        wall = item.trade
        layer = original.layers.get(item.layer)
        if not isinstance(wall, Wall) or not wall.length or not item.visible or layer and not layer.visible:
            continue
        try:
            wall = wall.moved(item.place.inside(inches) if item.place else inches)
        except ValueError:
            continue  # it leans, or it's stretched
        angle = math.atan2(wall.end[1] - wall.start[1], wall.end[0] - wall.start[0])
        off = math.remainder(angle, STEP)
        if wall.length > 1 and abs(off) * wall.length < DRIFT and 0 < wall.thickness * SIXTEENTHS < 0x8000:
            if abs(off) > 1e-4:
                x, y = wall.start[:2]
                end = x + wall.length * math.cos(angle - off), y + wall.length * math.sin(angle - off)
                wall = replace(wall, end=(*end, *wall.end[2:]))
            found[item.id] = wall
    floors = {levels.get(name) for name in found} - {None}
    if floors:
        main = min(floors, key=abs)
        found = {
            name: wall
            for name, wall in found.items()
            if levels.get(name) is None or abs(levels[name] - main) * size < SAME_FLOOR
        }
    return joined(found, CLOSE)


def _points(shape):
    return curves.flatten(shape, 1) if isinstance(shape, Arc) else points_of(shape)


def _fittings(original, walls, levels):
    """The doors and windows that are the ones in those walls: the wall and its opening, and how a door opens."""
    found, taken, size = {}, set(), UNITS.get(original.unit, 1) / UNITS["in"]
    for item in original.objects:
        if item.word not in ("door", "window") or item.trade:
            continue
        points = [point for shape in item.shapes for point in _points(shape)]
        points = [item.place.point(point) for point in points] if item.place else points
        points = [(x * size, y * size) for x, y, *_ in points]
        for name, wall in walls.items():
            if levels.get(name) != levels.get(item.id):
                continue
            (x, y), way = wall.start, [(b - a) / wall.length for a, b in zip(wall.start, wall.end, strict=True)]
            at = [((u - x) * way[0] + (v - y) * way[1], (v - y) * way[0] - (u - x) * way[1]) for u, v in points]
            for place, hole in enumerate(wall.openings):
                first, last, room = hole.along, hole.along + hole.width, wall.thickness
                if item.word != hole.kind or (name, place) in taken or not at:
                    continue
                if not all(first - room < along < last + room for along, _ in at):
                    continue
                side, out = max(((up > 0, abs(up)) for _, up in at), key=lambda end: end[1])
                door = None
                if item.word == "door" and out > wall.thickness:
                    tips = [along - first > hole.width / 2 for along, up in at if abs(up) > out * 0.98]
                    far = all(tips)
                    door = raw.HINGED if far or not any(tips) else raw.DOUBLE, not side, far
                elif out > wall.thickness:
                    continue
                found[item.id] = name, place, door
                taken.add((name, place))
                break
            if item.id in found:
                break
    return found


class _Writer:
    def __init__(self, new, source, before, kept, walls, fittings, visible, height):
        self.visible = visible  # for each layer that was read
        self.new, self.source, self.before, self.kept, self.walls = new, source, before, kept, walls
        self.fittings = fittings
        self.settings = bytearray(source.settings if source else new_settings(new))
        if height:
            struct.pack_into("<H", self.settings, raw.NUMBER_HEIGHT, height)
        self.records = []
        self.count = 0  # the objects so far

    def run(self):
        document = Document(b"", [], [], [], self.source.extra if self.source else Document.extra)
        if self.source:
            self.keep(document)
            self.count = 1 + max(
                (record.whole(raw.O_NUMBER) for record in self.records if record.kind == raw.OBJECT), default=-1
            )
        elif self.walls:
            self.add_walls()
        own = {*self.kept, *self.walls, *self.fittings}
        loose = [item for item in self.new.objects if item.id not in own]
        loose = [item for item in map(self.seen, loose) if item.shapes]
        self.choose_colours(loose)
        self.add(loose)
        document.records = self.records
        self.count_up()
        document.settings = bytes(self.settings)
        return document.to_bytes()

    def show(self, layer, visible=True):
        """Show or hide everything of one kind."""
        if is_shown(self.settings, layer) == visible:
            return
        if layer not in SHOWN:
            self.new.note(f"layer-changed: {PROGRAM} can't hide {tables.LAYERS[layer].lower()}")
            return
        place, bit = SHOWN[layer]
        self.settings[place] ^= bit

    def show_with(self, layer):
        """Show one kind of thing, as there's a new one of it."""
        if self.source and not is_shown(self.settings, layer) and any(i.layer == layer for i in self.before.objects):
            self.new.note("layer-changed: Something hidden shows now, as something new is of the same kind")
        self.show(layer)

    def count_up(self):
        """What the settings say about the numbers of things, which the program makes its tables from."""
        corners = sum(record.kind == raw.CORNER for record in self.records)
        struct.pack_into("<H", self.settings, raw.CORNERS, corners)
        for kind, (place, many, slots, free, last) in raw.NUMBERED.items():
            lists = [self.records, self.source.records if self.source else []]
            used, before = ([record.data[place] for record in found if record.kind == kind] for found in lists)
            if kind != raw.ROOM:
                used, before = ([record.whole(place) for record in found if record.kind == kind] for found in lists)
            if self.source and used == before:
                continue
            most = max(used, default=-1)
            values = {
                many: len(used),
                slots: max(most + 1, struct.unpack_from("<H", self.settings, slots)[0]),
                free: next(number for number in itertools.count() if number not in used),
                last: most & 0xFFFF,
            }
            for where, value in values.items():
                if where is not None:
                    struct.pack_into("<H", self.settings, where, value)

    # What was in the file.

    def keep(self, document):
        """The records of what's the same, and the ones that aren't for anything in the drawing."""
        source, known = self.source, {item.id for item in self.before.objects}
        gone, objects = set(), set()
        for number, record in enumerate(source.records, 1):
            if record.kind == raw.WALL and number not in self.kept:
                gone.add(record.whole(raw.W_NUMBER) + 1)
            if record.kind == raw.OBJECT and number not in self.kept:
                objects.add(raw.BESIDE_FIRST + 1 + record.whole(raw.O_NUMBER))
        left = False
        for number, record in enumerate(source.records, 1):
            owner = number - 1 if record.is_symbol else number
            left = owner in known and owner not in self.kept if record.kind != raw.LANDING_EDGE else left
            if left:
                continue
            record = self.kept.get(number, record)
            if record.kind == raw.OBJECT:
                # It isn't beside anything that has gone.
                links = [place for place in raw.O_BESIDE if record.whole(place) in gone | objects]
                record = record.changed(*((place, b"\0\0") for place in links))
            self.records.append(record)
        document.signs = source.signs
        first = len(source.records) + 1
        follows = True
        for number, record in enumerate(source.electrical, first):
            if number not in self.kept or record.whole(raw.E_WALL) in gone:
                follows = False
                continue
            if not follows:
                record = record.changed((raw.E_FIRST, b"\1\0"))
            document.electrical.append(record)
            follows = True
        for number, layer in self.new.layers.items():
            old = self.before.layers.get(number)
            if old and self.visible.get(number, old.visible) != old.visible:
                self.show(number, self.visible[number])
            if old and layer.colour != old.colour and number in tables.COLOUR_PLACES:
                self.settings[raw.COLOURS + tables.COLOUR_PLACES[number]] = self.number(layer.colour, number)

    # Walls.

    def add_walls(self):
        """The walls, after the corners that they have."""
        corners = []
        for wall in self.walls.values():
            for end in (wall.start, wall.end):
                if not any(math.dist(end[:2], corner) < CLOSE for corner in corners):
                    corners.append(end[:2])
        heights = Counter(round(wall.height * SIXTEENTHS) for wall in self.walls.values())
        height = heights.most_common(1)[0][0] if heights else 0
        if 0 < height < 0x8000:
            struct.pack_into("<H", self.settings, raw.HEIGHT, height)
        if len(heights) > 1:
            self.new.note("building-changed: Every wall has the same height now")
        for number, (x, y) in enumerate(corners):
            self.records.append(_record(raw.CORNER, (raw.PLACE, struct.pack("<2dH", x, y, number))))
        for number, (name, wall) in enumerate(self.walls.items()):
            self.add_wall(number, wall, corners, self.hung(name))
        inks = {tables.WALLS: Counter(), tables.DOORS: Counter(), tables.WINDOWS: Counter()}
        for item in self.new.objects:
            layer = tables.WALLS
            if item.id in self.fittings:
                layer = tables.DOORS if item.word == "door" else tables.WINDOWS
            elif item.id not in self.walls:
                continue
            pens = [pen for shape in item.shapes if (pen := getattr(shape, "pen", None))]
            inks[layer].update(self.number(pen.colour, item.layer) for pen in pens[:1])
        for layer, found in inks.items():
            if found:
                self.settings[raw.COLOURS + tables.COLOUR_PLACES[layer]] = found.most_common(1)[0][0]

    def hung(self, name):
        """How each door in a wall opens, by its place in the wall's list."""
        return {place: door for wall, place, door in self.fittings.values() if wall == name and door}

    def add_wall(self, number, wall, corners, hung):
        (x, y), (u, v) = wall.start[:2], wall.end[:2]
        angle = round(math.atan2(v - y, u - x) / STEP) * 15
        a, b = math.cos(math.radians(angle)), math.sin(math.radians(angle))
        a, b = round(a, 15) + 0.0, round(b, 15) + 0.0
        ends, between = [0, 0], []
        for place, corner in enumerate(corners, 1):
            along, off = (corner[0] - x) * a + (corner[1] - y) * b, (corner[1] - y) * a - (corner[0] - x) * b
            if abs(off) < CLOSE and -CLOSE < along < wall.length + CLOSE:
                if along < CLOSE:
                    ends[0] = place
                elif along > wall.length - CLOSE:
                    ends[1] = place
                else:
                    between.append(place)
        joints = [*ends, *between, 0]
        way = _way(angle)
        self.records.append(
            _record(
                raw.WALL,
                (raw.PLACE, struct.pack("<2d", x, y)),
                (raw.WAY, struct.pack("<3dhH", a, b, wall.length, way, round(wall.thickness * SIXTEENTHS))),
                (raw.W_NUMBER, struct.pack("<H", number)),
                (raw.W_FLAGS + 1, b"\1\1"),
                (raw.W_CORNERS, struct.pack(f"<{len(joints)}H", *joints)),
            )
        )
        for place, hole in enumerate(wall.openings):
            self.records.append(self.opening(hole, angle, hung.get(place)))

    @staticmethod
    def kind_of(hole):
        """What the program has for a door, if it's known how it opens: its kind, its side and its hinge."""
        swing = hole.swing
        both = swing and len(swing.hinges) > 1
        kinds = {"hinged": raw.DOUBLE if both else raw.HINGED, "sliding": raw.SLIDING, "folding": raw.BIFOLD}
        kind = {**kinds, "garage": raw.GARAGE}.get(hole.opens)
        if kind is None or not swing and hole.opens != "sliding":
            return None
        return kind, bool(swing and swing.right), bool(swing and swing.hinges == (True,))

    def opening(self, hole, angle, door):
        places = struct.pack("<2d", hole.along + hole.width / 2, hole.width)
        top = struct.pack("<H", _whole(hole.sill + (hole.height or USUAL_DOOR)))
        if hole.kind == "window":
            sill = struct.pack("<H", _whole(hole.sill))
            more = (raw.I_SILL, sill), (raw.D_OUTSIDE, bytes.fromhex("040000ff00ff0000ffffff0000ff"))
            return _record(raw.WINDOW, (raw.ALONG, places), (raw.D_HEIGHT, top), *more)
        kind, right, far = self.kind_of(hole) or door or (raw.DOORWAY, False, False)
        way = _way(angle + (-90 if right else 90)) if kind in (raw.HINGED, raw.DOUBLE) else 0
        more = struct.pack("<4Hh2B", USUAL_LEAF, far, right, kind, way, 0, 0xFF)
        return _record(
            raw.DOOR,
            (raw.ALONG, places),
            (raw.D_HEIGHT, top),
            (raw.D_OUTSIDE, bytes.fromhex("040000ff00ff")),
            (raw.D_LEAF, more),
        )

    # Everything else.

    def number(self, colour, layer):
        """The place of a colour in the palette."""
        rgb = self.new.rgb(colour, layer, BY_LAYER) or tables.BLACK
        return 3 + min(range(len(COLOURS)), key=lambda place: math.dist(COLOURS[place], rgb))

    def seen(self, item):
        """What shows on white paper, as none of the colours is white."""
        shapes = [
            shape for shape in item.shapes if self.new.rgb(shape.pen.colour, item.layer, BY_LAYER) != tables.WHITE
        ]
        if len(shapes) < len(item.shapes):
            self.new.note("colour-lost: Something in the colour of the paper was left out")
        return replace(item, shapes=shapes)

    def choose_colours(self, items):
        """Which of the two groups of symbols has each colour, as everything in one of them has the same."""
        lines, texts, sizes = Counter(), Counter(), Counter()
        for item in items:
            for shape in item.shapes:
                found = {Text: texts, Dimension: sizes}.get(type(shape), lines)
                found[self.number(shape.pen.colour, item.layer)] += 1
        places = [
            tables.COLOUR_PLACES[layer] for layer in (tables.FURNITURE, tables.FIXTURES, tables.TEXTS, tables.MANUAL)
        ]
        if self.source:
            most = [self.settings[raw.COLOURS + place] for place in places]
        else:
            first, second = [*(colour for colour, _ in lines.most_common(2)), 3, 3][:2]
            most = [first, second, *(found.most_common(1)[0][0] if found else 3 for found in (texts, sizes))]
            for place, colour in zip(places, most, strict=True):
                self.settings[raw.COLOURS + place] = colour
        *self.groups, ink, ink_of_sizes = most
        lost = set(lines) - set(self.groups) or set(texts) - {ink} or set(sizes) - {ink_of_sizes}
        if lost:
            self.new.note(f"colour-changed: {PROGRAM} has one colour for each kind of thing, so some are in another")

    def group(self, colour):
        """The group of symbols that has the colour that's most like one."""
        far = [math.dist(tables.PALETTE[colour], tables.PALETTE[other]) for other in self.groups]
        return raw.FIXTURE if far[1] < far[0] else raw.FURNITURE

    def add(self, items):
        found = []  # the group and the parts of everything with lines
        for item in items:
            groups = {}
            for shape in item.shapes:
                if isinstance(shape, Text):
                    self.records += self.text(shape)
                elif isinstance(shape, Dimension):
                    self.records.append(self.dimension(shape))
                else:
                    group = self.group(self.number(shape.pen.colour, item.layer))
                    groups.setdefault(group, []).extend(_parts(shape))
            found += [(group, parts, item.name) for group, parts in groups.items() if parts]
        if len(found) > MANY:
            joined = {}
            for group, parts, _ in found:
                joined.setdefault(group, []).extend(parts)
            found = [(group, parts, "") for group, parts in joined.items()]
        for group, parts, name in found:
            symbol, size = [], 0
            for part in parts:
                more = raw.PART_SIZES[part[0]]
                if size + more > MOST_PARTS:
                    self.add_symbol(group, symbol, name)
                    symbol, size = [], 0
                symbol.append(part)
                size += more
            self.add_symbol(group, symbol, name)

    def add_symbol(self, group, parts, name):
        """A piece of furniture, whose back is the top of what's in it, with its own symbol."""
        self.show_with(tables.FIXTURES if group == raw.FIXTURE else tables.FURNITURE)
        boxes = [_box(kind, numbers) for kind, numbers in parts]
        low, high = [min(box[i] for box in boxes) for i in (0, 1)], [max(box[i] for box in boxes) for i in (2, 3)]
        for axis in (0, 1):
            if high[axis] - low[axis] < EDGE:
                low[axis], high[axis] = low[axis] - EDGE, high[axis] + EDGE
        wide, deep = high[0] - low[0], high[1] - low[1]
        x, y = (low[0] + high[0]) / 2, high[1]
        library = b"FIXTLIB" if group == raw.FIXTURE else b"FURNLIB"
        words = (name.encode("cp1252", "replace") or b"Drawing")[: raw.S_TITLED - 1]
        data = b""
        for what, numbers in parts:
            values = _from(what, numbers, x, y)
            data += struct.pack(f"<2HB{len(values)}f", raw.PART_SIZES[what], what, 0, *values)
        size = raw.S_PARTS + len(data) + 2
        symbol = Record(bytes(raw.S_PARTS) + data + b"\0\0", True).changed(
            (0, struct.pack("<H", size)),
            (raw.S_ID, b"000"),
            (raw.S_NAME, b"D%d" % (self.count % 10**6)),
            (raw.S_SIZE, struct.pack("<2f", deep, wide)),
            (raw.S_KIND, bytes((OTHER[group],))),
            (raw.S_TITLE, words),
            (raw.S_HEIGHT + 2, bytes.fromhex("10420000803f0000803f0000803fffffffff")),
            (raw.S_LIBRARY, library),
            (raw.S_GROUP, bytes((group,))),
        )
        self.records.append(
            _record(
                raw.OBJECT,
                (raw.PLACE, struct.pack("<2dH", x, y, USUAL_DEPTH)),
                (raw.WAY, struct.pack("<3d", 0, -1, deep)),
                (raw.O_DEPTH + 8, struct.pack("<h3H", -2, max(1, min(0xFFFF, round(wide))), USUAL_TOP, 0)),
                (raw.O_KIND, bytes((max(1, min(0xFF, round(deep) - 6)),))),
                (raw.O_SYMBOL, struct.pack("<I", 1)),
                (raw.O_NUMBER, struct.pack("<2H", self.count, 0x200)),
                (raw.O_LEG + 2, b"\xff\xff\xff\xff"),
            )
        )
        self.records.append(symbol)
        self.count += 1

    def dimension(self, shape):
        """A dimension that isn't for any wall."""
        self.show_with(tables.MANUAL)
        angle, long = own.direction(shape.places), shape.style.length
        a, b = (round(way(math.radians(angle)), 15) + 0.0 for way in (math.cos, math.sin))
        marks = [
            struct.pack("<f5h", along, 0, -out, 0, 0, 0) for along, out in zip((0, long), shape.style.outs, strict=True)
        ]
        return _record(
            raw.DIMENSION,
            (raw.PLACE, struct.pack("<2d", *shape.places[0][:2])),
            (raw.WAY, struct.pack("<3dhH", a, b, long, _way(angle), 1)),
            (raw.M_COUNT, struct.pack("<3H", len(marks), 1, 0xFFFF)),
            (raw.M_MARKS, b"".join(marks)),
        )

    def text(self, text):
        words = text.text.encode("cp1252", "replace")
        if not words.strip() or not text.height:
            return []
        self.show_with(tables.TEXTS)
        height = text.height / tables.CAPITAL
        long = width(text.text) * height * tables.EM
        x, y = text.position[:2]
        # The program starts at the left of a box, and makes two lines of what's any wider than that.
        box = long * ROOMY
        x += box / 2 - long * {"left": 0, "centre": 0.5, "right": 1}[text.align]
        sizes = struct.pack("<3f", height, box, height * tables.TALL)
        more = (raw.T_COUNT, struct.pack("<H", len(words))), (raw.T_HEIGHT, sizes), (raw.T_LOOKS, b"\1\0\0\1\xfe\xff")
        place = raw.PLACE, struct.pack("<2d", x, y + tables.BASELINE * height)
        return [_record(raw.TEXT, place, *more, (raw.T_WORDS, words + b"\0"))]


def _way(angle):
    """The program's number for a direction."""
    return next(
        code if (angle - turn) % 360 == 0 else -code
        for code, turn in tables.ANGLES.items()
        if (angle - turn) % 180 == 0
    )


def _whole(number):
    return max(0, min(0x7FFF, round(number)))


def _record(kind, *changes):
    """A new record, which is as long as it has to be for what's in it."""
    size = max(raw.SIZES[kind], *(place + len(value) for place, value in changes))
    head = struct.pack("<3H", size, kind, 0x1830)
    return Record(head.ljust(size, b"\0")).changed(*changes)


def _parts(shape):
    """What a symbol has for a shape: lines from one place to another, parts of circles, and whole ones."""
    if isinstance(shape, Arc):
        if abs(shape.end - shape.start) >= ROUND:
            return [(raw.CIRCLE, (*shape.centre[:2], shape.radius))]
        first, last = sorted((shape.start, shape.end))
        ends = [(shape.centre[i] + shape.radius * turn(angle)) for angle in (first, last) for i, turn in _TURNS]
        return [(raw.ARC, (*ends, *shape.centre[:2], shape.radius))]
    if isinstance(shape, Lines):
        lines = shape.lines
    else:
        lines = [shape.places + (shape.places[:1] if shape.closed else [])]
    return [(raw.LINE, (*a[:2], *b[:2])) for line in lines for a, b in itertools.pairwise(line)]


_TURNS = (0, math.cos), (1, math.sin)


def _box(kind, numbers):
    """The left, bottom, right and top of a part."""
    if kind == raw.LINE:
        x, y, u, v = numbers
        return min(x, u), min(y, v), max(x, u), max(y, v)
    (x, y), radius = numbers[-3:-1], numbers[-1]
    return x - radius, y - radius, x + radius, y + radius


def _from(kind, numbers, x, y):
    """The numbers of a part of a symbol, from the place that the symbol has in the drawing."""
    count = len(numbers) - (kind != raw.LINE)
    return [value - (y if place % 2 else x) if place < count else value for place, value in enumerate(numbers)]


def new_settings(new):
    """The start of a plan that the program hasn't made, which opens with everything in view."""
    settings = bytearray(raw.START)
    settings[: len(raw.MAGIC)] = raw.MAGIC
    for place, data in tables.SETTINGS.items():
        data = bytes.fromhex(data)
        settings[place : place + len(data)] = data
    for place, colour in enumerate(tables.USUAL_COLOURS):
        settings[raw.COLOURS + place] = colour
    struct.pack_into("<H", settings, raw.HEIGHT, USUAL_HEIGHT * SIXTEENTHS)
    points = [point for found in new.walk() for point in _ends(found)] or [(0, 0)]
    (left, right), (low, high) = ((min(axis), max(axis)) for axis in zip(*points, strict=True))
    wide, tall = tables.WINDOW
    scale = min(USUAL_SCALE, wide * 0.8 / max(right - left, 1), tall * 0.8 / max(high - low, 1))
    across, down = wide / 2 - scale * (left + right) / 2, tall / 2 + scale * (low + high) / 2
    struct.pack_into("<H", settings, raw.VIEW_WIDE, wide)
    struct.pack_into("<3d", settings, raw.VIEW_ACROSS, scale, 0, across)
    struct.pack_into("<3d", settings, raw.VIEW_DOWN, 0, -scale, down)
    struct.pack_into("<2d", settings, raw.VIEW_TURN, scale, -scale)
    return bytes(settings)


def _ends(found):
    """Where a shape goes to, roughly."""
    points = [point[:2] for point in points_of(found.shape)]
    if found.place:
        points = [curves.moved(Line([point, point], None), found.place, 1).points[0][:2] for point in points]
    return points
