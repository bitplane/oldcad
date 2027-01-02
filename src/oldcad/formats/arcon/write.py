"""Turns a general drawing into an ArCon+ project.

Walls, windows, rooms, roofs, pillars, texts and dimensions are the program's own, and solids that go straight up are
its blocks. It has nothing that's only a line, but a block without any width is one on its plan, so that's what lines
are. What hasn't changed in one of the program's own projects keeps its record.
"""

import math
import struct
from dataclasses import dataclass, field, replace
from itertools import pairwise

from oldcad.errors import FormatError
from oldcad.formats.arcon import document as raw
from oldcad.formats.arcon import records, template
from oldcad.formats.arcon.convert import CAPITAL, EM, PROGRAM, RISE, SCALE, convert
from oldcad.formats.arcon.document import Document
from oldcad.formats.arcon.inside import inside_on_right
from oldcad.formats.arcon.planes import is_inside
from oldcad.formats.arcon.sections import Sections
from oldcad.model.buildings import Roof, Room, Storey, Wall
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Area, Dimension, DimensionStyle, Fill, Guide, Line, Pen, Place, Text
from oldcad.model.solids import Mesh
from oldcad.shared import dimensions, facing, lettering, styles
from oldcad.shared.arial import width as width_of  # of the letters of Arial
from oldcad.shared.fonts import mcad
from oldcad.shared.geometry import join_holes
from oldcad.shared.prisms import prisms
from oldcad.shared.simplify import Limits, at_real_size, simplify
from oldcad.shared.walls import find, outlines_of, without

POINT = EM * SCALE / 1000  # metres that a point is, at the scale of a new project
PAGE = 27, 18  # metres of a new project's page, whose middle is at 0, 0
USUAL_HEIGHT = 2.8
NEXT = 0.6  # of a storey's height that walls have to start above it to be on the next one
FIGURES = 8  # points
LEAST = 0.75  # the smallest that a text can be and still be one, as the program has whole ones
SHORTEST = 0.5  # metres of a dimension, as the program's marks at its ends always have the same size
NAMES = 12  # the same for the names of rooms
SAME = 0.006  # metres between two sizes that are the same
ABOUT = 0.05  # metres between the height of a wall and its storey, as floors are lower than where people walk
ALONG = 0.9  # the cosine of the angle between two sides that go the same way
STRAIGHT = 1 - 1e-6  # the same for a wall that wasn't turned
BESIDE = 0.05  # metres from a wall that its room is looked for
DARK = 60  # how far from black a line can be before there's a note
MOST_FLOORS = 250
ROUND = 16  # corners, or more, that a round pillar has
ON_ROOFS = "dormer", "skylight", "solar panel", "window"
POSTS = {"support": raw.SUPPORTS, "pillar": raw.SUPPORTS, "chimney": raw.CHIMNEYS}
ROOFS = {"lean-to": records.LEAN_TO, "gable": records.GABLE, "hip": records.HIP}
NOT_NEEDED = raw.GUIDELINES, raw.DIMENSIONS, raw.TEXTS, raw.SECTIONS  # sections that aren't there if they're empty
ADDED = {
    raw.STOREYS,
    raw.GUIDELINES,
    raw.TEXTS,
    raw.DIMENSIONS,
    raw.ROOMS,
    raw.BLOCKS,
    raw.OPENINGS,
    raw.WALL_CUTOUTS,
    raw.ROOFS,
}
NUMBERS = 56 << 16  # the section with the last number that something has

LINES = "object-changed: Lines are blocks without any width, as the program has nothing that's only a line"
FLAT = "fill-changed: Filled areas are blocks without any height, which have lines across them on the plan"
SLOPING = "solid-lost: Solids that don't go straight up are only the lines of their edges"
DOORS = "building-changed: Doors are all of one plain kind from the program's library, with a single leaf"
HINGES = "building-changed: Doors without one leaf that's known to open some way have the program's usual hinge"
KINDS = "building-changed: Sliding, folding and garage doors are hinged ones"
SMALL = "building-changed: Doors and windows that are too small for the program are only holes"
WINDOWS = "building-changed: Windows are all of one plain kind, in the right sizes"
TALL = "building-changed: Every wall is as high as its storey"
BLACK = "colour-lost: Lines and texts are black"
POINTS = "text-changed: The size of a text is a whole number of points, at a scale of 1 to 100"
METRES = "dimension-changed: Dimensions show their length in metres"
HIDDEN = "layer-lost: What's on hidden layers was left out"
MOVED = "place-changed: Everything was moved by {} m along and {} m up, onto the program's page"
REDRAWN = (
    "object-changed: The project was made again without the program's own stairs, dormers and furniture, as what was "
    "changed can't go into it as it is"
)

