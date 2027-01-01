"""What the numbers in MiniCAD+'s records stand for."""

import struct

from oldcad.model.shapes import Colour, Fill

POINT = 25.4 / 72  # millimetres
MIL = 0.0254  # millimetres in the thousandths of an inch that pens are measured in
THIN = 14  # thousandths that are no more than a dot on the screen
CAPITALS = 0.75  # how much of the size of some text its capitals are tall
# How far a line of text goes above and below its base, in sizes.
RISE = 1, 0.25
RISES = {20: (0.75, 0.25), 21: (0.83, 0.25)}
ARROW = 12  # points along one, unless it says
ENDS = "arrow", "arrow", "bullet", "slash", "cross"  # what can be on a line. The second arrow is wider
FONTS = {0: "Chicago", 2: "New York", 3: "Geneva", 4: "Monaco", 20: "Times", 21: "Helvetica", 22: "Courier"}
UNITS = {1: "in", 25.4: "mm", 2.54: "cm", 0.0254: "m", 1 / 12: "ft", 1 / 36: "yd"}  # by how many there are to an inch

BOLD, ITALIC, UNDERLINE, OUTLINE, SHADOW = 1, 2, 4, 8, 16
ALIGNS = {1: "left", 2: "centre", 3: "right"}
LEFT_TO_RIGHT, UPSIDE_DOWN = 1, 2
SLANT = 0.25  # radians
SPACINGS = {3: 1.5, 4: 2}  # how much further apart the lines of a text are

NOTHING, WHITE, BLACK = 0, 1, 2
# The patterns that are in the file and not in the program, which are resources with a number that's higher than theirs.
FIRST, LAST = 36, 71
PATTERN, FIRST_RESOURCE = b"ppat", 2000
# How long the dashes and gaps of each style are, in dots. Patterns below 0 are these.
STYLES = ((), (3, 3), (7, 3), (15, 3), (19, 3), (1, 2), (9, 3, 1, 2))
# The patterns from number 1. The ones from 36 are only what a new drawing has, as every file has its own.
DOTS = """
0000000000000000 ffffffffffffffff 77dd77dd77dd77dd aa55aa55aa55aa55 8822882288228822 8800220088002200
8000080080000800 8000000008000000 8080413e080814e3 ff808080ff080808 8142241881422418 8040201008040201
e070381c0e0783c1 77bbddee77bbddee 8844221188442211 99cc663399cc6633 2040800008040200 ff00ff00ff00ff00
ff000000ff000000 cc00000033000000 f0f0f0f00f0f0f0f ff888888ff888888 aa44aa11aa44aa11 0102040810204080
83070e1c3870e0c1 eeddbb77eeddbb77 1122448811224488 3366cc993366cc99 40a00000040a0000 aaaaaaaaaaaaaaaa
8888888888888888 0101101001011010 0008142a552a1408 ff80808080808080 8244281028448201 9021428409122448
1020408001000008 8850205080010205 4182050a142850a0 4088112244881020 0842009004401001 e070381c0e0783c1
83070e1c3870e0c1 f0f0f0f0f0f0f0f0 bf00bfbfb0b0b0b0 4422008844220088 1122440011224400 8000080080000800
8844221188442211 1122448811224488 8800220088002200 4cd2532d965946b3 99cc663399cc6633 9021428409122448
8822882288228822 81423c18183c4281 cc00000033000000 0101101001011010 808080ff121212ff f7bdff6ffbbfeffe
2040800008040200 8142241810204080 ff808080ff808080 8244394482010101 7f000000bf000000 8888888888888888
8080808080ff00ff 00000000ffffffff 007f7f7f7f7f7f7f 007f7f7f00f7f7f7 8244384482010101
"""
DOTS = {number: tuple(bytes.fromhex(rows)) for number, rows in enumerate(DOTS.split(), 1)}
# What a worksheet has in a cell that it couldn't work out.
PROBLEMS = {0: "#NULL?", 1: "# )?", 2: "#FAC?", 11: "#NAME?", 12: "#OPCODE?", 13: "#lexlevel"}


def _colours():
    """The Mac's usual 256: every mix of 6 levels, and then more reds, greens, blues and greys."""
    levels = range(255, -1, -51)
    mixes = [(red, green, blue) for red in levels for green in levels for blue in levels][:-1]
    more = [level * 17 for level in (14, 13, 11, 10, 8, 7, 5, 4, 2, 1)]
    ramps = [tuple(level if part in (place, 3) else 0 for part in range(3)) for place in range(3) for level in more]
    return tuple(mixes + ramps + [(level,) * 3 for level in more] + [(0, 0, 0)])


COLOURS = _colours()


def colour(number):
    return Colour(number, COLOURS[number])


def fill(pattern, front, back, dots=DOTS):
    """How something is filled, or None if it isn't."""
    if pattern == NOTHING:
        return None
    if pattern in (WHITE, BLACK):
        return Fill(colour(back if pattern == WHITE else front))
    rows = tuple(dots.get(pattern, ()))
    cover = sum(row.bit_count() for row in rows) / 64 if rows else 0.35
    return Fill(colour(front), "" if rows else f"number {pattern}", cover=cover, back=colour(back), dots=rows)


def resources(dots):
    """What a file has to have for its patterns, given the dots of each. The program won't open one without them."""
    return {
        (PATTERN, FIRST_RESOURCE + number): _pattern(number, bytes(dots[number])) for number in range(FIRST, LAST + 1)
    }


def _pattern(number, rows):
    # A picture of 8 by 8 dots, at 72 to an inch, whose colours are after its dots.
    picture = struct.pack(">IH4h2H3I", 0, 0x8001, 0, 0, 8, 8, 0, 0, 8, 72, 72)
    picture += struct.pack(">4H3I", 0, 1, 1, 1, 0, 86, 0)
    colours = struct.pack(">I2H", 1134 + number, 0, 1) + struct.pack(">8H", 0, *[0xFFFF] * 3, 1, 0, 0, 0)
    return struct.pack(">H3IhI", 1, 28, 78, 0, -1, 0) + rows + picture + rows + colours
