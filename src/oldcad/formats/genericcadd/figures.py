"""How Generic CADD draws its dimensions. Only their points and settings are in the file."""

import itertools
import math
from dataclasses import dataclass, replace

from oldcad.formats.genericcadd import document as raw
from oldcad.formats.genericcadd import letters, tables
from oldcad.model.shapes import Arc, Area, Fill, Line, Pen, Text
from oldcad.shared import extent, lettering

HOLLOW, FILLED, OPEN, NOTCHED, SLASH, CIRCLE = range(6)  # kinds of arrow
TURNED, ALIGNED, LEVEL, UPRIGHT = range(4)  # which way a length goes
LIMITS, APART, TOGETHER = 1, 2, 3  # how tolerances are written
NOTCH = 2 / 3  # of its length that the back of a notched arrow is from the tip
ROWS_APART = 1.25  # heights between two texts above each other
OUTSIDE, OUTSIDE_ARC = 2, 3  # arrows that a line from outside is long
MOST_DECIMALS = 6
ODD_DECIMALS = {8: 1}  # with more than that, it writes 2 or this many
MINUTES = tables.INCH  # the unit of an angle that's written in degrees, minutes and seconds
DEGREES = "°"
FIRST_WORDS = 17  # the row that the words are in
LETTERS_OF_ROW = 8


@dataclass(frozen=True)
class Style:
    """The settings of a dimension. Its lengths are in the unit of the drawing, and its angles are as in the file."""

    kind: int
    direction: int = ALIGNED
    angle: float = 0  # of the dimension line, or to the text of a radius or an angle
    far: float = 0  # from what's measured to the line, or past the circle
    fixed: float = 0  # the angle that a turned one has
    shift: tuple = (0, 0)  # of the text
    offset: float = 0  # from what's measured to where the lines from there start
    height: float = 1  # of the letters
    barb: float = math.pi / 6  # how far the sides of an arrow are turned
    arrow: float = 1  # how long those are
    past: float = 0.5  # how far the lines from what's measured go past the other, and how long they are before that
    before: float = 0.5
    less: float = 0  # the tolerances
    more: float = 0
    above: float = 0.25  # how far the text is over the line
    gap: float = 0.5  # and from the ends of it
    spacing: float = 0.2  # of the letters, in heights
    fractions: bool = False
    stretched: bool = False  # the lines start at what's measured
    in_line: bool = False
    outside: bool = False  # the arrows are
    bare: bool = False  # it has no sign for the unit
    arrows: tuple = (True, True)
    extensions: tuple = (True, True)
    has_line: bool = True
    has_text: bool = True
    arrow_kind: int = OPEN
    tolerance: int = 0
    unit: int = tables.INCH
    decimals: int = 3  # or what the smallest part of an inch is divided by
    other_side: bool = False
    words: str | None = None  # to use in place of the measurement
    monospaced: bool = False


def style_of(record, size):
    """The settings in a record. `size` is how long its unit is in the drawing's."""
    rows, pairs = record.rows, record.points(13)
    long = [(a * size, b * size) for a, b in pairs]
    flags, shown, choices, mono = rows[13], rows[14], rows[15], rows[16]
    words = None
    if choices[9]:
        typed = b"".join(row[2:] for row in rows[FIRST_WORDS:])[: choices[7]]
        words = typed.split(b"\r")[0].decode("cp437")
    return Style(
        record.kind,
        shown[8],
        pairs[6][0],
        long[6][1],
        pairs[11][1],
        long[3],
        *long[7],
        pairs[8][0],
        long[8][1],
        *long[9],
        *(pairs[10] if record.kind == raw.ANGLE else long[10]),
        long[11][0],
        long[12][0],
        pairs[12][1],
        bool(flags[2]),
        bool(flags[4]),
        bool(flags[5]),
        bool(flags[7]),
        bool(flags[9]),
        (bool(shown[2]), bool(shown[3])),
        (bool(shown[4]), bool(shown[5])),
        bool(shown[6]),
        bool(shown[7]),
        shown[9],
        choices[2],
        choices[3],
        choices[5],
        bool(choices[8]),
        words,
        mono[2:3] == b"M",
    )


