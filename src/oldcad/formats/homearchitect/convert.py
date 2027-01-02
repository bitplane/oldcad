"""Turns what's in a 3D Home Architect plan into a general drawing."""

import contextlib
import itertools
import math
import struct
from dataclasses import replace

from oldcad.formats.homearchitect import document as raw
from oldcad.formats.homearchitect import labels, tables
from oldcad.formats.homearchitect.joints import LEFT, RIGHT, Run, go_round, join
from oldcad.model import drawing
from oldcad.model.buildings import Opening, Swing, Wall
from oldcad.model.shapes import Arc, Dimension, Line, Lines, Pen, Place, Reference, Text, named
from oldcad.shared import looking
from oldcad.shared.arial import width  # of the letters of Arial

PROGRAM = "3D Home Architect"
SIXTEENTHS = 16
FURTHEST = 1e6  # inches
KINDS = {
    raw.WALL: "wall",
    raw.DOOR: "door",
    raw.WINDOW: "window",
    raw.BAY: "bay window",
    raw.BOW: "bow window",
    raw.FIREPLACE: "fireplace",
    raw.HEARTH: "fireplace",
    raw.PIER: "pier",
    raw.OBJECT: "cabinet",
    raw.ROOM: "room",
    raw.DIMENSION: "dimension",
    raw.TEXT: "text",
    raw.ARROW_TEXT: "text",
    raw.STAIRS: "stairs",
    raw.LANDING: "landing",
}
HOLES = raw.DOOR, raw.WINDOW, raw.BAY, raw.BOW, raw.FIREPLACE
IN_WALLS = raw.DOOR, raw.WINDOW, raw.BAY, raw.BOW, raw.FIREPLACE, raw.PIER
GROUPS = {raw.FIXTURE: "fixture", raw.FURNITURE: "furniture", raw.SIGN: "sign"}
OUTLET, BIG_OUTLET, LIGHT, SWITCH = 1, 2, 3, 4
FIRST_SIGN = 10  # what the numbers of things whose signs are in the file start after
# These are what the program draws with, in inches.
GARAGE_LESS = 8  # from the height of a garage door to how far in it goes
BEVEL = 5  # how much narrower the back of the place for a fire is, on each side
CORNER = 6  # how far from the corner of a room a cabinet can be and still join the one round it
SINKS = 1, 2, 3  # the kinds of fixtures that go in a cabinet when they're not too high to
BUILT_IN = 5, 6, 7, 11, 12, 14  # the ones that always do
HIGH = 20
AT_FRONT = 12, 14  # the ones that go against the front of it, and not in the middle
EDGE, SPA_EDGE = 3, 0.05  # how far a sink can be from the front, and a spa from the back
HEARTH_EDGE = 12  # how much wider what a fireplace stands on is, on each side
GAP = 6  # how far apart two cabinets in a row can be and still have one front
COUNTER = 36  # a cabinet that starts above this is drawn with dashes
BESIDE = 0.1  # how far apart the sides of two cabinets can be and still touch
WAYS = {
    **dict.fromkeys((raw.HINGED, raw.DOUBLE), "hinged"),
    **dict.fromkeys((raw.SLIDING, raw.POCKET), "sliding"),
    raw.BIFOLD: "folding",
    raw.GARAGE: "garage",
}
DOUBLE, MANY_FOLDS = 48, 38  # a pocket door that's as wide as the first is two, and a folding one from the second
DOT = 0.2  # the radius of a circle that only says where the letters of a sign go
STAIR_LETTERS, RISER = 5, 12  # no step is as high as the second
LOOSE = 1.03
NEAR_LIGHT = 8  # where a wire stops


# Which bit in the settings shows each layer. The others always do.
SHOWN = {
    tables.MANUAL: (raw.SHOWN, raw.MANUAL_SIZES),
    tables.AUTOMATIC: (raw.SHOWN, raw.AUTOMATIC_SIZES),
    tables.ROOMS: (raw.SHOWN, raw.ROOM_NAMES),
    tables.TEXTS: (raw.SHOWN, raw.TEXTS),
    tables.DOORS: (raw.SHOWN, raw.DOORS),
    tables.CABINETS: (raw.SHOWN, raw.CABINETS),
    tables.FIXTURES: (raw.SHOWN, raw.FIXTURES),
    tables.FURNITURE: (raw.SHOWN_TOO, raw.SOME_FURNITURE),
    tables.ELECTRICAL: (raw.SHOWN_TOO, raw.SOME_ELECTRICAL),
    tables.HIDDEN: (raw.SHOWN_TOO, raw.HIDDEN_WALLS),
    tables.BEAMS: (raw.SHOWN_TOO, raw.BEAMS),
}


def is_shown(settings, layer):
    place, bit = SHOWN.get(layer, (0, 0))
    return not bit or bool(settings[place] & bit)


class _Impossible(ValueError):
    """Something has a number that can't be a place or a size."""


def convert(document):
    return _Converter(document).drawing()


def _sane(*values, most=FURTHEST):
    if not all(abs(value) < most for value in values):
        raise _Impossible  # which isn't a number, or is one that's far too big
    return values


def run_of(record, place=raw.PLACE, way=raw.WAY, long=raw.LONG, thickness=raw.W_THICKNESS):
    """The middle line of a wall, or of a part of a bay window."""
    start, step, (size,) = record.reals(place), record.reals(way), record.reals(long, 1)
    _sane(*start, size)
    if size < 0 or abs(math.hypot(*step) - 1) > 1e-3:
        raise _Impossible
    return Run(start, step, size, record.whole(thickness) / SIXTEENTHS / 2)


def ways_of(record, wide):
    """What sort of door one is, and which way it opens."""
    kind = record.whole(raw.D_KIND)
    both = kind == raw.DOUBLE or kind == raw.BIFOLD and wide >= MANY_FOLDS
    far = record.whole(raw.D_FAR) != 0
    opens = WAYS.get(kind, "")
    if opens in ("", "sliding"):
        return opens, None
    hinges = () if kind == raw.GARAGE else (False, True) if both else (far,)
    return opens, Swing(record.whole(raw.D_RIGHT) != 0, hinges)


