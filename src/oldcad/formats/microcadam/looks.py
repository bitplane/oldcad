"""How Micro CADAM draws its lines, line ends and notes.

The lengths are from its own pictures and DXF files, in inches at the usual window size.
"""

import math

from oldcad.model.shapes import Text

COLOURS = 64  # numbers, though it only lets you choose the first few
# What the numbers from 1 are, unless a drawing says something else. The last one is behind the drawing.
CHOICES = 0x12, 0x1B, 0x24, 0x36, 0x25, 0x1A, 0x3C, 0x34, 0x19, 0x09, 0x28, 0x3F, 0x1A, 0x3F, 0, 0


def palette(choices=CHOICES):
    """The red, green and blue of each colour, from numbers for the 64 colours of an EGA screen."""

    def light(number, at):
        """The low three bits are for two thirds of the light in blue, green and red, and the next are for the rest."""
        return 170 * (number >> at & 1) + 85 * (number >> at + 3 & 1)

    chosen = [(light(number, 2), light(number, 1), light(number, 0)) for number in choices[: len(CHOICES)]]
    return ((255, 255, 255), *chosen, *[(0, 0, 0)] * (COLOURS - 1 - len(chosen)))


PALETTE = palette()
PAPER = len(CHOICES)  # the number of the colour that's behind everything

MEDIUM, LIGHT, HEAVY, DASHED, HEAVY_DASHED, CENTRE, PHANTOM, NO_CONTACT, BREAK = range(9)
WEIGHTS = {HEAVY: 2, HEAVY_DASHED: 2}  # though its screen shows them all the same
STEP = 0.15
DASHES = {
    DASHED: (STEP, STEP),
    HEAVY_DASHED: (STEP, STEP),
    CENTRE: (1, STEP, STEP, STEP),
    PHANTOM: (1.2, STEP, STEP, STEP, STEP, STEP),
}
SHORT = 1 / 15  # how much each end of a line loses if it isn't in contact
# The shape of a break line's zigzag, along the line and across it.
ZIGZAG = (0, 0), (0.0231, 0.0692), (0.0692, -0.0692), (0.0923, 0)

# What's at the end of a line that goes to the right and stops at (0, 0): how much longer the line is, and
# some strokes. A stroke that's only one number is the radius of a circle.
ARROW = [(-0.125, 0.040225), (0, 0), (-0.125, -0.040225)]
OPEN = [(-0.088035, 0.088035), (0, 0), (-0.088035, -0.088035)]
WIDE = [(-0.062249, 0.107819), (0, 0), (-0.062249, -0.107819)]
GAP = 5
ENDS = {
    1: ("arrow", 0, [ARROW]),
    2: ("", 0.25, [[(-x, y) for x, y in ARROW]]),
    3: ("bullet", 0, [0.05]),
    4: ("", 0.1, []),
    GAP: ("", -0.1, []),
    6: ("", 0.1, []),
    9: ("arrow", 0, [OPEN]),
    10: ("", 0.25, [[(-x, y) for x, y in OPEN]]),
    11: ("arrow", 0, [WIDE]),
    12: ("", 0.25, [[(-x, y) for x, y in WIDE]]),
    13: ("", 0.1, [[(-0.088035, -0.088035), (0.088035, 0.088035)]]),
    14: ("bullet", 0.1, [0.05]),
}

END_SIZES = {1: 0.125, 3: 0.1, 9: 0.088035, 11: 0.062249, 14: 0.1}

# Letters that aren't what they are in its character set, which is the PC's.
LETTERS = {"!": "°", "{": "Ø", "\x7f": "Δ"}
NEW_LINE, TOLERANCE, TOLERANCE_END, MEASURED = "$", "[", "]", "\x01"
ANY_NUMBER = b"\xff"  # on both sides of what was measured, in the file
CENTRED, RIGHT, FILLED = 1, 2, 3  # how the lines of a note are set


def dashes(length, style):
    """Where the strokes of a line start and end, if it's this many inches long. It has a whole number of them."""
    if not 0 < length < 1e6:
        return [(0, length)]
    steps = int(length / STEP + 1e-6)
    if style in (DASHED, HEAVY_DASHED):
        step = length / max(3, int(length / (2 * STEP) + 1e-6)) / 2
        count = round(length / step / 2)
        return [(max(0, (2 * n - 0.5) * step), min(length, (2 * n + 0.5) * step)) for n in range(count + 1)]
    if style in (CENTRE, PHANTOM):
        shorts = 1 if style == CENTRE else 2
        most, enough = (3, 20) if style == CENTRE else (2, 25)
        times = most if steps > enough else 1
        between = 2 * shorts + 1  # steps from one long dash to the next
        if steps < 2 * shorts + 1 + (style == CENTRE):
            step = length / (between + 4)
            long = 2 * step
        else:
            step = length / steps
            long = (steps - times * between) / (times + 1) * step
        found, at = [], 0
        for _ in range(times):
            found.append((at, at + long))
            at += long + step
            for _ in range(shorts):
                found.append((at, at + step))
                at += 2 * step
        found.append((at, length))
        return [(start, end) for start, end in found if end > start]
    if style == NO_CONTACT:
        return [(SHORT, length - SHORT)] if length > 2 * SHORT else []
    return [(0, length)]


