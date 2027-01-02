"""Turns a general drawing into a FloorPlan 3D plan.

Walls are walls, with their doors and windows. Lines go in as the program has them after it has read a DXF file, on a
layer of their own, and a solid as a piece of furniture that has its own shapes. What hasn't changed in one of the program's own plans stays what it was.
"""

import math
import struct
from dataclasses import replace
from functools import partial

from oldcad.errors import FormatError
from oldcad.formats.dxf.tables import FIRST
from oldcad.formats.floorplan3d import building, template
from oldcad.formats.floorplan3d import document as raw
from oldcad.formats.floorplan3d.convert import BASE, CAPITAL, PAPER, PROGRAM, SLANT, convert
from oldcad.formats.floorplan3d.document import Document, Reader
from oldcad.model.shapes import Area, Fill, Line, Text
from oldcad.model.solids import Mesh
from oldcad.shared import native, triangles
from oldcad.shared.arial import width as width_of  # of the letters of Arial
from oldcad.shared.facing import has_depth
from oldcad.shared.simplify import Limits, at_real_size, simplify
from oldcad.shared.walls import find, without

BLACK, MAGENTA = 7, 6
PALETTE = (*((number, FIRST[number]) for number in range(1, MAGENTA + 1)), (BLACK, (0, 0, 0)))  # of lines
MOST_COMMANDS = 1 << 24
MOST_CORNERS = 65535  # of each of the shapes that a type has, and as many triangles
MOST_TEXT = 1000000  # millimetres
WIDER = 1.2  # times longer than it should be that a text can get before its letters have to be smaller
CLOSE = 30  # how far from one of its own colours another can be before there's a note
LEAVES = raw.TEXT, raw.LABEL  # that nothing else knows of, like anything that's furniture

COLOUR_NOTE = "colour-changed: Lines got the nearest of the seven colours that the program has for them"
ACROSS = "building-changed: The plan has lines across the faces of solids, as they had to be cut into triangles"
ROUNDED = "text-changed: The height of a turned text was rounded to whole millimetres"
SHRUNK = "text-changed: The letters of a text got smaller, so that it isn't much longer"
HIDDEN = "layer-changed: Solids and turned texts on hidden layers went to the second floor, which is hidden"
REDRAWN = "object-changed: What was changed is more than texts, lines or furniture, so its walls were made again, and the rest became lines and furniture"

LIMITS = Limits(
    program=PROGRAM,
    unit="mm",
    shapes=(Line, Text, Mesh),
    bold=True,
    slants=(0, SLANT),
    paper=PAPER,
    layers=500,
    layer_name=63,
    text=1000,
    letters="cp1252",
    length_of=lambda text: 2 * width_of(text),
    points=MOST_CORNERS,
    heights=True,
    several=True,
    furthest=1e8,
)
# A model has solids of any colour, also white ones, and areas in it can be solids too.
DEEP = replace(LIMITS, shapes=(Area, Line, Text, Mesh), fills=(Fill(),), holes=True, paper=None)
PALE = 190  # how bright all of a colour is if it's hard to see on the plan


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    original = native.given_back(original, Document)
    if before and before == original:
        return source.to_bytes(), []
    changes = _changes(source, before, original) if before else None
    if changes:
        gone, objects = changes
        added = replace(original, objects=objects, notes=[])
    else:
        source, gone, added = template.empty(), set(), original
    lost = []
    walls, fittings = find(added, lost.append)
    if any(planned.wall.openings for planned in walls.values()):
        lost.append(building.PLAIN)
    added = replace(added, objects=without(added.objects, {*walls, *fittings}))
    limits = DEEP if any(map(has_depth, added.walk())) else LIMITS
    new = simplify(at_real_size(added), limits)
    for note in dict.fromkeys(lost):
        new.note(note)
    if before and not changes:
        new.note(REDRAWN)
    own = {key: source.storeys[key - 1] for key in new.layers} if changes else {}
    names = {item.id: item.name for item in added.everything() if item.name}
    return _Writer(new, source, gone, own, names, walls).run(), new.notes


