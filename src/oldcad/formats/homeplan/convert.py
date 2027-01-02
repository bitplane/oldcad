"""Turns what's in a Home Plan Pro file into a general drawing."""

import itertools
import math
from dataclasses import dataclass, field, replace

from oldcad.formats.homeplan import document as raw
from oldcad.formats.homeplan import figures, labels, tables
from oldcad.model import drawing
from oldcad.model.buildings import Opening, Wall
from oldcad.model.shapes import (
    BY_SYMBOL,
    Arc,
    Area,
    Bezier,
    Colour,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Lines,
    Outline,
    Pen,
    Picture,
    Place,
    Reference,
    Text,
    named,
)
from oldcad.shared.arial import width  # of the letters of Arial
from oldcad.shared.beside import NOT_HERE, linked
from oldcad.shared.curves import moved
from oldcad.shared.walls import swing_to

PROGRAM = "Home Plan Pro"
KINDS = {
    raw.LINE: "line",
    raw.DIMENSION: "dimension",
    raw.ELLIPSE: "ellipse",
    raw.RECTANGLE: "rectangle",
    raw.PATTERNED: "patterned rectangle",
    raw.TEXT: "text",
    raw.DOOR: "door",
    raw.ARC: "arc",
    raw.POLYGON: "polygon",
    raw.FILLED: "filled polygon",
    raw.WALL: "wall",
    raw.HIDE: "hidden area",
    raw.WINDOW: "window",
    raw.FIGURE: "figure",
    raw.PICTURE: "picture",
    raw.BEZIER: "curve",
    raw.PATTERNED_POLYGON: "patterned polygon",
}
WHITE = Colour(rgb=tables.WHITE)
WHITE_IN_LIST = 15
MOST_LINES = 5000  # to draw the inside of one wall or pattern
MOST_IN_ALL = 200000  # of those in a drawing
MOST_TESTS = 2000000  # of whether an opening is in a wall
MOST_WEIGHT = 100  # dots, that a line can be wide
# The inside of a wall.
FILLED, FALLING, RISING, FRAMING, CROSSED, CAVITY, INSULATION, MEASURED = range(1, 9)
HATCHED = {FALLING: 0, RISING: 1, CROSSED: 3}
CAVITY_WIDTH = 2  # inches
LOOP = math.radians(123.7)  # half of what there is of each round of insulation
# In dots of the screen.
LABEL, LABEL_HIGH = 11, 13
ARROW, TICK = 5, 7
# In inches.
DOOR_LETTERS, DOOR_LABEL = 10, 5


@dataclass
class Look:
    """How a dimension measures: its ends, and what it's written with."""

    slanted: bool = False
    metric: bool = False


@dataclass
class _Parts:
    """What a record becomes."""

    shapes: list = field(default_factory=list)
    drawn: list | None = None
    trade: object = None
    name: str = ""


def convert(document):
    return _Converter(document).drawing()


def symbol_of(figure, number, metric):
    """One of the program's figures as a symbol with a number."""
    header = raw.Record(bytes(raw.SIZE)).changed((raw.METRIC, int(metric)))
    return _Converter(raw.Document(header)).drawn_figure(figure, number)


def extent(record, figures):
    """Points that something reaches to, with the figures of the program that are known."""
    ends = record.ends
    if record.kind == raw.FIGURE:
        figure = figures.get(record.numbers(raw.PAGE, 2))
        half = [round(size / 2) for size in figure.size] if figure else (0, 0)
        return [tuple(value + way * reach for value, reach in zip(ends[0], half, strict=True)) for way in (-1, 1)]
    if record.kind == raw.TEXT:
        (left, top), (right, other) = ends  # which is as far above the top as the bottom is below it
        return [(left, top), (right, top + abs(other - top))]
    if record.kind == raw.ELLIPSE:
        reach = max(map(abs, record.numbers(raw.RADII, 2)))
        return [tuple(value + way * reach for value in ends[0]) for way in (-1, 1)]
    if record.kind in (raw.WALL, raw.WINDOW):
        return ends
    return [*ends, *record.points]