def packed(points, style, size):
    """The rows of a dimension, which are the other way round from `style_of`."""
    words, rows = b"", []
    if style.words is not None:
        words = (style.words + "\r").encode("cp437", "replace")
    tolerances = (style.less, style.more)
    if style.kind != raw.ANGLE:
        tolerances = [value / size for value in tolerances]
    places = [(x / size, y / size) for x, y in points]
    places += [(0, 0)] * (3 - len(places))
    edges = [(x / size, y / size) for x, y in _box(points, style)]
    numbers = [
        *places,
        (style.shift[0] / size, style.shift[1] / size),
        *edges,
        (style.angle, style.far / size),
        (style.offset / size, style.height / size),
        (style.barb, style.arrow / size),
        (style.past / size, style.before / size),
        tolerances,
        (style.above / size, style.fixed),
        (style.gap / size, style.spacing),
    ]
    rows = [raw.row(number, *pair) for number, pair in enumerate(numbers, 1)]
    flags = [style.fractions, 0, style.stretched, style.in_line, 0, style.outside, 0, style.bare]
    shown = [*style.arrows, *style.extensions, style.has_line, style.has_text, style.direction, style.arrow_kind]
    choices = [style.tolerance, style.unit, 0, style.decimals, 3, len(words), style.other_side, style.words is not None]
    for number, values in enumerate((flags, shown, choices), 14):
        rows.append(bytes([number, 0, *map(int, values)]))
    rows.append(bytes([17, 0]) + (b"M" if style.monospaced else b"P") + bytes(7))
    for start in range(0, len(words), LETTERS_OF_ROW):
        part = words[start : start + LETTERS_OF_ROW].ljust(LETTERS_OF_ROW, b"\0")
        rows.append(raw.row(len(rows) + 1)[:2] + part)
    return rows


def _box(points, style):
    """The corners of a box round all of it, which the program uses to pick it."""
    found = [point for shape in picture(points, style, Pen(), 1) for point in extent.points_of(shape)]
    xs, ys = zip(*(point[:2] for point in found or points), strict=True)
    return (min(xs), min(ys)), (max(xs), max(ys))


def written(value, style):
    """A length in inches, or an angle in degrees, as the program writes it."""
    places = style.decimals if style.decimals <= MOST_DECIMALS else ODD_DECIMALS.get(style.decimals, 2)
    if style.kind == raw.ANGLE and style.unit == MINUTES:
        seconds = round(value * 3600)
        return f"{seconds // 3600}:{seconds // 60 % 60}:{seconds % 60}"
    if style.kind == raw.ANGLE:
        return f"{value:.{places}f}" + ("" if style.bare else DEGREES)
    unit = style.unit if style.unit in tables.NAMES else tables.INCH
    sign = "" if style.bare else tables.SIGNS[unit]
    value *= tables.per_inch(unit)
    feet = ""
    if unit == tables.BOTH:
        parts = 12 * style.decimals if style.fractions and style.decimals else 12 * 10**places
        whole, left = divmod(round(value / 12 * parts), parts)
        feet, value = f"{whole}' ", left / parts * 12
    if not style.fractions or unit not in (tables.INCH, tables.BOTH):
        return f"{feet}{value:.{places}f}{sign}"
    below = max(style.decimals, 1)
    whole, above = divmod(round(value * below), below)
    shared = math.gcd(above, below)
    part = f" {above // shared}/{below // shared}" if above else ""
    return f"{feet}{whole}{part}{sign}"


def length_of(text, style):
    """How long a text is, in heights of its letters."""
    if style.monospaced:
        return len(text)
    ends = [letters.ENDS.get(letter, letters.ENDS["?"]) for letter in text]
    return sum(right - left for left, right in ends) / letters.SIZE + style.spacing * max(len(text) - 1, 0)


def says(points, style, inches):
    """Each text of a dimension. `inches` is how many there are in the unit of the drawing."""
    if not style.has_text:
        return []
    if style.words is not None:
        return [style.words] if style.words else []
    value = measured(points, style)
    if style.kind == raw.ANGLE:
        value, size = math.degrees(value), 1
    else:
        size = inches
    less, more = style.less * size, style.more * size
    value *= size
    if style.tolerance == LIMITS:
        return [written(value + more, style), written(value - less, style)]
    whole = written(value, style)
    if style.tolerance == APART:
        return [whole, "+" + written(more, style), "-" + written(less, style)]
    if style.tolerance == TOGETHER:
        return [whole, "±" + written(less, style)]
    return [whole] if not style.tolerance else []


def way(points, style):
    """The angle that a length goes at, from the first point to the second."""
    (ax, ay), (bx, by) = points[:2]
    if style.direction == ALIGNED:
        return math.atan2(by - ay, bx - ax)
    angle = {LEVEL: 0, UPRIGHT: math.pi / 2}.get(style.direction, style.fixed)
    back = (bx - ax) * math.cos(angle) + (by - ay) * math.sin(angle) < 0
    return angle + math.pi * back