LIMITS = Limits(
    program=PROGRAM,
    unit="m",
    shapes=(Area, Line, Text, Mesh, Guide),
    fills=(Fill(),),
    paper=(255, 255, 255),
    layers=0x10000,
    hides_layers=False,
    turned_text=False,
    text=1000,
    letters="cp1252",
    length_of=lambda text: 2 * width_of(text),
    heights=True,
    models=True,
    holes=True,
    several=True,
    furthest=raw.FURTHEST,
    dimensions=("linear", "aligned"),
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    if before and before == original:
        return source.data, []
    notes = replace(original, objects=[], notes=[], source=None)
    changes = _changes(source, before, original) if before else None
    if changes:
        project, floors = changes
    else:
        if before:
            notes.note(REDRAWN)
        project, floors = _new(original, notes)
    writer = _Writer(original, project, floors, notes)
    if not changes:
        writer.find_page()
    writer.run()
    return project.sections.to_bytes(), notes.notes


@dataclass
class _Floor:
    """A storey, in metres, and what's new on it."""

    number: int
    level: float
    height: float  # of its walls
    building: int = 0  # as it is in the numbers of its sections
    low: float = 0  # the bottom of its walls
    name: str = ""
    items: list = field(default_factory=list)
    walls: list = field(default_factory=list)  # new ones, and those that were changed
    rooms: list = field(default_factory=list)  # the number and outline of each new one
    doors: list = field(default_factory=list)  # new ones, with their walls and how they're drawn open


@dataclass
class _Wall:
    start: tuple  # in metres
    end: tuple
    thickness: float
    colour: tuple | None = None
    like: bytes = b""  # what it was before, with its sides
    at: int = -1  # where that was


class _Project:
    """The sections of a project, what goes from them and what's added."""

    def __init__(self, data):
        self.sections = Sections(data)
        self.last = struct.unpack_from("<I", self.sections[NUMBERS], 8)[0]
        self.gone = {}  # for each section's number, the places in it that go
        self.gone_walls = {}  # where they were in the file, by the number of the section and the storey's place there
        self.added = {}  # records, in the same way
        self.like = {}  # the records of walls and openings that were changed, by the id of the wall

    def number(self, count=1):
        self.last += count
        return self.last - count + 1

    def add(self, kind, floor, *found):
        place = (kind << 16) + floor.building
        if kind == raw.BLOCKS:
            place += raw.LAST_BUILDING
        self.added.setdefault(place, []).extend(found)

    def finish(self):
        for place in {**self.gone, **self.added}:
            kind, old = place >> 16, self.sections[place]
            data, count = bytearray(old or struct.pack("<3I", 12, 0, 0)), 0
            for start, end in sorted(self.gone.get(place, ()), reverse=True):
                counter = _counter(kind, data, start)
                if counter:
                    _count(data, counter, -1)
                del data[start:end]
            for record in self.added.get(place, ()):
                data += record
                count += 1
            if count:
                _count(data, 8, count)
            empty = kind in NOT_NEEDED and not struct.unpack_from("<I", data, 12 if kind == raw.SECTIONS else 8)[0]
            if kind == raw.SECTIONS and not empty:
                struct.pack_into("<I", data, 4, len(data))
            self.sections[place] = None if empty else bytes(data)
        numbers = bytearray(self.sections[NUMBERS])
        struct.pack_into("<I", numbers, 8, self.last)
        self.sections[NUMBERS] = bytes(numbers)


def _count(data, place, more):
    struct.pack_into("<I", data, place, struct.unpack_from("<I", data, place)[0] + more)


def _counter(kind, data, start):
    """Where a section says how many records it has, of the sort of the one at a place."""
    if kind == raw.OBJECTS:
        return 0
    if kind == raw.BEAMS:
        return 8 if data[start + 379] else 4
    return 12 if kind == raw.SECTIONS else 8


# A project that was changed


def _changes(source, before, original):
    """The project with its storeys, without what's gone and with what's new, if the rest of it can stay."""
    if source.problem or source.missing & ADDED or original.front or original.unit != before.unit:
        return None
    layers = {number: layer for number, layer in original.layers.items() if number in before.layers}
    rest = {"objects": [], "layers": {}, "notes": [], "source": None}
    if layers != before.layers or replace(original, **rest) != replace(before, **rest):
        return None
    try:
        project = _Project(source.data)
        if project.sections.to_bytes() != source.data:
            return None
    except (FormatError, struct.error, TypeError, IndexError):
        return None  # it isn't laid out like the ones that we know
    records_of = _Records(source, project)
    floors, left = {}, {item.id: item for item in original.objects}
    for was in before.objects:
        item = left.pop(was.id, None)
        if item == was and was.word != "building":
            continue
        if was.word != "building":
            if not records_of.drop(was):
                return None
            if item is not None:
                left[was.id] = item
            continue
        if item is None or replace(item, children=[]) != replace(was, children=[]):
            return None
        storeys = {child.id: child for child in item.children}
        if set(storeys) != {child.id for child in was.children}:
            return None
        for old in was.children:
            new, building = storeys[old.id], records_of.buildings[old.source.number]
            if replace(new, children=[]) != replace(old, children=[]):
                return None
            storey = old.source
            floor = _Floor(storey.number, storey.level, storey.top - storey.bottom, building, storey.bottom)
            floors[old.layer] = floor
            now = {child.id: child for child in new.children}
            for child in old.children:
                if now.get(child.id) == child:
                    del now[child.id]
                elif not records_of.drop(child, now.get(child.id)):
                    return None
            floor.items = list(now.values())
            walls = [*floor.items, *(child for child in old.children if child not in new.children)]
            if records_of.is_old(storey) and any(
                isinstance(item.trade, Wall) or item.word.endswith("wall") for item in _all(walls)
            ):
                return None
            if any(child.word == "roof" and child not in new.children for child in old.children) and any(
                child.word in ON_ROOFS and child in new.children for child in old.children
            ):
                return None  # they would be on nothing
    shown = next((f for f in floors.values() if f.number == source.current), next(iter(floors.values()), None))
    for item in left.values():
        if shown is None or any(isinstance(part.trade, Storey) for part in _all([item])):
            return None
        floors.get(item.layer, shown).items.append(item)
    return project, list(floors.values())


class _Records:
    """Where the record of everything in a project is."""

    def __init__(self, source, project):
        self.project, self.source = project, source
        self.buildings, self.ends = {}, {}  # by the number of a storey, and the section and ends by the start of each
        self.storeys = {}  # the bytes of each, by its number
        self.walls = {}  # the same for walls, with the place of the storey in the section
        starts = {}
        for number, start in _places(source.data):
            starts[number] = start
        for building in source.buildings:
            for kind, found in building.found.items():
                self.tile((kind << 16) + building.place, kind, found, starts)
            listed = (raw.STOREYS << 16) + building.place
            for index, storey in enumerate(building.storeys):
                self.buildings[storey.number] = building.place
                self.storeys[storey.number] = project.sections[listed][index]
                for wall in storey.walls:
                    self.walls[wall.at] = listed, index
        several = len(source.buildings)
        for kind in raw.OBJECTS, raw.BLOCKS:
            for place in range(several):
                number = (kind << 16) + raw.BUILDING * place + (raw.LAST_BUILDING if kind == raw.BLOCKS else 0)
                found = [
                    record
                    for record in source.shared.get(kind, [])
                    if number in starts and 0 <= record.at - starts[number] < len(project.sections[number])
                ]
                self.tile(number, kind, found, starts)

    def tile(self, number, kind, found, starts):
        """The records of a section fill it, so each of them goes as far as the next one."""
        if not found or number not in starts:
            return
        places = [(record[-1] if kind == raw.ROOFS else record) for record in found]
        if None in places:
            return
        places = [place.at - starts[number] for place in places]
        data = self.project.sections[number]
        counted = {raw.OBJECTS: None, raw.BEAMS: (4, 8)}.get(kind, (8,))
        if counted and sum(struct.unpack_from("<I", data, place)[0] for place in counted) != len(found):
            return
        if places != sorted(places):
            return
        for start, end in pairwise([*places, len(data)]):
            self.ends[start + starts[number]] = number, start, end

    def drop(self, item, new=None):
        """Take out the record of an object, and of what's in it, if it has one that's known."""
        if item.word == "wall" or item.word == "virtual wall":
            if item.source.at not in self.walls:
                return False
            listed, index = self.walls[item.source.at]
            self.project.gone_walls.setdefault((listed, index), set()).add(item.source.at)
            if new is not None and item.source.virtual:
                return False
            fittings = []
            for child in item.children:
                place = self.ends.get(child.source.at) if child.source else None
                if place is None:
                    return False
                number, start, end = place
                fittings.append((child.source, number >> 16, self.project.sections[number][start:end]))
                self.project.gone.setdefault(number, []).append((start, end))
            if new is not None:
                self.project.like[item.id] = self.wall_record(item.source), item.source, item.trade, fittings
            return True
        place = self.ends.get(getattr(item.source, "at", None))
        if place is None or item.children:
            return False
        number, start, end = place
        self.project.gone.setdefault(number, []).append((start, end))
        return True

    def wall_record(self, wall):
        """A wall with its sides."""
        data = self.source.data
        end = wall.at + struct.unpack_from("<I", data, wall.at)[0]
        while end + raw.SIDE <= len(data) and struct.unpack_from("<I", data, end)[0] == raw.SIDE:
            end += raw.SIDE
        return data[wall.at : end]

    def is_old(self, storey):
        """Whether the walls of a storey are like those of older versions, so they can't be changed."""
        data = raw.Bytes(self.storeys[storey.number])
        place = data.number(0)
        if data.number(place) < 20:
            return True
        place, end = place + data.number(place), place + data.number(place) + data.number(place + 12)
        while place < end:
            if data.number(place) not in (len(template.WALL), raw.SIDE):
                return True
            place += data.number(place)
        return False


def _places(data):
    """The number of each section and where it is."""
    count = struct.unpack_from("<I", data, 28)[0] + raw.EXTRA
    for place in range(count):
        number, start = struct.unpack_from("<2I", data, raw.TABLE + raw.PLACE * place)
        if start:
            yield number, start


# A new project


def _new(original, notes):
    """A project with the storeys that a drawing has, or as many as its walls need."""
    project, size = _Project(template.EMPTY), UNITS.get(original.unit, 1) / UNITS["m"]
    buildings = []
    loose = _storeys(original.objects, buildings, size)
    buildings = [(name, sorted(floors, key=lambda floor: floor.level)) for name, floors in buildings if floors]
    if not buildings:
        buildings = [("", _floors(original))]
    numbered = [floor for _, floors in buildings for floor in floors]
    if len(numbered) > MOST_FLOORS:
        raise FormatError(f"{PROGRAM} can't have that many storeys")
    main = min(numbered, key=lambda floor: abs(floor.level))
    shown = [floor for floor in numbered if any(_is_seen(original, item) for item in floor.items)]
    if loose and not numbered[0].items and len(numbered) == 1:
        numbered[0].items = loose
    else:
        for item in loose:
            _nearest(original, item, numbered, main, size).items.append(item)
    for number, floor in enumerate(numbered, 1):
        floor.number = number
    names = []
    for place, (name, floors) in enumerate(buildings):
        for floor, above in pairwise(floors):
            if abs(above.level - floor.level - floor.height) > SAME and above.level - floor.level > SAME:
                notes.note("building-changed: A storey goes as high as the floor of the next one")
                floor.height = above.level - floor.level
        storeys = [_storey(floor, project.number()) for floor in floors]
        listed = raw.STOREYS << 16
        if place:
            listed = project.sections.add_building(storeys)
        else:
            project.sections[listed] = storeys
        for floor in floors:
            floor.building, floor.low = listed & 0xFFFF, floor.level
        names.append(records.name(project.number(), name or f"Building {place + 1}"))
    first, starts = 4 * len(names), []
    for name in names:
        starts.append(first)
        first += len(name)
    head = struct.pack(f"<4I{len(names)}I", 16, 0, len(names), 16 + first, *starts)
    project.sections[raw.BUILDINGS << 16] = head + b"".join(names)
    view = bytearray(project.sections[raw.VIEW << 16])
    opened = main if main in shown or not shown else min(shown, key=lambda floor: abs(floor.level))
    struct.pack_into("<I", view, 36, opened.number)
    project.sections[raw.VIEW << 16] = bytes(view)
    return project, numbered


def _storeys(items, buildings, size, own=None):
    """Put the storeys among some objects in a list of buildings. The rest of the objects are given back."""
    loose = []
    for item in items:
        if isinstance(item.trade, Storey):
            if own is None:
                own = []
                buildings.append(("", own))
            inside = item.children
            if item.shapes:
                inside = [replace(item, children=[], trade=None, place=None), *inside]
            if item.place:
                inside = [
                    replace(child, place=child.place.inside(item.place) if child.place else item.place)
                    for child in inside
                ]
            if item.layer is not None:
                inside = [child if child.layer is not None else replace(child, layer=item.layer) for child in inside]
            storey = item.trade
            own.append(
                _Floor(
                    0, storey.level * size, (storey.height or 0) * size or USUAL_HEIGHT, name=storey.name, items=inside
                )
            )
        elif item.place in (None, Place()) and any(isinstance(part.trade, Storey) for part in _all(item.children)):
            found = []
            buildings.append((item.name, found))
            loose += _storeys(item.children, buildings, size, found)
            if item.shapes:
                loose.append(replace(item, children=[]))
        else:
            loose.append(item)
    return loose


def _all(items):
    for item in items:
        yield item
        yield from _all(item.children)


def _moved(items, move=(0, 0, 0)):
    """Everything that's only been moved, and how far."""
    for item in items:
        if item.place and replace(item.place, origin=(0, 0, 0)) != Place():
            continue
        here = tuple(a + b for a, b in zip(move, item.place.origin, strict=True)) if item.place else move
        yield item, here
        yield from _moved(item.children, here)


def _is_seen(original, item):
    layer = original.layers.get(item.layer)
    return item.visible and (layer is None or layer.visible)


def _floors(original):
    """The storeys that the walls of a drawing are on, if it doesn't say."""
    walls, _ = find(original, lambda note: None)
    floors = []
    for planned in sorted(walls.values(), key=lambda planned: planned.level):
        level, height = planned.level / 1000, planned.wall.height / 1000
        if floors and level < floors[-1].level + NEXT * floors[-1].height:
            floors[-1].height = max(floors[-1].height, level + height - floors[-1].level)
        else:
            floors.append(_Floor(0, level, height))
    if not floors:
        floors.append(_Floor(0, 0, USUAL_HEIGHT))
    main = min(range(len(floors)), key=lambda index: abs(floors[index].level))
    for index, floor in enumerate(floors):
        floor.name = "Ground floor" if index == main else f"Floor {index - main}"
    return floors


def _nearest(original, item, floors, main, size):
    """The storey that something is on, which is the one that it isn't under."""
    alone = replace(original, objects=[item])
    if not any(map(facing.has_depth, alone.walk(hidden=True))):
        return main
    box = alone.extent()
    bottom = (*box[0], 0)[2] * size if box else 0
    under = [floor for floor in floors if floor.level <= bottom + SAME]
    return max(under, key=lambda floor: floor.level, default=min(floors, key=lambda floor: floor.level))


def _storey(floor, number):
    """The record of a storey without any walls."""
    record = records.Record(Sections(template.EMPTY)[raw.STOREYS << 16][0])
    record.data[8:10] = bytes((6, floor.number))  # one with a name of its own
    ceiling = min(0.16, floor.height / 4)
    record.put(10, "7f", floor.level, floor.level + floor.height, 0, ceiling, 0, 0, floor.height)
    name = (floor.name or f"Floor {floor.number}").encode("cp1252", "replace").replace(b"\0", b" ")[:100]
    record.data[424:525] = name.ljust(101, b"\0")
    return bytes(record.put(619, "I", 1 << min(floor.number, 31)).put(691, "I", number))


class _Writer:
    def __init__(self, original, project, floors, notes):
        self.original, self.project, self.floors, self.notes = original, project, floors, notes
        self.size = UNITS.get(original.unit, 1) / UNITS["m"]
        self.move = (0, 0)
        # The layers of storeys are only hidden since there's one to look at.
        self.own = {item.layer for item in _all(original.objects) if isinstance(item.trade, Storey)}

    def run(self):
        for floor in self.floors:
            if floor.items:
                self.floor(floor)
        self.finish_walls()
        self.project.finish()

    def find_page(self):
        """Move everything to the middle of the page, if it isn't on it."""
        box = at_real_size(self.original).extent()
        if not box:
            return
        ends = [(low * self.size, high * self.size) for low, high in zip(*(point[:2] for point in box), strict=True)]
        if all(-page / 2 <= low and high <= page / 2 for (low, high), page in zip(ends, PAGE, strict=True)):
            return
        self.move = tuple(-round((low + high) / 2) for low, high in ends)
        if any(self.move):
            self.notes.note(MOVED.format(*self.move))

    def place(self, point, move=(0, 0, 0)):
        """A place in the drawing's units as metres in the file."""
        return tuple((point[axis] + move[axis]) * self.size + self.move[axis] for axis in (0, 1))

    def floor(self, floor):
        hidden = {number for number, layer in self.original.layers.items() if not layer.visible} - self.own
        layers = {n: replace(layer, visible=n not in hidden) for n, layer in self.original.layers.items()}
        part = at_real_size(replace(self.original, objects=floor.items, layers=layers, notes=[], source=None))
        if any(found.layer in hidden for found in part.walk(hidden=True)):
            self.notes.note(HIDDEN)
        seen = {id(found.object) for found in part.walk()}
        lost = []
        walls, fittings = find(part, lost.append)
        shown = {item.id for item in _all(part.objects) if id(item) in seen}
        walls = {name: planned for name, planned in walls.items() if name in shown}
        for item, move in _moved(part.objects):
            if item.id in shown and isinstance(item.trade, Room):
                self.room(floor, item, move)
        for name, planned in walls.items():
            self.wall(floor, name, planned)
        for note in dict.fromkeys(lost):
            self.notes.note(note)
        part = replace(part, objects=without(part.objects, {*walls, *fittings}))
        taken = set()
        for item, move in _moved(part.objects):
            if item.id in shown and self.own_thing(floor, part, item, move):
                taken.add(item.id)
        part = replace(part, objects=without(part.objects, taken))
        # A dimension is on the plan, whichever way the solids would be seen from.
        flat = [item for item in part.objects if not any(facing.is_deep(s) for one in _all([item]) for s in one.shapes)]
        rest = [item for item in part.objects if not any(item is other for other in flat)]
        flat = dimensions.remade(replace(part, objects=flat), (), lambda item: self.our_dimension(part, item))
        part = replace(flat, objects=[*rest, *flat.objects])
        new = simplify(part, LIMITS)
        for note in new.notes:
            self.notes.note(note)
        self.blocks = []
        self.lines = set()
        for item in new.objects:
            for shape in item.shapes:
                self.shape(floor, new, item, shape)
        self.project.add(raw.BLOCKS, floor, *self.blocks)

    # Walls

    def wall(self, floor, name, planned):
        wall, project = planned.wall, self.project
        start, end = (
            tuple(value / 1000 + more for value, more in zip(point, self.move, strict=True))
            for point in (wall.start, wall.end)
        )
        like, before, was, fittings = project.like.get(name, (b"", None, None, []))
        colour = None if before and planned.colour == before.colour else planned.colour
        floor.walls.append(_Wall(start, end, wall.thickness / 1000, colour, like, before.at if before else -1))
        if abs(wall.height / 1000 - floor.height) > ABOUT or abs(planned.level / 1000 - floor.low) > ABOUT:
            self.notes.note(TALL)
        length, angle = math.dist(start, end), math.atan2(end[1] - start[1], end[0] - start[0])
        old = []
        if was and len(was.openings) == len(fittings):
            # The record of a window has its direction in it. Others go by their wall.
            straight = math.cos(_way(was.start, was.end) - angle) > STRAIGHT
            old = [pair for pair in zip(was.openings, fittings, strict=True) if straight or pair[0].kind != "window"]
        for place, hole in enumerate(wall.openings):
            along, width, sill, high = (value / 1000 for value in (hole.along, hole.width, hole.sill, hole.height))
            sill += planned.level / 1000 - floor.level
            part = (along + width / 2) / length
            middle = tuple(a + (b - a) * part for a, b in zip(start, end, strict=True))
            # One that only moved with its wall, or along it, keeps its record.
            same = next((pair for pair in old if self.is_same(pair[0], hole)), None)
            if same:
                old.remove(same)
                _, kind, record = same[1]
                project.add(kind, floor, records.moved(record, kind, 0, middle))
            elif hole.kind == "window" and high > 0.2 and width > 0.2:
                self.notes.note(WINDOWS)
                sizes = width, sill, high, wall.thickness / 1000, floor.height
                project.add(raw.OPENINGS, floor, records.window(project.number(), floor.number, middle, angle, *sizes))
            elif hole.kind == "door" and high > 0.2 and width > 0.2 and place not in planned.doorways:
                self.notes.note(DOORS)
                swing = hole.swing
                if hole.opens not in ("", "hinged"):
                    self.notes.note(KINDS)
                elif not swing or len(swing.hinges) != 1:
                    self.notes.note(HINGES)
                floor.doors.append((floor.walls[-1], along + width / 2, middle, angle, (width, sill, high), swing))
            else:
                if hole.kind in ("door", "window") and place not in planned.doorways:
                    self.notes.note(SMALL)
                project.add(
                    raw.WALL_CUTOUTS, floor, records.cutout(project.number(), floor.number, middle, width, sill, high)
                )

    def doors(self, floor, walls):
        """The new doors of a storey, which need all of its walls."""
        turned_round = {}
        for index, first, last in inside_on_right([(wall.start, wall.end) for wall in walls]):
            turned_round.setdefault(id(walls[index]), []).append((first, last))
        for wall, along, middle, angle, sizes, swing in floor.doors:
            # The program sees an outer wall from the end that has the inside on its left.
            other = any(first <= along <= last for first, last in turned_round.get(id(wall), ()))
            right, far = (swing.right, swing.hinges == (True,)) if swing else (other, other)
            opened = swing.opened if swing else None
            number = self.project.number()
            ways = right != other, far != right
            record = records.door(number, floor.number, middle, angle, *sizes, *ways, opened)
            self.project.add(raw.OPENINGS, floor, record)

    def is_same(self, was, hole):
        sizes = [(was.width, hole.width), (was.sill, hole.sill), (was.height, hole.height)]
        return was.kind == hole.kind and all(abs(a * self.size - b / 1000) < SAME for a, b in sizes)

    def finish_walls(self):
        """Put the walls of every storey where any of them changed in again, as they have to fit each other."""
        sections, gone = self.project.sections, self.project.gone_walls
        new = {floor.number: floor for floor in self.floors}
        for building in {floor.building for floor in self.floors}:
            listed = (raw.STOREYS << 16) + building
            storeys = list(sections[listed])
            for index, storey in enumerate(storeys):
                floor, left = new.get(storey[9]), gone.get((listed, index), set())
                if floor and (floor.walls or left):
                    start = self.start_of(listed, index)
                    storeys[index] = _rebuilt(
                        storey, start, left, floor.walls, lambda walls, f=floor: self.walls(f, walls)
                    )
            sections[listed] = storeys

    def walls(self, floor, walls):
        """The records of all the walls of a storey."""
        if floor.doors:
            self.doors(floor, walls)
        found = {
            number: Wall([v * 1000 for v in wall.start], [v * 1000 for v in wall.end], wall.thickness * 1000, 1)
            for number, wall in enumerate(walls)
        }
        outlines, made = outlines_of(found), []
        for number, wall in enumerate(walls):
            size, olds = len(template.WALL), []
            for place in range(size, len(wall.like), raw.SIDE):
                side = raw.Bytes(wall.like[place : place + raw.SIDE])
                one, other = side.points(12, 1)[0], side.points(28, 1)[0]
                olds.append((_way(one, other), side.number(8), side.data))
            sides = []
            outline = [tuple(value / 1000 for value in point) for point in outlines[number]]
            for a, b in pairwise([*outline, outline[0]]):
                same = [old for old in olds if math.cos(old[0] - _way(a, b)) > ALONG]
                beside = _room_by(floor.rooms, a, b) or next((room for _, room, _ in same if room), 0)
                face = next((data for _, _, data in [*same, *olds]), b"")
                sides.append((a, b, self.project.number(), beside, face))
            like = wall.like[:size]
            own = struct.unpack_from("<I", like, records.WALL_NUMBER)[0] if like else self.project.number()
            made.append(records.wall(own, wall.start, wall.end, wall.thickness, sides, wall.colour, like))
        return made

    def start_of(self, listed, index):
        """Where a storey was in the file that's changed."""
        source = self.original.source
        if not isinstance(source, Document):
            return 0
        for number, start in _places(source.data):
            if number == listed:
                return struct.unpack_from("<I", source.data, start + 8 + raw.PLACE * index)[0]
        return 0

    # Other things that the program has

    def own_thing(self, floor, part, item, move):
        """Whether something could be made into what the program has for it, when it's moved by so much."""
        if isinstance(item.trade, Room):
            return True
        if isinstance(item.trade, Roof) and item.trade.kind in ROOFS and 0.01 < item.trade.pitch < 1.5:
            self.roof(floor, item.trade, move)
            return True
        if item.word in POSTS and len(item.shapes) == 1 and isinstance(item.shapes[0], Mesh):
            return self.post(floor, part, item, move)
        return False

    def room(self, floor, item, move):
        outline = [self.place(point, move) for point in item.trade.outline]
        texts = [shape for shape in item.picture if isinstance(shape, Text)]
        if texts:
            first = max(texts, key=lambda text: text.position[1])
            x, y = self.place(first.position, move)
            x += {"left": 0, "centre": -0.5, "right": -1}[first.align] * width_of(item.trade.name) * NAMES * POINT
            place = x, y + first.height * self.size / CAPITAL * RISE
        else:
            x, y = _middle(outline)
            place = x - width_of(item.trade.name) * NAMES * POINT / 2, y + NAMES * POINT / 2
        number = self.project.number()
        floor.rooms.append((number, outline))
        self.project.add(raw.ROOMS, floor, records.room(number, floor.number, item.trade.name, place))

    def roof(self, floor, trade, move):
        across, up = (math.cos(trade.angle), math.sin(trade.angle)), (-math.sin(trade.angle), math.cos(trade.angle))
        corners = [
            self.place([trade.corner[axis] + across[axis] * a + up[axis] * b for axis in (0, 1)], move)
            for a, b in ((0, 0), (trade.length, 0), (trade.length, trade.width), (0, trade.width))
        ]
        upright = math.pi / 2
        pitches = {
            "lean-to": (trade.pitch, upright, upright, upright),
            "gable": (trade.pitch, upright, trade.pitch, upright),
            "hip": (trade.pitch,) * 4,
        }[trade.kind]
        eaves = (trade.level + move[2]) * self.size - floor.level
        self.project.add(raw.ROOFS, floor, records.roof(floor.number, ROOFS[trade.kind], corners, pitches, eaves))

    def post(self, floor, part, item, move):
        found = list(prisms(item.shapes[0]))
        if len(found) != 1 or found[0][0] is None:
            return False
        outline, low, high = found[0]
        outline = [self.place(point, move) for point in outline]
        low, high = ((value + move[2]) * self.size for value in (low, high))
        if high - low < SAME or abs(low - floor.low) > SAME:
            return False
        middle = tuple(sum(values) / len(outline) for values in zip(*outline, strict=True))
        far = [math.dist(middle, point) for point in outline]
        kind, sides = POSTS[item.word], [math.dist(a, b) for a, b in pairwise([*outline, outline[0]])]
        if max(far) - min(far) > 1e-4 or max(sides[0], sides[1]) > 5:
            return False
        if len(outline) == 4:
            sizes, angle = sides[:2], math.atan2(outline[1][1] - outline[0][1], outline[1][0] - outline[0][0])
        elif len(outline) >= ROUND and kind == raw.SUPPORTS:
            sizes, angle = [2 * max(far)], 0
        else:
            return False
        fill = item.shapes[0].fill
        colour = part.rgb(fill.colour, item.layer) if fill else None
        number = self.project.number()
        self.project.add(
            kind, floor, records.post(kind, number, floor.number, middle, sizes, high - low, angle, colour)
        )
        return True

    def our_dimension(self, part, item):
        """A dimension that the program can have, with the size of its figures, or None."""
        shape = item.shapes[0]
        measure = dimensions.measure_of(shape)
        if (
            not measure
            or measure.type not in (dimensions.ROTATED, dimensions.ALIGNED)
            or measure.value * self.size < SHORTEST
        ):
            return None
        texts = [drawn for drawn in item.drawn or () if isinstance(drawn, Text)]
        said = shape.text or "".join(text.text for text in texts[:1])
        if (numbers := dimensions.NUMBER.findall(said)) and not self.says(numbers[0], measure.value, texts):
            return None
        if said and not numbers and "<>" not in said:
            return None
        height = max((text.height for text in texts if not text.on_paper), default=0)
        if 0 < height * self.size < LEAST * CAPITAL * POINT:
            return None
        made = styles.dimension_of(measure, pen=Pen(), style=DimensionStyle(height=height, on_paper=False))
        return replace(item, shapes=[made], drawn=None)

    def says(self, number, value, texts):
        """Whether the words of a dimension are its length, in some unit."""
        try:
            said = float(number.replace(",", "."))
        except ValueError:
            return False
        digits = len(number.replace(",", ".").partition(".")[2])
        return any(
            abs(said - value * self.size * 1000 / UNITS[unit]) <= 0.51 * 10**-digits + 1e-9
            for unit in ("m", "cm", "mm", "in", "ft", *([self.original.unit] if self.original.unit in UNITS else []))
        )

    # Shapes

    def shape(self, floor, new, item, shape):
        if isinstance(shape, Mesh):
            self.solid(floor, new, item, shape)
        elif isinstance(shape, Area):
            self.area(floor, new, item, shape)
        elif isinstance(shape, Text):
            self.text(floor, new, item, shape)
        elif isinstance(shape, Dimension):
            self.dimension(floor, shape)
        elif isinstance(shape, Guide):
            self.guide(floor, shape)
        else:
            self.look(new, shape.pen, item.layer)
            self.line(floor, [*shape.places, *(shape.places[:1] if shape.closed else [])])

    def look(self, new, pen, layer):
        rgb = pen and new.rgb(pen.colour, layer)
        if rgb and math.dist(rgb, (0, 0, 0)) > DARK:
            self.notes.note(BLACK)

    def block(self, floor, outline, height, base, colour=None):
        outline = [tuple(value + more for value, more in zip(point, self.move, strict=True)) for point in outline]
        outline = [point for point, last in zip(outline, [outline[-1], *outline], strict=False) if point != last]
        if len(outline) < 2:
            return
        number = self.project.number()
        self.blocks.append(records.block(number, floor.number, outline, height, base, colour))

    def line(self, floor, points):
        """Each part is by itself, as the program would fill a line with corners in its 3D view."""
        for a, b in pairwise(points):
            base = min((*a, 0)[2], (*b, 0)[2])
            base = base - floor.level if len(a) > 2 or len(b) > 2 else 0
            ends = tuple(sorted((tuple(a[:2]), tuple(b[:2]))))
            if ends[0] == ends[1] or (*ends, round(base, 4)) in self.lines:
                continue
            self.lines.add((*ends, round(base, 4)))
            self.notes.note(LINES)
            self.block(floor, ends, 0, base)

    def area(self, floor, new, item, shape):
        colour = new.rgb(shape.fill.colour, item.layer) or (0, 0, 0)
        corners = [point for edge in shape.boundaries for point in edge]
        heights = [(*point, 0)[2] for point in corners]
        if heights and max(heights) - min(heights) > 1e-6:
            self.notes.note(SLOPING)
            for edge in shape.boundaries:
                self.line(floor, [*edge, *edge[:1]])
            return
        if heights:
            flat = [[point[:2] for point in edge] for edge in shape.boundaries if len(edge) > 2]
            base = heights[0] - floor.level if any(len(point) > 2 for point in corners) else 0
            self.notes.note(FLAT)
            if flat:
                self.block(floor, join_holes(flat), 0, base, colour)

    def solid(self, floor, new, item, shape):
        colour = new.rgb(shape.fill.colour, item.layer) if shape.fill else None
        if not shape.fill:
            for edge in shape.edges:
                self.line(floor, list(edge))
            return
        for outline, *more in prisms(shape):
            if outline is None:
                self.notes.note(SLOPING)
                part = replace(shape, faces=more[0])
                for edge in part.edges:
                    self.line(floor, list(edge))
                continue
            low, high = more
            self.block(floor, outline, high - low, low - floor.level, colour or (200, 200, 200))

    def points(self, height):
        """The size in points of letters that are so many metres high."""
        size = height / CAPITAL / POINT
        whole = max(1, round(size))
        if abs(whole - size) > 0.02 * size:
            self.notes.note(POINTS)
        return whole

    def text(self, floor, new, item, shape):
        if shape.height < LEAST * CAPITAL * POINT:
            self.look(new, shape.pen, item.layer)
            drawn = lettering.drawn(shape, mcad.FONT, self.notes.note)
            for points in drawn.lines if drawn else ():
                self.line(floor, points)
            return
        self.look(new, shape.pen, item.layer)
        size = self.points(shape.height)
        high = size * POINT
        along = {"left": 0, "centre": -0.5, "right": -1}[shape.align] * width_of(shape.text) * high
        x, y = (value + more for value, more in zip(shape.position[:2], self.move, strict=True))
        across, up = (math.cos(shape.angle), math.sin(shape.angle)), (-math.sin(shape.angle), math.cos(shape.angle))
        place = tuple(p + a * along + u * high * RISE for p, a, u in zip((x, y), across, up, strict=True))
        number = self.project.number()
        face = shape.font or "Arial"
        self.project.add(
            raw.TEXTS, floor, records.text(number, floor.number, shape.text, size, place, shape.angle, face)
        )

    def guide(self, floor, shape):
        if shape.kind != "line":
            self.notes.note("line-lost: Guides that aren't straight were left out")
            return
        ends = [value + more for point in shape.places for value, more in zip(point[:2], self.move, strict=True)]
        number = self.project.number()
        self.project.add(raw.GUIDELINES, floor, records.guideline(number, floor.number, ends))

    def dimension(self, floor, shape):
        measure = dimensions.measure_of(shape)
        line = measure.tips
        points = line if measure.type == dimensions.ROTATED else [shape.points[name] for name in ("first", "second")]
        start, end, a, b = (
            tuple(value + more for value, more in zip(point[:2], self.move, strict=True)) for point in (*points, *line)
        )
        size = self.points(shape.style.height) if shape.style.height else FIGURES
        length = math.dist(start, end)
        x, y = (end[0] - start[0]) / length, (end[1] - start[1]) / length
        off = (a[1] - start[1]) * x - (a[0] - start[0]) * y
        angle = math.atan2(y, x)
        turn = math.remainder(angle, math.pi)
        turn += math.pi if turn <= -math.pi / 2 + 1e-9 else 0
        high = size * POINT
        wide = width_of(f"{length:.2f}") * high
        over = high * 1.15
        middle = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        place = (
            middle[0] - math.cos(turn) * wide / 2 - math.sin(turn) * over,
            middle[1] - math.sin(turn) * wide / 2 + math.cos(turn) * over,
        )
        self.notes.note(METRES)
        number = self.project.number()
        self.project.add(
            raw.DIMENSIONS,
            floor,
            records.dimension(number, floor.number, start, end, off, size, place, turn, "Arial"),
        )


def _middle(outline):
    """A place inside an outline, as near its middle as there is one on a few lines across it."""
    xs, ys = zip(*outline, strict=True)
    middle = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    places = [
        (min(xs) + (max(xs) - min(xs)) * a / 20, min(ys) + (max(ys) - min(ys)) * b / 20)
        for a in range(1, 20)
        for b in range(1, 20)
    ]
    inside = [place for place in places if is_inside(place, outline)]
    return min(inside, key=lambda place: math.dist(place, middle), default=middle)


def _way(start, end):
    return math.atan2(end[1] - start[1], end[0] - start[0])


def _room_by(rooms, start, end):
    """The number of the first room that's on the right of a side of a wall, or 0."""
    long = math.dist(start, end) or 1
    x, y = ((b - a) / long for a, b in zip(start, end, strict=True))
    for part in range(1, 20):
        place = [a + (b - a) * part / 20 + off * BESIDE for a, b, off in zip(start, end, (y, -x), strict=True)]
        for number, outline in rooms:
            if is_inside(place, outline):
                return number
    return 0


def _rebuilt(storey, start, gone, new, make):
    """A storey with other walls. The places of those that are gone, or changed, are from the start of the file."""
    data, changed = raw.Bytes(storey), {wall.at: wall for wall in new if wall.at >= 0}
    size = data.number(0)
    first = size + data.number(size)
    end, more = first + data.number(size + 12), data.number(size + 16)
    walls, place = [], first
    while place < end:
        stop = place + data.number(place)
        while stop < end and data.number(stop) == raw.SIDE:
            stop += raw.SIDE
        at = place + start
        if at in changed:
            walls.append(changed[at])
        elif at not in gone:
            one, other = data.points(place + 8, 2)
            walls.append(_Wall(one, other, data.length(place + 32), None, storey[place:stop], at))
        place = stop
    walls += [wall for wall in new if wall.at < 0]
    virtual = []
    if more:
        place = end + 12
        for _ in range(data.number(end + 8)):
            length = data.number(place + 4)
            if place + start not in gone:
                virtual.append(storey[place : place + length])
            place += length
    made, others = b"".join(make(walls)), b"".join(virtual)
    if others:
        others = struct.pack("<3I", 12, 12 + len(others), len(virtual)) + others
    counts = struct.pack("<3I", len(walls), len(made), len(others))
    return storey[: size + 8] + counts + storey[size + 20 : first] + made + others + storey[end + more :]
