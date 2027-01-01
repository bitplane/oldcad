"""What's the same for every CADintosh drawing, and isn't in the file: its line styles, fonts and patterns."""

import math
import struct
import unicodedata

from oldcad.formats.svg import WIDTHS
from oldcad.model.shapes import Colour, Fill

DOT = 25.4 / 72  # millimetres, for something that's in dots of the screen

# The dashes and gaps of each line style, in dots of the screen. The first is solid, and so is a break line, which
# has a zigzag here and there.
SOLID, BREAK = 1, 5
BREAK_NAME = "break"
DASHES = {SOLID: (), 2: (46, 6), 3: (38, 5, 3, 5), 4: (30, 5, 3, 5, 3, 5), BREAK: (), 6: (6, 4)}

# What can be on the end of a line, by its number.
REVERSED, ARROW, TRIANGLE, SQUARE, STAR, CIRCLE = 1, 2, 3, 4, 5, 6
END_SIZES = {REVERSED: 0x95E, ARROW: 0x966, TRIANGLE: 0x96E, SQUARE: 0x976, STAR: 0x97E, CIRCLE: 0x986}  # settings
USUAL_SIZE = 10.0  # millimetres
ARROW_HALF = math.radians(7.5)  # half of the angle of an arrow

FONTS = {
    0: "Chicago",
    2: "New York",
    3: "Geneva",
    4: "Monaco",
    20: "Times",
    21: "Helvetica",
    22: "Courier",
    2002: "Charcoal",
}
OTHER_FONT = "font "  # and its number, for one that we don't know the name of
ALIKE = {
    "arial": 21,
    "swiss": 21,
    "sans": 21,
    "roman": 20,
    "serif": 20,
    "courier": 22,
    "mono": 22,
    "consolas": 22,
}  # words in the names of others
FIXED = "Monaco", "Courier"
SYSTEM = "Chicago", "Charcoal"  # which look the same on a newer Mac
WIDER = 0.92, 1.04, 1.1  # how wide its capitals, figures and other letters are, next to those of Helvetica
FIGURE = 0.556  # how wide a figure is, in sizes of the font
FIXED_WIDTH = 0.6
CAPITAL = 0.72  # how high a capital is
CAPITALS = {"Times": 0.66, "New York": 0.66, "Courier": 0.6}