def _changes(source, before, original):
    """The numbers of the records that are gone from a plan, and its new objects, if the rest can stay."""
    if not source.packed or source.problem or source.free is None or original.front:
        return None
    if replace(original, objects=[], notes=[], source=None) != replace(before, objects=[], notes=[], source=None):
        return None
    storeys = {item.id: item for item in original.objects}
    gone, objects = set(), []
    for was in before.objects:
        item = storeys.pop(was.id, None)
        if item is None or replace(item, children=[]) != replace(was, children=[]):
            return None
        if item == was:
            continue
        left = {child.id: child for child in item.children}
        if was.source.kind == raw.IMPORTED:
            # It has all of its lines in one record, so that's made again.
            gone.add(was.source.number)
            objects += [replace(child, layer=item.layer) for child in item.children]
            continue
        for old in was.children:
            if left.get(old.id) == old:
                del left[old.id]
                continue
            record = old.source
            if old.children or record is None or old.word != "furniture" and record.kind not in LEAVES:
                return None
            gone.add(record.number)
        objects += [replace(child, layer=item.layer) for child in left.values()]
    return gone, [*objects, *storeys.values()]


class _Body:
    """Bytes with marks in them, which say where they are in the file."""

    def __init__(self, base):
        self.base, self.data = base, bytearray()

    def add(self, *parts):
        for part in parts:
            self.data += part

    def words(self, *values):
        self.data += struct.pack(f"<{len(values)}I", *values)

    def mark(self):
        self.words(self.base + len(self.data))

    def copy(self, source, start, end):
        """Some bytes from another file, with new numbers in the marks."""
        reader, place = Reader(source.body[:end], source.base), start
        while (found := reader.next_mark(place)) >= 0:
            self.add(source.body[place:found])
            self.mark()
            place = found + 4
        self.add(source.body[place:end])


def _name(text):
    data = text.encode("cp1252", "replace").replace(b"\0", b" ")
    return struct.pack("<I", len(data)) + data


def _kind(number, kind):
    return struct.pack("<IHH", number, *kind)


