"""What the numbers in MacDraft's files stand for."""

import math
from dataclasses import dataclass
from fractions import Fraction

from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Colour, Fill, Pen

POINT = 25.4 / 72  # millimetres
PAGE_UNITS = 576  # to an inch of paper
CAPITALS = 0.75  # how much of the size of some text its capitals are tall
SLANT = 0.25  # of italics, in radians
GENEVA = 3
FONTS = {
    0: "Chicago",
    2: "New York",
    GENEVA: "Geneva",
    4: "Monaco",
    13: "Zapf Dingbats",
    16: "Palatino",
    20: "Times",
    21: "Helvetica",
    22: "Courier",
    23: "Symbol",
}
STYLES = {2: "italic", 4: "underlined", 8: "outlined", 16: "shadowed"}
ALIGNS = {0: "left", 1: "centre", 255: "right"}
SPACINGS = 1, 1.5, 2
AS_TYPED, UPPERCASE, LOWERCASE, TITLE = range(4)
WEIGHTS = 1, 2, 3, 4, 6, 8, 12, 16  # the widths of its lines in points
DASHES = 4, 4  # points

COLOURS = (255, 255, 255), (0, 0, 0)
WHITE, BLACK = (Colour(number, rgb) for number, rgb in enumerate(COLOURS))

DECIMAL_INCHES, FRACTIONS, DECIMAL_FEET, METRIC = range(4)
UNIT_OF = "in", "in", "ft", "mm"
# How many times smaller things are on paper, and how many stored units there are to an inch if it's shown in
# fractions, to one if it's in decimals, and to a foot.
ENGLISH = {
    1: (1 / 2, 1024, 1000, 10000),
    2: (1, 512, 500, 5000),
    3: (2, 256, 200, 1000),
    4: (4, 128, 100, 1000),
    5: (8, 64, 50, 500),
    6: (12, 32, 40, 500),
    7: (16, 32, 20, 200),
    8: (24, 16, 20, 200),
    9: (48, 8, 10, 100),
    10: (96, 4, 5, 50),
    11: (120, 4, 5, 50),
    12: (240, 2, 2, 20),
    13: (360, 1, 1, 10),
    14: (480, 1, 1, 10),
    15: (600, 1, 1, 10),
    16: (1200, 0.5, 0.5, 5),
    17: (1 / 10, 5120, 5000, 50000),
    18: (1 / 4, 2048, 2000, 20000),
}
METRES = {
    1: 1 / 2,
    2: 1,
    3: 2,
    4: 5,
    5: 10,
    6: 20,
    7: 50,
    8: 100,
    9: 200,
    10: 500,
    11: 1000,
    12: 2000,
    13: 1 / 10,
    14: 1 / 4,
}
SHOWN_AS_HALF = 0x0E, 0x16  # scales whose lengths in feet the program gets wrong


@dataclass(frozen=True)
class Label:
    """How a dimension line says its length."""

    places: int = 3  # after the decimal point
    size: int = 12  # of its letters, in points


@dataclass(frozen=True)
class Scale:
    ratio: float  # how many times smaller things are on paper
    unit: str
    steps: float  # stored units to one of those

    def step(self, unit):
        """How long a stored unit is in another unit."""
        return 1 / self.steps if unit == self.unit else UNITS[self.unit] / UNITS[unit] / self.steps


SCALES = {
    number << 2 | kind: Scale(ratio, UNIT_OF[kind], steps)
    for number, (ratio, *several) in ENGLISH.items()
    for kind, steps in zip((FRACTIONS, DECIMAL_INCHES, DECIMAL_FEET), several, strict=True)
} | {number << 2 | METRIC: Scale(ratio, "mm", 20 / ratio) for number, ratio in METRES.items()}

