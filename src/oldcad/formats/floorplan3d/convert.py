"""Turns a FloorPlan 3D plan into a general drawing.

What everything is, with its heights, goes in the shapes of each object, and its sign on the plan in what's drawn. The
plan shows one storey, as the program does, and each of them has its own layer. Places are in millimetres.
"""

import math
import struct
from dataclasses import dataclass, field
from itertools import pairwise

from oldcad.errors import FormatError
from oldcad.formats.dxf.tables import FIRST
from oldcad.formats.floorplan3d import document as raw
from oldcad.formats.floorplan3d import openings, walls
from oldcad.formats.floorplan3d.solid import Builder
from oldcad.model import buildings, drawing
from oldcad.model.shapes import Colour, Dimension, Fill, Line, Lines, Pen, Text, named
from oldcad.model.solids import Mesh
from oldcad.shared.arial import width as width_of  # of the letters of Arial

PROGRAM = "FloorPlan 3D"
PAPER = 220, 220, 220
BLACK, RED, GREY = (Colour(rgb=rgb) for rgb in ((0, 0, 0), (255, 0, 0), (180, 180, 180)))
ORANGE = Colour(rgb=(255, 160, 64))  # of a driveway on the plan
PEN, FAINT = Pen(colour=BLACK), Pen(0.5, colour=BLACK)
DASHED = Pen(dots=(4, 3), colour=BLACK)
CAPITAL, BASE = 0.716, 0.7  # of the height of a text, and how far its letters are under the top of its line
SLANT = 0.2126  # radians, of an italic letter
NOSING = 20  # millimetres that a step goes over the one under it
ARROW = 200, 70  # how long the one on some stairs is, and half its width
TREAD = 50  # how thick one is
INSET = 50, 100  # from the ends of the stairs to those of the line along them
AWAY, PAST, TICK, GAP, SMALL = 150, 70, 44, 28, 140  # the lines and the letters of a dimension
STEP = math.radians(12)
FRONT, SPLASH = 25.4, 12.7  # of a worktop, over what's under it, and the edge along the wall
MOST_TURNS = 400  # steps of some stairs
MOST_CORNERS = 2000000  # of everything that's put down, as many things can be of one big type
SIZES = {(1, 9): 4, (1, 11): 8, (3, 11): 8, (4, 11): 8, (6, 11): 4}  # where the height, width and depth of boxes are
RAIL = 50.8  # millimetres across one of a balcony
DECK_POST = 70  # bytes before the end that the size of its posts is
LIBRARY = "building-lost: Some things only have their places marked, as oldcad doesn't know the shapes of their types"
BOXES = "building-changed: Cookers, fridges and other machines are only boxes"
OTHERS = "building-info: The program shows other storeys in grey, and here they're on hidden layers"
UNKNOWN = "object-lost: Some things that oldcad doesn't know were left out"
IMPOSSIBLE = "object-lost: Something with an impossible size or place isn't shown"
BAYS = "building-changed: Bay and bow windows are shown flat"
IN_ROOFS = "building-lost: Skylights and dormers were left out"
TEXTURES = "colour-lost: Colours are shown without their textures"
TOO_MANY = "object-lost: There are too many things with a lot of detail to show all of them"


@dataclass
class _Floor:
    """A storey while it's being converted.

    The heights of walls, doors, windows, slabs and roofs are from 0, and those of all that's put down from the storey.
    """

    storey: raw.Storey
    object: drawing.Object
    walls: dict = field(default_factory=dict)  # by number
    ends: set = field(default_factory=set)  # nodes that only one wall goes to

    @property
    def level(self):
        return self.storey.level


def convert(document):
    return _Converter(document).drawing