class _Writer:
    def __init__(self, new, source, gone, own, names, walls):
        self.new, self.source, self.gone = new, source, gone
        self.names = names  # of the objects, as simpler ones have none
        self.own = own  # the storeys of the layers, if they're already in the file
        self.free = source.free
        self.walls = walls
        self.types = []  # functions that write them
        self.placed = {}  # what goes on each storey, as functions that write it
        self.corners = {}  # what goes after that, which is where its walls meet
        self.layers = []  # the number of each, its name, whether it's shown, its lines and its texts
        self.hidden = []  # the numbers of storeys
        self.nearest = {}
        self.builder = building.Builder(self.number, self.types)

    def number(self):
        self.free += 1
        return self.free - 1

    def run(self):
        floors = [storey for storey in self.source.storeys if storey.kind == raw.STOREY]
        for key, layer in self.new.layers.items():
            items = [item for item in self.new.objects if (item.layer or min(self.new.layers)) == key]
            own = self.own.get(key)
            if own and not items and not any(wall.layer == key for wall in self.walls.values()):
                continue
            if own and own.kind == raw.STOREY:
                floor, shown = own, own.number == self.source.current
            else:
                hidden = not layer.visible and len(floors) > 1
                floor = floors[1] if hidden else next((f for f in floors if f.number == self.source.current), floors[0])
                shown = layer.visible
            lines, texts, before = [], [], len(self.placed.get(floor.number, []))
            self.build(key, floor)
            for item in items:
                self.object(item, floor, lines, texts)
            if not own and not layer.visible and len(self.placed.get(floor.number, [])) > before:
                self.new.note(HIDDEN)
                self.hidden = [floor.number]
            if lines or texts or not own or own.number in self.gone:
                name = layer.name or f"Layer {key}"
                numbers = self.number(), self.number(), self.number()
                self.layers.append((numbers, name, shown, lines, texts))
        return self.to_bytes()

    def to_bytes(self):
        source, body = self.source, _Body(self.source.base)
        self.settings(body)
        body.copy(source, source.settings, source.storeys_start - 4)
        for write in self.types:
            write(body)
        body.words(0)
        self.storeys(body)
        for layer in self.layers:
            self.layer(body, *layer)
        body.copy(source, source.storeys_end, len(source.body))
        if len(body.data) > raw.MOST_BYTES:
            raise FormatError(f"That's too much for {PROGRAM}")
        return source.with_body(bytes(body.data))

    def settings(self, body):
        """How everything is looked at, with the layers that are hidden, and the next free number."""
        source, place = self.source, self.source.seen_at
        body.add(source.body[: source.free_at], struct.pack("<I", self.free))
        body.add(source.body[source.free_at + 4 : place])
        old = {number: shown for number, shown in source.seen.items() if number not in self.gone}
        new = {numbers[0]: shown for numbers, _, shown, *_ in self.layers}
        if old or not all(new.values()) or self.hidden:
            kinds = {storey.number: storey.kind for storey in source.storeys} | dict.fromkeys(new, raw.IMPORTED)
            seen = dict.fromkeys(kinds, True) | old | new | dict.fromkeys(self.hidden, False)
            seen = {number: shown for number, shown in seen.items() if number in kinds and number not in self.gone}
            body.words(len(seen))
            flags = struct.pack(f"<I{raw.FILTERS}H", raw.FILTERS, *(n != raw.DIMENSIONS for n in range(raw.FILTERS)))
            for number, shown in seen.items():
                body.add(struct.pack("<IHI", 2, shown, number), _kind(number, kinds[number]), flags)
        else:
            body.words(0)
        body.copy(source, place + 4 + raw.SHOWN_SIZE * len(source.seen), source.settings)

    def storeys(self, body):
        source, place = self.source, self.source.storeys_start
        gone, added = [], {}

        def find(records):
            for record in records:
                if record.number in self.gone:
                    gone.append((record.start, record.end, None))
                else:
                    find(record.parts)

        for storey in source.storeys:
            if storey.number in self.gone:
                gone.append((storey.start, storey.end, None))
                continue
            find(storey.records)
            if storey.number in self.placed:
                first = storey.records[0].start
                graph = next(record.end for record in storey.records if record.kind == raw.GRAPH)
                gone += [(first, first, storey.number), (graph, graph, -storey.number)]
                added |= {
                    storey.number: self.placed[storey.number],
                    -storey.number: self.corners.get(storey.number, []),
                }
        for start, end, number in sorted(gone, key=lambda part: part[:2]):
            body.copy(source, place, start)
            place = end
            for write in added.get(number, []):
                write(body)
        body.copy(source, place, source.storeys_end)

    # What's in the drawing

    def build(self, key, floor):
        """The walls that are on a layer, which are only joined to each other."""
        first = min(self.new.layers)
        walls = {
            name: wall
            for name, wall in self.walls.items()
            if (wall.layer if wall.layer in self.new.layers else first) == key
        }
        if not walls:
            return
        graph = next(record.number for record in floor.records if record.kind == raw.GRAPH)
        written, corners = self.builder.add(walls, floor, graph)
        self.placed.setdefault(floor.number, []).extend(written)
        self.corners.setdefault(floor.number, []).extend(corners)

    def object(self, item, floor, lines, texts):
        faces = {}
        for shape in item.shapes:
            layer = item.layer
            if isinstance(shape, Mesh) and shape.fill:
                colour = self.solid_colour(shape.fill, layer)
                shown = shape.sides() if shape.pen else [[False] * len(face) for face in shape.faces]
                points = [_deep(point) for point in shape.places]
                if shape.pen and any(len(face) > 3 for face in shape.faces):
                    self.new.note(ACROSS)
                for face, sides in zip(shape.faces, shown, strict=True):
                    faces.setdefault(colour, []).extend(_triangles([points[corner] for corner in face], sides))
            elif isinstance(shape, Mesh):
                lines += [(self.colour(shape.pen, layer), list(edge)) for edge in shape.edges]
            elif isinstance(shape, Area):
                colour = self.solid_colour(shape.fill, layer)
                faces.setdefault(colour, []).extend(_cut(shape.boundaries))
                if shape.pen:
                    lines += [(self.colour(shape.pen, layer), [*edge, edge[0]]) for edge in shape.boundaries if edge]
            elif isinstance(shape, Text):
                self.text(shape, layer, floor, texts)
            elif len(shape.places) > 1:
                closed = shape.places[:1] if shape.closed else []
                lines.append((self.colour(shape.pen, layer), [*shape.places, *closed]))
        faces = {colour: found for colour, found in faces.items() if found}
        if faces:
            self.furniture(item, floor, faces)

    def solid_colour(self, fill, layer):
        rgb = self.new.rgb(fill.colour, layer) or (0, 0, 0)
        # The plan has the sides in the same colour.
        return tuple(level - CLOSE for level in PAPER) if math.dist(rgb, PAPER) < CLOSE / 2 else rgb

    def rgb(self, pen, layer):
        rgb = self.new.rgb(pen.colour, layer) or (0, 0, 0)
        return rgb if min(rgb) < PALE else (0, 0, 0)

    def colour(self, pen, layer):
        rgb = self.rgb(pen, layer)
        if rgb not in self.nearest:
            self.nearest[rgb], found = min(PALETTE, key=lambda colour: math.dist(colour[1], rgb))
            if math.dist(found, rgb) > CLOSE:
                self.new.note(COLOUR_NOTE)
        return self.nearest[rgb]

    def text(self, shape, layer, floor, texts):
        high, size = shape.height / CAPITAL, width_of(shape.text)
        wanted = shape.length or 2 * size * shape.width
        if size * high > wanted * WIDER > 0:
            high = wanted * WIDER / size
            self.new.note(SHRUNK)
        along = {"left": 0, "centre": -0.5, "right": -1}[shape.align] * size * high
        turn = (math.cos(shape.angle), math.sin(shape.angle))
        x, y, z = _deep(shape.position)
        x, y = x + turn[0] * along, y + turn[1] * along
        if turn[0] > 1 - 1e-9 and not shape.bold and not shape.slant:
            texts.append((self.colour(shape.pen, layer), (x, y + CAPITAL * high, z), high, shape.text))
            return
        red, green, blue = self.rgb(shape.pen, layer)
        colour, style = red | green << 8 | blue << 16, bool(shape.slant) + 2 * shape.bold
        whole = min(max(1, round(high)), MOST_TEXT)
        if abs(whole - high) > high / 50:
            self.new.note(ROUNDED)
        # Its place is the middle of it.
        across, up = size * high / 2, (BASE - 0.5) * high
        place = x + turn[0] * across - turn[1] * up, y + turn[1] * across + turn[0] * up, z - floor.level
        number, angle = self.number(), math.degrees(shape.angle) % 360

        def write(body):
            body.add(_kind(number, raw.TEXT), struct.pack("<IB4d4I", 2, 1, angle, *place, colour, style, whole, 0))
            body.add(b"Arial".ljust(65, b"\0"), _name(shape.text))
            body.mark()

        self.placed.setdefault(floor.number, []).append(write)

    def furniture(self, item, floor, faces):
        """A type with the triangles, and one of it where they were."""
        corners = [point for found in faces.values() for points, _ in found for point in points]
        sizes = [(min(values), max(values)) for values in zip(*corners, strict=True)]
        middle = *(sum(ends) / 2 for ends in sizes[:2]), sizes[2][0]
        kind, number = self.number(), self.number()
        name = self.names.get(item.id) or item.word.capitalize()
        self.types.append(partial(self.type, number=kind, name=name, faces=faces, middle=middle))
        place = middle[0], middle[1], middle[2] - floor.level

        def write(body):
            body.add(_kind(number, template.PLACED), template.PLACED_HEAD)
            body.add(struct.pack("<5d", 0, 0, *place), _kind(kind, template.OWN))
            body.add(_materials(faces), struct.pack("<I", 1))
            body.mark()

        self.placed.setdefault(floor.number, []).append(write)

    # Records

    def layer(self, body, numbers, name, _, lines, texts):
        """A storey for some lines, as the program makes for each layer of a DXF file."""
        storey, graph, number = numbers
        body.add(_kind(storey, raw.IMPORTED), struct.pack("<II", 1, 0), _name(name))
        body.add(_kind(graph, raw.GRAPH), struct.pack("<II", 1, 0))
        body.mark()
        if lines or texts:
            self.lines(body, number, lines, texts)
        body.words(0)
        body.mark()

    def lines(self, body, number, lines, texts):
        places, points, commands = {}, [], []

        def place(point):
            key = _deep(point)
            if key not in places:
                places[key] = len(points)
                points.append(key)
            return places[key]

        now = None
        for colour, line in lines:
            if colour != now:
                commands.append(raw.COLOUR << 24 | colour)
                now = colour
            act = raw.START[self.source.newer]
            for point in line:
                commands.append(act << 24 | place(point))
                act = raw.LINE[self.source.newer]
        for colour, top, high, words in texts:
            if colour != now:
                commands.append(raw.COLOUR << 24 | colour)
                now = colour
            data = words.encode("cp1252", "replace") + b"\0"
            data += bytes(-len(data) % 4)
            above = top[0], top[1] + high, top[2]
            commands.append(raw.LETTERS[self.source.newer] << 24 | place(top))
            commands.append(raw.START[False] << 24 | place(above))
            commands.append(raw.WORDS << 24 | len(data) // 4)
            commands += struct.unpack(f"<{len(data) // 4}I", data)
        if max(len(points), len(commands)) >= MOST_COMMANDS:
            raise FormatError(f"That's too much for one layer of {PROGRAM}")
        # They're near their middle, as the numbers don't have many digits.
        sizes = [(min(values), max(values)) for values in zip(*points, strict=True)]
        middle = [round((low + high) / 2) for low, high in sizes]
        near = [[value - centre for value, centre in zip(point, middle, strict=True)] for point in points]
        body.add(_kind(number, raw.IMPORT), struct.pack("<I", 2), _name("drawing.dxf"))
        body.add(struct.pack("<7d", 1, *middle, *(high - low for low, high in sizes)))
        ends = [end - centre for side in zip(*sizes, strict=True) for end, centre in zip(side, middle, strict=True)]
        body.add(struct.pack("<I6fI", BLACK, *ends, len(points)))
        body.add(struct.pack(f"<{3 * len(points)}f", *(value for point in near for value in point)))
        body.words(0, len(commands), *commands)
        body.words(0)
        body.mark()

    def type(self, body, number, name, faces, middle):
        """Something with its own shapes, as the program makes from a 3DS file."""
        label = name.encode("cp1252", "replace")[: raw.NAME - 1].ljust(raw.NAME, b"\0")
        body.add(_kind(number, template.OWN), template.TYPE_HEAD, label, template.TYPE_SIZES)
        body.add(_materials(faces), template.SHAPE_HEAD, struct.pack("<4f", 1, 1, 1, 1))
        body.add(_name("drawing.3ds"), struct.pack("<I", len(faces)))
        for index, colour in enumerate(faces):
            body.add(_name(f"M{index}"), template.looks(colour), struct.pack("<I", 0))
        shapes = [shape for index, found in enumerate(faces.values()) for shape in _shapes(index, found, middle)]
        body.words(len(shapes))
        for index, (points, sides) in enumerate(shapes):
            body.add(struct.pack("<I", 2), _name(f"Mesh{index}"), struct.pack("<IH", len(points), len(sides)))
            body.add(*(struct.pack("<3f", *point) for point in points), bytes(8))
            body.add(*(struct.pack("<5H", *side) for side in sides))
            body.add(struct.pack("<12f", 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0))
        body.words(0)
        body.mark()


def _materials(faces):
    found = [struct.pack("<I", len(faces))]
    for index, colour in enumerate(faces):
        found.append(template.MATERIAL_HEAD + f"M{index}".encode()[:16].ljust(17, b"\0") + bytes(colour) + bytes(9))
    return b"".join(found)


def _shapes(material, faces, middle):
    """The points and the triangles of some faces, in parts that are small enough."""
    places, points, sides = {}, [], []
    for corners, shown in faces:
        if len(places) + 3 > MOST_CORNERS or len(sides) >= MOST_CORNERS:
            yield points, sides
            places, points, sides = {}, [], []
        for corner in corners:
            if corner not in places:
                places[corner] = len(points)
                points.append([value - centre for value, centre in zip(corner, middle, strict=True)])
        sides.append((*(places[corner] for corner in corners), shown, material))
    if sides:
        yield points, sides


def _deep(point):
    return (*map(float, point), 0.0)[:3]


def _triangles(points, sides):
    """Triangles for a face, with bits for the sides of each that the pen draws."""
    if len(points) < 3:
        return []
    edges = {frozenset((a, b)) for a, b, shown in zip(points, [*points[1:], points[0]], sides, strict=True) if shown}
    facing = triangles.normal(points)
    if not facing:
        return []
    found = []
    for triangle in triangles.face(points, facing):
        ends = zip(triangle, [*triangle[1:], triangle[0]], strict=True)
        found.append((tuple(triangle), sum((4 >> side) * (frozenset(pair) in edges) for side, pair in enumerate(ends))))
    return found


def _cut(boundaries):
    """Triangles for a flat area with holes, without any sides that show."""
    boundaries = [[_deep(point) for point in points] for points in boundaries if len(points) > 2]
    facing = boundaries and triangles.normal(boundaries[0])
    if not facing:
        return []
    plane = triangles.Plane(boundaries[0], facing)
    found = triangles.area([[plane.down(point) for point in points] for points in boundaries]) or []
    return [(tuple(tuple(plane.up(corner)) for corner in triangle), 0) for triangle in found]