# The fills by their numbers, which go across the four columns of the menu.
PATTERNS = (
    "0000000000000000 0040040000100100 8040201008040201 0102040810204080 0000000000000000 0842009004401001 "
    "e070381c0e0783c1 83070e1c3870e0c1 8000000008000000 042a402502512442 4422008844220088 1122440011224400 "
    "8000080080000800 4aa48852843a4411 8844221188442211 1122448811224488 8800220088002200 4cd2532d965946b3 "
    "99cc663399cc6633 3366cc993366cc99 8822882288228822 dbbeedbbfeabbeeb cc00000033000000 0101101001011010 "
    "aa55aa55aa55aa55 f7bdff6ffbbfeffe 2040800008040200 40a00000040a0000 77dd77dd77dd77dd 8244394482010101 "
    "ff000000ff000000 8888888888888888 ffffffffffffffff 81423c18183c4281 b130031bb8c00c8d 6c92828244281000 "
    "ff808080ff808080 8142241810204080 ff808080ff080808 8080413e080814e3 ff888888ff888888 ff80808080808080 "
    "bf00bfbfb0b0b0b0 aa00800088008000 aa44aa11aa44aa11 8244281028448201 0008142a552a1408 10387cfe7c381000 "
    "102054aaff020408 808080808094aa55 08042a55ff402010 77898f8f7798f8f8 881422418800aa00 77ebddbe77ff55ff "
    "1022408a4022108a efddbf75bfddef75 9f90909ff90909f9 f0782442870f1221 fe82feeeef28efee f9fc664f9f3f66f3 "
    "af5faf5f0d0b0d0b a0110a1c284482c1 f0f0f0f00f0f0f0f c86432199923468c"
)
PATTERNS = tuple(tuple(bytes.fromhex(rows)) for rows in PATTERNS.split())
NOTHING, PLAIN_WHITE, GREY, PLAIN_BLACK = 0, 4, 20, 32


def cover(rows):
    """How much of a pattern is black."""
    return sum(row.bit_count() for row in rows) / 64


def fill(number, patterns=PATTERNS):
    """How something is filled, or None if it isn't."""
    if number == NOTHING:
        return None
    rows = patterns[number]
    if not any(rows):
        return Fill(WHITE)
    return Fill(BLACK) if set(rows) == {255} else Fill(BLACK, cover=cover(rows), back=WHITE, dots=rows)


def pen(weight, ink, dashed, patterns=PATTERNS):
    """A pen, or None if it doesn't draw. One with a pattern is the grey that it looks like from far away."""
    look = fill(ink, patterns)
    if not look:
        return None
    colour, name = look.colour, ""
    if look.dots:
        colour, name = Colour(rgb=(round(255 * (1 - look.cover)),) * 3), pattern_name(ink)
    dashes = tuple(length * POINT for length in DASHES) if dashed else ()
    return Pen(width=WEIGHTS[weight] * POINT, dashes=dashes, on_paper=True, colour=colour, name=name)


def pattern_name(number):
    return f"MacDraft pattern {number}"


def pattern_of(name):
    """The number in that name, or 0 if it's another."""
    number = name.removeprefix(pattern_name(""))
    return int(number) if number != name and number.isdigit() and int(number) < len(PATTERNS) else 0


def font_name(font, size, style):
    return " ".join(
        [FONTS.get(font, f"font {font}"), str(size), *(word for bit, word in STYLES.items() if style & bit)]
    )


def as_shown(text, case):
    """The letters that the program shows, as it can change their case."""
    if case == UPPERCASE:
        return text.upper()
    if case == LOWERCASE:
        return text.lower()
    return text.title() if case == TITLE else text


