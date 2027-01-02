"""Turns what's in a Home Plan file into a general drawing."""

import math
from dataclasses import dataclass, field

from oldcad.formats.homeplandos import document as raw
from oldcad.formats.homeplandos import figures, labels, letters
from oldcad.model import drawing
from oldcad.model.buildings import Opening, Wall
from oldcad.model.shapes import Arc, Area, Colour, Dimension, Ellipse, Fill, Line, Lines, Pen, Reference, Text, named
from oldcad.shared.walls import swing_to

PROGRAM = "Home Plan"
PAPER, INK = (243, 243, 243), (0, 0, 162)  # as the program comes. They can be changed, and aren't in the file
DOT = 25.4 / 72  # millimetres on paper that a dot of the screen is taken to be
DOTS = 2, 2  # dots and gaps of a dotted line
THICK = 3  # dots
KINDS = {
    raw.LINE: "line",
    raw.ERASED: "erased line",
    raw.TEXT: "text",
    raw.RECTANGLE: "rectangle",
    raw.ELLIPSE: "ellipse",
    raw.BLANK: "deleted area",
    raw.FRAMING: "framing",
    raw.DIMENSION: "dimension",
    raw.WALL: "wall",
    raw.ARC: "arc",
    raw.DOOR: "door",
    raw.DOUBLE_ELLIPSE: "double ellipse",
    raw.DOUBLE_RECTANGLE: "double rectangle",
}
MOST_LINES = 200000  # in the framing of a whole plan
MOST_TESTS = 2000000  # of whether a door is in a wall
# Where a door is from its hinge, and the way that it opens, going across and down.
LEFT, RIGHT, UP, DOWN = (-1, 0), (1, 0), (0, -1), (0, 1)
DOORS = (DOWN, LEFT), (UP, LEFT), (DOWN, RIGHT), (UP, RIGHT), (RIGHT, UP), (LEFT, UP), (RIGHT, DOWN), (LEFT, DOWN)
# How far the letters on a door stand from where it is when it's shut, at each of the two sizes of plan that have them.
DOOR_LABELS = {UP: (-2, 1), DOWN: (7, 5), LEFT: (-1, 2), RIGHT: (9, 6)}
DOOR_LETTERS = 2 / 3  # the size of those
LEAST_DOOR = 24  # inches, or as many times 25 mm, that a door has a label from
# In dots.
LEAST_ARROWS, LEAST_STUDS = 36, 3  # what's shorter has no arrows, or nothing in it
TICK, ARROW = 5, 3
BASELINE = 4  # under the place of a text
BESIDE, AROUND = 2.5, 12.5  # from a label to the line that it's in, at its ends and above it
STUD = 2  # but only one on any bigger plan


@dataclass(frozen=True)
class Look:
    """How the program writes a dimension."""

    step: int
    metric: bool


@dataclass
class _Parts:
    """What a record becomes."""

    shapes: list = field(default_factory=list)
    drawn: list | None = None
    trade: object = None
    name: str = ""


def convert(document):
    return _Converter(document).drawing()