# Eight rows of dots for each pattern, by its number. They're see-through.
MATERIALS = {
    1: ("Cast iron", "0204081020408001"),
    2: ("Malleable iron casting", "050a142850a04182"),
    3: ("Cast steel", "54a851a2458a152a"),
    4: ("Copper", "2204881022408801"),
    5: ("Bronze, brass", "250a942852a04982"),
    6: ("Tin, lead, zinc, babbitt", "92204a942902a449"),
    7: ("Nickel, nickel alloy", "0122448020428408"),
    8: ("Winding, coil", "888888ff888888ff"),
    9: ("Glass", "000000000051a245"),
    10: ("Cellulose", "0000000000214284"),
    11: ("Marble, slate, porcelain", "02247085410440c0"),
    12: ("Gasket and insulation", "5522558855225588"),
    13: ("Rubber", "10a040a005020508"),
    14: ("Leather", "5020500005020500"),
    15: ("Compact in layers", "000000ff000000ff"),
    16: ("Grinding wheel", "0040040001200200"),
    17: ("Wood with grain", "1060408081020c08"),
    18: ("Wood against grain", "0003fc0000009f60"),
    19: ("Brickwork", "1020408001020408"),
    20: ("Stonework", "1020408181820408"),
    21: ("Concrete", "6060000182010000"),
    22: ("Refractory clay", "1824428181422418"),
    23: ("Soil", "50a041a2552a1400"),
    24: ("Liquid", "0000830000000e00"),
}
OTHER_MATERIAL = "", "0011224400112244"  # for any other number
PATTERNS = {
    1: ("Horizontal bricks", "ff080808ff808080"),
    2: ("Slanted bricks", "0204081422418001"),
    3: ("Grass", "0000018200001028"),
    4: ("Arcs", "2020aa050202aa50"),
    5: ("Zigzag", "0408008040200002"),
    6: ("Dots", "666c8d8118d8c006"),
    7: ("Mosaic 1", "8fc66cf8f163361f"),
    8: ("Mosaic 2", "aa00884122148800"),
    9: ("Mosaic 3", "8000aa0080008800"),
    10: ("Balls", "77898f8f7798f8f8"),
    11: ("Horizontal roof tiles", "080814e38080413e"),
    12: ("Vertical roof tiles", "1824428160100808"),
    13: ("Checkerboard", "0f0f0f0ff0f0f0f0"),
    14: ("Diamonds", "80c1e3f7fff7e3c1"),
}
OTHER_PATTERN = "Floor tiles", "112244ff884422ff"
GREYS = (
    "0000000000000000",
    "0800000000000000",
    "0002000000200000",
    "0022000000220000",
    "1002400001200400",
    "1002400401200400",
    "1002400401208400",
    "1002a00401208400",
    "5002a00441049002",
    "8a55aa55a255aa54",
    "55aa55aa55aa55aa",
    "ddaa77bad5aa77aa",
    "fedffbfebfebffbd",
    "6ffd5ffbfedf7bff",
    "effdbffbfedf7bff",
    "effdbffbfedffbff",
    "effdbffffedffbff",
    "ffddffffffddffff",
    "fffdffffdfffffff",
    "f7ffffffffffffff",
    "ffffffffffffffff",
)  # from the first, which is white, and each 5 % darker than the last
LINES, MATERIAL, GREY, PATTERN = 0xFFFE, 0, 1, 2  # the kinds of hatch


def fill(kind, number, colour=None):
    """How an area is filled, for any kind of hatch but lines."""
    colour = colour or Colour(rgb=(0, 0, 0))
    if kind == GREY:
        dark = min(max(number, 1), len(GREYS)) - 1
        dots = tuple(bytes.fromhex(GREYS[dark]))
        return Fill(colour, cover=dark / (len(GREYS) - 1), dots=dots if 0 < dark < len(GREYS) - 1 else ())
    known, other = (MATERIALS, OTHER_MATERIAL) if kind == MATERIAL else (PATTERNS, OTHER_PATTERN)
    _, dots = known.get(number, other)
    dots = tuple(bytes.fromhex(dots))
    return Fill(colour, cover=sum(row.bit_count() for row in dots) / 64, dots=dots)


def fills():
    """Every fill that there is, with its kind and number."""
    found = [(GREY, number) for number in range(2, len(GREYS) + 1)]
    found += [(MATERIAL, number) for number in MATERIALS] + [(PATTERN, number) for number in (*PATTERNS, 15)]
    return {(look := fill(kind, number)).dots or look.cover: (kind, number) for kind, number in reversed(found)}


def font_name(number):
    return FONTS.get(number, f"{OTHER_FONT}{number}")


def font_number(name):
    """The number for a font, and whether it's really that one."""
    for number, known in FONTS.items():
        if known.lower() == name.lower():
            return number, True
    number = name[len(OTHER_FONT) :]
    if name.startswith(OTHER_FONT) and number.isdigit() and int(number) < 0x10000:
        return int(number), True
    return next((number for word, number in ALIKE.items() if word in name.lower()), 0), not name


def capital(font):
    return CAPITALS.get(font, CAPITAL)


def letter(font):
    return FIXED_WIDTH if font in FIXED else FIGURE


