"""What the numbers in Claris CAD's files stand for."""

import struct

from oldcad.formats.clariscad import document as raw
from oldcad.model.shapes import Colour, Fill, Pen

POINT = 25.4 / 72  # millimetres
CAPITALS = 0.75  # how much of the size of some text its capitals are tall
LETTER = 0.55  # and how wide its letters are, roughly
LETTERS = ((" .,:;'|!()[]ijlft", 0.38), ("MWmw@%", 1), ("ABCDEFGHIJKLNOPQRSTUVXYZ", 0.76), ("0123456789", 0.67))
SLANT = 0.25  # of italics, in radians
FONTS = {0: "Chicago", 2: "New York", 3: "Geneva", 4: "Monaco", 20: "Times", 21: "Helvetica", 22: "Courier"}
GENEVA = 3
FACES = {2: "italic", 4: "underlined", 8: "outlined", 16: "shadowed"}
ALIGNS = {0: "left", 1: "centre", -1: "right"}
UNITS = ("in", "ft", "mi", "cm", "m", "km", "mm")  # by the number in a ruler
GROUPS = {
    0xC8604200: "linear dimension",
    0xC8600202: "linear dimension",  # in a row of them
    0xC820A200: "angular dimension",
    0xE8606800: "radius",
    0xE8608800: "diameter",
    0xA8006A90: "label",
    0xE860C800: "centre mark",
    0xC860C240: "hatch",
}
DIMENSIONS = ("linear dimension", "angular dimension", "radius", "diameter", "label")

NOTHING, WHITE, BLACK = 0, 5, 6  # patterns
IS_COLOUR = 0x4000  # in the number of a pattern
# The patterns that every drawing starts with, from number 1. A file has its own list in its resource fork.
DOTS = (
    "783c1e0f87c3e1f0 8844221188442211 bbeedd77bbeedd77 cc336699cc336699 0000000000000000 ffffffffffffffff "
    "7ffffffff7ffffff 7ffff7ff7ffff7ff 77ffddff77ffddff 77dd77dd77dd77dd aa55aa55aa55aa55 8822882288228822 "
    "8800220088002200 8000080080000800 8000000008000000 8080413e080814e3 ff808080ff080808 8142241881422418 "
    "8040201008040201 e070381c0e0783c1 77bbddee77bbddee 8844221188442211 99cc663399cc6633 2040800008040200 "
    "ff00ff00ff00ff00 ff000000ff000000 cc00000033000000 f0f0f0f00f0f0f0f ff888888ff888888 aa44aa11aa44aa11 "
    "0102040810204080 83070e1c3870e0c1 eeddbb77eeddbb77 1122448811224488 3366cc993366cc99 40a00000040a0000 "
    "aaaaaaaaaaaaaaaa 8888888888888888 0101101001011010 0008142a552a1408 ff80808080808080 8244281028448201 "
    "8000000000000000 8010022001084004 aa00aa00aa00aa00 55ff55ff55ff55ff ddff77ffddff77ff aa00800088008000 "
    "081c22c180010204 b130031bd8c00c8d 881422418800aa00 8244394482010101 038448300c020101 55a04040550a0404 "
    "102054aaff020408 2050888888880502 bf00bfbfb0b0b0b0 f87422478f172271 77898f8f7798f8f8"
)
DOTS = tuple(tuple(bytes.fromhex(rows)) for rows in DOTS.split())
COLOURS = (
    (255, 255, 255),
    (0, 0, 0),
    (0xDD, 0x08, 0x06),
    (0x00, 0x80, 0x11),
    (0x00, 0x00, 0xD4),
    (0xFC, 0xF3, 0x05),
    (0x02, 0xAB, 0xEA),
    (0xF2, 0x08, 0x84),
)


def room_for(text, bold):
    """How wide some text can get in the fonts of a Macintosh, for letters that are 1 high from line to line."""
    sizes = [next((size for letters, size in LETTERS if letter in letters), 0.6) for letter in text]
    return sum(sizes) + 0.1 * bold * len(text)


def dots(resources):
    """The patterns of a file, from number 1."""
    data = resources.get((b"bawP", 256), b"")
    return tuple(tuple(data[start + 4 : start + 12]) for start in range(0, len(data) - 11, 12)) or DOTS


def colours(resources):
    """The colours of a file, whose numbers in the file start at 1."""
    data = resources.get((b"Ctbl", 256), b"")
    return tuple(tuple(data[start : start + 6 : 2]) for start in range(6, len(data) - 9, 16)) or COLOURS


def ink(number, dots, colours):
    """The colour of a pen or an area, its dots and what's between them. It's None if there's nothing to see."""
    if number == NOTHING:
        return None
    if number & IS_COLOUR:
        place = (number & ~IS_COLOUR) - 1
        return (Colour(place, colours[place]) if place < len(colours) else Colour(1, colours[1])), (), None
    rows = dots[number - 1] if number <= len(dots) else (255,) * 8
    white, black = Colour(0, colours[0]), Colour(1, colours[1])
    if not any(rows):
        return white, (), None
    return (black, (), None) if set(rows) == {255} else (black, rows, white)


def fill(number, dots, colours):
    """How something is filled, or None if it isn't."""
    found = ink(number, dots, colours)
    if found is None:
        return None
    front, rows, back = found
    cover = sum(row.bit_count() for row in rows) / 64 if rows else 1
    return Fill(front, cover=cover, back=back, dots=rows)


