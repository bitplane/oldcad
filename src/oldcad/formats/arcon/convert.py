"""Turns an ArCon project into a general drawing.

What everything is, with its heights, goes in the shapes of each object, and its sign on the plan in what's drawn. The
plan shows one storey, as the program does, and each of them has its own layer. Places are in centimetres, which the
program shows its sizes in.
"""

import math
from dataclasses import dataclass, field

from oldcad.formats.arcon import document as raw
from oldcad.formats.arcon import roofs, walls
from oldcad.formats.arcon.document import Damaged
from oldcad.formats.arcon.inside import inside_on_right
from oldcad.formats.arcon.planes import Solid, area, height, is_inside, level, rising, unit
from oldcad.formats.arcon.stairs import outline_of
from oldcad.formats.arcon.stairs import stairs as steps_of
from oldcad.model import buildings, drawing
from oldcad.model.shapes import Area, Colour, Dimension, Fill, Line, Lines, Pen, Place, Reference, Text
from oldcad.model.solids import SEAM, Mesh
from oldcad.shared.arial import width as width_of  # of the letters of Arial

PROGRAM = "ArCon+"
SCALE = 100  # which the program starts at, and its letters are for
BLACK, GREY = Colour(rgb=(0, 0, 0)), Colour(rgb=(160, 160, 160))
PEN = Pen(colour=BLACK)
THIN = Pen(0.5, colour=BLACK)
DASHED = Pen(0.5, dashes=(3, 1.5), on_paper=True, colour=BLACK)
GUIDE = Pen(0.5, dots=(1, 3), colour=Colour(rgb=(0, 0, 255)))
HATCH = Fill(BLACK, lines=((math.pi / 4, 1.2),))
PLASTER, TILES, TIMBER, STONE = (
    Fill(Colour(rgb=rgb)) for rgb in ((224, 220, 210), (168, 88, 62), (196, 158, 112), (176, 176, 176))
)
EM = 127 / 360  # centimetres on paper to a point
CAPITAL, RISE, LINE = 0.716, 0.905, 1.15  # of the letters of Arial, and how far apart its lines are
TICK, CROSSING = 12.5, 25  # the ends of a dimension
OVERHANG = 50  # of a guideline, past everything else
MOST_MEETINGS = 4000000  # of walls with each other, to know which side of them is the inside
MOST_TESTS = 2000000  # of whether an opening is in a wall, or a name in a room
ON_WALL = 5  # centimetres that an opening can be from the middle of its wall
NAMED, WITH_AREA = 1, 8  # what the label of a room shows
TO_CEILING = 0.1  # how far what's as high as its storey is from the next one
OLD_PREFIXES = ("Ke", "Er", "Ob", "Da")  # kinds of storey, in front of the names in the oldest projects

LIBRARY_OPENINGS = "building-changed: Doors have one plain leaf and windows are only holes, as their shapes are in the program's library"
LIBRARY_OBJECTS = "building-lost: Furniture and other objects only have their places marked, as they're in the program's own library: "
TEXTURES = "colour-lost: Colours and textures were left out"
UNKNOWN_SIZES = (
    "building-lost: Some doors and windows are only marked, as their sizes aren't known in files from older versions"
)
LOOSE = "building-lost: Some doors and windows aren't in a wall"


@dataclass
class _Gap:
    """A hole in a wall."""

    hole: raw.Hole
    along: float
    width: float
    slopes: tuple  # under it, and on top of it


@dataclass
class _Floor:
    """A storey while it's being converted, in centimetres."""

    storey: raw.Storey
    layer: int
    object: drawing.Object
    joints: dict = field(default_factory=dict)  # how many walls end at each place
    rooms: list = field(default_factory=list)  # the closed lines round them
    roofs: list = field(default_factory=list)
    turned_round: dict | None = (
        None  # the stretches of walls that have the inside on their right, by the id of the wall
    )
    dormers: list = field(default_factory=list)  # the line along the front of each, and how thick its walls are

    @property
    def level(self):
        return self.storey.level * 100

    @property
    def low(self):
        return self.storey.bottom * 100

    @property
    def high(self):
        return self.storey.top * 100


def convert(document):
    return _Converter(document).drawing