def level_of(angle):
    """The angle of a text along a line, which is never turned back."""
    level = angle % math.pi
    return 0 if math.pi - level < 1e-6 else level


def line_of(points, style):
    """The ends of the line of a length, and which way is up from what's measured to that."""
    angle = way(points, style)
    turn = -1 if style.other_side else 1
    up = -math.sin(angle) * turn, math.cos(angle) * turn
    heights = [x * up[0] + y * up[1] for x, y in points[:2]]
    top = max(heights) + style.far
    return [_moved(point, up, top - high) for point, high in zip(points, heights, strict=False)], up


def arc_of(points, style):
    """Where the arc of an angle starts and ends. It goes past the place that the file says."""
    first, second, corner = points[:3]
    start, end = _angle(corner, first), _angle(corner, second)
    if (style.angle - start) % math.tau > (end - start) % math.tau:
        start, end = end, start
    return start, start + (end - start) % math.tau


def measured(points, style):
    """What it measures, which is in radians for an angle."""
    if style.kind == raw.LINEAR:
        return math.dist(*line_of(points, style)[0])
    if style.kind == raw.ANGLE:
        start, end = arc_of(points, style)
        return end - start
    return math.dist(*points[:2]) * (2 if style.kind == raw.DIAMETER else 1)


def picture(points, style, pen, inches):
    """All the lines and texts of a dimension."""
    return _Figure(points, style, replace(pen, dots=(), dashes=()), inches).run()