def zoom_of(document):
    """How many steps there are to a dot when the program opens a drawing."""
    points = [point for record in document.records for point in extent(record, document.figures)]
    if not points:
        return tables.USUAL_ZOOM
    xs, ys = zip(*points, strict=True)
    return tables.zoom_for(*(max(values) - min(0, *values) for values in (xs, ys)))


class _Converter:
    def __init__(self, document):
        self.document = document
        self.metric = document.metric
        self.unit = "mm" if self.metric else "in"
        self.steps = 1 if self.metric else labels.STEPS  # in a unit
        self.inch = 25 if self.metric else labels.STEPS  # steps, in what the program counts as one
        self.dot = zoom_of(document) * self.inch / labels.STEPS  # steps
        self.left = MOST_IN_ALL
        self.symbols = {}
        self.cut = False

    def drawing(self):
        names, objects = {}, []
        for number, record in enumerate(self.document.records, 1):
            name = record.layer.decode("cp1252", "replace")
            layer = names.setdefault(name, len(names) + 1)
            parts = self.parts(record)
            kind = KINDS.get(record.kind, "unknown")
            fields = {"shapes": parts.shapes, "drawn": parts.drawn, "worked_out": parts.drawn is not None}
            fields |= {"name": parts.name, "trade": parts.trade}
            objects.append(drawing.Object(number, kind, layer, **fields, source=record))
        self.openings(objects)
        names = names or {"Base Layer": 1}
        scale = self.dot / self.steps * drawing.UNITS[self.unit] / tables.DOT
        black = Colour(rgb=tables.BLACK)
        layers = {number: drawing.Layer(number, black, name, scale=scale) for name, number in names.items()}
        new = drawing.Drawing(PROGRAM, objects, self.unit, layers=layers, source=self.document)
        new.symbols = [symbol for symbol in self.symbols.values() if symbol]
        new.problem = self.document.problem
        gone = sum(isinstance(shape, Picture) and not shape.data for item in objects for shape in item.shapes)
        if gone:
            new.note(NOT_HERE, count=gone)
        if any(item.word == "unknown" for item in objects):
            new.note("object-lost: Something of a kind that oldcad doesn't know isn't shown")
        if lost := {page for (page, _), symbol in self.symbols.items() if not symbol}:
            names = ", ".join(figures.file_of(page) for page in sorted(lost))
            new.note(f"symbol-lost: Some figures aren't shown, as they're in the program's own library: {names}")
        if self.cut:
            new.note("fill-lost: Some patterns have too many lines to show")
        return new

    def openings(self, objects):
        """Puts the doors and windows in the walls that they're on."""
        walls = [item.trade for item in objects if item.trade]
        holes = [item for item in objects if item.word in ("door", "window")]
        if len(walls) * len(holes) > MOST_TESTS:
            return
        for item in holes:
            ends = item.source.points[:2] if item.word == "door" else item.source.ends
            if len(ends) < 2:
                continue
            ends = self.points(ends)
            for wall in walls:
                long = wall.length
                across = tuple((b - a) / long for a, b in zip(wall.start, wall.end, strict=True))
                away = [(x - wall.start[0], y - wall.start[1]) for x, y in ends]
                along = sorted(x * across[0] + y * across[1] for x, y in away)
                aside = max(abs(y * across[0] - x * across[1]) for x, y in away)
                if aside <= wall.thickness * 0.51 and -0.01 * long <= along[0] < along[1] <= 1.01 * long:
                    hole = Opening(item.word, along[0], along[1] - along[0], 0)
                    if item.word == "door" and len(item.source.points) > 2:
                        hole.opens, hole.swing = "hinged", swing_to(wall, *self.points(item.source.points[:3]))
                    wall.openings.append(hole)
                    break

    # Places and looks.

    def point(self, place):
        """Where something is in the drawing, whose y goes up."""
        return place[0] / self.steps, -place[1] / self.steps

    def points(self, places):
        return [self.point(place) for place in places]

    def colours(self, record, in_figure):
        """The colours of the lines and of the fill."""
        if record.data[raw.TRUE_COLOUR]:
            line, inside = (Colour(rgb=tuple(record.data[place : place + 3])) for place in (raw.COLOUR, raw.FILL))
        else:
            number, other = record.data[raw.COLOUR] & 15, record.data[raw.FILL] & 15
            line, inside = Colour(rgb=tables.LINES[number]), Colour(rgb=tables.FILLS[other])
            if record.number(raw.PATTERN) >= tables.FIRST_DOTS:
                inside = WHITE  # behind the small patterns
            in_figure = in_figure and number != WHITE_IN_LIST
        return BY_SYMBOL if in_figure else line, inside

    def pen(self, record, colour):
        weight = min(max(1, record.number(raw.WEIGHT)), MOST_WEIGHT)
        style = record.data[raw.STYLE]
        dots = tables.DASHES[style] if weight == 1 and style < len(tables.DASHES) else ()
        return Pen(weight, dots, colour=colour)

    def parts(self, record, in_figure=False):
        line, inside = self.colours(record, in_figure)
        pen = self.pen(record, line)
        start, end = record.ends
        points = record.points
        match record.kind:
            case raw.LINE:
                return _Parts([Line(self.points((start, end)), pen)])
            case raw.DIMENSION:
                return self.dimension(record, start, end, pen)
            case raw.ELLIPSE:
                return self.ellipse(record, start, pen, inside)
            case raw.RECTANGLE | raw.POLYGON:
                points = points if len(points) > 1 else _box(start, end)
                return _Parts([Line(self.points(points), pen, True)])
            case raw.PATTERNED | raw.PATTERNED_POLYGON:
                points = points if len(points) > 2 else _box(start, end)
                return _Parts(self.pattern(record, points, pen, inside))
            case raw.TEXT:
                return _Parts(self.text(record, start, in_figure))
            case raw.DOOR:
                return _Parts(self.door(points, pen))
            case raw.ARC:
                return _Parts([self.arc(points, pen)] if len(points) > 2 else [Line(self.points((start, end)), pen)])
            case raw.FILLED:
                if len(points) < 3:
                    return _Parts([Line(self.points(points), pen)] if len(points) == 2 else [])
                shown = None if record.number(raw.EXTRA) == raw.NO_OUTLINE else pen
                fill = tables.fill(record.number(raw.PATTERN), inside, line)
                return _Parts([Area([self.points(points)], fill, shown)])
            case raw.WALL:
                return self.wall(record, start, end, pen, inside)
            case raw.HIDE:
                points = points if len(points) > 2 else _box(start, end)
                return _Parts([Area([self.points(points)], Fill(WHITE))])
            case raw.WINDOW:
                pane = points[:4] if len(points) > 2 else _box(start, end)
                return _Parts([Area([self.points(pane)], Fill(Colour(rgb=tables.PANE)), pen)])
            case raw.FIGURE:
                return self.figure(record, start, line)
            case raw.PICTURE:
                name = record.words(raw.WORDS, raw.MOST_WORDS).decode("cp1252", "replace")
                size = [abs(b - a) / self.steps for a, b in zip(start, end, strict=True)]
                corner = self.point((min(start[0], end[0]), max(start[1], end[1])))
                picture = Picture(Place.at(corner, size), linked(self.document.beside, name) or b"", name)
                return _Parts([picture], name=name)
            case raw.BEZIER:
                if len(points) < 4:
                    return _Parts([Line(self.points((start, end)), pen)])
                first, last, leaves, arrives = self.points(points[:4])
                return _Parts([Bezier([first, leaves, arrives, last], pen)])
        return _Parts()

    # Round things.

    def ellipse(self, record, centre, pen, inside):
        across, up = (abs(radius) / self.steps for radius in record.numbers(raw.RADII, 2))
        angle = -math.radians(record.number(raw.TURN) % 360)
        centre = self.point(centre)
        pen = replace(pen, dots=()) if angle else pen  # as it only draws those on one that's level
        if across == up:
            curve = Arc(centre, across, 0, math.tau, pen)
        else:
            curve = Ellipse(centre, (across, up), angle, 0, math.tau, pen)
        number = record.number(raw.PATTERN)
        if number < 0 or not (across and up):
            return _Parts([curve])
        return _Parts([Area([curve], tables.fill(number, inside, pen.colour), pen)])

    def arc(self, points, pen):
        """An arc from the first point to the second that goes through the third."""
        a, b, c = self.points(points[:3])
        (px, py), (qx, qy) = ((x - a[0], y - a[1]) for x, y in (b, c))
        cross = 2 * (px * qy - py * qx)
        if abs(cross) <= 1e-9 * math.hypot(px, py) * math.hypot(qx, qy):
            return Line([a, c, b], pen)
        p, q = px * px + py * py, qx * qx + qy * qy
        x, y = (qy * p - py * q) / cross, (px * q - qx * p) / cross
        centre = a[0] + x, a[1] + y
        start, end, between = (math.atan2(place[1] - centre[1], place[0] - centre[0]) for place in (a, b, c))
        turn = (end - start) % math.tau
        if (between - start) % math.tau > turn:
            turn -= math.tau
        return Arc(centre, math.hypot(x, y), start, start + turn, pen)

    # Texts.

    def words(self, corner, words, size, angle, pen, **looks):
        """A text whose top left corner is at a place in steps. Its size is in dots, unless it's said to be real."""
        real, font, bold = looks.get("real", False), looks.get("font", tables.USUAL_FONT), looks.get("bold", False)
        long = looks.get("long") or width(words, bold) * size
        to = 1 / self.steps if real else tables.DOT
        down = tables.ABOVE * size * (1 if real else self.dot)
        x, y = corner[0] + math.sin(angle) * down, corner[1] + math.cos(angle) * down
        slant = tables.SLANT if looks.get("italic") else 0
        height, letter = size * tables.CAPITAL * to, size * tables.LETTER * to
        fields = {
            "slant": slant,
            "underlined": looks.get("underlined", False),
            "bold": bold,
            "pen": pen,
            "length": long * to,
        }
        return Text(self.point((x, y)), words, font, height, letter, angle, on_paper=not real, **fields)

    def text(self, record, corner, in_figure):
        words = record.words(raw.WORDS, raw.MOST_WORDS).decode("cp1252", "replace")
        if not words.strip():
            return []
        points, turn = record.numbers(raw.TEXT_SIZE, 2)
        size = abs(record.number(raw.FILL))
        if record.number(raw.PATTERN) != raw.IN_RGB:
            # An old one's points are dots, and the oldest only have a box, from a zoom of an inch to a dot.
            (_, bottom), (_, top) = record.ends
            size = points if points > 0 else round(abs(top - bottom) / labels.STEPS) or tables.USUAL_SIZE
            colour = tables.LINES[record.data[raw.TEXT_COLOUR] & 15]
        else:
            red, green, blue, system = record.data[raw.TEXT_COLOUR : raw.TEXT_COLOUR + 4]
            colour = tables.BLACK if system else (red, green, blue)
        pen = Pen(colour=BY_SYMBOL if in_figure else Colour(rgb=colour))
        font = record.words(raw.FONT, raw.MOST_FONT).decode("cp1252", "replace") or tables.USUAL_FONT
        bold, italic, underlined = map(bool, record.data[raw.TEXT_LOOKS : raw.TEXT_LOOKS + 3])
        looks = {"font": font, "bold": bold, "italic": italic, "underlined": underlined}
        long = self.measured(record, size, width(words, bold) * size)
        return [self.words(corner, words, size, math.radians(turn / 10) % math.tau, pen, long=long, **looks)]

    def measured(self, record, size, usual):
        """How long a text was in dots when it was made, or about what it should be if the file's length is no use.

        The box of a text is as big as it was then, at a zoom that isn't in the file but is one of only a few.
        """
        (left, bottom), (right, top) = record.ends
        long, high = right - left, abs(top - bottom)
        if long <= 0 or not high or not size:
            return usual
        near = high / size
        zooms = [2.0**power * inch for power in range(16) for inch in (1, 25 / 32)]
        long /= min(zooms, key=lambda zoom: abs(math.log(zoom / near)))
        return long if 0.75 * usual < long < 1.35 * usual else usual

    def label(self, middle, words, angle, pen):
        """A small text on a white box, in the middle of a line."""
        space = width(" ") * LABEL
        long = width(words) * LABEL
        along, down = (math.cos(angle), -math.sin(angle)), (math.sin(angle), math.cos(angle))

        def at(across, below):
            across, below = across * self.dot, below * self.dot
            return tuple(place + across * a + below * b for place, a, b in zip(middle, along, down, strict=True))

        left, high = -(long + space) / 2, LABEL_HIGH / 2
        box = [at(x, y) for x, y in ((left, -high), (-left, -high), (-left, high), (left, high))]
        corner = at(left + space, -high)
        return [Area([self.points(box)], Fill(WHITE)), self.words(corner, words, LABEL, angle, Pen(colour=pen.colour))]

    # Measurements.

    def dimension(self, record, start, end, pen):
        slanted = bool(record.number(raw.SLANTED))
        pen = replace(pen, weight=1)  # however thick the file says that it is
        shape = Dimension(
            "aligned", named(("first", "second"), self.points((start, end))), pen=pen, style=Look(slanted, self.metric)
        )
        return _Parts([shape], self.measure(start, end, pen, slanted))

    def measure(self, start, end, pen, slanted=False, room=None):
        """A line with its length on it, and something at each end that can only take up some room in a wall."""
        size = ARROW if room is None else min(ARROW, room / self.dot)
        long = math.dist(start, end)
        shapes = [Line(self.points((start, end)), pen)]
        words = labels.length_text(long, self.metric)
        # The text is level, unless the line goes straight up.
        angle = math.pi / 2 if start[0] == end[0] and long else 0
        middle = tuple((a + b) / 2 for a, b in zip(start, end, strict=True))
        shapes += self.label(middle, words, angle, pen)
        if not long:
            return shapes
        (x, y), found = ((b - a) / long * self.dot for a, b in zip(start, end, strict=True)), []

        def at(place, along, across):
            return self.point((place[0] + along * x - across * y, place[1] + along * y + across * x))

        for place, way in ((start, 1), (end, -1)):
            if slanted:
                found.append([at(place, -size, size), at(place, size, -size)])
            else:
                found.append([at(place, way * size, size), at(place, 0, 0), at(place, way * size, -size)])
            if room is None:
                found.append([at(place, 0, TICK), at(place, 0, -TICK)])
        return [*shapes, Lines(found, replace(pen, dots=()))]

    # Parts of a house.

    def door(self, points, pen):
        """A white slice with a line along the open door, and the width written on it."""
        if len(points) < 3:
            return []
        hinge, closed, opened = points[:3]  # which aren't where the record starts if it's been flipped
        reach = math.dist(hinge, closed)
        centre, a, b = self.points((hinge, closed, opened))
        if not reach:
            return [Line([centre, b], pen)]
        start, end = (math.atan2(y - centre[1], x - centre[0]) for x, y in (a, b))
        turn = math.remainder(end - start, math.tau)
        arc = Arc(centre, reach / self.steps, start, start + turn, pen)
        inside = Area([Outline([Line([centre, a], pen), arc], pen, True)], Fill(WHITE))
        shapes = [inside, arc, Line([centre, b], pen)]
        words = labels.door_text(reach, self.metric)
        size = DOOR_LETTERS * self.inch
        angle = labels.level(start)
        x, y = ((q - p) / reach for p, q in zip(hinge, closed, strict=True))
        # Which side the door opens to, square to the way that it's closed.
        side = math.copysign(1, x * (opened[1] - hinge[1]) - y * (opened[0] - hinge[0]))
        away, back = DOOR_LABEL * self.inch * side, width(words) * size / 2
        corner = (
            (hinge[0] + closed[0]) / 2 - y * away - math.cos(angle) * back,
            (hinge[1] + closed[1]) / 2 + x * away + math.sin(angle) * back,
        )
        across, high = (math.cos(angle), -math.sin(angle)), 1.1 * size
        box = [
            (corner[0] + a * across[0] - b * across[1], corner[1] + a * across[1] + b * across[0])
            for a, b in ((0, 0), (2 * back, 0), (2 * back, high), (0, high))
        ]
        label = self.words(corner, words, size, angle, Pen(colour=pen.colour), real=True)
        return [*shapes, Area([self.points(box)], Fill(WHITE)), label]

    def wall(self, record, start, end, pen, inside):
        long, thick = math.dist(start, end), record.number(raw.WALL_WIDTH)
        if not long:
            return _Parts([Line(self.points((start, end)), pen)])
        x, y = ((b - a) / long for a, b in zip(start, end, strict=True))

        def at(along, across):
            """A place in a wall, from its start and from the line that it was drawn along."""
            return start[0] + along * x - across * y, start[1] + along * y + across * x

        edge = self.points([at(0, 0), at(long, 0), at(long, thick), at(0, thick)])
        middle = [self.point(at(place, thick / 2)) for place in (0, long)]
        trade = Wall(*middle, abs(thick) / self.steps, 0)
        kind, thin = record.number(raw.PATTERN), Pen(colour=inside)
        if kind == FILLED:
            return _Parts([Area([edge], Fill(inside), pen)], trade=trade)
        if kind in HATCHED:
            return _Parts([Area([edge], tables.hatch(HATCHED[kind], inside), pen)], trade=trade)
        shapes = [Area([edge], Fill(WHITE), pen)]
        if kind == FRAMING:
            places = self.studs(record, long)
            lines = [self.points((at(place, 0), at(place, thick))) for place in places]
            shapes += [Lines(lines, thin)] if lines else []
        elif kind == CAVITY:
            inset = max(0, (abs(thick) - CAVITY_WIDTH * self.inch) / 2)
            side = math.copysign(inset, thick)
            corners = [(inset, side), (long - inset, side), (long - inset, thick - side), (inset, thick - side)]
            if long > 2 * inset:
                shapes.append(Line(self.points(itertools.starmap(at, corners)), thin, True))
        elif kind == INSULATION:
            shapes += self.insulation(at, long, thick, thin)
        elif kind == MEASURED:
            shapes += self.measure(at(0, thick / 2), at(long, thick / 2), thin, room=abs(thick) / 2)
        return _Parts(shapes, trade=trade)

    def allowed(self, count):
        """Whether there's still room for some lines."""
        fits = count <= min(self.left, MOST_LINES)
        self.left -= count if fits else 0
        self.cut = self.cut or not fits
        return fits

    def studs(self, record, long, place=raw.SPACING):
        """How far along the sides of some framing are."""
        apart, thick = (size * self.inch for size in record.numbers(place, 2))
        if apart <= 0 or not self.allowed(2 * int(long / apart) + 2):
            return []
        found = [thick, long - thick]
        for number in range(1, int(long / apart) + 1):
            found += [number * apart, number * apart + thick]
        return sorted({place for place in found if 0 < place < long})

    def insulation(self, at, long, thick, pen):
        """Loops that go from one side to the other, from the end of the wall to its start."""
        size = abs(thick)
        if not size or not self.allowed(int(2 * long / size) + 2):
            return []
        ends = self.point(at(0, 0)), self.point(at(0, thick))
        out = math.atan2(ends[0][1] - ends[1][1], ends[0][0] - ends[1][0])
        found, place, far = [], long - size / 3, False
        while place >= size / 4:
            centre = self.point(at(place, thick * (2 if far else 1) / 3))
            middle = out + math.pi * far
            found.append(Arc(centre, size / 3 / self.steps, middle - LOOP, middle + LOOP, pen))
            place, far = place - size / 2, not far
        return found

    def pattern(self, record, points, pen, inside):
        """Bricks, tiles and so on at their real size, from the top left of the box that the area is in."""
        shapes = [Area([self.points(points)], Fill(inside), pen)]
        place = raw.PATTERN_SIZES[record.kind]
        wide, high = (size * self.inch for size in record.numbers(place, 2))
        kind, upright = record.number(raw.PATTERN), record.number(raw.EXTRA) == raw.UPRIGHT
        xs, ys = zip(*points, strict=True)
        left, top, right, bottom = min(xs), min(ys), max(xs), max(ys)
        rows, columns, joints = [], [], []
        if kind == tables.SIDING:
            rows, columns = ([], [(left, right, wide)]) if upright else ([(top, bottom, wide)], [])
        elif kind == tables.TILES:
            rows, columns = [(top, bottom, high)], [(left, right, wide)]
        elif kind in (tables.BRICKS, tables.BLOCKS, tables.SHINGLES):
            rows = [(top, bottom, high)]
            joints = [(left, wide), (left - wide / 2, wide)]
        elif kind == tables.FRAMING:
            low, long = (left, right - left) if upright else (top, bottom - top)
            lines = [_across(points, low + stud, int(upright)) for stud in self.studs(record, long, place)]
            lines = [self.points(line) for some in lines for line in some]
            return [*shapes, Lines(lines, Pen(colour=pen.colour))] if lines else shapes
        spaces = [apart for *_, apart in rows + columns + joints]
        if not spaces or min(spaces) <= 0:
            return shapes
        count = sum(int((last - first) / apart) for first, last, apart in rows + columns)
        if joints:
            count += int((bottom - top) / high + 1) * int((right - left) / wide + 1)
        if not self.allowed(count):
            return shapes
        lines = [
            line
            for axis, some in enumerate((rows, columns))
            for first, last, apart in some
            for number in range(1, math.ceil((last - first) / apart))
            for line in _across(points, first + number * apart, axis)
        ]
        for odd, (first, apart) in enumerate(joints):
            for number in range(1, math.ceil((right - first) / apart)):
                x = first + number * apart
                for (_, above), (_, below) in _across(points, x, 1):
                    # The pieces of this joint, which are only in every other row.
                    row = max(0, math.floor((above - top) / high))
                    row += (row + odd) % 2
                    while top + row * high < below:
                        ends = max(above, top + row * high), min(below, top + (row + 1) * high)
                        if ends[0] < ends[1]:
                            lines.append([(x, ends[0]), (x, ends[1])])
                        row += 2
        return [*shapes, Lines([self.points(line) for line in lines], Pen(colour=pen.colour))] if lines else shapes

    # Figures.

    def figure(self, record, place, colour):
        page, number, across, down, turn = record.numbers(raw.PAGE, 5)
        symbol = self.symbol(page, number)
        name = symbol.name if symbol else figures.name_of(page, number)
        where = Place.at(self.point(place), (abs(across) / 100, abs(down) / 100), -math.radians(turn % 360))
        return _Parts([Reference(name, where, symbol and symbol.id, colour)], name=name)

    def symbol(self, page, number):
        if (page, number) not in self.symbols:
            figure = self.document.figures.get((page, number))
            first = len(self.document.records) + 1
            self.symbols[page, number] = figure and self.drawn_figure(figure, first + len(self.symbols))
        return self.symbols[page, number]

    def drawn_figure(self, figure, number):
        """A symbol whose place is the middle of the figure."""
        place = Place((-figure.size[0] / 2 / self.steps, figure.size[1] / 2 / self.steps, 0))
        records = [record for record in figure.records if record.kind != raw.FIGURE]
        shapes = [moved(shape, place, 0) for record in records for shape in self.parts(record, True).shapes]
        return drawing.Object(number, "figure", name=figure.name, shapes=shapes, source=figure)


def _box(start, end):
    (left, top), (right, bottom) = start, end
    return [(left, top), (right, top), (right, bottom), (left, bottom)]


def _across(points, place, axis):
    """The parts of a level line that are in a polygon, or of an upright one if the axis is 1."""
    found = []
    for a, b in zip(points, [*points[1:], points[0]], strict=True):
        (along, other), (last, end) = (a, b) if axis == 0 else (a[::-1], b[::-1])
        if (other <= place) != (end <= place):
            found.append(along + (last - along) * (place - other) / (end - other))
    found.sort()
    pairs = zip(found[::2], found[1::2], strict=False)
    return [[(p, place) if axis == 0 else (place, p) for p in pair] for pair in pairs]