def zigzags(length):
    """A break line of this many inches, as points along it and across it."""
    steps = int(length / STEP + 1e-6)
    count = 1 if steps <= 10 else 3 if steps <= 21 else 5
    wide = ZIGZAG[-1][0]
    straight = (length - count * wide) / (count + 1)
    if straight < 0:
        return [(0, 0), (length, 0)]
    points = [(0, 0)]
    for number in range(count):
        start = straight + number * (straight + wide)
        points += [(start + along, across) for along, across in ZIGZAG]
    return [*points, (length, 0)]


def readable(letters):
    """What a note's bytes are as text, with its signs for new lines and so on left in."""
    return "".join(LETTERS.get(letter, letter) for letter in letters.split(b"\0")[0].decode("cp437"))


class Note:
    """A note's own numbers, and where its letters go."""

    def __init__(self, element):
        head = element.words(0, 18)
        self.height, _, self.x, self.y, self.width = element.reals(0, 5)
        self.gap, self.spacing = element.reals(6, 2)
        self.angle, slant = (math.radians((head[at] ^ 0x8000) / 10 - 0x8000 / 10) for at in (2, 10))
        self.slant = slant
        self.pitch = self.height + self.spacing  # from one line to the next
        self.how = head[3]
        # There's a letter that isn't shown on both sides of what was measured in a dimension, and it takes up a place.
        self.letters = readable(element.data[36:].rstrip(b" \0").replace(ANY_NUMBER, MEASURED.encode()))

    def long(self, count):
        return count * (self.width + self.gap) - self.gap if count > 0 else 0

    def texts(self, pen):
        """What it says as shapes: one, unless there's a tolerance or its lines are filled out."""
        main, sign, more = self.letters.partition(TOLERANCE)
        lines = [line.rstrip() for line in main.split(NEW_LINE)]
        small = [line.rstrip() for line in more.partition(TOLERANCE_END)[0].split(NEW_LINE)] if sign else []
        size = self.long(max(map(len, lines)))
        whole = size
        if sign:
            whole += self.long(max(map(len, small))) / 2 + self.gap
        across = self.how >> 4 & 15
        left = {
            0: -self.height / 4,
            1: self.width / 2,
            2: whole / 2,
            3: whole - self.width / 2,
        }.get(across, whole + self.height / 4)
        down = (len(lines) - 1) * self.pitch
        # How far the bottom of the first line is above the place.
        up = {
            1: down - self.height / 2,
            2: (down - self.height) / 2,
            3: -self.height / 2,
            4: -1.25 * self.height,
        }.get(self.how & 15, down + self.height / 4)
        set_as = self.how >> 8 & 7
        found = []
        if set_as == FILLED and len(lines) > 1:
            for number, line in enumerate(lines):
                gap = self.gap
                if len(line) > 1:
                    gap = (size - len(line) * self.width) / (len(line) - 1)
                found.append(self.text(line, -left, up - number * self.pitch, pen, gap=gap))
        else:
            align, along = {CENTRED: ("centre", size / 2), RIGHT: ("right", size)}.get(set_as, ("left", 0))
            found.append(self.text("\n".join(lines), along - left, up, pen, align))
        for number, line in enumerate(small):
            # All of this is at half the size, and halfway up the other letters.
            above = self.height / 4 + (len(small) - 1) * self.pitch / 4 - number * self.pitch / 2
            place = size + self.gap - left, up + above
            found.append(self.text(line, *place, pen, size=0.5))
        return [text for text in found if text.text.strip()]

    def text(self, letters, along, up, pen, align="left", gap=None, size=1):
        gap = self.gap if gap is None else gap
        if "\n" not in letters and align == "left":
            along += (len(letters) - len(letters.lstrip(MEASURED))) * (self.width + gap) * size
            letters = letters.strip(MEASURED)
        cos, sin = math.cos(self.angle), math.sin(self.angle)
        place = self.x + along * cos - up * sin, self.y + along * sin + up * cos
        height, width = self.height * size, self.width * size
        most = max(map(len, letters.split("\n")))
        return Text(
            place,
            letters.replace(MEASURED, " "),
            "MICRO CADAM",
            height,
            width,
            self.angle,
            self.slant,
            align,
            letter_spacing=gap * size / width if width else 0,
            line_spacing=self.pitch / self.height if self.height else 1,
            proportional=False,
            pen=pen,
            length=max(0, most * (width + gap * size) - gap * size),
        )
