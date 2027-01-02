"""Turns what's in a FloorPlan Plus file into a general drawing."""

import itertools
import math
from dataclasses import dataclass, replace

from oldcad.formats.floorplanplus import document as raw
from oldcad.formats.floorplanplus import labels, tables
from oldcad.model import drawing
from oldcad.model.buildings import Opening, Wall
from oldcad.model.shapes import Area, Dimension, Fill, Line, Lines, Pen, Place, Reference, Text, named
from oldcad.shared.arial import width  # of the letters of Arial
from oldcad.shared.curves import moved
from oldcad.shared.walls import as_drawn

PROGRAM = "FloorPlan Plus"
KINDS = {
    raw.WALL: "wall",
    raw.DOOR: "door",
    raw.WINDOW: "window",
    raw.FLOOR: "floor",
    raw.SYMBOL: "symbol",
    raw.RAILING: "railing",
    raw.STAIRS: "stairs",
    raw.SPIRAL: "spiral stairs",
    raw.WIRE: "wire or pipe",
    raw.AREA: "area",
    raw.SHAPE: "shape",
    raw.TEXT: "text",
    raw.DIMENSION: "dimension",
}
# The program draws everything of one of these before the next. Other objects come after doors and windows.
FIRST = {raw.FLOOR: 0, raw.AREA: 1, raw.WALL: 2, raw.DOOR: 3, raw.WINDOW: 3, raw.TEXT: 5, raw.DIMENSION: 5}
OTHERS = 4
BLACK = tables.colour(0)
CLOSE = 1e-6
SAME = 0.01  # inches, that the parts of two copies of a symbol can be apart
AROUND = 32  # points in a circle, as the program has
OPEN_ARROW = 5
FURTHEST = 1e9


class _Impossible(ValueError):
    """An object has a number that can't be a place or a size."""


@dataclass
class Look:
    """How a dimension is written."""

    height: float = 12  # of its text
    fill: int = tables.SOLID  # of its arrows
    arrow: int = 3
    italic: bool = False
    bold: bool = False
    underlined: bool = False


def convert(document):
    return _Converter(document).drawing()


def frame_of(wall):
    """Where a wall starts, which way it goes, how long it is, and its thickness, which is below 0 if it's on the right."""
    (x, y), end = wall.points(raw.W_ENDS, 2)
    long = math.dist((x, y), end)
    if not long:
        raise _Impossible
    across = (end[0] - x) / long, (end[1] - y) / long
    side = wall.points(raw.W_FACE, 2)[1]
    left = across[0] * (side[1] - y) - across[1] * (side[0] - x)
    return (x, y), across, long, math.copysign(wall.real(raw.W_THICKNESS), left)


def place_in_wall(wall, record):
    """What moves the parts of a door or a window to where they are."""
    start, across, _, thick = frame_of(wall)
    (left, top), (right, _), (_, bottom) = record.points(raw.O_BOX, 3)
    if right == left or top == bottom:
        raise _Impossible
    wide, left_side = record.real(raw.O_WIDTH), bool(wall.data[raw.W_LEFT])
    backwards, over = (bool(record.data[raw.O_TURN] & bit) for bit in (1, 2))
    up = abs(thick) / (top - bottom)
    if record.kind == raw.WINDOW:
        up, low = thick / (top - bottom), thick * over
    elif record.data[raw.O_FITS]:
        # The program puts these beside a wall whose thickness is on the right, and not in it.
        low, backwards = thick * over, backwards == left_side
    else:
        # Others open to the side that the wall's thickness is on, and start in the middle of the wall.
        up, low, over = 1, thick / 2, over == left_side
    size = wide / (right - left) * (-1 if backwards else 1)
    up = -up if over else up
    away = record.real(raw.ALONG) + wide / 2 - size * (left + right) / 2, low - up * bottom
    (x, y), (a, b) = start, across
    origin = x + away[0] * a - away[1] * b, y + away[0] * b + away[1] * a, 0
    return Place(origin, (a * size, b * size, 0), (-b * up, a * up, 0))


