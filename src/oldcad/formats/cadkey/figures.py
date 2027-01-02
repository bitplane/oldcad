"""The dimensions, labels and arrows of CADKEY, whose lines, arrows and texts are all finished in the file."""

import math
from dataclasses import dataclass, field

from oldcad.formats.cadkey import document as raw
from oldcad.formats.cadkey import letters, tables
from oldcad.model.shapes import Arc, Area, Dimension, Fill, Line, Text, named

WAYS = {1: "horizontal", 2: "vertical"}
LENGTH = "first", "second", "line", "line end"
NEAR = 1e-9
UPRIGHT = 31  # what the file has for a letter that doesn't lean. One more is one degree more to the left


@dataclass(frozen=True)
class Head:
    """What's on the end of a line."""

    kind: int
    tip: tuple
    angle: float  # of the line that goes away from it
    size: float

    @classmethod
    def read(cls, record, place):
        return cls(record.read(place, "I")[0], record.numbers(place + 4, 2), *record.numbers(place + 20, 2))

    def at(self, along, up):
        cos, sin = math.cos(self.angle), math.sin(self.angle)
        return self.tip[0] + along * cos - up * sin, self.tip[1] + along * sin + up * cos

    def shape(self, pen):
        long, half = self.size, self.size / tables.HALF
        if self.kind == tables.SLASH:
            return Line([self.at(-half, -half), self.at(half, half)], pen)
        if self.kind == tables.DOT:
            return Area([Arc(self.tip, half)], Fill(pen.colour))
        points = [self.tip, self.at(long, half), self.at(long, -half)]
        return Area([points], Fill(pen.colour)) if self.kind == tables.FILLED else Line(points, pen, closed=True)


@dataclass
class Figure:
    """The parts of a dimension."""

    lines: list = field(default_factory=list)  # every one that has a place, with the last six bytes of its record
    arcs: list = field(default_factory=list)
    heads: list = field(default_factory=list)
    points: list = field(default_factory=list)  # what it measures
    circle: tuple = ()
    value: float = 0
    factor: float = 1  # from lengths in the part to the figure
    decimals: int = 0

    def line(self, record, place):
        self.lines.append((record.numbers(place, 4), record.read(place + 32, "6B")))

    def head(self, record, place):
        """An arrow, and the six bytes about how it looks."""
        self.heads.append((Head.read(record, place), record.read(place + 36, "6B")))


def read(record):
    """What's in the record of a dimension, a label, an arrow or a witness line."""
    found = Figure()
    if record.kind in (raw.ARROW, raw.WITNESS):
        found.line(record, 64)
        found.head(record, 102)
        return found
    place = record.words[1]
    if record.kind == raw.LABEL:
        for start in (4, 42):
            found.line(record, place + start)
        found.head(record, place + 80)
        return found
    found.decimals = record.word(place + 10)
    place += raw.AFTER
    if record.kind == raw.LENGTH:
        _, sides, lines = record.read(place, "3H")
        found.points = record.points(place + 8, 2)
        place += 56
        for _ in range(sides):
            found.line(record, place)
            place += raw.SIDE
        found.value = record.numbers(len(record.body) - 18, 1)[0]
    elif record.kind == raw.ANGLE:
        found.points = record.points(place + 10, 4)
        found.circle = record.numbers(place + 130, 3)
        first = place + 154 + raw.LEFTOVERS * (record.read(place + 8, "H")[0] > 0)
        for start in (first, first + 88):
            found.arcs.append((record.numbers(start, 5), record.read(start + 40, "6B")))
            found.head(record, start + 46)
        found.value = record.numbers(len(record.body) - 8, 1)[0]
        return found
    else:
        lines = record.read(place + 6, "I")[0]
        found.circle = record.numbers(place + 10, 6)
        place += 58
        found.value = record.numbers(len(record.body) - 8, 1)[0]
    for _ in range(lines):
        found.line(record, place)
        found.head(record, place + 38)
        place += raw.STROKE
    found.factor = record.numbers(place + 25, 1)[0] or 1
    return found