class _Converter:
    def __init__(self, document):
        self.document = document
        self.next = 1
        self.record = None  # that something is being made from
        self.tests = 0
        self.meetings = 0
        self.drawing = drawing.Drawing(PROGRAM, [], "cm", source=document, problem=document.problem)
        self.floors = []
        for index, building in enumerate(document.buildings):
            self.building(index, building)
        shown = self.shown()
        for floor in self.floors:
            self.drawing.layers[floor.layer].visible = self.drawing.layers[floor.layer].was_visible = floor in shown
        self.around()
        kinds = {raw.STOREYS: "walls", raw.OPENINGS: "doors and windows", raw.DORMER_WINDOWS: "windows of dormers"}
        for kind in sorted(document.missing):
            self.drawing.note(f"file-lost: Some {kinds.get(kind) or NAMES.get(kind, 'parts')} couldn't be read")

    def number(self):
        self.next += 1
        return self.next - 1

    def shown(self):
        """The storey that the program opens at, and the one beside it in each of the other buildings."""
        main = next((floor for floor in self.floors if floor.storey.number == self.document.current), None)
        main = main or min(self.floors, key=lambda floor: abs(floor.level), default=None)
        groups = {}
        for floor in self.floors:
            groups.setdefault(floor.object.relations[0].ids[0], []).append(floor)
        found = [
            min(group, key=lambda floor: (floor is not main, abs(floor.level - main.level)))
            for group in groups.values()
        ]
        for floor in self.floors:
            floor.object.relations = []
        return found

    def add(self, floor, kind, shapes, drawn=None, **fields):
        fields.setdefault("source", self.record)
        item = drawing.Object(self.number(), kind, shapes=shapes, drawn=drawn, **fields)
        item.worked_out = drawn is not None
        floor.object.children.append(item)
        return item

    def building(self, index, building):
        several = len(self.document.buildings) > 1
        item = drawing.Object(self.number(), "building", name=building.name)
        mine = {}
        for storey in building.storeys:
            name = storey.name[2:] if storey.name[:2] in OLD_PREFIXES and storey.name[2:3].isupper() else storey.name
            layer = len(self.floors) + 1
            full = f"{building.name or f'Building {index + 1}'}: {name}" if several else name
            self.drawing.layers[layer] = drawing.Layer(layer, BLACK, full, scale=SCALE)
            trade = buildings.Storey(name, storey.level * 100, storey.height * 100)
            part = drawing.Object(self.number(), "storey", layer, name=name, trade=trade, source=storey)
            part.relations = [drawing.Relation("parents", 0, [item.id])]
            floor = _Floor(storey, layer, part)
            self.floors.append(floor)
            mine.setdefault(storey.number, floor)
            item.children.append(part)
        self.drawing.objects.append(item)
        if not mine:
            return
        self.mine, self.first = mine, next(iter(mine.values()))
        # The roofs come first, as walls don't go through them.
        made = []
        for record in building.found[raw.ROOFS]:
            made += self.safely(raw.ROOFS, self.roof, record)
        gaps = self.gaps(building)
        for floor in mine.values():
            floor.joints = walls.joints([wall for wall in map(_scaled, floor.storey.walls) if wall])
            for wall in floor.storey.walls:
                self.safely(raw.STOREYS, self.wall, floor, wall, gaps)
        for kind, convert in (
            (raw.ROOMS, self.room),
            (raw.STAIRS, self.stairs),
            (raw.SUPPORTS, self.support),
            (raw.CHIMNEYS, self.chimney),
            (raw.BEAMS, self.beam),
            (raw.CEILING_CUTOUTS, self.ceiling_cutout),
        ):
            for record in building.found[kind]:
                self.safely(kind, convert, record)
        for floor, item in made:
            floor.object.children.append(item)
        for kind, convert in (
            (raw.DORMERS, self.dormer),
            (raw.DORMER_WINDOWS, self.dormer_window),
            (raw.SKYLIGHTS, self.skylight),
            (raw.DIMENSIONS, self.dimension),
            (raw.TEXTS, self.text),
            (raw.GUIDELINES, self.guideline),
        ):
            for record in building.found[kind]:
                self.safely(kind, convert, record)

    def safely(self, kind, convert, *values):
        """Convert something, or note that it couldn't be."""
        record = values[0][-1] if kind == raw.ROOFS else values[0]
        self.record = record if isinstance(record, raw.Bytes) else None
        try:
            found = convert(*values)
        except (Damaged, ZeroDivisionError, OverflowError, ValueError):
            self.document.missing.add(kind)
            return []
        return found or []

    def floor(self, number):
        return self.mine.get(number, self.first)

    def letters(self, font, lines):
        """What the program writes, from the top left of the first letter."""
        size = font.size * EM * SCALE / 10
        turn = math.radians(font.angle)
        x, y = (value * 100 for value in font.position)
        found = []
        for index, line in enumerate(lines):
            down = size * (RISE + LINE * index)
            place = x + math.sin(turn) * down, y - math.cos(turn) * down
            long = width_of(line) * size
            pen = Pen(colour=BLACK)
            found.append(Text(place, line, font.face, CAPITAL * size, size / 2, turn, pen=pen, length=long))
        return found

    def gaps(self, building):
        """The holes in each wall, by the id of the wall."""
        found, every = {}, [*building.found[raw.OPENINGS], *building.found[raw.WALL_CUTOUTS]]
        lengths = {id(floor): [(wall, _scaled(wall)) for wall in floor.storey.walls] for floor in self.mine.values()}
        for hole in every:
            floor = self.floor(hole.storey)
            x, y = (value * 100 for value in hole.position)
            best, far = None, ON_WALL
            self.tests += len(lengths[id(floor)])
            if self.tests > MOST_TESTS:
                self.drawing.note("building-lost: There are too many doors and windows to show all of them")
                break
            for wall, scaled in lengths[id(floor)]:
                if wall.virtual or not scaled:
                    continue
                across, up = unit(scaled.start, scaled.end)
                a, b = x - scaled.start[0], y - scaled.start[1]
                off, along = abs(a * up - b * across), a * across + b * up
                if off < far and -1 < along < math.dist(scaled.start, scaled.end) + 1:
                    best, far = (wall, scaled, along), off
            if not best:
                self.drawing.note(LOOSE)
                self.add(floor, hole.kind, [_cross((x, y))], name=hole.library)
                continue
            if hole.width <= 0 or hole.height <= 0:
                self.drawing.note(UNKNOWN_SIZES)
                self.add(floor, hole.kind, [_cross((x, y))], name=hole.library)
                continue
            if hole.library:
                self.drawing.note(LIBRARY_OPENINGS)
            wall, scaled, along = best
            way = unit(scaled.start, scaled.end)
            wide = hole.width * 100
            left = tuple(a + b * (along - wide / 2) for a, b in zip(scaled.start, way, strict=True))
            first = hole.sill, hole.height
            second = hole.right or first
            ends = [(floor.level + 100 * sill, floor.level + 100 * (sill + high)) for sill, high in (first, second)]
            slopes = tuple(rising(left, way, one, (other - one) / wide) for one, other in zip(*ends, strict=True))
            found.setdefault(id(wall), []).append(_Gap(hole, along - wide / 2, wide, slopes))
        return found

    def wall(self, floor, wall, gaps):
        scaled = _scaled(wall)
        if not scaled:
            return
        if wall.virtual:
            self.add(floor, "virtual wall", [Line([scaled.start, scaled.end], DASHED)], source=wall)
            return
        corners, lines = walls.outline_of(scaled, floor.joints)
        mine = sorted(gaps.get(id(wall), []), key=lambda gap: gap.along)
        parts = list(walls.pieces(scaled, corners, mine))
        made = walls.body(scaled, parts, floor.low, floor.high, [found.faces for found in floor.roofs])
        openings = []
        for gap in mine:
            heights = [height(slope, self.at(scaled, place)) for slope in gap.slopes for place in _ends(gap)]
            low, top = min(heights), max(heights)
            hole = buildings.Opening(gap.hole.kind, gap.along, gap.width, top - low, low - floor.low)
            if gap.hole.opened is not None:
                right, far = self.ways_of(floor, gap, wall)
                hole.opens, hole.swing = "hinged", buildings.Swing(right, (far,), gap.hole.opened)
            openings.append(hole)
        high = floor.high - floor.low
        trade = buildings.Wall(scaled.start, scaled.end, scaled.thickness, high, openings)
        drawn = [Area([part], HATCH) for part, holes in parts if not holes]
        drawn.append(Lines(lines, PEN))
        fill = Fill(Colour(rgb=wall.colour)) if wall.colour else PLASTER
        shapes = [Mesh(made.points, made.faces, PEN, fill, SEAM)] if made.faces else []
        item = self.add(floor, "wall", shapes, drawn, trade=trade, source=wall)
        for gap in mine:
            self.opening(floor, item, scaled, gap)

    def at(self, wall, along, across=0):
        """A place along a wall, to the left of its middle."""
        x, y = unit(wall.start, wall.end)
        return wall.start[0] + x * along - y * across, wall.start[1] + y * along + x * across

    def opening(self, floor, item, wall, gap):
        hole, half = gap.hole, wall.thickness / 2
        left, right = _ends(gap)
        box = [self.at(wall, *place) for place in ((left, -half), (right, -half), (right, half), (left, half))]
        drawn = [Line(box, PEN, True)]
        if hole.kind == "window":
            drawn.append(Line([self.at(wall, left), self.at(wall, right)], PEN))
            if hole.label:
                drawn += self.letters(hole.label, [f"SH {hole.sill * 100:.2f}"])
        # It's only a frame in the middle of the wall, and a leaf.
        frame = [
            (*point, height(slope, point))
            for slope, places in zip(gap.slopes, ((left, right), (right, left)), strict=True)
            for point in (self.at(wall, place) for place in places)
        ]
        shapes = [Line(frame, PEN, True)]
        if hole.opened is not None:
            leaf = self.leaf(floor, wall, gap, item.source)
            drawn.append(Line(leaf, PEN))
            low, top = (height(slope, leaf[0]) for slope in gap.slopes)
            shapes.append(Line([(*point, low) for point in leaf] + [(*point, top) for point in leaf[::-1]], PEN, True))
        item.children.append(
            drawing.Object(
                self.number(),
                hole.kind,
                shapes=shapes,
                drawn=drawn,
                worked_out=True,
                name=hole.library,
                source=hole,
            )
        )

    def ways_of(self, floor, gap, source):
        """Whether a door opens to the right of its wall, and whether its hinge is at the far end."""
        along, (outwards, turned) = gap.along + gap.width / 2, gap.hole.swing
        other = any(first <= along / 100 <= last for first, last in self.turned_round(floor).get(id(source), ()))
        right = outwards != other
        return right, turned != right

    def leaf(self, floor, wall, gap, source):
        """Both ends of an open door, from its hinge."""
        right, far = self.ways_of(floor, gap, source)
        hinge, way = (gap.along + gap.width, -1) if far else (gap.along, 1)
        side = -1 if right else 1
        off = side * wall.thickness / 2
        across, up = math.cos(gap.hole.opened) * gap.width, math.sin(gap.hole.opened) * gap.width
        return [self.at(wall, hinge, off), self.at(wall, hinge + way * across, off + side * up)]

    def turned_round(self, floor):
        if floor.turned_round is None:
            floor.turned_round = {}
            listed = [wall for wall in floor.storey.walls if _scaled(wall)]
            self.meetings += len(listed) ** 2
            if self.meetings <= MOST_MEETINGS:
                for index, first, last in inside_on_right([(wall.start, wall.end) for wall in listed]):
                    floor.turned_round.setdefault(id(listed[index]), []).append((first, last))
        return floor.turned_round

    def room(self, record):
        floor = self.floor(record.number(8))
        name = record.words(180, record.number(12))
        label = raw.Font.at(record, 24, 96)
        x, y = (value * 100 for value in label.position)
        if not floor.rooms:
            floor.rooms = [
                loop for loop in walls.loops([w for w in map(_scaled, floor.storey.walls) if w]) if area(loop) < 0
            ]
        self.tests += sum(map(len, floor.rooms))
        outline = None
        if self.tests <= MOST_TESTS:
            inside = [loop for loop in floor.rooms if is_inside((x, y), loop)]
            outline = min(inside, key=lambda loop: abs(area(loop)), default=None)
        lines = [name] if name else []
        shapes, trade = [], None
        if outline:
            trade = buildings.Room(name, outline[::-1])
            shapes = [Line([(*point, floor.level) for point in trade.outline], PEN, True)]
            if record.number(92) & WITH_AREA:
                # The program takes the corners to the nearest centimetre first.
                whole = [tuple(math.floor(value + 0.5) for value in point) for point in outline]
                lines.append(f"{abs(area(whole)) / 10000:.2f} m²")
        drawn = self.letters(label, lines)
        item = self.add(floor, "room", shapes or drawn, drawn if shapes else None, name=name, trade=trade)
        note = record.words(180 + record.number(12), record.number(16))
        if note:
            item.attributes["note"] = drawing.Attribute(note)

    def stairs(self, record):
        floor = self.floor(record.number(8))
        try:
            found = steps_of(record)
        except Damaged:
            self.drawing.note("building-changed: Some stairs are only a line, as their kind isn't known")
            self.add(floor, "stairs", [Line(outline_of(record), THIN)])
            return
        self.drawing.note(
            "building-changed: Stairs have only their steps, as their rails and sides are worked out by the program"
        )
        solid = Solid()
        up = (0, 0, floor.level)
        for outline, low, top in found.treads:
            solid.block(outline, *(tuple(a + b for a, b in zip(slope, up, strict=True)) for slope in (low, top)))
        drawn = [Line(outline, THIN, True) for outline, _, _ in found.treads]
        lines = [f"{max(1, found.steps)} Steps."]
        if found.steps:
            lines.append(f"{round(found.rise, 1):g}/{round(found.tread, 1):g}")
        drawn += self.letters(raw.Font.at(record, 61, 129), lines)
        item = self.add(floor, "stairs", [Mesh(solid.points, solid.faces, THIN, TIMBER)], drawn, name=found.kind)
        for name in ("steps", "rise", "tread", "height"):
            item.attributes[name] = drawing.Attribute(getattr(found, name), "length" if name != "steps" else "number")

    def post(self, record, kind, fill):
        """Something upright with a box or a circle for its outline."""
        floor = self.floor(record.number(8))
        x, y = (value * 100 for value in record.points(12, 1)[0])
        wide, deep, high = (value * 100 for value in record.lengths(24, 3))
        turn = record.length(36)
        if record.byte(40):
            high = floor.high - TO_CEILING - floor.low
        if kind == "support" and not record.number(20):
            angles = [math.tau * step / 32 for step in range(32)]
            corners = [(wide / 2 * math.cos(angle), deep / 2 * math.sin(angle)) for angle in angles]
        else:
            corners = [(a * wide / 2, b * deep / 2) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        place = Place.at((x, y), angle=turn)
        outline = [place.point(corner) for corner in corners]
        self.block(floor, kind, outline, floor.low, floor.low + high, fill)

    def block(self, floor, kind, outline, low, high, fill, hatch=HATCH):
        if high == low and fill is not TIMBER and kind == "block":
            return self.add(floor, "area", [Area([[(*point, low) for point in outline]], fill, PEN)])
        solid = Solid()
        solid.block(outline, level(low), level(high))
        drawn = [Area([outline], hatch, PEN)] if hatch else [Line(outline, DASHED, True)]
        smooth = 0.35 if len(outline) > 16 else 0
        return self.add(floor, kind, [Mesh(solid.points, solid.faces, PEN, fill, smooth)], drawn)

    def support(self, record):
        self.post(record, "support", STONE)

    def chimney(self, record):
        self.post(record, "chimney", STONE)

    def beam(self, record):
        floor = self.floor(record.number(8))
        outline = [tuple(value * 100 for value in point) for point in record.points(12, 4)]
        high = record.length(375) * 100
        low = (
            floor.low if record.byte(379) else floor.high - (floor.storey.ceiling + floor.storey.suspended) * 100 - high
        )
        kind = "lower beam" if record.byte(379) else "upper beam"
        self.block(floor, kind, outline, low, low + high, TIMBER, None)

    def ceiling_cutout(self, record):
        floor = self.floor(record.number(8))
        outline = [tuple(value * 100 for value in point) for point in record.points(40, record.number(32))]
        self.add(floor, "ceiling cutout", [Line(outline, DASHED, True)])

    def roof(self, record):
        """The roof, and the storey that it's on. It's added later, to be on top."""
        storey, kind, outline, settings, whole = record
        floor = self.floor(storey)
        name = ROOFS.get(kind, "")
        if not outline:
            raise Damaged("A roof has no outline")
        edge = [tuple(value * 100 for value in point) for point in outline]
        try:
            found = roofs.roof(roofs.sides_of(settings, len(outline)), floor.level)
        except Damaged:
            self.drawing.note("building-changed: Some roofs are only an outline, as their settings aren't known")
            return [
                (floor, drawing.Object(self.number(), "roof", shapes=[Line(edge, PEN, True)], name=name, source=whole))
            ]
        if not found.faces:
            self.drawing.note("building-changed: Some roofs are only an outline, as they have too many corners")
            return [
                (
                    floor,
                    drawing.Object(
                        self.number(), "roof", shapes=[Line(found.edge, PEN, True)], name=name, source=whole
                    ),
                )
            ]
        floor.roofs.append(found)
        solid = Solid()
        for face, slope in found.faces:
            solid.face([(*point, height(slope, point)) for point in face])
        mesh = Mesh(solid.points, solid.faces, PEN, TILES, SEAM)
        flat = [[point[:2] for point in line] for line in mesh.edges]
        item = drawing.Object(self.number(), "roof", shapes=[mesh], drawn=[Lines(flat, THIN)], name=name, source=whole)
        item.worked_out = True
        item.trade = self.trade_of(found, floor)
        return [(floor, item)]

    def trade_of(self, found, floor):
        """What the shared model has a name for: a lean-to, a gable or a hip roof with one slope on a rectangle."""
        pitches = [side.slopes[0][0] for side in found.sides]
        edge = found.edge
        ways = [unit(a, b) for a, b in zip(edge, [*edge[1:], edge[0]], strict=True)]
        square = len(edge) == 4 and all(
            abs(a[0] * b[0] + a[1] * b[1]) < 1e-3 for a, b in zip(ways, [*ways[1:], ways[0]], strict=True)
        )
        if not square or any(len(side.slopes) > 1 for side in found.sides):
            return None
        sloping = [index for index, pitch in enumerate(pitches) if pitch < roofs.UPRIGHT]
        starts = [found.sides[index].slopes[0][1] for index in sloping]
        if max(pitches[index] for index in sloping) - min(pitches[index] for index in sloping) > 1e-3:
            return None
        if max(starts) - min(starts) > 0.1:
            return None
        kind = {1: "lean-to", 2: "gable", 4: "hip"}.get(len(sloping))
        lengths = [math.dist(a, b) for a, b in zip(edge, [*edge[1:], edge[0]], strict=True)]
        first = sloping[0]
        if kind == "hip":
            first = 0 if lengths[0] >= lengths[1] else 1
        if kind is None or kind == "gable" and sloping[1] - sloping[0] != 2:
            return None
        x, y = ways[first]
        long, wide = lengths[first], lengths[(first + 1) % 4]
        pitch = math.radians(pitches[first])
        return buildings.Roof(kind, edge[first], long, wide, pitch, math.atan2(y, x), starts[0] + floor.level)

    def dormer(self, record):
        floor = self.floor(record.number(8))
        start = tuple(value * 100 for value in record.points(28, 1)[0])
        main = None
        for found in floor.roofs:
            if is_inside(start, found.edge):
                main = found
        found = roofs.dormer(record, main, floor.level)
        floor.dormers.append((found.corners, found.wall))
        front = Line(found.plan or found.corners, PEN, len(found.plan) > 2)
        if not found.faces:
            self.drawing.note(
                "building-changed: Some dormers are only a line along their front, as their shape isn't known"
            )
            self.add(floor, "dormer", [front], name=found.kind)
            return
        solid, sides = Solid(), Solid()
        for face, slope in found.faces:
            solid.face([(*point, height(slope, point)) for point in face])
        for face, slope in found.body:
            for a, b in zip(face, [*face[1:], face[0]], strict=True):
                tops = [height(slope, point) for point in (a, b)]
                lows = [height(found.under, point) for point in (a, b)]
                if any(top - low > 0.01 for top, low in zip(tops, lows, strict=True)) and self.outside(found, a, b):
                    sides.face([(*a, lows[0]), (*b, lows[1]), (*b, tops[1]), (*a, tops[0])])
        shapes = [Mesh(solid.points, solid.faces, PEN, TILES, SEAM)]
        if sides.faces:
            shapes.append(Mesh(sides.points, sides.faces, PEN, PLASTER, SEAM))
        drawn = [Lines([[point[:2] for point in line] for line in shapes[0].edges], THIN), front]
        self.add(floor, "dormer", shapes, drawn, name=found.kind)

    def outside(self, found, a, b):
        """Whether a line is on the front or a side of a dormer, and not between two of its slopes."""
        (start, end), way = found.corners, found.way
        along = unit(start, end)
        wide = math.dist(start, end)
        places = [
            [sum((p - s) * w for p, s, w in zip(point, start, direction, strict=True)) for direction in (along, way)]
            for point in (a, b)
        ]
        return any(
            all(abs(place[axis] - value) < 0.01 for place in places) for axis, value in ((0, 0), (0, wide), (1, 0))
        )

    def dormer_window(self, hole):
        floor = self.floor(hole.storey)
        place = tuple(value * 100 for value in hole.position)
        if hole.width <= 0:
            self.drawing.note(UNKNOWN_SIZES)
            self.add(floor, hole.kind, [_cross(place)], name=hole.library)
            return
        if hole.library:
            self.drawing.note(LIBRARY_OPENINGS)
        slope = next((slope for found in floor.roofs if (slope := found.slope_at(place))), None)
        size = math.hypot(*slope[:2]) if slope else 0
        x, y = (slope[1] / size, -slope[0] / size) if size else (1, 0)
        half = hole.width * 50
        ends = [(place[0] + x * half * side, place[1] + y * half * side) for side in (-1, 1)]
        low = floor.level + hole.sill * 100
        frame = [(*point, z) for z, points in ((low, ends), (low + hole.height * 100, ends[::-1])) for point in points]
        wall = next((size for line, size in floor.dormers if _off(line, place) < size / 2 + ON_WALL), 0)
        box = [
            (a - y * wall * part, b + x * wall * part)
            for part, points in ((-0.5, ends), (0.5, ends[::-1]))
            for a, b in points
        ]
        drawn = [Line(box, PEN, True)] if wall else [Line(ends, PEN)]
        if hole.label:
            drawn += self.letters(hole.label, [f"SH {hole.sill * 100:.2f}"])
        self.add(floor, hole.kind, [Line(frame, PEN, True)], drawn, name=hole.library, source=hole)

    def skylight(self, record):
        """Something in a roof, or on it, whose place is its lower left corner."""
        floor = self.floor(record.number(8))
        x, y = (value * 100 for value in record.lengths(32, 2))
        wide, long = (value * 100 for value in record.lengths(176, 2))
        name = raw.file_name(record.words(192, record.number(188)))
        kind = "skylight" if record.number(8) != 3 else "solar panel"
        slope = next((slope for found in floor.roofs if (slope := found.slope_at((x, y)))), None)
        if name:
            self.drawing.note(LIBRARY_OBJECTS + "skylights and solar panels")
        if not slope or not math.hypot(*slope[:2]):
            self.add(floor, kind, [_cross((x, y))], name=name)
            return
        steep = math.hypot(*slope[:2])
        up = slope[0] / steep, slope[1] / steep
        reach = long / math.hypot(1, steep)
        corners = [
            (x + up[1] * a + up[0] * b, y - up[0] * a + up[1] * b)
            for a, b in ((0, 0), (wide, 0), (wide, reach), (0, reach))
        ]
        solid = [(*point, height(slope, point)) for point in corners]
        self.add(floor, kind, [Line(solid, PEN, True)], [Line(corners, PEN, True)], name=name)

    def dimension(self, record):
        floor = self.floor(record.byte(42))
        start, end = (tuple(value * 100 for value in point) for point in record.points(22, 2))
        x, y = unit(start, end)
        off = record.length(38) * 100
        line = [(point[0] - y * off, point[1] + x * off) for point in (start, end)]
        ends = []
        for point, out in zip(line, (-1, 1), strict=True):
            ends.append([point, (point[0] + x * out * TICK, point[1] + y * out * TICK)])
            ends.append([(point[0] - y * CROSSING * s, point[1] + x * CROSSING * s) for s in (-1, 1)])
            slope = (x - y) * TICK / 2, (x + y) * TICK / 2
            ends.append([tuple(p + s * d for p, d in zip(point, slope, strict=True)) for s in (-1, 1)])
        whole, small = _length_text(math.dist(start, end))
        font = raw.Font.at(record, 48, 124)
        drawn = [Lines([line, *ends], THIN), *self.letters(font, [whole])]
        if small:
            # The half centimetre is small, and above the others.
            size = drawn[-1].length, font.size * EM * SCALE / 10
            turn = math.radians(font.angle)
            place = tuple(
                p + size[0] * a + 0.35 * size[1] * b
                for p, a, b in zip(drawn[-1].position, _ways(turn)[0], _ways(turn)[1], strict=True)
            )
            letter = Text(place, small, font.face, 0.5 * size[1], 0.3 * size[1], turn, pen=Pen(colour=BLACK))
            drawn.append(letter)
        shape = Dimension("aligned", [start, end, line[0]], pen=THIN, roles=("first", "second", "line"))
        self.add(floor, "dimension", [shape], drawn)

    def text(self, record):
        floor = self.floor(record.byte(80))
        font = raw.Font.at(record, 4, 72)
        words = record.words(97, record.number(85))
        self.add(floor, "text", self.letters(font, words.replace("\r\n", "\n").split("\n")))

    def guideline(self, record):
        floor = self.floor(record.byte(27))
        start, end = (tuple(value * 100 for value in point) for point in record.points(5, 2))
        x, y = unit(start, end)
        points = [point for wall in floor.storey.walls for point in (wall.start, wall.end)]
        reach = [(a * 100 - start[0]) * x + (b * 100 - start[1]) * y for a, b in points]
        places = [0, math.dist(start, end), *reach]
        ends = [tuple(a + b * place for a, b in zip(start, (x, y), strict=True)) for place in _past(places)]
        self.add(floor, "guideline", [Line(ends, GUIDE)])

    def around(self):
        """What isn't in one of the buildings."""
        every = {floor.storey.number: floor for floor in reversed(self.floors)}
        if not self.floors:
            return
        self.mine, self.first = every, self.floors[0]
        shared = self.document.shared
        for record in shared.get(raw.BLOCKS, []):
            self.safely(raw.BLOCKS, self.solid_block, record)
        names = []
        for record in shared.get(raw.OBJECTS, []):
            names += self.safely(raw.OBJECTS, self.object, record)
        if names:
            kept = sorted(set(names))
            more = f" and {len(kept) - 10} more" if len(kept) > 10 else ""
            self.drawing.note(LIBRARY_OBJECTS + ", ".join(kept[:10]) + more)
        if shared.get(raw.PLOT):
            self.extra("Plot", raw.PLOT, self.plot)
        if shared.get(raw.SECTIONS):
            self.extra("Sections", raw.SECTIONS, self.section)

    def extra(self, name, kind, convert):
        layer = max(self.drawing.layers, default=0) + 1
        self.drawing.layers[layer] = drawing.Layer(layer, BLACK, name, scale=SCALE)
        for record in self.document.shared[kind]:
            for item in self.safely(kind, convert, record):
                item.layer = layer
                self.drawing.objects.append(item)

    def solid_block(self, record):
        floor = self.floor(record.number(299))
        high, base = (value * 100 for value in record.lengths(44, 2))
        mark = record.data.find(b"ShEd")
        if mark < 0:
            raise Damaged("A block has no outline")
        place, outline = mark + 104, []
        for _ in range(raw.MOST_POINTS):
            outline.append(tuple(value * 100 for value in record.points(place + 9, 1)[0]))
            if not record.number(place + 1):
                break
            place += 29
        if high == 0 and len(outline) == 2:
            points = [(*point, floor.level + base) if floor.level + base else point for point in outline]
            self.add(floor, "line", [Line(points, PEN)])
            return
        if len(outline) < 3:
            raise Damaged("A block has no outline")
        colour = record.colour(60)
        fill = Fill(Colour(rgb=colour)) if colour else TIMBER
        self.block(floor, "block", outline, floor.level + base, floor.level + base + high, fill)

    def object(self, record):
        """A cross where something from the library is, as only its name is in the file. Its own size isn't."""
        across, deep, _ = record.lengths(12, 3)
        turn = record.length(24)
        x, y, z = (value * 100 for value in record.lengths(28, 3))
        name = raw.file_name(record.words(85))
        under = [floor for floor in self.floors if floor.low <= z] or self.floors[:1]
        floor = max(under, key=lambda floor: floor.level)
        place = Place.at((x, y), (across, deep), turn)
        item = self.add(floor, "object", [Reference(name, place, colour=GREY)], name=name)
        item.attributes["height of its middle"] = drawing.Attribute(z, "length", "cm")
        return [name] if name else []

    def plot(self, record):
        kind, points = record
        if kind == "outline":
            outline = [tuple(value * 100 for value in point) for point in points]
            return [drawing.Object(self.number(), "plot", shapes=[Line(outline, PEN, True)])]
        x, y, z = (value * 100 for value in points[0])
        item = drawing.Object(self.number(), "high point", shapes=[_cross((x, y))])
        item.attributes["height"] = drawing.Attribute(z, "length", "cm")
        return [item]

    def section(self, record):
        ends, name = record
        line = Line([tuple(value * 100 for value in point) for point in ends], DASHED)
        return [drawing.Object(self.number(), "section", shapes=[line], name=name, source=self.record)]


ROOFS = {
    0: "gable",
    1: "pent",
    2: "hipped",
    3: "part-hipped",
    4: "mansard gable",
    5: "mansard hipped",
    6: "barrel",
    7: "free",
}
NAMES = {
    raw.OBJECTS: "objects from the program's library",
    raw.GUIDELINES: "guidelines",
    raw.DIMENSIONS: "dimensions",
    raw.TEXTS: "texts",
    raw.STAIRS: "stairs",
    raw.ROOFS: "roofs",
    raw.SUPPORTS: "supports",
    raw.CHIMNEYS: "chimneys",
    raw.CEILING_CUTOUTS: "holes in ceilings",
    raw.WALL_CUTOUTS: "holes in walls",
    raw.SKYLIGHTS: "skylights",
    raw.ROOMS: "rooms",
    raw.BUILDINGS: "names of buildings",
    raw.PLOT: "parts of the plot",
    raw.SECTIONS: "sections",
    raw.BEAMS: "beams",
    raw.DORMERS: "dormers",
    raw.BLOCKS: "blocks",
}


def _scaled(wall):
    """A wall in centimetres, or nothing if it has no length."""
    start, end = (tuple(value * 100 for value in point) for point in (wall.start, wall.end))
    if math.dist(start, end) < 1e-3:
        return None
    sides = [tuple(tuple(value * 100 for value in point) for point in pair) for pair in wall.sides]
    return raw.Wall(start, end, abs(wall.thickness) * 100, sides, wall.virtual)


def _off(line, point):
    """How far a place is from a line between two others."""
    (a, b), (c, d) = line
    long = math.dist(*line) or 1
    across, up = (c - a) / long, (d - b) / long
    along = min(long, max(0, (point[0] - a) * across + (point[1] - b) * up))
    return math.dist(point, (a + across * along, b + up * along))


def _ends(gap):
    return gap.along, gap.along + gap.width


def _past(places):
    return min(places) - OVERHANG, max(places) + OVERHANG


def _ways(turn):
    return (math.cos(turn), math.sin(turn)), (-math.sin(turn), math.cos(turn))


def _cross(point, size=10):
    x, y = point
    return Lines([[(x - size, y - size), (x + size, y + size)], [(x - size, y + size), (x + size, y - size)]], THIN)


def _length_text(length):
    """Metres to the centimetre, and a small figure for the millimetres if there are any."""
    small = math.floor(length * 2 + 0.501) * 5  # as the program only goes to the nearest half of a centimetre
    metres, rest = divmod(small, 1000)
    return f"{metres}.{rest // 10:02d}", str(rest % 10) if rest % 10 else ""