def length_shown(units, code, places, feet, inches, metric_unit):
    """How the program writes a length on a dimension line, given in stored units."""
    scale, kind = SCALES[code], code & 3
    if kind == METRIC:
        name, size = (("mm", 1), ("cm", 10), ("dm", 100), ("m", 1000))[metric_unit]
        return _decimals(units / scale.steps / size, places) + name
    if kind == DECIMAL_FEET:
        return _decimals(units / scale.steps / (2 if code in SHOWN_AS_HALF else 1), places) + "'"
    # Only the smaller scales show feet.
    whole = 12 if feet and scale.ratio >= FIRST_WITH_FEET else 0
    if kind == DECIMAL_INCHES:
        length = units / scale.steps
        above, rest = divmod(length, whole) if whole else (0, length)
        rest = _decimals(rest, places)
    else:
        length = Fraction(round(units)) / Fraction(scale.steps)
        above, rest = divmod(length, whole) if whole else (0, length)
        rest, part = divmod(rest, 1)
        rest = f"{rest or ''}  {part}" if part else str(rest)
    return f"{above:.0f}' {rest}\"" if above and inches else f'{rest}"'


FIRST_WITH_FEET = 8


def _decimals(value, places):
    """A number with so many decimal places, or none if it's whole. The program never rounds one down to nothing."""
    if math.isclose(value, round(value), abs_tol=1e-6):
        return str(round(value))
    return f"{max(value, 10**-places):.{places}f}"


def heights(font, size):
    """How far the top of a text is over its first line, and how far it is from that to the next, in points."""
    if (font, size) in MEASURED:
        return MEASURED[font, size]
    ascent, step = HEIGHTS.get(font, HEIGHTS[GENEVA])
    return round(size * ascent / 12), round(size * step / 12)


# Of the fonts in System 7.5, for the usual size, and for the ones that aren't that times something.
HEIGHTS = {
    0: (12, 16),
    2: (12, 16),
    GENEVA: (12, 16),
    4: (12, 16),
    13: (10, 13),
    16: (10, 15),
    20: (9, 12),
    21: (10, 14),
    22: (10, 12),
    23: (13, 18),
}
MEASURED = {
    (2, 24): (21, 29),
    (GENEVA, 9): (10, 12),
    (GENEVA, 18): (18, 23),
    (GENEVA, 24): (22, 29),
    (21, 24): (20, 25),
    (22, 24): (17, 23),
}


# What a new drawing starts with. A lot of it isn't known, and is the same in every file.
PAGE = 4608, 6016  # across and down, for one sheet of paper in the printer
MOST_PAPER = 27648  # each way
KNOWN = {
    0x000: "000200000002026202620000",
    0x056: "0001",
    0x05C: "dfffffff00000000eed7ffff000000009dd5bfff",
    0x070: "40888000feeeffff10040000ffdfffff00000000f7fdffff00000000ffffffff00080000fb6dbfff00000000edb6bfff",
    0x0A0: "40000000eddaffff",
    0x0C8: "0005080901890a07018b0a0b018e0a0c01900a0e019208120193",
    0x0F2: "0144000a0152000c",
    0x0FE: "000000000000000000040009ffffffffffffffff0020",
    0x11A: "00010001",
    0x148: "00010001",
    0x15C: "030c0002000000030003000100000000",
    0x17C: "0023010001230000",
    0x18A: "00010030003000007fff7fff8001800100000140014000010002000000230100012300000000",
    0x1CA: "ffff",
    0x21C: "0101000300200100010000010008000100080001000104800480",
    0x23C: "0100",
    0x248: "02f00240",
    0x252: "0001",
    0x25A: "030c",
    0x26C: "00020002",
}
RULER = "0240020002000001000104081020408080802020202020202020" + "44" * 8  # at 1:1


def ratio(scale):
    """How many times bigger things are on paper than another number of them, as whole numbers."""
    return (1, round(scale.ratio)) if scale.ratio >= 1 else (round(1 / scale.ratio), 1)


# How wide the letters are for text that's 1 high, more or less. The program doesn't show what goes past the box.
LETTERS = ((" .,:;'|!()[]ijlft", 0.38), ("MWmw@%", 1), ("ABCDEFGHIJKLNOPQRSTUVXYZ", 0.76), ("0123456789", 0.67))


def room_for(text, bold):
    """How wide some text can get, in sizes of the letters."""
    sizes = [next((size for letters, size in LETTERS if letter in letters), 0.6) for letter in text]
    return sum(sizes) + 0.1 * bold * len(text)