class _Converter:
    def __init__(self, document):
        self.document = document
        self.next, self.corners = 1, 0
        self.drawing = drawing.Drawing(PROGRAM, [], "mm", paper=PAPER, source=document, problem=document.problem)
        self.flights = {}
        main = next((storey.number for storey in document.storeys if storey.number == document.current), None)
        main = main or next((storey.number for storey in document.storeys if storey.kind == raw.STOREY), None)
        hidden = False
        seen = document.seen
        for index, storey in enumerate(document.storeys, 1):
            shown = storey.number == main or storey.kind != raw.STOREY and seen.get(storey.number, True)
            hidden |= (
                not shown
                and seen.get(storey.number, True)
                and any(record.kind != raw.GRAPH or record.parts for record in storey.records)
            )
            self.drawing.layers[index] = drawing.Layer(index, BLACK, storey.name, shown, shown)
            trade = None
            if storey.kind == raw.STOREY:
                trade = buildings.Storey(storey.name, storey.level, storey.heights[0])
            item = drawing.Object(self.number(), "storey", index, name=storey.name, trade=trade, source=storey)
            self.drawing.objects.append(item)
            self.storey(_Floor(storey, item))
        if hidden:
            self.drawing.note(OTHERS)

    def number(self):
        self.next += 1
        return self.next - 1

    def type(self, record):
        return self.document.types.get(record.type)

    def colours(self, record):
        """The colours of something, which are its type's unless it has its own."""
        kind = self.type(record)
        found = record.materials or (kind.materials if kind else [])
        return [Colour(rgb=material.rgb) for material in found] or [GREY]

    def add(self, floor, kind, shapes, drawn=None, parent=None, **fields):
        item = drawing.Object(self.number(), kind, shapes=shapes, drawn=drawn, **fields)
        item.worked_out = drawn is not None
        (parent or floor.object).children.append(item)
        return item

    def storey(self, floor):
        records = floor.storey.records
        meets = {}
        for record in records:
            if record.kind == raw.WALL:
                floor.walls[record.number] = record
                for piece in record.pieces:
                    for node in piece.nodes:
                        meets[node] = meets.get(node, 0) + 1
            if record.kind == raw.FLIGHT:
                self.flights[record.number] = record
        floor.ends = {node for node, count in meets.items() if count == 1} | {0}
        for record in records:
            self.safely(floor, record)
        if floor.storey.dimensions:
            self.dimensions(floor)

    def safely(self, floor, record):
        """Convert something, or note that it couldn't be."""
        convert = {
            raw.WALL: self.wall,
            raw.GRAPH: self.graph,
            raw.TEXT: self.text,
            raw.ROOM: self.room,
            raw.ROOF: self.roof,
            raw.IMPORT: self.imported,
            raw.FLIGHT: self.flight,
            raw.SPIRAL: self.spiral,
            raw.LOT: self.lot,
            raw.NODE: None,
            raw.OPENING: None,  # the stairs that made it say the same
            raw.LABEL: None,  # of a room that's gone, as a room has its own
            **dict.fromkeys(raw.SURFACES),  # the same
        }.get(record.kind, self.placed)
        if not record.known:
            self.drawing.note(UNKNOWN)
            return
        if not convert:
            return
        numbers = [*record.place, record.angle, record.lift, record.height, floor.level]
        numbers += [value for corner in record.corners for value in corner]
        for piece in record.pieces:
            numbers += [*piece.starts, *piece.ends, piece.bottom, piece.top]
        if not walls.is_sane(numbers):
            self.drawing.note(IMPOSSIBLE)
            return
        try:
            convert(floor, record)
        except (FormatError, ValueError, OverflowError, ZeroDivisionError, struct.error):
            self.drawing.note(IMPOSSIBLE)

    # Walls, with their doors and windows

    def wall(self, floor, record):
        kind = self.type(record)
        if kind and kind.kind in raw.OPEN_TYPES:
            return  # it's only the edge of a slab
        sides = walls.sides_of(kind)
        found, gaps = [], []
        for part in record.parts:
            if not walls.is_sane([*part.place, part.angle]):
                self.drawing.note(IMPOSSIBLE)
                continue
            shape = openings.shape_of(self.document.types.get(part.type))
            found.append((part, shape))
            if shape:
                turn = math.radians(part.angle)
                ends = [part.place[0] + math.cos(turn) * x for x in (shape.start, shape.start + shape.width)]
                gaps.append(walls.Gap(*ends, part.place[2], part.place[2] + shape.height))
        colours = self.colours(record)
        drawn = [Lines(walls.lines_of(record, sides, gaps, floor.ends), PEN)]
        solid = walls.solid_of(record, sides, gaps, colours[min(1, len(colours) - 1)], FAINT)
        start, end = walls.length_of(record)
        line = Builder(record.place, record.angle)
        bottom = min((piece.bottom for piece in record.pieces), default=0)
        high = max((piece.top for piece in record.pieces), default=0) - bottom
        holes = [
            buildings.Opening(
                _opening(part, shape),
                gap.start - start,
                gap.end - gap.start,
                gap.high - gap.low,
                gap.low - bottom,
                *openings.ways_of(shape, part),
            )
            for (part, shape), gap in zip([pair for pair in found if pair[1]], gaps, strict=True)
        ]
        middle = (sides[0] - sides[1]) / 2
        trade = buildings.Wall(line.at(start, middle), line.at(end, middle), sum(sides), high, holes)
        name = kind.name if kind else ""
        item = self.add(floor, "wall", [solid], drawn, trade=trade, name=name, source=record)
        for part, shape in found:
            self.opening(floor, item, record, part, shape)

    def opening(self, floor, item, wall, part, shape):
        kind = self.document.types.get(part.type)
        name = kind.name if kind else ""
        place = Builder(wall.place, wall.angle).at(*part.place[:2])
        level = part.place[2]
        builder = Builder(place, wall.angle + math.radians(part.angle), level)
        if not shape:
            self.drawing.note(LIBRARY)
            self.add(floor, _opening(part), [_cross(place, level)], parent=item, name=name, source=part)
            return
        materials = part.materials or kind.materials
        if shape.solids:
            drawn, solids = self.solids(kind, materials, builder)
        elif kind.kind[1] == raw.DOORS:
            drawn, solids = openings.door(shape, builder, materials, part.opened)
        else:
            if kind.kind[0] in openings.BAYS:
                self.drawing.note(BAYS)
            drawn, solids = openings.window(shape, builder, materials)
        self.add(floor, _opening(part, shape), solids, drawn, parent=item, name=name, source=part)

    # What's written

    def graph(self, floor, record):
        for part in record.parts:
            self.safely(floor, part)

    def text(self, floor, record, parent=None):
        self.add(floor, "text", self.letters(record, floor.level), parent=parent, source=record)

    def letters(self, record, level):
        """The lines of a text. Its place is the middle of them all, but each starts at the left."""
        lines = record.name.replace("\r\n", "\n").split("\n")
        high = record.height
        longest = max(map(width_of, lines)) * high
        builder = Builder(record.place, math.radians(record.angle))
        found = []
        for index, line in enumerate(lines):
            if not line.strip():
                continue
            place = builder.at(-longest / 2, (len(lines) / 2 - index - BASE) * high)
            turn = math.radians(record.angle)
            pen, long = Pen(colour=Colour(rgb=record.colour)), width_of(line) * high
            lean, bold = SLANT * (record.style & 1), record.style > 1
            size = CAPITAL * high, high / 2
            found.append(Text(place, line, record.font, *size, turn, lean, pen=pen, bold=bold, length=long))
        return found

    def imported(self, floor, record):
        path = record.path
        if not walls.is_sane([path.scale, *path.move, *(value for point in path.points for value in point)]):
            self.drawing.note(IMPOSSIBLE)
            return
        points = [
            tuple((value + move) * path.scale for value, move in zip(point, path.move, strict=True))
            for point in path.points
        ]

        def colour(number):
            # It only has the first ones, again and again, and 7 is white there, which is black on paper that's pale.
            return Colour(rgb=FIRST[number % 8]) if number % 8 != 7 else BLACK

        for number, line in path.lines:
            if len(line) > 1:
                closed = line[0] == line[-1] and len(line) > 3
                places = [points[place] for place in (line[:-1] if closed else line)]
                flat = places if any(point[2] for point in places) else [point[:2] for point in places]
                self.add(floor, "line", [Line(flat, Pen(colour=colour(number)), closed)])
        for number, start, top, words in path.texts:
            # However it was turned, the program writes it straight, down from where it starts.
            high = math.dist(points[start], points[top])
            x, y, _ = points[start]
            pen, long = Pen(colour=colour(number)), width_of(words) * high
            shape = Text((x, y - CAPITAL * high), words, "Arial", CAPITAL * high, high / 2, pen=pen, length=long)
            self.add(floor, "text", [shape])

    # Rooms, and what's over and under them

    def room(self, floor, record):
        outline = [corner[:2] for corner in record.corners]
        if len(outline) < 3:
            return
        # What's round some rooms, or a slab, is like a room without an area.
        room = buildings.Room(record.name, outline) if record.area else None
        line = Line([(*point, floor.level) for point in outline], FAINT, True)
        item = self.add(floor, "room" if room else "outline", [line], [], name=record.name, trade=room, source=record)
        for part in record.parts:
            if part.kind == raw.LABEL:
                self.safely_in(item, self.text, floor, part)
            elif part.kind in raw.SURFACES:
                self.safely_in(item, self.surface, floor, part, outline)

    def safely_in(self, item, convert, floor, part, *values):
        if part.hidden:
            return
        if not part.known:
            self.drawing.note(UNKNOWN)
            return
        if not walls.is_sane([*part.place, part.angle, part.height]):
            self.drawing.note(IMPOSSIBLE)
            return
        convert(floor, part, *values, parent=item)

    def surface(self, floor, record, outline, parent=None):
        colours = [Colour(rgb=material.rgb) for material in record.materials] or [GREY]
        kinds = [None, *raw.SURFACES]
        if kinds.index(record.kind) == 1:
            # The floor and the ceiling of a room, which only show in 3D.
            mesh = Mesh(
                [(*point, record.height) for point in outline], [list(range(len(outline)))], FAINT, Fill(colours[0])
            )
            self.add(
                floor,
                "ceiling" if record.height > floor.level + 1 else "floor",
                [mesh],
                [],
                parent=parent,
                source=record,
            )
            for part in record.parts:
                self.safely(floor, part)
            return
        name = {2: "slab", 3: "balcony", 4: "deck"}[kinds.index(record.kind)]
        # It's from the floor to the height in the file.
        drawn = [Line(outline, Pen(colour=colours[0]), True)]
        builder = Builder(level=floor.level)
        builder.prism(outline, 0, record.height - floor.level)
        shapes = [builder.mesh(colours[0], FAINT)]
        if name != "slab":
            more, rails = self.rails(record, outline, name, record.height)
            drawn += more
            shapes += rails
        self.add(floor, name, shapes, drawn, parent=parent, name=record.name, source=record)

    def rails(self, record, outline, name, level):
        """The rails round a balcony or a deck, which are a little inside its edges."""
        places = {"balcony": (574, 606, -12), "deck": (1522, 1554, -53)}[name]
        high, post, inset = (struct.unpack_from("<d", record.data, place % len(record.data))[0] for place in places)
        if not all(0 < size < 10000 for size in (high, post, inset)):
            raise FormatError
        corners = outline if _area(outline) > 0 else outline[::-1]
        inner = _inset(corners, inset)
        colour = Pen(colour=Colour(rgb=(139, 108, 67) if name == "balcony" else (180, 156, 107)))
        drawn, shapes = self.railing([*inner, inner[0]], RAIL, post, high, level, colour)
        if name == "deck":
            size = struct.unpack_from("<d", record.data, len(record.data) - DECK_POST)[0]
            for corner, beside in zip(corners, _inset(corners, size), strict=True):
                # Under each corner there's a thick post.
                turn = (corner[0], beside[1]), (beside[0], corner[1])
                drawn.append(Line([corner, turn[0], beside, turn[1]], colour, True))
        return drawn, shapes

    def railing(self, points, wide, post, high, level, pen):
        """A rail along a line with a post at each corner."""
        lines, posts, builder = [], [], Builder(level=level)
        for index, point in enumerate(points[:-1] if points[0] == points[-1] else points):
            near = points[index + 1] if index + 1 < len(points) else points[index - 1]
            turned = Builder(point, math.atan2(near[1] - point[1], near[0] - point[0]))
            half = post / 2
            box = [turned.at(x, y) for x, y in ((-half, -half), (half, -half), (half, half), (-half, half))]
            posts.append(Line(box, pen, True))
            builder.prism(box, 0, high)
        for a, b in pairwise(points):
            long = math.dist(a, b)
            if long <= post:
                continue
            along = Builder(a, math.atan2(b[1] - a[1], b[0] - a[0]))
            ends = post / 2, long - post / 2
            lines += [[along.at(x, side * wide / 2) for x in ends] for side in (-1, 1)]
            box = [along.at(x, y) for x, y in ((ends[0], -wide / 2), (ends[1], -wide / 2))]
            box += [along.at(x, y) for x, y in ((ends[1], wide / 2), (ends[0], wide / 2))]
            builder.prism(box, high - wide, high)
        return [*posts, Lines(lines, pen)], [builder.mesh(pen.colour)]

    def roof(self, floor, record):
        colours = self.colours(record)
        pen = Pen(colour=colours[0])
        shapes, drawn, skipped = [], [], False
        for face in record.parts:
            if face.kind != raw.ROOF_FACE or not face.known or len(face.corners) < 3:
                self.drawing.note(UNKNOWN)
                continue
            if not walls.is_sane(value for corner in face.corners for value in corner):
                self.drawing.note(IMPOSSIBLE)
                continue
            skipped |= bool(face.children)
            points = [(x, y, z) for x, y, z in face.corners]
            shapes.append(Mesh(points, [list(range(len(points)))], FAINT, Fill(colours[0])))
            drawn.append(Line([point[:2] for point in points], pen, True))
        if skipped:
            self.drawing.note(IN_ROOFS)
        kind = self.type(record)
        self.add(floor, "roof", shapes, drawn, name=kind.name if kind else "", source=record)

    # Everything that's put down somewhere

    def placed(self, floor, record):
        kind = self.type(record)
        if not kind:
            raise FormatError
        level = floor.level + record.place[2]
        builder = Builder(record.place, math.radians(record.angle), level)
        family, name = record.kind[1], kind.name
        what = {
            raw.COLUMNS: ("column", self.column),
            raw.CABINETS: ("cabinet", self.cabinet),
            raw.FENCES: ("fence", self.fence),
            raw.BALUSTRADES: ("balustrade", self.fence),
            raw.DRIVEWAYS: ("driveway", self.driveway),
        }.get(family if not kind.solids else None)
        if what:
            drawn, shapes = what[1](record, kind, builder)
            self.add(floor, what[0], shapes, drawn, name=name, source=record)
        elif kind.solids:
            drawn, shapes = self.solids(kind, record.materials or kind.materials, builder)
            self.add(floor, "furniture", shapes, drawn, name=name, source=record)
        elif kind.kind in SIZES:
            self.drawing.note(BOXES)
            high, wide, deep = struct.unpack_from("<3d", kind.data, SIZES[kind.kind])
            if not all(0 < size < openings.MOST for size in (high, wide, deep)):
                raise FormatError
            builder.box((-wide / 2, wide / 2), (-deep / 2, deep / 2), (0, high))
            box = ((-1, -1), (1, -1), (1, 1), (-1, 1))
            drawn = [Line([builder.at(x * wide / 2, y * deep / 2) for x, y in box], PEN, True)]
            self.add(floor, "furniture", [builder.mesh(self.colours(record)[0])], drawn, name=name, source=record)
        else:
            self.drawing.note(LIBRARY)
            self.add(floor, "furniture", [_cross(record.place[:2], level)], name=name, source=record)

    def solids(self, kind, materials, builder):
        """The sign and the shapes of something that has its own in the file."""
        self.corners += sum(len(solid.points) + len(solid.faces) for solid in kind.solids)
        if self.corners > MOST_CORNERS:
            self.drawing.note(TOO_MANY)
            return [], []
        colours = [Colour(rgb=material.rgb) for material in materials] or [GREY]
        drawn, shapes, signs = [], [], any(solid.flat for solid in kind.solids)
        for solid in kind.solids:
            points = [(*builder.at(x, y), builder.level + z) for x, y, z in solid.points]
            by_colour = {}
            for index, face in enumerate(solid.faces):
                place = solid.materials[index] if index < len(solid.materials) else 0
                by_colour.setdefault(place if place < len(colours) else 0, []).append(index)
            for place, mine in by_colour.items():
                colour = colours[place]
                if solid.flat or not signs:
                    edges = {}
                    for index in mine:
                        face = solid.faces[index]
                        for a, b in zip(face, [*face[1:], face[0]], strict=True):
                            if a != b:
                                edges[min(a, b), max(a, b)] = [points[a][:2], points[b][:2]]
                    drawn.append(Lines(list(edges.values()), Pen(colour=colour)))
                if not solid.flat:
                    # The first bit is the last side, as in a 3DS file. The program shows all of them on the plan.
                    hidden = (
                        [[not shown & (4 >> side) for side in range(3)] for shown in (solid.shown[i] for i in mine)]
                        if solid.shown
                        else []
                    )
                    faces = [list(solid.faces[index]) for index in mine]
                    shapes.append(Mesh(points, faces, None if hidden else FAINT, Fill(colour), hidden=hidden))
        return drawn, shapes

    def column(self, record, kind, builder):
        colour = self.colours(record)[0]
        across, deep = struct.unpack_from("<2d", kind.data, 18)
        shape = struct.unpack_from("<I", kind.data, 2)[0]
        high = struct.unpack_from("<d", record.data, 4)[0]
        if not all(0 < size < openings.MOST for size in (across, deep)) or not abs(high) < openings.MOST:
            raise FormatError
        if shape:
            steps = range(round(2 * math.pi / STEP))
            outline = [(across / 2 * math.cos(STEP * step), across / 2 * math.sin(STEP * step)) for step in steps]
        else:
            outline = [(x * across / 2, y * deep / 2) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        builder.prism(outline, 0, high)
        line = Line([builder.at(*point) for point in outline], Pen(colour=colour), True)
        return [line], [builder.mesh(colour)]

    def cabinet(self, record, kind, builder):
        """Part of a row of cabinets, which goes along from its back left corner."""
        body, top = [*self.colours(record), GREY][:2]
        wide, high, deep = struct.unpack_from("<3d", kind.data, 12)
        sort, size = struct.unpack_from("<Id", record.data, 24)
        reader = raw.Reader(record.data, place=36)
        beside = [reader.reference(), reader.reference()]
        deep += FRONT
        if sort == 2:
            wide = size
        if not all(0 < value < openings.MOST for value in (wide, high, deep)):
            raise FormatError
        pen, front = Pen(colour=top), Pen(colour=body)
        if sort == 1:
            # It fills the corner that two rows make.
            box = [(0, 0), (-deep, 0), (-deep, -deep), (0, -deep)]
            drawn = [Line([builder.at(*point) for point in (box[1], box[0], box[3])], pen)]
            builder.prism(box, 0, high)
            return drawn, [builder.mesh(body)]
        lines = [[(0, 0), (0, wide)], [(SPLASH, 0), (SPLASH, wide)], [(deep, 0), (deep, wide)]]
        lines += [[(0, y), (deep, y)] for y, other in zip((0, wide), beside, strict=True) if not other]
        drawn = [Lines([[builder.at(*point) for point in line] for line in lines], pen)]
        drawn.append(Line([builder.at(deep - FRONT, y) for y in (0, wide)], front))
        builder.box((0, deep - FRONT), (0, wide), (0, high - FRONT))
        shapes = [builder.mesh(body)]
        builder.box((0, deep), (0, wide), (high - FRONT, high))
        return drawn, [*shapes, builder.mesh(top)]

    def fence(self, record, kind, builder):
        high, _, wide = struct.unpack_from("<3d", kind.data, 16)
        post = struct.unpack_from("<d", kind.data, 48)[0]
        long = struct.unpack_from("<d", record.data, 56)[0]
        if not all(0 < size < openings.MOST for size in (high, wide, post, long)):
            raise FormatError
        ends = [builder.at(0, y) for y in (0, long)]
        return self.railing(ends, wide, post, high, builder.level, Pen(colour=self.colours(record)[0]))

    def driveway(self, record, kind, builder):
        """A strip through two or more places, with sharp bends. It's in one colour on the plan, whatever its own is."""
        count = struct.unpack_from("<I", record.data, 4)[0]
        if not 1 < count <= len(record.data) // 24:
            raise FormatError
        places = [struct.unpack_from("<3d", record.data, 8 + 24 * index) for index in range(count)]
        # After a number for each place there's one for each part between them, and how wide that is.
        sizes = [struct.unpack_from("<d", record.data, 20 + 28 * count + 12 * index)[0] for index in range(count - 1)]
        if not walls.is_sane(value for place in places for value in place):
            raise FormatError
        if not all(0 < size < openings.MOST for size in sizes):
            raise FormatError
        ways = []
        for (x, y, _), (right, top, _) in pairwise(places):
            long = math.dist((x, y), (right, top))
            if long < 1e-3:
                raise FormatError
            ways.append(((right - x) / long, (top - y) / long))
        left, right = [], []
        parts = list(zip(ways, sizes, strict=True))
        for (x, y, z), (a, one), (b, two) in zip(places, [parts[0], *parts], [*parts, parts[-1]], strict=True):
            turn, along = a[0] * b[1] - a[1] * b[0], a[0] * b[0] + a[1] * b[1]
            if abs(turn) > 0.05:
                # Where the two sides meet.
                out = [(one * q - two * p) / 2 / turn for p, q in zip(a, b, strict=True)]
            elif along > 0:
                out = -(a[1] + b[1]) * (one + two) / 8, (a[0] + b[0]) * (one + two) / 8
            else:
                raise FormatError  # it turns right back
            left.append((x + out[0], y + out[1], z))
            right.append((x - out[0], y - out[1], z))
        for (a, b), (c, d) in zip(pairwise(right), pairwise(left), strict=True):
            builder.face(a, b, d, c)
        outline = [builder.at(x, y) for x, y, _ in [*left, *reversed(right)]]
        return [Line(outline, Pen(colour=ORANGE), True)], [builder.mesh(self.colours(record)[0])]

    def flight(self, floor, record):
        """Straight stairs, and the landing before them if there's one."""
        kind = self.type(record)
        wide = struct.unpack_from("<d", record.data, 5)[0]
        steps, run, _, _, tread, riser = struct.unpack_from("<I5d", record.data, _steps_at(record))
        if not 0 < steps <= MOST_TURNS or not all(0 < size < openings.MOST for size in (wide, run, tread, riser)):
            raise FormatError
        builder = Builder(record.place, math.radians(record.angle), floor.level + record.place[2])
        go, half = tread - NOSING, wide / 2
        lines = [[(x, 0), (x, run)] for x in (-half, half)]
        lines += [[(-half, y), (half, y)] for y in (*(go * step for step in range(1, steps + 1)), run)]
        tip = run - INSET[1]
        lines += [[(0, INSET[0]), (0, tip)], [(0, tip), (-ARROW[1], tip - ARROW[0])]]
        lines += [[(-ARROW[1], tip - ARROW[0]), (ARROW[1], tip - ARROW[0])], [(ARROW[1], tip - ARROW[0]), (0, tip)]]
        drawn = [Lines([[builder.at(*point) for point in line] for line in lines], PEN)]
        drawn.append(Line([builder.at(-half, 0), builder.at(half, 0)], Pen(colour=RED)))
        for step in range(steps):
            top = (step + 1) * riser
            builder.box((-half, half), (go * step, go * step + tread), (top - TREAD, top))
        drawn += self.landing(record, builder)
        name = kind.name if kind else ""
        self.add(floor, "stairs", [builder.mesh(self.colours(record)[0])], drawn, name=name, source=record)

    def landing(self, record, builder):
        """The file has two opposite corners of it, without the nosing of its two sides at the steps."""
        corners = struct.unpack_from("<6d", record.data, _steps_at(record) + 93)
        ends = [(corners[place], corners[place + 1]) for place in (0, 3)]
        if not walls.is_sane(corners):
            raise FormatError
        back = Builder((0, 0), -math.atan2(builder.sin, builder.cos))
        x, y = builder.place[:2]
        found = [back.at(a - x, b - y) for a, b in ends]
        (left, right), (front, far) = (sorted(values) for values in zip(*found, strict=True))
        if far - front < 1 or right - left < 1:
            return []
        # The stairs before it come from one of its sides.
        other = next((flight for flight in self.flights.values() if flight is not record
                      and abs(flight.place[2] + _rise(flight) - record.place[2]) < 200), None)  # fmt: skip
        if other:
            side = back.at(other.place[0] - x, other.place[1] - y)[0]
            left, right = (
                (left - NOSING, right) if side < left else (left, right + NOSING) if side > right else (left, right)
            )
        box = [(left, front), (right, front), (right, far + NOSING), (left, far + NOSING)]
        builder.prism(box, -TREAD, 0)
        return [Line([builder.at(*point) for point in box], Pen(colour=self.colours(record)[0]), True)]

    def spiral(self, floor, record):
        kind = self.type(record)
        data = record.data
        place = _steps_at(record)
        steps = struct.unpack_from("<I", data, place)[0]
        start, turn = struct.unpack_from("<d16xd", data, len(data) - 76)
        inner, outer = struct.unpack_from("<2d", data, len(data) - 16)
        riser = struct.unpack_from("<d", data, place + 36)[0]
        sizes = inner, outer, riser
        if (
            not 0 < steps <= MOST_TURNS
            or not all(0 < size < openings.MOST for size in sizes)
            or not 0 < abs(turn) < 360
        ):
            raise FormatError
        builder = Builder(record.place, math.radians(record.angle), floor.level + record.place[2])

        def at(radius, degrees):
            angle = math.radians(degrees)
            return radius * math.cos(angle), radius * math.sin(angle)

        circle = [builder.at(*at(inner, math.degrees(STEP) * step)) for step in range(round(2 * math.pi / STEP))]
        lines = [[at(inner, start + turn * step), at(outer, start + turn * step)] for step in range(steps + 1)]
        tip = at((inner + outer) / 2, start)
        for side in (-1, 1):
            angle = math.radians(start - math.copysign(90, turn) - turn / 2) + side * math.atan2(*ARROW[::-1])
            size = math.hypot(*ARROW)
            lines.append([tip, (tip[0] + size * math.cos(angle), tip[1] + size * math.sin(angle))])
        drawn = [Lines([[builder.at(*point) for point in line] for line in lines], PEN), Line(circle, PEN, True)]
        for step in range(steps):
            ends = start + turn * step, start + turn * (step + 1)
            ends = sorted(ends)
            box = [at(inner, ends[0]), at(outer, ends[0]), at(outer, ends[1]), at(inner, ends[1])]
            builder.prism(box, (step + 1) * riser - TREAD, (step + 1) * riser)
        name = kind.name if kind else ""
        self.add(floor, "stairs", [builder.mesh(self.colours(record)[0])], drawn, name=name, source=record)

    def lot(self, floor, record):
        """A piece of land, with the lines that nothing can be built past."""
        kind = self.type(record)
        if not kind:
            raise FormatError
        builder = Builder(record.place, math.radians(record.angle))
        count = struct.unpack_from("<I", kind.data, 52)[0]
        if not 2 < count <= (len(kind.data) - 56) // 144:
            raise FormatError
        sides = [struct.unpack_from("<2d16xd", kind.data, 56 + 144 * index) for index in range(count)]
        if not all(0 < long < 1e8 and abs(way) < 1e4 and abs(off) < 1e8 for long, way, off in sides):
            raise FormatError
        place, lines, limits, drawn = (0.0, 0.0), [], [], []
        size = max(long for long, *_ in sides) / 25
        for index, (long, way, off) in enumerate(sides):
            angle = math.radians(way)
            along = math.cos(angle), math.sin(angle)
            end = place[0] + along[0] * long, place[1] + along[1] * long
            lines.append([builder.at(*place), builder.at(*end)])
            middle = (place[0] + end[0]) / 2, (place[1] + end[1]) / 2
            turn = builder_angle = math.atan2(builder.sin, builder.cos) + angle
            limits.append([builder.at(x - along[1] * off, y + along[0] * off) for x, y in (place, end)])
            degrees = way % 360
            # Its length is inside, and which way it goes outside.
            for words, apart in ((f"{long:.0f}", 0.25), (_bearing(degrees), -1)):
                up = 1 if not math.pi / 2 < builder_angle % (2 * math.pi) <= math.pi + 0.01 else -1
                turn = builder_angle + (0 if up > 0 else math.pi)
                low = apart * size if up > 0 else -(apart + CAPITAL) * size
                spot = builder.at(middle[0] - along[1] * low, middle[1] + along[0] * low)
                drawn.append(Text(spot, words, "Arial", CAPITAL * size, size / 2, turn, align="centre", pen=PEN,
                                  length=width_of(words) * size))  # fmt: skip
            # Each corner's number is outside the side that ends there.
            spot = builder.at(
                end[0] + along[1] * size + along[0] * size / 3, end[1] - along[0] * size + along[1] * size / 3
            )
            spot = spot[0], spot[1] - CAPITAL * size / 2
            drawn.append(
                Text(spot, str((index + 1) % count + 1), "Arial", CAPITAL * size, size / 2, align="centre", pen=PEN)
            )
            place = end
        shapes = [Lines(lines, PEN), Lines(limits, DASHED)]
        self.add(floor, "lot", shapes, [*shapes, *drawn], name=kind.name, source=record)

    def dimensions(self, floor):
        """How long each wall is on the outside, if the plan shows that. It's only worked out, as the file doesn't say."""
        rooms = [record for record in floor.storey.records if record.kind == raw.ROOM]
        # What's round a group of rooms is one without a name or an area.
        outside = {room.number for room in (*self.document.rooms, *rooms) if not room.area}
        for wall in floor.walls.values():
            kind = self.type(wall)
            if kind and kind.kind in raw.OPEN_TYPES:
                continue
            offsets = walls.sides_of(kind)
            builder = Builder(wall.place, wall.angle)
            for side, way in ((0, 1), (1, -1)):
                mine = [piece for piece in wall.pieces if piece.rooms[side] in outside]
                if len(mine) != len(wall.pieces) or not mine:
                    continue
                ends = mine[0].starts[side], mine[-1].ends[side]
                off = way * offsets[side]
                points = [builder.at(end, off) for end in ends]
                if walls.is_sane(value for point in points for value in point) and math.dist(*points) > 1:
                    self.dimension(floor, points, builder.at(ends[0], off + way * AWAY), way)

    def dimension(self, floor, points, line, way):
        start, end = points
        long = math.dist(start, end)
        along = (end[0] - start[0]) / long, (end[1] - start[1]) / long
        out = -along[1] * way, along[0] * way

        def at(point, x, y):
            return tuple(p + x * a + y * b for p, a, b in zip(point, along, out, strict=True))

        lines = [[at(start, -PAST, AWAY), at(end, PAST, AWAY)]]
        lines += [[at(point, 0, GAP), at(point, 0, AWAY + PAST)] for point in points]
        lines += [[at(point, -TICK * way, AWAY - TICK), at(point, TICK * way, AWAY + TICK)] for point in points]
        turn = math.atan2(along[1], along[0])
        turn = turn + math.pi if not -math.pi / 2 + 1e-6 < turn <= math.pi / 2 + 1e-6 else turn
        up = -math.sin(turn), math.cos(turn)
        words = f"{long:.0f}"
        middle = at(start, long / 2, AWAY)
        place = tuple(p + u * 20 for p, u in zip(middle, up, strict=True))
        text = Text(place, words, "Arial", CAPITAL * SMALL, SMALL / 2, turn, align="centre", pen=PEN,
                    length=width_of(words) * SMALL)  # fmt: skip
        shape = Dimension("aligned", named(("first", "second", "line"), [start, end, line]), pen=PEN)
        self.add(floor, "dimension", [shape], [Lines(lines, PEN), text])


def _opening(record, shape=None):
    if record.kind[1] == raw.DOORS and shape and not shape.leaf and not shape.solids:
        return "opening"
    return "window" if record.kind[1] in (raw.WINDOWS, raw.OWN_WINDOWS) else "door"


def _cross(place, level, size=100):
    """A mark for something whose shape isn't known."""
    x, y = place
    return Lines([[(x - size, y - size, level), (x + size, y + size, level)],
                  [(x - size, y + size, level), (x + size, y - size, level)]], FAINT)  # fmt: skip


def _steps_at(record):
    """Where the number of steps is, which is after the holes that the stairs have in the floor and the ceiling."""
    reader = raw.Reader(record.data, place=41)
    reader.reference()
    reader.reference()
    return reader.place + 16


def _rise(flight):
    """How high some stairs go."""
    return struct.unpack_from("<d", flight.data, _steps_at(flight) + 12)[0] if len(flight.data) >= 93 else 0


def _area(outline):
    return sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(outline, [*outline[1:], outline[0]], strict=True)) / 2


def _inset(corners, size):
    """An outline that goes anticlockwise, that much further in."""
    found = []
    for index, corner in enumerate(corners):
        before, after = corners[index - 1], corners[(index + 1) % len(corners)]
        ways = [(b[0] - a[0], b[1] - a[1]) for a, b in ((before, corner), (corner, after))]
        ways = [(x / math.hypot(x, y), y / math.hypot(x, y)) for x, y in ways]
        (ax, ay), (bx, by) = ways
        share = 1 + ax * bx + ay * by
        if share < 1e-3:
            raise FormatError
        found.append((corner[0] - (ay + by) * size / share, corner[1] + (ax + bx) * size / share))
    return found


def _bearing(degrees):
    seconds = round(degrees * 3600) % (360 * 3600)
    return f"{seconds // 3600}d {seconds // 60 % 60}m {seconds % 60}s"