class _Figure:
    def __init__(self, points, style, pen, inches):
        self.points, self.style, self.pen = points, style, pen
        self.texts = says(points, style, inches)
        self.found = []

    def run(self):
        {raw.LINEAR: self.linear, raw.ANGLE: self.angle}.get(self.style.kind, self.across)()
        return self.found

    def line(self, *points):
        if math.dist(points[0], points[1]):
            self.found.append(Line(list(points), self.pen))

    def length(self):
        """How long all of the text is, and how high."""
        height, sizes = self.style.height, [length_of(text, self.style) for text in self.texts]
        if not sizes:
            return 0
        if self.style.words is None and self.style.tolerance == LIMITS:
            return max(sizes) * height
        rest = max(sizes[1:], default=None)
        return (sizes[0] + (0 if rest is None else rest + self.style.spacing)) * height

    def write(self, middle, angle):
        """Put the text with its middle at a place. Tolerances are above each other."""
        style, height = self.style, self.style.height
        if not self.texts:
            return
        along, up = (math.cos(angle), math.sin(angle)), (-math.sin(angle), math.cos(angle))
        start = _moved(_moved(middle, along, -self.length() / 2), up, -height / 2)
        apart = ROWS_APART * height / 2
        places = {1: [(0, 0)], 2: [(0, apart), (0, -apart)]}.get(len(self.texts))
        after = (length_of(self.texts[0], style) + style.spacing) * height
        if len(self.texts) == 3:
            places = [(0, 0), (after, apart), (after, -apart)]
        elif style.tolerance == TOGETHER and len(self.texts) == 2:
            places = [(0, 0), (after, 0)]
        for text, (right, high) in zip(self.texts, places, strict=True):
            place = _moved(_moved(start, along, right), up, high)
            self.found.append(text_at(place, text, height, angle, style, self.pen))

    def up(self):
        """How far the middle of a text is from the line that it's on."""
        return self.style.above + self.style.height / 2 + self.rows() / 2 * self.style.height

    def rows(self):
        """How much higher two texts above each other are than one, in heights."""
        return ROWS_APART * (len(self.texts) > 1 and self.style.tolerance in (LIMITS, APART))

    def linear(self):
        style = self.style
        (a, b), up = line_of(self.points, style)
        angle = way(self.points, style)
        level = level_of(angle)
        middle = (a[0] + b[0]) / 2 + style.shift[0], (a[1] + b[1]) / 2 + style.shift[1]
        if not style.in_line:
            middle = _moved(middle, (-math.sin(level), math.cos(level)), self.up())
        self.write(middle, level)
        along = math.cos(angle), math.sin(angle)
        if style.outside:
            out = OUTSIDE * style.arrow
            pieces = [(a, _moved(a, along, -out)), (b, _moved(b, along, out))]
        else:
            pieces = [(a, b)]
            left = (math.dist(a, b) - self.length()) / 2 - style.gap
            shift = style.shift[0] * along[0] + style.shift[1] * along[1]
            off = abs(style.shift[1] * along[0] - style.shift[0] * along[1])
            if style.in_line and self.texts and abs(shift) < left and off < style.height / 2 + style.gap:
                pieces = [(a, _moved(a, along, left + shift)), (_moved(b, along, shift - left), b)]
        for piece in pieces if style.has_line else ():
            self.line(*piece)
        for shown, point, tip in zip(style.extensions, self.points, (a, b), strict=False):
            start = _moved(point, up, style.offset) if style.stretched else _moved(tip, up, -style.before)
            if shown:
                self.line(start, _moved(tip, up, style.past))
        turn = math.pi * style.outside
        for shown, tip, back in zip(style.arrows, (a, b), (angle, angle + math.pi), strict=True):
            if shown:
                self.found += arrow(tip, back + turn, style.arrow_kind, style.arrow, style.barb, self.pen)

    def angle(self):
        style, corner = self.style, self.points[2]
        start, end = arc_of(self.points, style)
        radius = abs(style.far)
        half = (start + end) / 2
        middle = _moved(_at(corner, radius, half), style.shift, 1)
        self.write(middle, 0)
        tips = [_at(corner, radius, angle) for angle in (start, end)]
        if style.has_line and radius:
            if style.outside:
                out = OUTSIDE_ARC * style.arrow / radius
                pieces = [(start - out, start), (end, end + out)]
            else:
                pieces = self.beside_text(corner, radius, start, end, middle)
            self.found += [Arc(corner, radius, *piece, self.pen) for piece in pieces]
        for shown, point, tip, angle in zip(style.extensions, self.ends(), tips, (start, end), strict=True):
            along = math.cos(angle), math.sin(angle)
            low = _moved(point, along, style.offset) if style.stretched else _moved(tip, along, -style.before)
            if shown:
                self.line(low, _moved(tip, along, style.past))
        turn = math.pi * style.outside
        for shown, tip, back in zip(style.arrows, tips, (start + math.pi / 2, end - math.pi / 2), strict=True):
            if shown:
                self.found += arrow(tip, back + turn, style.arrow_kind, style.arrow, style.barb, self.pen)

    def ends(self):
        """What's measured, with the point first that the arc starts from."""
        first, second, corner = self.points[:3]
        start, _ = arc_of(self.points, self.style)
        turned = abs(math.remainder(_angle(corner, first) - start, math.tau)) > 1e-6
        return (second, first) if turned else (first, second)

    def beside_text(self, corner, radius, start, end, middle):
        """The parts of an arc that aren't behind the text, which is level."""
        if not self.texts:
            return [(start, end)]
        style = self.style
        wide, high = self.length() / 2 + style.gap, style.height * (1 + self.rows()) / 2 + style.gap
        x, y = middle[0] - corner[0], middle[1] - corner[1]
        crossings = []
        for value, cross in ((x - wide, False), (x + wide, False), (y - high, True), (y + high, True)):
            if abs(value) < radius:
                turn = math.asin(value / radius) if cross else math.acos(value / radius)
                crossings += [turn, math.pi - turn if cross else -turn]
        places = sorted(start + (turn - start) % math.tau for turn in crossings)
        places = [start, *(place for place in places if place < end), end]
        found = []
        for low, high_end in itertools.pairwise(places):
            px, py = _at((0, 0), radius, (low + high_end) / 2)
            if abs(px - x) < wide and abs(py - y) < high or high_end - low < 1e-9:
                continue
            if found and found[-1][1] == low:
                found[-1] = found[-1][0], high_end
            else:
                found.append((low, high_end))
        return found or [(start, end)]  # as it doesn't leave any of it out if there's no room

    def across(self):
        """A radius or a diameter, whose text goes along it. Inside, it's in the middle of its line."""
        style = self.style
        centre, radius = self.points[0], math.dist(*self.points[:2])
        angle, reach = style.angle, radius + style.far
        along, whole = (math.cos(angle), math.sin(angle)), style.kind == raw.DIAMETER
        inside = style.far < 0
        half = self.length() / 2
        middle = reach + style.gap + half if not inside else 0 if whole else radius / 2
        self.write(_moved(_moved(centre, along, middle), style.shift, 1), angle - math.pi * (angle >= math.pi))
        edge, back = _moved(centre, along, radius), _moved(centre, along, -radius)
        start, end = -radius if whole else 0, radius if inside else reach
        pieces = [(start, end)]
        if self.texts:
            x, y = style.shift
            middle += x * along[0] + y * along[1]
            low, high = middle - half - style.gap, middle + half + style.gap
            if start < low and high < end and abs(y * along[0] - x * along[1]) < style.height / 2 + style.gap:
                pieces = [(start, low), (high, end)]
        for piece in pieces if style.has_line else ():
            self.line(*(_moved(centre, along, place) for place in piece))
        tips = [(edge, angle + math.pi), (back, angle)] if whole else [(edge, angle + math.pi * inside)]
        for shown, (tip, turn) in zip(style.arrows, tips, strict=False):
            if shown:
                self.found += arrow(tip, turn, style.arrow_kind, style.arrow, style.barb, self.pen)