def _corners(record, whole=True):
    """The corners of an object, from one end of its back to the other, without its round ends unless it's whole."""
    (x, y), (a, b) = record.reals(raw.PLACE), record.reals(raw.WAY)
    deep, half = record.reals(raw.O_DEPTH, 1)[0], record.whole(raw.O_WIDTH) / 2
    _sane(x, y, a, b, deep)
    first, last = [(half, 0), (half, deep)], [(-half, deep), (-half, 0)]
    if not whole:
        shape, leg = record.data[raw.O_SHAPE], record.whole(raw.O_LEG)
        # Round ends are drawn with two lines each.
        wide = min(deep, half if shape == 3 else 2 * half)
        curve = [(wide * (1 - math.cos(turn)), deep * math.sin(turn)) for turn in (math.pi / 4, math.pi / 2)]
        if shape in raw.FIRST_ROUND:
            first[1:] = [(half - along, out) for along, out in curve]
        if shape in raw.LAST_ROUND:
            last[:1] = [(along - half, out) for along, out in reversed(curve)]
        if 0 < leg < min(deep, 2 * half):
            # It goes round a corner of a room, and its front is cut off or has a corner of its own.
            inner = [] if record.data[raw.O_KIND] == raw.WALL_CABINET else [(half - leg, leg)]
            last[:1] = [(half - leg, deep), *inner, (-half, leg)]
    return [(x - b * along + a * out, y + a * along + b * out) for along, out in first + last]


def _readable(way):
    """A direction or the opposite one, whichever words on it would go."""
    turned = way[0] < -1e-4 or abs(way[0]) <= 1e-4 and way[1] < 0
    return (-way[0], -way[1]) if turned else way


def _beside(height):
    """How far the middle of a number is from its line, when it isn't on it."""
    return height / 2 + 2.5


def _meet(one, way, other, across):
    """Where the lines through two places meet, that are at a right angle to two ways."""
    size = way[0] * across[1] - way[1] * across[0]
    if abs(size) < 0.2:
        return None
    first, second = way[0] * one[0] + way[1] * one[1], across[0] * other[0] + across[1] * other[1]
    return (first * across[1] - second * way[1]) / size, (second * way[0] - first * across[0]) / size


def _is_built_in(symbol):
    """Whether it's a fixture that the program draws in a cabinet."""
    kind = symbol.data[raw.S_KIND]
    return kind in BUILT_IN or kind in SINKS and symbol.floats(raw.S_HEIGHT)[0] < HIGH


def _without(line, others):
    """The parts of a line that aren't on any of the others."""
    start, end = line
    long = math.dist(start, end)
    if not long:
        return []
    a, b = (end[0] - start[0]) / long, (end[1] - start[1]) / long
    places = [
        [((x - start[0]) * a + (y - start[1]) * b, (y - start[1]) * a - (x - start[0]) * b) for x, y in other]
        for other in others
    ]
    covered = sorted(
        sorted(along for along, _ in other) for other in places if all(abs(off) < BESIDE for _, off in other)
    )
    found, reached = [], 0
    for first, last in [*covered, [long, long]]:
        if first > reached + BESIDE:
            found.append([(start[0] + at * a, start[1] + at * b) for at in (reached, min(first, long))])
        reached = max(reached, min(last, long))
    return found