def width(text, font=""):
    """How long a line of text is, in sizes of the font."""
    letters = [part for part in unicodedata.normalize("NFD", text) if not unicodedata.combining(part)]
    if font in FIXED:
        return FIXED_WIDTH * len(letters)
    widths = [WIDTHS[ord(part) - 32] / 1000 if " " <= part <= "~" else FIGURE for part in letters]
    if font in SYSTEM:
        sizes = [WIDER[0 if part.isupper() else 1 if part.isdecimal() else 2] for part in letters]
        widths = [wide * size for wide, size in zip(widths, sizes, strict=True)]
    return sum(widths)


PENS = 25, 35, 50, 70, 100, 120  # the widths of the program's own pens in 1/100 mm, from the first

BY_PEN = 0xD59  # a setting: things have the colours and widths of their pens, and not their own

VIEW = 0x906  # settings: the left and bottom of what the window shows, and the length of a dot, in millimetres on paper
WINDOW = 776, 524  # dots, for a new drawing
PLACE = 0x709  # settings: the top, left, bottom and right of the window, with its bars
BARS = 16, 32  # dots of those that are beside and above or below the drawing

# The settings of a new drawing, by where they are. Everything else in them is 0.
SETTINGS = {
    0x000: "0000001003500900002d",
    0x010: "00000002000005d0",  # a drawing without this is "corrupted"
    0x02C: "013100000131",
    0x248: "03313a31",  # the scale, as it's written
    0x5EA: "09540007000100010001000100000006",
    0x601: "23",
    0x620: "04496e6368",
    0x62B: "0101000001",
    0x635: "0101",
    0x63B: "010000000101000008010000010001000001",
    0x681: "010001000200020003000300010001",
    0x6B0: "01",
    0x6BE: "0100ffffffffffffeeee",
    0x6CC: "777777777777666666666666",
    0x6DC: "ffffffff0000ffff01000001",
    0x6EC: "01000001000000480048",
    0x6FB: "6401f40100001e",
    0x709: "2800040254031c",  # where the window is
    0x72B: "0100320001",
    0x73D: "0c0001",
    0x74D: "0100000001",
    0x75F: "010001",
    0x76D: "020002000400010000",
    0xAA6: "03494e3b",  # what starts and ends a page for a plotter
    0xBA6: "0350473b",
    0xCA6: "0100",
    0xD1D: "0100010001000100010001000100010002000100010001",
    0xD55: "ff001900000064",  # with colours and widths that belong to each thing, and not to its pen
    0xD63: "6400640064",
    0xD87: "0100000364636d",
    0xDA3: "060006",
    0xDB5: "02",
    0xF43: "80" + "ff" * 128 + "000018",  # every layer can be seen
}
# And its lengths, most of them in millimetres.
LENGTHS = {
    0x776: (1.0, 0.0, 0.0, 2.0, 3.5, 1.0, 5.0, 3.5, 2.0, 3.5, 1.0, 1.0, 1.0, 0.03937, 1.0, 10.0, 10.0, 0.0, 90.0),
    0x81E: (10.0, 10.0, 10.0, 10.0, 10.0, 10.0, 0.25, 0.35, 0.5, 0.7, 1.0, 1.2, 0.35, 0.05, 0.0, 0.0, 1.0),
    0x906: (-137.0, -92.5, 25.4 / 72, 10.0, 0.05, 7.5, 0.0, 1.0, 1.0, 10.0, 0.3),
    0x95E: (10.0, 10.0, 10.0, 10.0, 10.0, 10.0, 10.0, 5.0, 0.05, 100.0),
    0xCA8: (210.0, 297.0, 420.0, 594.0, 841.0, 1189.0, 100.0, 297.0, 210.0, 297.0, 420.0, 594.0, 841.0, 100.0),
}


def new_settings(size):
    settings = bytearray(size)
    for place, text in SETTINGS.items():
        data = bytes.fromhex(text)
        settings[place : place + len(data)] = data
    for place, lengths in LENGTHS.items():
        struct.pack_into(f">{len(lengths)}d", settings, place, *lengths)
    return bytes(settings)