def text_at(place, text, height, angle, style, pen):
    """One text in the font for dimensions, from its left end."""
    font = letters.MONOSPACED if style.monospaced else letters.ENGINEER
    made = Text(
        place,
        text,
        font,
        height,
        height * lettering.KNOWN[font].width / letters.SIZE,
        angle,
        proportional=not style.monospaced,
        pen=replace(pen, weight=1),
    )
    if not style.monospaced:
        made.length = length_of(text, style) * height
        if abs(style.spacing - letters.GAP / letters.SIZE) > 1e-6:
            made.letter_spacing = (style.spacing - letters.GAP / letters.SIZE) * height / made.width
    return made


def arrow(tip, angle, kind, size, barb, pen):
    """What's at the end of a line, whose angle goes from the tip to its tail."""
    if kind == CIRCLE:
        return [Arc(tip, size / 2, pen=pen)] if size else []
    if kind == SLASH:
        ends = [_at(tip, way * size / 2, angle + barb) for way in (1, -1)]
        return [Line(ends, pen)]
    if kind == NOTCHED:
        half = size * math.tan(barb)
        along, over = (math.cos(angle), math.sin(angle)), (-math.sin(angle), math.cos(angle))
        sides = [_moved(_moved(tip, along, size), over, way * half) for way in (1, -1)]
        return [Area([[tip, sides[0], _moved(tip, along, size * NOTCH), sides[1]]], Fill(pen.colour), pen)]
    sides = [_at(tip, size, angle + turn) for turn in (barb, -barb)]
    if kind == OPEN:
        return [Line([sides[0], tip, sides[1]], pen)]
    if kind == FILLED:
        return [Area([[tip, *sides]], Fill(pen.colour), pen)]
    return [Line([tip, *sides], pen, closed=True)]


def _moved(point, way, far):
    return point[0] + way[0] * far, point[1] + way[1] * far


def _at(centre, radius, angle):
    return centre[0] + radius * math.cos(angle), centre[1] + radius * math.sin(angle)


def _angle(start, end):
    return math.atan2(end[1] - start[1], end[0] - start[0])


@dataclass(frozen=True)
class Pointer:
    """The settings of a line from a note to what it's about."""

    shoulder: float  # how long the level part is
    gap: float  # from that to the text
    barb: float
    height: float
    arrow: float
    spacing: float
    arrow_kind: int
    right: bool  # the text is on that side
    monospaced: bool
    words: str

    @property
    def style(self):
        return Style(raw.LEADER, height=self.height, spacing=self.spacing, monospaced=self.monospaced)


def pointer_of(one, size):
    """A note's settings, from its record."""
    (shoulder, gap), (barb, height), (long, spacing) = (one.numbers(row) for row in (4, 5, 6))
    choices = one.rows[7]
    words = b"".join(row[2:] for row in one.rows[8:])[: choices[4]].decode("cp437").replace("\r", "")
    sizes = shoulder * size, gap * size, barb, height * size, long * size, spacing
    return Pointer(*sizes, choices[2], bool(choices[3]), choices[5:6] == b"M", words)


def note(points, pointer, pen):
    """The line, the arrow and the text of a note."""
    tip, elbow = points[:2]
    pen, side = replace(pen, dots=(), dashes=()), 1 if pointer.right else -1
    end = elbow[0] + side * pointer.shoulder, elbow[1]
    found = [Line([tip, elbow, end], pen)]
    found += arrow(tip, _angle(tip, elbow), pointer.arrow_kind, pointer.arrow, pointer.barb, pen)
    if pointer.words.strip():
        long = length_of(pointer.words, pointer.style) * pointer.height
        left = end[0] + side * pointer.gap - (0 if pointer.right else long)
        place = left, elbow[1] - pointer.height / 2
        found.append(text_at(place, pointer.words, pointer.height, 0, pointer.style, pen))
    return found