class _Converter:
    def __init__(self, document):
        self.document = document
        self.runs = {}  # the walls, by their number, which starts from 1
        self.holes = {}  # what's in each of them
        self.corners = {}
        self.cabinets = {}  # and other objects, by the numbers that they know each other by
        self.boxes = []  # the ones that can have another round a corner
        self.chains = {}  # the parts of each bay window
        self.chain_walls = {}  # and what each is in
        self.foundation = None
        self.footings, self.under_bays = {}, {}  # the same as the walls and the parts of bay windows, but wider
        self.symbols = {}
        self.lost = 0
        self.walls = {}  # the numbers of their records, by the numbers that other things know them by
        self.before = None  # where the last electrical thing was
        self.first = len(document.records) + len(document.electrical) + 1  # number for a symbol
        self.looks = self.layers()

    def layers(self):
        settings = self.document.settings
        return {
            number: drawing.Layer(number, self.colour(number), name, visible=is_shown(settings, number))
            for number, name in tables.LAYERS.items()
        }

    def colour(self, layer):
        if layer in tables.SAME_COLOURS:
            return tables.colour(tables.SAME_COLOURS[layer])
        return tables.colour(self.document.settings[raw.COLOURS + tables.COLOUR_PLACES[layer]])

    def drawing(self):
        self.find_walls()
        objects, wall, landing, room = [], None, None, False
        for number, record in enumerate(self.document.records, 1):
            if record.kind == raw.WALL:
                wall = number
            if record.kind == raw.LANDING_EDGE and landing:
                self.fill_in(landing, record)
            if record.kind not in KINDS:
                continue
            item = drawing.Object(number, KINDS[record.kind], source=record)
            if record.kind in IN_WALLS:
                item.source = record, number - (wall or 0)
            self.fill_in(item, record, wall, number, room)
            room = record.kind == raw.ROOM
            landing = item if record.kind == raw.LANDING else landing
            objects.append(item)
        places = len(self.document.records) + 1
        for number, record in enumerate(self.document.electrical, places):
            item = drawing.Object(number, "electrical", tables.ELECTRICAL, source=record)
            self.fill_in(item, record)
            objects.append(item)
        new = drawing.Drawing(
            PROGRAM,
            objects,
            "in",
            layers=self.looks,
            palette=tables.PALETTE,
            problem=self.document.problem,
            source=self.document,
        )
        new.symbols = list(self.symbols.values())
        settings = self.document.settings
        (wide,) = struct.unpack_from("<H", settings, raw.VIEW_WIDE)
        (scale, _, across), (_, other, down) = (
            struct.unpack_from("<3d", settings, place) for place in (raw.VIEW_ACROSS, raw.VIEW_DOWN)
        )
        if scale > 0 > other:
            # The file doesn't say how high the window was.
            high = wide * tables.WINDOW[1] / tables.WINDOW[0]
            looking.add(new, "", (-across / scale, (high - down) / other, (wide - across) / scale, -down / other), True)
        if self.document.settings[raw.SHOWN_TOO] & raw.ROOM_SIZES and any(item.word == "room" for item in new.objects):
            new.note("dimension-lost: The sizes that the program writes in rooms aren't shown")
        if self.lost:
            new.note("object-lost: Something with an impossible size or place isn't shown", count=self.lost)
        return new

    def find_walls(self):
        """Every wall, with what's in it and where its faces end."""
        number = None
        for place, record in enumerate(self.document.records, 1):
            if record.kind == raw.OBJECT:
                with contextlib.suppress(_Impossible):
                    _corners(record)
                    self.cabinets[raw.BESIDE_FIRST + 1 + record.whole(raw.O_NUMBER)] = record
                    if record.data[raw.O_SHAPE] or record.whole(raw.O_LEG):
                        continue
                    following = self.document.records[place : place + 1]  # which a damaged file can be without
                    if not raw.has_symbol(record) or following and _is_built_in(following[0]):
                        self.boxes.append(record)
            if record.kind == raw.WALL:
                number = place
                self.walls[record.whole(raw.W_NUMBER) + 1] = number
                try:
                    run = run_of(record)
                    shift = -record.signed(raw.W_SHIFT) / SIXTEENTHS / 2
                    self.runs[number] = run = replace(run, start=run.at(0, shift), shift=shift)
                    run.look = record.data[raw.W_FLAGS] & (raw.INVISIBLE | raw.RAILING | raw.BEAM)
                except _Impossible:
                    self.lost += 1
                    number = None
                    continue
                self.holes[number] = []
                for corner in record.corners:
                    self.corners.setdefault(corner, []).append(number)
            elif record.kind in HOLES and number:
                try:
                    middle, wide = _sane(*record.reals(raw.ALONG))
                    if record.kind in (raw.BAY, raw.BOW):
                        self.chains[place] = self.chain(record, number)
                        self.chain_walls[place] = number
                        continue
                except _Impossible:
                    continue
                sizes = record.whole(raw.D_HEIGHT), 0
                if record.kind == raw.WINDOW:
                    sizes = sizes[0] - record.whole(raw.I_SILL), record.whole(raw.I_SILL)
                hole = Opening(KINDS[record.kind], middle - wide / 2, wide, *sizes)
                if record.kind == raw.DOOR:
                    hole.opens, hole.swing = ways_of(record, wide)
                self.holes[number].append(hole)
        nodes = [record for record in self.document.records if record.kind == raw.CORNER]
        self.find_footings()
        for runs in (self.runs, self.footings):
            meetings = []
            for corner, walls in self.corners.items():
                if not 0 < corner <= len(nodes):
                    continue
                place = nodes[corner - 1].reals(raw.PLACE)
                meeting = [runs[number] for number in dict.fromkeys(walls) if number in runs]
                meetings.append([(run, run.along(place)) for run in meeting])
            join([meeting for meeting in meetings if meeting])

    def find_footings(self):
        """What's under each wall of a foundation, unless that only has piers."""
        records = self.document.records
        self.foundation = next((record for record in records if record.kind == raw.FOUNDATION), None)
        if not self.foundation or self.foundation.whole(raw.G_PIERS):
            return
        half = self.foundation.whole(raw.G_FOOTING) / 2
        for number, run in self.runs.items():
            if not run.look:
                self.footings[number] = Run(run.start, run.way, run.long, half)
        for place, parts in self.chains.items():
            under = self.footings.get(self.chain_walls[place])
            if under:
                lower = [Run(part.start, part.way, part.long, half) for part, _ in parts]
                if go_round(under, lower):
                    self.under_bays[place] = lower

    def fill_in(self, item, record, *more):
        makers = {
            raw.WALL: self.wall,
            raw.DOOR: self.door,
            raw.WINDOW: self.window,
            raw.BAY: self.bay,
            raw.BOW: self.bay,
            raw.FIREPLACE: self.fireplace,
            raw.HEARTH: self.hearth,
            raw.PIER: self.pier,
            raw.OBJECT: self.object,
            raw.ROOM: self.room,
            raw.DIMENSION: self.dimension,
            raw.TEXT: self.text,
            raw.ARROW_TEXT: self.arrow_text,
            raw.STAIRS: self.stairs,
            raw.LANDING: self.landing,
            raw.LANDING_EDGE: self.landing_edge,
            raw.ELECTRICAL: self.electrical,
        }
        try:
            makers[record.kind](item, record, *more)
        except _Impossible:
            self.lost += 1

    def pen(self, dashed=False):
        return Pen(dots=tables.DASHES if dashed else ())

    # Walls and what's in them.

    def wall(self, item, record, _, number, room):
        flags = record.data[raw.W_FLAGS]
        item.layer = tables.WALLS
        if flags & raw.BEAM:
            item.layer = tables.BEAMS
        elif flags & raw.INVISIBLE:
            item.layer = tables.HIDDEN
        run = self.runs.get(number)
        if not run:
            return
        height = self.document.number(raw.HEIGHT) / SIXTEENTHS
        holes = self.holes[number]
        item.trade = Wall(run.at(0), run.at(run.long), 2 * run.half, height, holes)
        pen = self.pen(flags & raw.INVISIBLE)
        lines = run.faces([(hole.along, hole.along + hole.width) for hole in holes]) + run.caps
        item.shapes = [Lines(lines, pen)] if lines else []
        if footing := self.footings.get(number):
            holes = [
                (hole.along, hole.along + hole.width)
                if hole.kind == "fireplace"
                else (hole.along + footing.half, hole.along + hole.width - footing.half)
                for hole in holes
            ]
            holes = [hole for hole in holes if hole[0] < hole[1]]
            ends = [
                [footing.face(LEFT, end), footing.face(RIGHT, end)]
                for hole, kind in zip(holes, self.holes[number], strict=False)
                for end in hole
                if kind.kind == "door"
            ]
            item.shapes.append(Lines(footing.faces(holes) + footing.caps + ends, self.pen(True)))

    def frame(self, record, wall):
        """What puts a place along a wall, from the middle of something in it, and across it into the drawing."""
        if wall not in self.runs:
            raise _Impossible
        run, (middle, wide) = self.runs[wall], _sane(*record.reals(raw.ALONG))
        if wide < 0:
            raise _Impossible
        return run, wide / 2, lambda along, across=0: run.at(middle + along, across)

    def door(self, item, record, wall, *_):
        item.layer = tables.DOORS
        run, half, at = self.frame(record, wall)
        kind = record.whole(raw.D_KIND)
        item.name = "doorway" if kind == raw.DOORWAY else ""
        side = -1 if record.whole(raw.D_RIGHT) else 1  # that it opens to
        way = -1 if record.whole(raw.D_FAR) else 1  # from its hinge, along the wall
        thick, leaf = run.half, record.data[raw.D_LEAF] / SIXTEENTHS

        def put(along, up):
            return at(way * along, side * up)

        shift = run.shift * side  # which the program moves a door by once more
        lines = [[put(end, -thick), put(end, thick)] for end in (-half, half)]
        pen, shapes = self.pen(), []
        match kind:
            case raw.HINGED | raw.DOUBLE:
                angle = tables.WAYS.get(abs(record.signed(raw.D_WAY)), math.nan)
                angle += math.pi if record.signed(raw.D_WAY) < 0 else 0
                wide = half if kind == raw.DOUBLE else 2 * half
                shapes = self.leaf(put, -half, -half + wide, thick, shift, leaf, angle)
                if kind == raw.DOUBLE:
                    shapes += self.leaf(put, half, half - wide, thick, shift, leaf, angle, True)
            case raw.SLIDING:
                # Both are an inch thick, and as far from the middle in any wall.
                for end, up in ((-half, -1), (-half / 2, 1)):
                    shapes.append(self.box(put, end, up * 0.5, end + half, up * 1.5))
            case raw.POCKET | raw.BIFOLD:
                both = 2 * half >= (DOUBLE if kind == raw.POCKET else MANY_FOLDS)
                wide, lines = half if both else 2 * half, [] if kind == raw.POCKET else lines
                for turn in (1, -1) if both else (1,):

                    def turned(along, up, turn=turn):
                        return put(turn * along, up)

                    if kind == raw.BIFOLD:
                        shapes += self.folds(turned, half, wide, leaf)
                        continue
                    shapes.append(self.box(turned, -half - wide / 2, -leaf / 2, wide / 2 - half, leaf / 2))
                    lines += [[turned(-half, side * thick), turned(-half, side * thick / 2)] for side in (1, -1)]
                if kind == raw.POCKET and not both:
                    lines.append([put(half, -thick), put(half, thick)])
            case raw.GARAGE:
                high = record.whole(raw.D_HEIGHT) - GARAGE_LESS
                shapes = [
                    Line(
                        [put(-half, thick), put(-half, thick + high), put(half, thick + high), put(half, thick)],
                        self.pen(True),
                    )
                ]
                lines.append([put(-half, thick), put(half, thick)])
        outside = {0: thick, 1: -thick}.get(record.data[raw.D_OUTSIDE])
        if outside and not (kind == raw.GARAGE and outside == side * thick):
            lines.append([at(-half, outside), at(half, outside)])
        item.shapes = [Lines(lines, pen), *shapes, *self.size_of(record, run, at)]

    def folds(self, put, half, wide, leaf):
        """Both parts of a door that folds."""
        long, thin, found = wide / 2 * math.sqrt(0.5), leaf * math.sqrt(0.5), []
        for (x, y), up in (((0, 0), 1), ((long + thin, long - thin), -1)):
            corners = (
                (x, y),
                (x + long, y + up * long),
                (x + long + thin, y + up * (long - thin)),
                (x + thin, y - up * thin),
            )
            found.append(Line([put(along - half, out) for along, out in corners], self.pen(), True))
        return found

    def box(self, put, left, low, right, high):
        return Line([put(left, low), put(right, low), put(right, high), put(left, high)], self.pen(), True)

    def leaf(self, put, hinge, edge, thick, shift, leaf, angle, other=False):
        """A door that's open, and the way that its edge goes to shut it, which is to the middle of the wall."""
        pen, corner, end = self.pen(), put(hinge, thick + shift), put(edge, -shift)
        across = put(1, 0)[0] - put(0, 0)[0], put(1, 0)[1] - put(0, 0)[1]
        out = put(0, 1)[0] - put(0, 0)[0], put(0, 1)[1] - put(0, 0)[1]
        a, b = math.cos(angle), math.sin(angle)
        if other:
            # The other half of a double door is its reflection.
            along = a * across[0] + b * across[1]
            a, b = a - 2 * along * across[0], b - 2 * along * across[1]
        if not a * out[0] + b * out[1] > 0:
            a, b = out
        wide = abs(edge - hinge)
        way = 1 if edge > hinge else -1
        side = (-b, a) if (-b * across[0] + a * across[1]) * way > 0 else (b, -a)
        tip = corner[0] + wide * a, corner[1] + wide * b
        ends = [(x + side[0] * leaf, y + side[1] * leaf) for x, y in (tip, corner)]
        start = math.atan2(b, a)
        turn = math.remainder(math.atan2(end[1] - corner[1], end[0] - corner[0]) - start, math.tau)
        return [Line([tip, corner, ends[1], ends[0]], pen), Arc(corner, wide, start, start + turn, pen)]

    def window(self, item, record, wall, *_):
        item.layer = tables.WINDOWS
        run, half, at = self.frame(record, wall)
        item.shapes = self.glass(at, half, run.half) + self.size_of(record, run, at)

    def glass(self, at, half, thick):
        panes = [[at(-half, up * thick / 5), at(half, up * thick / 5)] for up in (1, -1)]
        return [self.box(at, -half, -thick, half, thick), Lines(panes, self.pen())]

    def chain(self, record, wall):
        """The walls of a bay or a bow window, in the order that they go along the wall that it's in."""
        run, *_ = self.frame(record, wall)
        if record.kind == raw.BAY:
            parts = [
                run_of(record, start, start + raw.B_WAY, start + raw.B_LONG, start + raw.B_THICKNESS)
                for start in raw.B_PARTS
            ]
            windows = [record.reals(start) for start in raw.B_WINDOWS]
            # The last of the sides is in the other direction, and the front comes after both.
            first, last, front = parts
            (middle, wide) = windows[1]
            last = Run(last.at(last.long), (-last.way[0], -last.way[1]), last.long, last.half)
            parts = [(first, windows[0]), (front, windows[2]), (last, (last.long - middle, wide))]
        else:
            first = run_of(
                record, raw.C_PART, raw.C_PART + raw.B_WAY, raw.C_PART + raw.B_LONG, raw.C_PART + raw.B_THICKNESS
            )
            count = record.whole(raw.C_COUNT)
            if not 1 < count < 100:
                raise _Impossible
            (a, b), (c, d) = first.way, run.way
            turn = -2 * math.atan2(b * c - a * d, a * c + b * d) / (count - 1)
            parts, start = [], first.start
            for number in range(count):
                cos, sin = math.cos(turn * number), math.sin(turn * number)
                part = Run(start, (a * cos - b * sin, a * sin + b * cos), first.long, first.half)
                parts.append((part, record.reals(raw.C_WINDOW)))
                start = part.at(part.long)
        for _, window in parts:
            _sane(*window)
        if not go_round(run, [part for part, _ in parts]):
            raise _Impossible
        return parts

    def bay(self, item, record, _, number, *more):
        """A window that sticks out of the wall."""
        item.layer = tables.WINDOWS
        if number not in self.chains:
            return
        parts, lines = self.chains[number], []
        if self.foundation:
            # There aren't any windows in it, only the walls that are under them.
            item.layer = tables.WALLS
            item.shapes = [Lines([line for part, _ in parts for line in part.faces()], self.pen())]
            if number in self.under_bays:
                lines = [line for part in self.under_bays[number] for line in part.faces()]
                item.shapes.append(Lines(lines, self.pen(True)))
            return
        windows = []
        for part, (middle, wide) in parts:
            windows.append((middle - wide / 2, middle + wide / 2))
            item.shapes += self.glass(
                lambda along, up, part=part, middle=middle: part.at(middle + along, up), wide / 2, part.half
            )
        if record.kind == raw.BAY:
            for (part, _), window in zip(parts, windows, strict=True):
                lines += part.faces([window])
        else:
            # The pieces between two windows go straight from the corner of one to the corner of the next.
            for side in (LEFT, RIGHT):
                ends = [parts[0][0].face(side, parts[0][0].ends[side][0])]
                for (part, _), window in zip(parts, windows, strict=True):
                    ends += [part.face(side, along) for along in window]
                ends.append(parts[-1][0].face(side, parts[-1][0].ends[side][1]))
                lines += [list(pair) for pair in zip(ends[::2], ends[1::2], strict=True)]
        item.shapes.append(Lines(lines, replace(self.pen(), colour=self.looks[tables.WALLS].colour)))

    def fireplace(self, item, record, wall, *_):
        item.layer = tables.WALLS
        run, half, at = self.frame(record, wall)
        (shift,), side = _sane(*record.reals(raw.F_SHIFT, 1)), -1 if record.whole(raw.F_RIGHT) else 1

        def put(along, out):
            return at(along, side * (out - run.half - shift))

        item.shapes = self.hearth_lines(record, half, put)
        if self.looks[tables.AUTOMATIC].visible and not self.foundation:
            item.shapes += self.hearth_sizes(record, half, put, run.way)
        if self.foundation:
            # What it stands on is wider, and goes from one face of the wall round to the other.
            points = item.shapes[0].places
            places = [
                (run.along(point), (point[0] - run.start[0]) * -run.way[1] + (point[1] - run.start[1]) * run.way[0])
                for point in points
            ]
            (left, right), (low, high) = ((min(axis), max(axis)) for axis in zip(*places, strict=True))
            lines = []
            for near, far in ((run.half, high + HEARTH_EDGE), (-run.half, low - HEARTH_EDGE)):
                ends = left - HEARTH_EDGE, right + HEARTH_EDGE
                if abs(far) > abs(near):
                    lines.append(
                        [run.at(ends[0], near), run.at(ends[0], far), run.at(ends[1], far), run.at(ends[1], near)]
                    )
            item.shapes = [Lines(lines, self.pen(True))]

    def hearth_sizes(self, record, half, put, way):
        """How wide a fireplace and its opening are, which the program shows with the dimensions that it makes."""
        height, pen = self.document.number(raw.NUMBER_HEIGHT), self.pen()
        pen, way, found = replace(pen, colour=self.looks[tables.AUTOMATIC].colour), _readable(way), []
        beside = _beside(height) if self.document.settings[raw.DRAWN] & raw.BESIDE_LINE else 0
        box, deep, back = (record.whole(raw.F_BOX + 2 * count) for count in range(3))
        for side, out, tick in ((half, 10, 0), (box / 2, deep + back + 8, 3)):
            x, y = put(0, out)
            line = Run((x + beside * way[1], y - beside * way[0]), way, 0, 0)
            lines, number = self.measured(line, -side, side, height, pen)
            lines += [[line.at(end, -tick), line.at(end, tick)] for end in (-side, side) if tick]
            found += [Lines(lines, pen), number]
        return found

    def hearth(self, item, record, *_):
        """A fireplace that isn't in a wall."""
        item.layer = tables.WALLS
        run = run_of(record, thickness=raw.H_WIDTH)
        item.shapes = self.hearth_lines(record, run.half * SIXTEENTHS, lambda along, out: run.at(out, along), raw.H_BOX)

    def hearth_lines(self, record, half, at, place=raw.F_BOX):
        """The outline of a fireplace, the place for the fire in it, and the hearth before it."""
        box, deep, back, front = (record.whole(place + 2 * count) for count in range(4))
        out, side = deep + back, box / 2
        inner = [(side, out), (side, out - deep / 3), (side - BEVEL, out - deep), (BEVEL - side, out - deep)]
        inner += [(-side, out - deep / 3), (-side, out)]
        outline = [at(*corner) for corner in ((-half, 0), (half, 0), (half, out), *inner, (-half, out))]
        mat = [at(half, out), at(half, out + front), at(-half, out + front), at(-half, out)]
        return [Line(outline, self.pen(), True), Line(mat, self.pen())]

    def pier(self, item, record, wall, *_):
        item.layer = tables.WALLS
        run, half, _ = self.frame(record, wall)
        (out,) = _sane(*record.reals(raw.P_SHIFT, 1))
        (along,) = record.reals(raw.ALONG, 1)

        def at(left, up=0):
            return run.at(along + left, up - out)

        if record.whole(raw.P_SHAPE) == raw.ROUND:
            item.shapes = [Arc(at(0), half, 0, math.tau, self.pen(True))]
        else:
            item.shapes = [replace(self.box(at, -half, -half, half, half), pen=self.pen(True))]

    # Things in rooms.

    def object(self, item, record, _, number, *more):
        """A cabinet, a fixture or some furniture, whose place is the middle of its back."""
        (x, y), (a, b) = record.reals(raw.PLACE), record.reals(raw.WAY)
        (deep,) = record.reals(raw.O_DEPTH, 1)
        _sane(x, y, a, b, deep)
        item.layer = tables.CABINETS
        following = self.document.records[number : number + 1]
        if raw.has_symbol(record) and following:
            (symbol,) = following
            item.word, item.name = (
                GROUPS.get(symbol.data[raw.S_GROUP], "symbol"),
                symbol.words(raw.S_TITLE, raw.S_TITLED).replace("@", " "),
            )
            item.layer = tables.FURNITURE if item.word == "furniture" else tables.FIXTURES
            back = deep - symbol.floats(raw.S_SIZE)[0]
            kind = symbol.data[raw.S_KIND]
            if kind == raw.SPA:
                back = min(back / 2, SPA_EDGE)
            elif kind not in AT_FRONT:
                back -= min(back / 2, EDGE) if _is_built_in(symbol) else back / 2
            place = Place.at((x + a * back, y + b * back), angle=math.atan2(a, -b))
            item.shapes = [Reference(symbol.words(raw.S_NAME, 8), place, self.symbol(symbol))]
            if item.word == "furniture" or not _is_built_in(symbol):
                return
        item.shapes += self.cabinet(record, item.layer != tables.CABINETS)

    def cabinet(self, record, under=False):
        """The edges of a cabinet, apart from where there's a wall or another cabinet beside it."""
        corners = _corners(record, False)
        *links, past = (record.whole(place) for place in raw.O_BESIDE)
        first, last, behind = links
        links += [past] if record.whole(raw.O_LEG) else []
        near = [self.cabinets[link] for link in links if link in self.cabinets]
        others = [_corners(other) for other in near if other.whole(raw.O_TOP) == record.whole(raw.O_TOP)]
        edges = [edge for other in others for edge in itertools.pairwise([*other, other[0]])]
        sides = [list(side) for side in itertools.pairwise([*corners, corners[0]])]
        hidden = {len(sides) - 1: behind}
        if record.data[raw.O_SHAPE] not in raw.FIRST_ROUND:
            hidden[0] = first
        if record.data[raw.O_SHAPE] not in raw.LAST_ROUND:
            hidden[len(sides) - 2] = last
        hidden = {side for side, link in hidden.items() if 0 < link <= raw.BESIDE_FIRST}
        for end, front, back in self.turns(record):
            # The fronts of two cabinets in a corner of a room, or nearly beside each other, stop where they meet.
            sides[1][end] = front
            if back:
                sides[-1][1 - end] = back
            hidden.add(2 * end)
        above = record.whole(raw.O_BOTTOM) > COUNTER * SIXTEENTHS
        lines = [line for count, side in enumerate(sides) if count not in hidden for line in _without(side, edges)]
        pen = self.pen(above)
        if under:
            pen = replace(pen, colour=self.looks[tables.CABINETS].colour)
        return [Lines(lines, pen)] if lines else []

    def turns(self, record):
        """Which ends of a cabinet go on to the next one, and where they meet it at the front and at the back."""
        if record not in self.boxes:
            return
        high = record.whole(raw.O_TOP)
        back, left, right, other_back = _corners(record)
        for end, corner in enumerate((left, right)):
            other = self.cabinets.get(record.whole(raw.O_BESIDE[end]))
            if other and other in self.boxes:
                place, (a, b) = _corners(other)[2 - end], record.reals(raw.WAY)
                out = (place[0] - corner[0]) * a + (place[1] - corner[1]) * b
                if BESIDE < math.dist(place, corner) < GAP and abs(out) < BESIDE:
                    yield end, place, None
        for other in self.boxes:
            if other is record or other.whole(raw.O_TOP) != high:
                continue
            way, across = record.reals(raw.WAY), other.reals(raw.WAY)
            corners = _corners(other)
            place = _meet(left, way, corners[1], across)
            if not place:
                continue

            def beyond(corner, place=place, way=across):
                return (corner[0] - place[0]) * way[0] + (corner[1] - place[1]) * way[1]

            end = 0 if beyond(left) < beyond(right) else 1
            other_end = 0 if beyond(corners[1], way=way) < beyond(corners[2], way=way) else 1
            ends = beyond((left, right)[end]), beyond(corners[1 + other_end], way=way)
            deep = other.real(raw.O_DEPTH), record.real(raw.O_DEPTH)
            if not all(-CORNER - most < near < CORNER for near, most in zip(ends, deep, strict=True)):
                continue
            if beyond((left, right)[1 - end]) > -BESIDE and beyond(corners[2 - other_end], way=way) > -BESIDE:
                yield end, place, _meet((back, other_back)[end], way, corners[0], across)

    def symbol(self, record):
        """The number of a symbol, which the file has again for each copy."""
        words = record.words(raw.S_NAME, 8), record.data[raw.S_PARTS :], record.data[raw.S_KIND]
        if words not in self.symbols:
            shapes = [shape for kind, numbers in record.parts for shape in self.part(kind, numbers, record)]
            number = self.first + len(self.symbols)
            self.symbols[words] = drawing.Object(number, "symbol", name=words[0], shapes=shapes, source=record)
        return self.symbols[words].id

    def part(self, kind, numbers, record):
        pen = self.pen()
        _sane(*numbers)
        letters = tables.LETTERS_ON_SIGNS.get(record.data[raw.S_KIND])
        match kind:
            case raw.LINE:
                x, y, *end = numbers
                return [Line([(x, y), tuple(end)], pen)]
            case raw.ARC:
                start, end, centre = numbers[:2], numbers[2:4], numbers[4:6]
                first, last = (math.atan2(y - centre[1], x - centre[0]) for x, y in (start, end))
                return [Arc(tuple(centre), numbers[6], first, first + ((last - first) % math.tau or math.tau), pen)]
            case raw.CIRCLE if letters and record.data[raw.S_GROUP] == raw.SIGN and numbers[2] < DOT:
                height = tables.SIGN_LETTERS / (1 if len(letters) == 1 else 1.3)
                return [self.words(letters, (numbers[0], numbers[1] - height * tables.CAPITAL / 2), height, "centre")]
            case raw.CIRCLE:
                return [Arc(tuple(numbers[:2]), numbers[2], 0, math.tau, pen)]
            case raw.BOX:
                return self.rounded(*numbers)
        return []

    def rounded(self, left, low, right, high, tall, radius):
        """A box with round corners, from the line across its middle."""
        long = math.hypot(right - left, high - low)
        if not long:
            return []
        a, b = (right - left) / long, (high - low) / long

        def at(along, up):
            return left + along * a - up * b, low + along * b + up * a

        half, angle = tall / 2, math.atan2(b, a)
        radius = min(radius, half, long / 2) if radius > 0 else 0
        if not radius:
            return [Line([at(0, -half), at(long, -half), at(long, half), at(0, half)], self.pen(), True)]
        shapes, near, far = [], (radius, half - radius), (long - radius, radius - half)
        corners = (near[0], far[1]), (far[0], far[1]), (far[0], near[1]), (near[0], near[1])
        for count, corner in enumerate(corners):
            start = angle + math.pi * (1 + count / 2)
            shapes.append(Arc(at(*corner), radius, start, start + math.pi / 2, self.pen()))
        sides = [[at(near[0], -half), at(far[0], -half)], [at(long, far[1]), at(long, near[1])]]
        sides += [[at(far[0], half), at(near[0], half)], [at(0, near[1]), at(0, far[1])]]
        return [*shapes, Lines(sides, self.pen())]

    def room(self, item, record, *_):
        item.layer = tables.ROOMS
        (area,) = _sane(*record.reals(raw.R_AREA, 1), most=1e12)
        item.attributes["area"] = drawing.Attribute(abs(area), "area", "sq in")
        ceiling = record.whole(raw.R_CEILING)
        if ceiling != raw.USUAL_CEILING:
            item.attributes["ceiling height"] = drawing.Attribute(ceiling / SIXTEENTHS, "length", "in")

    # Texts and measurements.

    def words(self, words, place, height, align="left", angle=0, long=0):
        """One line of text, given the bottom of its capitals."""
        sizes = height * tables.CAPITAL, height * tables.LETTER
        long = long or width(words) * height * tables.EM
        return Text(place, words, tables.FONT, *sizes, angle, align=align, length=long, pen=self.pen())

    def text(self, item, record, _, number, room):
        """Some text, which is the label of a room if it comes after that."""
        item.layer = tables.ROOMS if room else tables.TEXTS
        (x, y), (height, wide, tall) = record.reals(raw.PLACE), record.floats(raw.T_HEIGHT, 3)
        _sane(x, y, height, wide, tall)
        if not height > 0:
            raise _Impossible
        size = record.whole(raw.T_COUNT)
        words = record.data[-size - 1 : -1].decode("cp1252", "replace") if size < len(record.data) - raw.T_WORDS else ""
        item.name = words if room else ""
        lines = words.split("\r\n")
        if tall / height > tables.TALL + (len(lines) - 0.5) * tables.LINE:
            lines = [line for part in lines for line in labels.wrapped(part, wide / height / tables.EM * LOOSE)]
        for count, line in enumerate(lines):
            down = y - (tables.BASELINE + count * tables.LINE) * height
            if line.strip():
                item.shapes.append(self.words(line, (x - wide / 2, down), height))
        if room and (area := self.document.records[number - 2].real(raw.R_AREA)) < 0:
            # The label of everything inside the walls says how much there is.
            place = x, down - tables.AREA_LINE * height
            words = f"{-_sane(area, most=1e12)[0] / 144:.0f} sq ft"
            item.shapes.append(self.words(words, place, height * tables.AREA_HEIGHT, "centre"))

    def arrow_text(self, item, record, *more):
        self.text(item, record, *more)
        (x, y), (height, wide, tall) = record.reals(raw.PLACE), record.floats(raw.T_HEIGHT, 3)
        tip, middle = (_sane(*record.floats(place, 2)) for place in (raw.T_TIP, raw.T_TIP + 8))
        if abs(middle[0] - x) > wide / 2:
            # The program leaves more room on the left.
            start = x - wide / 2 - 4 if middle[0] < x else x + wide / 2 + 2, y - tall / 2
        else:
            start = x, y + 4 if middle[1] > y - tall / 2 else y - tall - 4
        angle = math.atan2(tip[1] - middle[1], tip[0] - middle[0])
        cos, sin = math.cos(angle) * height, math.sin(angle) * height
        barbs = [(tip[0] - cos - side * sin / 2, tip[1] - sin + side * cos / 2) for side in (1, -1)]
        item.shapes.append(Lines([[start, middle, tip], [barbs[0], tip, barbs[1]]], self.pen()))

    def dimension(self, item, record, *_):
        """A line with one or more measurements on it."""
        item.layer = tables.MANUAL if record.whole(raw.M_MANUAL) else tables.AUTOMATIC
        item.worked_out, item.drawn = True, []
        if not any(record.reals(raw.WAY)):
            return  # which the program leaves in the file when what it measured is gone
        line = run_of(record)
        marks, height = [], self.document.number(raw.NUMBER_HEIGHT)
        for number in range(record.whole(raw.M_COUNT)):
            place = raw.M_MARKS + raw.MARK * number
            (along,), side, out = record.floats(place), record.signed(place + 4), record.signed(place + 6)
            marks.append((*_sane(along + side / SIXTEENTHS), -out))
        marks.sort()
        pen, lines = self.pen(), []
        for (one, near), (other, far) in itertools.pairwise(marks):
            points = [line.at(one, near), line.at(other, far), line.at(one), line.at(other)]
            item.shapes.append(
                Dimension("linear", named(("first", "second", "line", "line end"), points), pen=pen, style=height)
            )
            more, number = self.measured(line, one, other, height, pen)
            lines += more
            item.drawn.append(number)
        for along, out in marks:
            way = math.copysign(1, out)
            lines.append([line.at(along, out - 5 * way if abs(out) > 8 else 3 * way), line.at(along, -3 * way)])
        if lines:
            item.drawn.insert(0, Lines(lines, pen))

    def measured(self, line, one, other, height, pen):
        """The lines between two places along a line, with arrowheads, and how far apart they are."""
        words = labels.length_text(other - one)
        middle, gap = (one + other) / 2, width(words) * height * tables.EM / 2 + 2
        beside = self.document.settings[raw.DRAWN] & raw.BESIDE_LINE
        if other - one > 2 * gap and not beside:
            lines = [[line.at(one), line.at(middle - gap)], [line.at(middle + gap), line.at(other)]]
        else:
            lines = [[line.at(one), line.at(other)]]
        lines += [[line.at(end - turn * 3, turn * 1.5), line.at(end)] for end, turn in ((one, -1), (other, 1))]
        up = _beside(height) if beside else 0
        return lines, self.along_line(words, line.at(middle), line.way, height, up, pen)

    def along_line(self, words, middle, way, height, up, pen):
        """Words whose middle is somewhere above a place on a line, that go the way it goes."""
        a, b = _readable(way)
        up -= height * tables.CAPITAL / 2
        place = middle[0] - up * b, middle[1] + up * a
        return replace(self.words(words, place, height, "centre", math.atan2(b, a)), pen=pen)

    def size_of(self, record, run, at):
        """The width and height that the program can write beside a door or a window, such as 3068."""
        if not self.document.settings[raw.DRAWN] & raw.OPENING_SIZES:
            return []
        height = self.document.number(raw.NUMBER_HEIGHT)
        sizes = record.real(raw.WIDE), record.whole(raw.D_HEIGHT)
        if record.kind == raw.WINDOW:
            sizes = sizes[0], sizes[1] - record.whole(raw.I_SILL)
        words = "".join(f"{int(size) // 12}{int(size) % 12}" for size in sizes)
        side = -1 if record.data[raw.D_OUTSIDE] == 1 else 1
        pen = replace(self.pen(), colour=self.looks[tables.AUTOMATIC].colour)
        return [self.along_line(words, at(0, side * (run.half + height / 2 + 4)), run.way, height, 0, pen)]

    # Stairs.

    def stairs(self, item, record, *_):
        item.layer = tables.STAIRS
        line = run_of(record)
        half, treads = _sane(*record.reals(raw.U_WIDE, 1))[0] / 2, record.whole(raw.U_TREADS)
        if not 0 < treads < 1000:
            raise _Impossible
        steps = [line.long * step / treads for step in range(treads + 1)]
        outline = [line.at(0, half), line.at(line.long, half), line.at(line.long, -half), line.at(0, -half)]
        down = record.whole(raw.U_DOWN)
        arrow = replace(self.pen(), colour=self.looks[tables.MANUAL].colour)
        item.shapes = [Line(outline, self.pen(), True)]
        item.attributes["height"] = drawing.Attribute(record.signed(raw.U_BOTTOM) / SIXTEENTHS, "length", "in")
        item.shapes.append(Lines([[line.at(step, -half), line.at(step, half)] for step in steps[1:-1]], self.pen()))
        if record.signed(raw.U_BOTTOM) if not down else record.signed(raw.U_TOP) < -RISER * SIXTEENTHS:
            return  # as it goes on from other stairs, which say which way it goes
        words, centre = "DN" if down else "UP", line.long - 10 if down else 10
        place = line.at(centre)
        ends = (line.long - 19, 10) if down else (19, line.long - 10)
        item.shapes.append(Line([line.at(end) for end in ends], arrow))
        tip, base = (2.5, 10) if down else (line.long - 2.5, line.long - 10)
        item.shapes.append(Line([line.at(base, 2.25), line.at(tip), line.at(base, -2.25)], arrow, True))
        item.shapes.append(
            replace(
                self.words(words, (place[0], place[1] - STAIR_LETTERS * tables.CAPITAL / 2), STAIR_LETTERS, "centre"),
                pen=arrow,
            )
        )

    def landing(self, item, record, *_):
        item.layer = tables.STAIRS

    def landing_edge(self, item, record, *_):
        if not record.real(raw.LONG):
            return
        line = run_of(record)
        if not item.shapes:
            item.shapes = [Lines([], self.pen())]
        item.shapes[0].lines.append([line.at(0), line.at(line.long)])

    # Electrical things.

    def electrical(self, item, record, *_):
        """A light, a switch or something else, and a curve from what's before it on the same circuit."""
        item.layer = tables.ELECTRICAL
        kind, wall = record.whole(raw.E_KIND), record.whole(raw.E_WALL)
        item.attributes["height"] = drawing.Attribute(record.whole(raw.E_HEIGHT), "length", "in")
        x, y = _sane(*record.floats(raw.E_PLACE, 2))
        line = None
        if wall:
            if self.walls.get(wall) not in self.runs:
                raise _Impossible
            run = self.runs[self.walls[wall]]
            side = -1 if record.whole(raw.E_SIDE) else 1
            a, b = run.way
            line = Run(run.face(side, x), (-b * side, a * side), 0, 0)  # which goes into the room
            line = Run(line.at(-y), line.way, 0, 0)
        else:
            line = Run((x, y), (0, -1), 0, 0)
        item.name, item.shapes, reach = self.sign(kind, line, not wall)
        here = line.at(reach), line.way if wall else None
        if self.before and not record.whole(raw.E_FIRST):
            item.shapes += self.wire(*self.before, *here)
        self.before = here

    def sign(self, kind, line, free):
        """The name of something electrical, what it looks like, and how far from the wall its wire starts."""
        pen = self.pen()

        def cross(out, half):
            return [line.at(out, -half), line.at(out, half)]

        if kind in (OUTLET, BIG_OUTLET):
            lines = [[line.at(0, side), line.at(8.1, side)] for side in (2, -2)]
            lines += [[line.at(0), line.at(9)]] if kind == BIG_OUTLET else []
            name = "220V outlet" if kind == BIG_OUTLET else "110V outlet"
            return name, [Arc(line.at(17 / 3), 10 / 3, 0, math.tau, pen), Lines(lines, pen)], 9
        if kind == LIGHT:
            line = line if free else Run(line.at(17 / 3), line.way, 0, 0)
            ways = [(math.cos(turn * math.pi / 2), math.sin(turn * math.pi / 2)) for turn in range(4)]
            lines = [[line.at(size * a, size * b) for size in (10 / 3, 17 / 3)] for a, b in ways]
            return "light", [Arc(line.at(0), 10 / 3, 0, math.tau, pen), Lines(lines, pen)], 0 if free else 41 / 3
        if kind == SWITCH:
            angle, size = math.atan2(line.way[1], line.way[0]), 5 / 3
            lines = [[line.at(0), line.at(34 / 3)], cross(17 / 3, 1)]
            lines += [[line.at(9, 1), line.at(9, -8 / 3)], [line.at(7 / 3, -1), line.at(7 / 3, 8 / 3)]]
            quarter = math.pi / 2
            arcs = [
                Arc(line.at(22 / 3, 1), size, angle, angle + 2 * quarter, pen),
                Arc(line.at(4, -1), size, angle + 2 * quarter, angle + 4 * quarter, pen),
            ]
            return "switch", [Lines(lines, pen), *arcs], 41 / 3
        for symbol in self.document.signs:
            if symbol.data[raw.S_KIND] + FIRST_SIGN == kind:
                start = line.at(-17 / 3 if free else 0)
                place = Place.at(start, angle=math.atan2(line.way[0], -line.way[1]))
                name = symbol.words(raw.S_TITLE, raw.S_TITLED).replace("@", " ")
                return name, [Reference(symbol.words(raw.S_NAME, 8), place, self.symbol(symbol))], 0 if free else 41 / 3
        raise _Impossible

    def wire(self, start, first, end, last):
        """Part of a circle between two places, each with the way out of the wall that it's at, if it's at one.

        It leaves the wall as straight as it can, and stops short of something that isn't at a wall.
        """
        x, y = end[0] - start[0], end[1] - start[1]
        long = math.hypot(x, y)
        if not long:
            return []
        a, b = first or last or (0, 0)
        side = 1 if a * y - b * x >= 0 else -1
        centre = (start[0] + end[0]) / 2 - 0.7 * side * y, (start[1] + end[1]) / 2 + 0.7 * side * x
        angles = []
        for (u, v), way, turn in ((start, first, 1), (end, last, -1)):
            near = 0 if way else turn * NEAR_LIGHT / long
            angles.append(math.atan2(v + near * y - centre[1], u + near * x - centre[0]))
        begin, stop = angles[:: int(side)]
        turn = (stop - begin) % math.tau
        # There's nothing left of it between two lights that are close together.
        whole = 2 * math.atan2(0.5, 0.7) + 1e-6
        return (
            [Arc(centre, math.dist(start, centre), begin, begin + turn, Pen(dots=tables.WIRES))] if turn < whole else []
        )