def shapes(record, colours, depth):
    """What a dimension is, and what the program draws for it. What isn't one only has its lines and its text."""
    figure = read(record)
    drawn = []

    def flat(x, y):
        return (x, y, depth) if depth else (x, y)

    def pen(look):
        style, width, _, colour, shown, _ = look
        return tables.look(colour, style, width, colours) if shown else None

    for (x, y, a, b), look in figure.lines:
        if pen(look) and math.dist((x, y), (a, b)) > NEAR:
            drawn.append(Line([flat(x, y), flat(a, b)], pen(look)))
    for (x, y, radius, start, sweep), look in figure.arcs:
        if pen(look) and radius > 0 and sweep:
            drawn.append(Arc(flat(x, y), radius, start, start + sweep, pen(look)))
    for head, look in figure.heads:
        if pen(look) and head.size:
            # Its dashes are for its line, and only that has a depth of its own.
            drawn.append(_raised(head.shape(tables.look(look[3], tables.SOLID, 1, colours)), depth))
    if record.kind in (raw.ARROW, raw.WITNESS):
        return drawn, None
    words = text(record, colours)
    drawn += letters.drawn(words) or [words]
    if record.kind == raw.LABEL:
        return drawn, None
    return [_meaning(record, figure, words, colours, flat)], drawn


def _raised(shape, depth):
    if depth and isinstance(shape, Line):
        shape.points = named(tuple(shape.points), [(*point, depth) for point in shape.places])
    elif depth and isinstance(shape.boundaries[0], Arc):
        shape.boundaries[0].centre = *shape.boundaries[0].centre, depth
    elif depth:
        shape.boundaries = [[(*point, depth) for point in shape.boundaries[0]]]
    return shape


def text(record, colours):
    """The text of a note, or of anything that begins like one."""
    x, y, depth, height, across, angle, more = record.numbers(64, 7)
    font = letters.FONTS[min(record.style, 1)] if record.kind == raw.NOTE else letters.BOX
    said = letters.said(record.words[0]).removesuffix("\n")
    pen = tables.look(record.colour, tables.SOLID, record.width, colours)
    height, lean = abs(height), record.body[130] - UPRIGHT
    width = abs(height * across)
    right, up, tall = leaning(math.radians(lean), width, height)
    cos, sin = math.cos(angle), math.sin(angle)
    place = x + right * cos - up * sin, y + right * sin + up * cos
    return Text(
        (*place, depth) if depth else place,
        said,
        font,
        tall,
        width,
        angle,
        math.radians(-lean),
        line_spacing=(1 + more) * height / tall if tall else 1,
        proportional=False,
        bold=font == letters.BOLD and record.body[124] > 0,
        underlined=bool(record.body[125]),
        pen=pen,
    )


def leaning(angle, width, height):
    """How far a text that leans to the left by an angle is moved to the right and up, and how high it is.

    The program turns the strokes of each letter round its middle, and moves it. That was measured on the screen.
    """
    sin, tall = abs(math.sin(angle)), height * math.cos(angle)
    moved = sin * (3.1 * width - height / 2 if angle > 0 else height / 2 - 0.757 * width)
    return moved, (tall - height) / 2, tall


def _meaning(record, figure, words, colours, flat):
    look = tables.look(record.colour, tables.SOLID, record.width, colours)
    said = words.text
    if record.kind == raw.ANGLE:
        centre, (radius, start, sweep) = figure.points[3][:2], figure.circle
        usual = f"{figure.value:.{min(figure.decimals, 15)}f}°"
        corner = figure.arcs[0][0][:2] if figure.arcs else centre
        ends = [
            (corner[0] + radius * math.cos(turn), corner[1] + radius * math.sin(turn))
            for turn in (start + sweep, start)
        ]
        middle = corner[0] + radius * math.cos(start + sweep / 2), corner[1] + radius * math.sin(start + sweep / 2)
        points = [flat(*point) for point in (corner, *ends, middle)]
        found = Dimension("angle", named(("corner", "first", "second", "line"), points), radius, pen=look)
    else:
        usual = f"{figure.value:.{min(figure.decimals, 15)}f}"
        if record.kind == raw.LENGTH:
            first, second = (flat(*point[:2]) for point in figure.points)
            angle = record.numbers(len(record.body) - 10, 1)[0]
            line = next((flat(*ends[:2]) for ends, look in figure.lines[-2:]), second)
            long = figure.value / figure.factor
            end = flat(line[0] + long * math.cos(angle), line[1] + long * math.sin(angle))
            kind = WAYS.get(record.word(4), "aligned")
            found = Dimension(kind, named(LENGTH, [first, second, line, end]), pen=look)
        else:
            x, y, _, radius, *_ = figure.circle
            tip = next((head.tip for head, look in figure.heads if look[4]), None)
            kind = "radius" if record.kind == raw.RADIUS else "diameter"
            points, roles = [flat(x, y)], ("centre", "towards")
            points.append(flat(*(tip or (x + radius, y))))
            found = Dimension(kind, named(roles, points), radius, pen=look)
    found.text = "" if said == usual and figure.factor == 1 else said
    return found