def pen(number, points, dash, dots, colours):
    """A pen, or None if it doesn't draw. One with a pattern is the grey that it looks like from far away."""
    found = ink(number, dots, colours)
    if found is None:
        return None
    front, rows, back = found
    name = ""
    if rows:
        share = sum(row.bit_count() for row in rows) / 64
        front = Colour(rgb=tuple(round(a * share + b * (1 - share)) for a, b in zip(front.rgb, back.rgb, strict=True)))
        name = pattern_name(number)
    return Pen(
        width=points * POINT, dashes=tuple(size * POINT for size in dash), on_paper=True, colour=front, name=name
    )


def pattern_name(number):
    return f"pattern {number}"


def dash(row):
    """The lengths of the dashes and gaps in a row of that table, in points. Some of them have a mark in the top bit."""
    sizes = [(size & 0x7FFFFFFF) / 65536 for size in struct.unpack_from(">6I", row, 4)]
    while sizes and not sizes[-1]:
        sizes.pop()
    return tuple(sizes) if len(sizes) % 2 == 0 else (*sizes, sizes[0])


def colour(number):
    """One of the program's own colours, by its number in a file."""
    return Colour(number - 1, COLOURS[number - 1])


def number_of(colour, colours):
    """The pattern that's all of the nearest colour."""
    rgb = colour.rgb or COLOURS[1]
    number = min(range(len(colours)), key=lambda place: sum((a - b) ** 2 for a, b in zip(colours[place], rgb)))
    if colours[number] in ((0, 0, 0), (255, 255, 255)):
        return WHITE if any(colours[number]) else BLACK
    return IS_COLOUR | number + 1


def current_ruler(resources):
    about = resources.get((b"Dinf", 256), b"")
    return struct.unpack_from(">H", about, 16)[0] if len(about) >= 62 else 1


def ruler_row(unit, points, metric, uses=1):
    """A ruler, given how many points on the paper are one of its units. It has more divisions the more room it has."""
    divisions = max((count for count in (1, 2, 5, 10, 20) if points / count >= 4), default=1)
    if not metric:
        divisions = max((count for count in (1, 2, 4, 8) if points / count >= 4), default=1)
    step = points / divisions
    return struct.pack(">IddHH", uses, step, 1 / step, divisions, UNITS.index(unit) | (0x2100 if metric else 0x2000))


# What a new drawing starts with. A lot of it isn't known, so it's from an empty one.
PAGE = 576, 763.2  # points across and down
PATTERNS = [number for number in range(1, len(DOTS) + 1) if number not in (WHITE, BLACK)]
ROWS = {raw.RULERS: 24, raw.PENS: 12, raw.DASHES: 28, raw.ARROWS: 14, raw.STYLES: 18}  # bytes in each
COUNTS = {0x104: raw.RULERS, 0x106: raw.PENS, 0x108: raw.STYLES, 0x10A: raw.ARROWS, 0x10C: raw.DASHES}
DASHES = ((9, 3), (72, 5, 9, 5), (72, 5, 9, 5, 9, 5), (9, 9), (5, 4), (18, 5))
# The printer's settings are in here, with the size of the page.
HEADER = bytes.fromhex(
    "4341443244320001000c0000012c012c000000000c6c0960ffc4ffb50ca809ab2a02052803fc01000000012c012c0000"
    "00000c6c0960000104000064000001010001000000000001270f00010000000000000000000000000000000000000000"
    "000000000000ffc4ffb50ca809ab0008000000000000000000000000000000000007007c004800000048000000000000"
    "000001010000000000000000"
).ljust(0x10E, b"\0") + struct.pack(">3H", 54, len(DOTS), len(COLOURS)).ljust(raw.HEADER - 0x10E, b"\0")
SETTINGS = bytes.fromhex(
    "643f000900280004026b033b0000000100010001000100020002000100010000000600000003000c0000000000000002"
    "0000000000000240000002fb3333000001e4000002170000000000000000000002fb333302400000"
)
TINTS = bytes.fromhex(
    "000000010005ffffffffffff0000001e0000000100060000000000000000002100000001000add6b08c206a2000000cd"
    "00000001000a0000800011b00000015500000001000a00000000d4000000019900000001000afc00f37d052f00000045"
    "00000001000a0241ab54eaff0000011100000001000af2d7085684ec00000089"
)
# The widths in points, as a 16.16 number, and in dots.
PEN_SIZES = ((18578, 1), (65021, 1), (130039, 2), (75528, 1), (150984, 2), (301968, 5))
ROWS_AT_FIRST = {
    raw.RULERS: [ruler_row("in", 72, False)],
    raw.PENS: [struct.pack(">IIHH", 1, size, dots, dots) for size, dots in PEN_SIZES],
    raw.DASHES: [
        struct.pack(
            ">7I", 2, *(size << 16 | (place == 1) << 31 for place, size in enumerate(sizes)), *[0] * (6 - len(sizes))
        )
        for sizes in DASHES
    ],
    raw.ARROWS: [struct.pack(">IHII", 1, number, 9 << 16, 158076) for number in range(1, 5)]
    + [struct.pack(">IHII", 1, 5, 0x48000, 0x48000), struct.pack(">IHII", 1, 6, 0xFFFC6658, 0x399A8)],
    raw.STYLES: [],
}


def resources():
    """The patterns and colours for a new file."""
    patterns = b"".join(struct.pack(">I8B", 1, *rows) for rows in DOTS)
    return {(b"bawP", 256): patterns, (b"Ctbl", 256): TINTS}