class _Converter:
    def __init__(self, document):
        self.document = document
        self.metric, self.step = document.metric, document.step
        self.unit = "mm" if self.metric else "in"
        self.inch = labels.MILLIMETRES if self.metric else 1  # or what the program counts as one, in the unit
        self.dot = self.inch * self.step
        self.symbols = {}
        self.left = MOST_LINES

    def drawing(self):
        objects = []
        for number, record in enumerate(self.document.records, 1):
            parts = self.parts(record)
            kind = "figure" if parts.name else KINDS.get(record.kind, "unknown")
            fields = {"shapes": parts.shapes, "drawn": parts.drawn, "worked_out": parts.drawn is not None}
            fields |= {"name": parts.name, "trade": parts.trade}
            objects.append(drawing.Object(number, kind, 1, **fields, source=record))
        self.openings(objects)
        scale = self.dot * drawing.UNITS[self.unit] / DOT
        layers = {1: drawing.Layer(1, Colour(rgb=INK), scale=scale)}
        new = drawing.Drawing(PROGRAM, objects, self.unit, PAPER, layers=layers, source=self.document)
        new.symbols = list(self.symbols.values())
        new.problem = self.document.problem
        if any(item.word == "unknown" for item in objects):
            new.note("object-lost: Something of a kind that oldcad doesn't know isn't shown")
        if self.left < 0:
            new.note("building-lost: Some framing has too many lines to show")
        return new

    def openings(self, objects):
        """Puts the doors in the walls that they're on."""
        walls = [item.trade for item in objects if item.trade]
        doors = [item for item in objects if item.word == "door" and item.shapes]
        if len(walls) * len(doors) > MOST_TESTS:
            return
        for item in doors:
            ends = self.points(_doorway(item.source)[:3])
            for wall in walls:
                long = wall.length
                across = tuple((b - a) / long for a, b in zip(wall.start, wall.end, strict=True))
                away = [(x - wall.start[0], y - wall.start[1]) for x, y in ends]
                along = sorted(x * across[0] + y * across[1] for x, y in away[:2])
                aside = max(abs(y * across[0] - x * across[1]) for x, y in away[:2])
                if aside <= wall.thickness * 0.51 and -self.dot < along[0] < along[1] < long + self.dot:
                    swing = swing_to(wall, *ends)
                    wall.openings.append(Opening("door", along[0], along[1] - along[0], 0, 0, "hinged", swing))
                    break

    def point(self, place):
        """Where something is in the drawing, whose y goes up."""
        return place[0] * self.dot, -place[1] * self.dot

    def points(self, places):
        return [self.point(place) for place in places]

    def lines(self, lines, pen):
        return Lines([self.points(line) for line in lines], pen)

    def box(self, left, top, right, bottom, pen):
        return Line(self.points([(left, top), (right, top), (right, bottom), (left, bottom)]), pen, True)

    def oval(self, x, y, across, down, pen):
        centre, across, down = self.point((x, y)), abs(across) * self.dot, abs(down) * self.dot
        if across == down:
            return Arc(centre, across, 0, math.tau, pen)
        return Ellipse(centre, (across, down), 0, 0, math.tau, pen)

    def text(self, position, words, angle=0, size=1):
        height, width = (length * size * self.dot for length in (letters.HEIGHT, letters.WIDTH))
        return Text(self.point(position), words, letters.FONT, height, width, angle)

    def parts(self, record):
        x, y, right, bottom = numbers = record.numbers
        weight = THICK if record.style == raw.THICK else 1
        solid = Pen(weight)
        pen = Pen(dots=DOTS) if record.style == raw.DOTTED else solid
        match record.kind:
            case raw.LINE:
                return _Parts([Line(self.points([(x, y), (right, bottom)]), pen)])
            case raw.ERASED:
                return _Parts([Line(self.points([(x, y), (right, bottom)]), Pen(weight, colour=Colour(rgb=PAPER)))])
            case raw.TEXT:
                words = record.words.decode("ascii", "replace")
                return _Parts([self.text((x, y + BASELINE), words)] if words.strip() else [])
            case raw.RECTANGLE:
                return _Parts([self.box(*numbers, pen)])
            case raw.ELLIPSE:
                return _Parts([self.oval(*numbers, solid)])
            case raw.BLANK:
                edge = self.box(*numbers, solid).points
                return _Parts([Area([edge], Fill(Colour(rgb=PAPER)), Pen(colour=Colour(rgb=PAPER)))])
            case raw.FRAMING:
                return _Parts(self.framing(record, pen))
            case raw.DIMENSION:
                return self.dimension(x, y, right, bottom)
            case raw.WALL:
                return self.wall(record, pen)
            case raw.ARC:
                return _Parts(self.arc(record, solid))
            case raw.DOOR:
                return _Parts(self.door(record))
            case raw.DOUBLE_ELLIPSE:
                thick = round(record.number(0))
                inner = [max(0, abs(radius) - thick) for radius in (right, bottom)]
                return _Parts([self.oval(*numbers, solid), *([self.oval(x, y, *inner, solid)] if all(inner) else [])])
            case raw.DOUBLE_RECTANGLE:
                return _Parts(self.double(record, pen))
        figure, turn = divmod(record.kind - raw.FIGURES, 5)
        if 0 <= figure < len(figures.NAMES) and turn < 4:
            place = figures.place_of(figure, turn, self.point((x, y)), record.number(1))
            symbol = self.symbol(figure)
            return _Parts([Reference(symbol.name, place, symbol.id)], name=symbol.name)
        return _Parts()

    def symbol(self, figure):
        if figure not in self.symbols:
            number = len(self.document.records) + len(self.symbols) + 1
            self.symbols[figure] = symbol_of(figure, number, self.metric)
        return self.symbols[figure]

    def arc(self, record, pen):
        """An arc that goes anticlockwise, from one whole degree to another."""
        x, y, start, end = record.numbers
        radius = record.number(0)
        if start == end or radius != int(radius) or not radius:
            return []  # as the program doesn't draw them either
        start, end = math.radians(start), math.radians(end)
        return [Arc(self.point((x, y)), radius * self.dot, start, end if end > start else end + math.tau, pen)]

    def double(self, record, pen):
        """A rectangle with another inside it."""
        x, y, right, bottom = record.numbers
        thick = round(record.number(0))
        found = [self.box(x, y, right, bottom, pen)]
        (left, right), (top, bottom) = sorted((x, right)), sorted((y, bottom))
        if left + thick <= right - thick and top + thick <= bottom - thick:
            found.append(self.box(left + thick, top + thick, right - thick, bottom - thick, pen))
        return found

    def framing(self, record, pen):
        """A box with pairs of lines across it, for studs or joists."""
        x, y, right, bottom = record.numbers
        shapes = [self.box(x, y, right, bottom, pen)]
        level = abs(right - x) >= abs(bottom - y)
        (start, end), (low, high) = sorted((x, right)), sorted((y, bottom))
        if not level:
            (start, end), (low, high) = (low, high), (start, end)
        apart = (24 if record.words.strip() == b"24" else 16) // self.step
        if apart < LEAST_STUDS or start == end:
            return shapes
        count = (end - start) // apart + 1
        if 2 * count > self.left:
            self.left = -1
            return shapes
        self.left -= 2 * count
        stud = STUD if self.step == 1 else 1
        places = {end - stud}
        for number in range(count):
            places |= {start + number * apart, start + number * apart + stud}
        lines = [[(place, low), (place, high)] for place in sorted(places) if start < place < end]
        lines = lines if level else [[place[::-1] for place in line] for line in lines]
        return [*shapes, self.lines(lines, pen)] if lines else shapes

    def wall(self, record, pen):
        """Two lines, which are as long as the corners need, and one across each end that isn't at a corner."""
        faces = _faces(record)
        if not faces:
            return _Parts([self.box(*record.numbers, pen)])
        (a, b), (c, d) = faces
        lines = [[a, b], [c, d]]
        # The lines end beside each other, unless they meet those of the next wall.
        for one, other, far in ((a, c, b), (b, d, a)):
            if (other[0] - one[0]) * (far[0] - one[0]) + (other[1] - one[1]) * (far[1] - one[1]) == 0:
                lines.append([one, other])
        start, end = ([(p + q) / 2 for p, q in zip(*pair, strict=True)] for pair in ((a, c), (b, d)))
        trade = None
        if long := math.dist(a, b):
            thick = abs((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])) / long
            if thick and start != end:
                trade = Wall(self.point(start), self.point(end), thick * self.dot, 0)
        return _Parts([self.lines(lines, pen)], trade=trade)

    def door(self, record):
        """An open door over the gap that it leaves in the wall, and how wide that is."""
        found = _doorway(record)
        if not found:
            return []
        hinge, shut, opened, along, away = found
        reach = math.dist(hinge, shut)
        white = Colour(rgb=PAPER)
        start, end = (math.atan2(-y, x) for x, y in (along, away))
        turn = math.remainder(end - start, math.tau)
        arc = Arc(self.point(hinge), reach * self.dot, start, start + turn, Pen())
        centre, a, b = self.points((hinge, shut, opened))
        edge = [centre, *(self._on(centre, arc, number / 32) for number in range(33))]
        shapes = [Line([centre, b], Pen(THICK)), Area([edge], Fill(white)), Line([centre, a], Pen(colour=white))]
        shapes += [Line([centre, b], Pen()), arc]
        if reach * self.step < LEAST_DOOR or self.step > len(DOOR_LABELS[UP]):
            return shapes
        words = labels.length_text(math.floor(reach + 1e-6), self.step, self.metric, spaced=False)
        half = letters.width(words) * DOOR_LETTERS / 2
        x, y = ((p + q) / 2 for p, q in zip(hinge, shut, strict=True))
        off = DOOR_LABELS[away][self.step - 1]
        if away in (UP, DOWN):
            return [*shapes, self.text((x - half + 1, y + off), words, size=DOOR_LETTERS)]
        return [*shapes, self.text((x + off, y + half), words, math.pi / 2, DOOR_LETTERS)]

    @staticmethod
    def _on(centre, arc, share):
        angle = arc.start + (arc.end - arc.start) * share
        return centre[0] + arc.radius * math.cos(angle), centre[1] + arc.radius * math.sin(angle)

    def dimension(self, x, y, right, bottom):
        """A level or an upright line with its length on it, whichever is nearer to what was drawn."""
        level = abs(right - x) >= abs(bottom - y)
        end = (right, y) if level else (x, bottom)
        shape = Dimension(
            "aligned", named(("first", "second"), self.points([(x, y), end])), style=Look(self.step, self.metric)
        )
        return _Parts([shape], self.measure((x, y), end, level))

    def measure(self, start, end, level):
        start, end = sorted((start, end))
        long = end[0] - start[0] if level else end[1] - start[1]
        x, y = ((a + b) // 2 for a, b in zip(start, end, strict=True))
        words = labels.length_text(long, self.step, self.metric, spaced=long >= LEAST_ARROWS or not level)
        half = letters.width(words) / 2
        if level:
            texts, gap = [self.text((x - half + 1, y + BASELINE), words)], half + BESIDE
        elif self.metric:
            texts, gap = [self.text((x + BASELINE + 1, y + half), words, math.pi / 2)], half + 1
        else:
            # The feet are above the inches.
            rows, gap = words.split(" "), AROUND
            first = BASELINE if len(rows) == 1 else 0
            texts = [
                self.text((x - letters.width(row) / 2 + 1, y + first + 2 * BASELINE * number), row)
                for number, row in enumerate(rows)
            ]

        def at(along, across):
            """A place from the start of the line."""
            return (start[0] + along, start[1] + across) if level else (start[0] + across, start[1] + along)

        middle = (x - start[0]) if level else (y - start[1])
        lines = [[at(place, -TICK), at(place, TICK)] for place in (0, long)]
        if middle - gap > 0:
            lines += [[at(0, 0), at(middle - gap, 0)], [at(middle + gap, 0), at(long, 0)]]
        if long >= LEAST_ARROWS or not level and not self.metric:
            for place, way in ((1, 1), (long - 1, -1)):
                lines.append([at(place + way * ARROW, -ARROW), at(place, 0), at(place + way * ARROW, ARROW)])
        return [self.lines(lines, Pen()), *texts]


def symbol_of(figure, number, metric):
    """One of the program's figures as a symbol with a number."""
    size = labels.MILLIMETRES if metric else 1
    shapes = [_sized(shape, size) for shape in figures.shapes(figure)]
    return drawing.Object(number, "figure", name=figures.NAMES[figure], shapes=shapes, source=figure)


def _sized(shape, size):
    def point(place):
        return place[0] * size, place[1] * size

    match shape:
        case Lines():
            return Lines([list(map(point, line)) for line in shape.lines], shape.pen)
        case Area():
            return Area([_sized(edge, size) for edge in shape.boundaries], shape.fill, shape.pen)
        case Arc():
            return Arc(point(shape.centre), shape.radius * size, shape.start, shape.end, shape.pen)
    return Ellipse(point(shape.centre), point(shape.radii), shape.angle, shape.start, shape.end, shape.pen)


def _faces(record):
    """The ends of the two lines of a wall, from first to last, which are written as seven letters for each."""
    words = record.words[:28].decode("ascii", "replace")
    try:
        values = [int(words[at : at + size]) for start in range(0, 28, 7) for at, size in ((start, 4), (start + 4, 3))]
    except ValueError:
        return None
    places = list(zip(values[::2], values[1::2], strict=True))
    return places[:2], places[2:]


def _doorway(record):
    """The hinge, the other side of the doorway, the end of the open door, and the ways to those two from the first."""
    words, (x, y, right, bottom) = record.words, record.numbers
    reach = math.dist((x, y), (right, bottom))
    if len(words) != 1 or not words.isdigit() or not 0 < int(words) <= len(DOORS) or not reach:
        return None
    along, away = DOORS[int(words) - 1]
    shut, opened = ((x + way[0] * reach, y + way[1] * reach) for way in (along, away))
    return (x, y), shut, opened, along, away