class _Converter:
    def __init__(self, document):
        self.document = document
        self.symbols = {}
        self.first = sum(map(len, document.levels)) + 1  # number for a symbol

    def drawing(self):
        objects, layers, lost, number = [], {}, 0, 0
        for level, records in enumerate(self.document.levels, 1):
            if not records and (level > 1 or any(self.document.levels)):
                continue
            layers[level] = drawing.Layer(
                level,
                BLACK,
                self.document.level_name(level - 1) or f"Level {level}",
                visible=level == min(layers, default=level),
            )
            walls, found = {}, []
            for record in records:
                number += 1
                try:
                    item = drawing.Object(number, KINDS[record.kind], level, name=record.name, source=record)
                    self.fill_in(item, record, walls)
                except _Impossible:
                    lost += 1
                    continue
                found.append(item)
            for wall, item, found_in in walls.values():
                holes = [as_drawn(item.trade, hole, fitting.shapes, 0.5) for hole, fitting in found_in]
                item.shapes = self.wall(wall, holes)
                item.trade.openings = holes
            objects += sorted(found, key=lambda item: FIRST.get(item.source.kind, OTHERS))
        new = drawing.Drawing(
            PROGRAM,
            objects,
            "in",
            layers=layers,
            palette=tables.PALETTE,
            problem=self.document.problem,
            source=self.document,
        )
        new.symbols = [symbol for _, symbol in self.symbols.values()]
        if len(layers) > 1:
            new.note(
                "layer-changed: Only the first level shows when the program opens a drawing, so the others are hidden layers"
            )
        if lost:
            new.note("object-lost: Something with an impossible size or place isn't shown", count=lost)
        return new

    def fill_in(self, item, record, walls):
        if record.kind in raw.NAMES and record.kind not in (raw.STAIRS, raw.SPIRAL):
            place = raw.NAMES[record.kind]
            for name in ("part number", "category"):
                place += raw.NAMED
                if words := record.words(place, raw.NAMED):
                    item.attributes[name] = drawing.Attribute(words, "text")
        match record.kind:
            case raw.WALL:
                start, across, long, thick = frame_of(record)
                ends = [(x - across[1] * thick / 2, y + across[0] * thick / 2) for x, y in record.points(raw.W_ENDS, 2)]
                item.trade = Wall(*ends, abs(thick), record.real(raw.W_HEIGHT))
                self.checked([start, *ends, (long, item.trade.height), *record.points(raw.W_FACE, 2)])
                walls[record.number] = record, item, []
            case raw.DOOR | raw.WINDOW:
                if record.whole(raw.IN_WALL) not in walls:
                    raise _Impossible
                wall, _, holes = walls[record.whole(raw.IN_WALL)]
                place = place_in_wall(wall, record)
                self.checked([place.origin[:2], place.x[:2], place.y[:2]])
                item.shapes = [moved(shape, place, 0) for part in record.parts for shape in self.part(part)]
                sizes = (record.real(at) for at in (raw.ALONG, raw.O_WIDTH, raw.O_HEIGHT, raw.O_SILL))
                holes.append((Opening(item.word, *sizes), item))
            case raw.SYMBOL:
                item.shapes = self.symbol(record)
            case raw.STAIRS:
                item.shapes = self.stairs(record)
            case raw.SPIRAL:
                item.shapes = self.spiral(record)
            case raw.DIMENSION:
                item.shapes, item.drawn = self.dimension(record)
                item.worked_out = True
            case _:
                item.shapes = self.part(record)

    # Plain shapes and texts.

    def checked(self, points):
        if not all(abs(value) < FURTHEST for point in points for value in point):
            raise _Impossible  # which isn't a number, or is one that's far too big
        return points

    def pen(self, colour, style):
        dots = tables.STYLES[style] if style < len(tables.STYLES) else ()
        return Pen(dots=dots, colour=tables.colour(colour))

    def part(self, record):
        """What's in a shape or a text, which can be part of something else."""
        if record.kind == raw.TEXT:
            return self.text(record)
        record = record.shape
        points = self.checked(record.corners)
        colour, number, style = (record.data[place] for place in (raw.S_COLOUR, raw.S_FILL, raw.S_LINE))
        pen, closed = self.pen(colour, style), bool(record.data[raw.S_CLOSED])
        fill = tables.fill(number, pen.colour)
        if fill and len(points) > 2:
            # It's filled even if the line doesn't go back to where it starts.
            around = None if style == tables.NO_OUTLINE else replace(pen, colour=BLACK)
            return [Area([points], fill, around)]
        return [Line(points, pen, closed)] if len(points) > 1 else []

    def words(self, words, corner, height, angle, pen, font="", italic=False, bold=False, underlined=False):
        """A text, given the bottom left corner of its line."""
        up = tables.UNDER * height
        x, y = corner[0] - math.sin(angle) * up, corner[1] + math.cos(angle) * up
        self.checked([(x, y), (height, angle)])
        sizes = height * tables.CAPITAL, height * tables.LETTER
        looks = {"slant": tables.SLANT if italic else 0, "underlined": underlined, "bold": bold, "pen": pen}
        long = width(words, bold) * height * tables.EM * tables.NARROWER.get(font, 1)
        return Text((x, y), words, font or tables.USUAL_FONT, *sizes, angle, length=long, **looks)

    def text(self, record):
        words = record.words(raw.T_WORDS, raw.MOST_WORDS)
        height = record.real(raw.T_HEIGHT)
        if not words.strip() or not height > 0:
            return []
        looks = (bool(flag) for flag in record.data[raw.T_LOOKS : raw.T_LOOKS + 3])
        font, pen = record.words(raw.T_FONT, raw.MOST_FONT), Pen(colour=tables.colour(record.data[raw.T_COLOUR]))
        corner, angle = record.points(raw.T_PLACE, 1)[0], record.real(raw.T_ANGLE)
        return [self.words(words, corner, height, angle, pen, font, *looks)]

    # Parts of a house.

    def wall(self, record, holes):
        """The pieces of a wall between its doors and windows, each with a line round it."""
        start, across, long, _ = frame_of(record)
        first, last = record.points(raw.W_ENDS, 2)
        far, near = record.points(raw.W_FACE, 2)
        thick = frame_of(record)[3]

        def cut(along):
            x, y = start[0] + along * across[0], start[1] + along * across[1]
            return [(x, y), (x - thick * across[1], y + thick * across[0])]

        ends = [[first, near]]
        reached = 0
        for hole in sorted(holes, key=lambda hole: hole.along):
            left, right = max(0, hole.along), min(long, hole.along + hole.width)
            if left >= right or right <= reached:
                continue
            if left > reached or len(ends) == 1:
                ends += [cut(left), cut(right)]
            else:
                ends[-1] = cut(right)
            reached = right
        ends.append([last, far])
        pen = self.pen(record.data[raw.W_COLOUR], record.data[raw.W_LINE])
        fill = tables.fill(record.data[raw.W_FILL], pen.colour)
        shapes = []
        for (a, b), (c, d) in zip(ends[::2], ends[1::2], strict=True):
            if math.dist(a, c) > CLOSE or math.dist(b, d) > CLOSE:
                edge = self.checked([a, c, d, b])
                shapes.append(Area([edge], fill, pen) if fill else Line(edge, pen, True))
        return shapes

    def stairs(self, record):
        """Steps with an arrow that goes up them."""
        wide, _, long = (record.real(raw.R_WIDTH + 4 * place) for place in range(3))
        (x, y), angle = record.points(raw.R_PLACE, 1)[0], record.real(raw.R_ANGLE)
        self.checked([(x, y), (wide, long), (angle, 0)])
        cos, sin = math.cos(angle), math.sin(angle)
        steps = max(1, record.data[raw.R_STEPS])

        def at(along, up):
            return x + along * long * cos - up * wide * sin, y + along * long * sin + up * wide * cos

        pen = self.pen(record.data[raw.R_COLOUR], record.data[raw.R_LINE])
        tail = 1 - 1 / steps
        lines = [[at(0, 0.5), at(1, 0.5)], [at(tail, 0.7), at(1, 0.5), at(tail, 0.3)]]
        lines += [[at(step / steps, 0), at(step / steps, 1)] for step in range(1, steps)]
        return [Line([at(0, 0), at(1, 0), at(1, 1), at(0, 1)], pen, True), Lines(lines, pen)]

    def spiral(self, record):
        """A circle with a pole in it, lines to the first and last steps, and an arrow that goes up between them."""
        pole, size = (record.real(place) / 2 for place in (raw.C_POLE, raw.C_SIZE))
        start, end = (record.real(raw.C_ANGLES + 4 * place) for place in range(2))
        x, y = record.points(raw.C_PLACE, 1)[0]
        self.checked([(x, y), (pole, size), (start, end)])
        way = -1 if record.data[raw.C_CLOCKWISE] else 1
        turn = (end - start) * way % math.tau or math.tau

        def at(angle, away):
            return x + away * math.cos(angle), y + away * math.sin(angle)

        pen = self.pen(record.data[raw.C_COLOUR], record.data[raw.C_LINE])
        circles = [
            Line([at(number * math.tau / AROUND, away) for number in range(AROUND)], pen, True) for away in (size, pole)
        ]
        # It's in steps that start from the end that's first if you go round anticlockwise.
        step, first = math.tau / AROUND, start if way > 0 else end
        angles = [first + step * count for count in range(math.ceil(turn / step - CLOSE))] + [first + turn]
        tip = at(end, size / 2)
        arrow = [
            (
                tip[0] + size / 5 * (way * math.sin(end) + side * math.cos(end)),
                tip[1] + size / 5 * (side * math.sin(end) - way * math.cos(end)),
            )
            for side in (1, -1)
        ]
        lines = [[at(angle, pole), at(angle, size)] for angle in (start, end)]
        lines.append([at(angle, size / 2) for angle in angles])
        return [*circles, Lines([*lines, [arrow[0], tip, arrow[1]]], pen)]

    # Symbols.

    def symbol(self, record):
        """A copy of a symbol. The file has all its parts again for each, where they are in the drawing."""
        (left, top), right, bottom = self.checked(record.points(raw.BOX, 3))
        x, y = (right[0] - left, right[1] - top), (left - bottom[0], top - bottom[1])
        wide, high = math.hypot(*x), math.hypot(*y)
        shapes = [shape for part in record.parts for shape in self.part(part)]
        if not wide or not high or abs(x[0] * y[0] + x[1] * y[1]) > 1e-4 * wide * high:
            return shapes
        x, y = (x[0] / wide, x[1] / wide), (y[0] / high, y[1] / high)
        # It's exactly square, and not only as near as the numbers in the file are.
        y = (-x[1], x[0]) if x[0] * y[1] > x[1] * y[0] else (x[1], -x[0])
        away = [-(bottom[0] * axis[0] + bottom[1] * axis[1]) for axis in (x, y)]
        shapes = [moved(shape, Place((*away, 0), (x[0], y[0], 0), (x[1], y[1], 0)), 0) for shape in shapes]
        key = record.name, tuple((record.kind, len(part.data), part.data[5:9]) for part in record.parts)
        points = [point for shape in shapes for point in _points(shape)]
        name = record.name
        for number in itertools.count():
            others, symbol = self.symbols.get((key, number), (None, None))
            if symbol is None:
                symbol = drawing.Object(self.first + len(self.symbols), "symbol", name=name, shapes=shapes)
                self.symbols[key, number] = points, symbol
                break
            if all(math.dist(a, b) <= SAME for a, b in zip(points, others, strict=True)):
                break
        return [Reference(name, Place((*bottom, 0), (*x, 0), (*y, 0)), symbol.id)]

    # Measurements.

    def dimension(self, record):
        ends = self.checked(record.points(raw.M_POINTS, 2))
        height = max(0, self.checked([(record.real(raw.M_HEIGHT), 0)])[0][0])
        colour, style, fill, arrow, *looks = record.data[raw.M_COLOUR : raw.M_HEIGHT]
        look, pen = Look(height, fill, arrow, *map(bool, looks)), self.pen(colour, style)
        return [Dimension("aligned", named(("first", "second"), ends), pen=pen, style=look)], self.measure(
            *ends, pen, look
        )

    def measure(self, first, second, pen, look):
        """A line with its length in the middle if there's room, or else after its end."""
        long, height = math.dist(first, second), look.height
        angle = math.atan2(second[1] - first[1], second[0] - first[0]) if long else -math.pi / 2
        angle = math.remainder(angle, math.pi)
        if angle > math.pi / 2 - 1e-4:
            angle -= math.pi  # so that it's read from the right
        cos, sin = math.cos(angle), math.sin(angle)
        if (second[0] - first[0]) * cos + (second[1] - first[1]) * sin < 0:
            first = second
        head = height / 2

        def at(along, up=0):
            return first[0] + along * cos - up * sin, first[1] + along * sin + up * cos

        words = labels.length_text(long)
        space = sum(tables.ROOM.get(letter, tables.DIGIT) + tables.SLANTED * look.italic for letter in words)
        room = (space + tables.SPACE) * height
        outside = long <= 2 * height
        if long >= room + 2 * height:
            lines = [(head, (long - room) / 2), ((long + room) / 2, long - head)]
            corner = (long - width(words, look.bold) * tables.EM * height) / 2
        elif outside:
            lines, corner = [(-height, -head), (long + head, long + height)], long + height + tables.SPACE * height / 2
        else:
            lines, corner = [(head, long - head)], long + tables.SPACE * height / 2
        lines = [[at(a), at(b)] for a, b in lines] + [[at(end, -head), at(end, head)] for end in (0, long)]
        shapes = [Lines(lines, pen)]
        fill = tables.fill(look.fill, pen.colour)
        for end, way in ((0, 1), (long, -1)):
            way = -way if outside else way
            arrow = [at(end + way * head, head / 2), at(end), at(end + way * head, -head / 2)]
            if look.arrow == OPEN_ARROW:
                shapes.append(Lines([arrow, [at(end), at(end + way * head)]], pen))
            elif fill:
                shapes.append(Area([arrow], fill, replace(pen, dots=(), colour=BLACK)))
            else:
                shapes.append(Area([arrow], Fill(tables.colour(15)), replace(pen, dots=())))
        if height:
            ink = Pen(colour=pen.colour)
            looks = look.italic, look.bold, look.underlined
            shapes.append(self.words(words, at(corner, -head), height, angle, ink, "", *looks))
        return shapes


def _points(shape):
    if isinstance(shape, Text):
        return [shape.position]
    return shape.places if isinstance(shape, Line) else shape.boundaries[0]
