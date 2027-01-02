"""What the program's numbers stand for. The colours and patterns are the ones on its screen."""

import itertools
import math
from dataclasses import replace

from oldcad.model.shapes import Colour, Fill, Pen, Rule
from oldcad.shared import ruling

# The program's name for a unit, and how many of ours there are in it.
UNITS = {0: ("m", 1), 1: ("cm", 10), 2: ("cm", 1), 3: ("mm", 1)}

# Only the last 8 are in its Color Palette, but it draws with all of them.
COLOURS = (
    (170, 170, 170),
    (0, 0, 0),
    (255, 255, 255),
    (102, 153, 187),
    (153, 153, 153),
    (204, 68, 68),
    (136, 136, 136),
    (85, 85, 85),
    (51, 136, 51),
    (51, 51, 255),
    (102, 119, 119),
    (119, 136, 136),
    (221, 221, 221),
    (34, 51, 51),
    (51, 51, 51),
    (204, 204, 204),
)
BLACK, WHITE, USUAL = 1, 2, 13

WEIGHTS = 1, 2, 3, 4  # dots across. The program draws nothing for the others
SOLID, BARE = 0xFFFF, 0  # lines without gaps, and ones that aren't drawn
STYLES = SOLID, 0xFF00, 0xF0F0, 0xCCCC, 0x8888, 0xFF88, 0xFAFA, 0xE4E4  # in the order of its menu


def dots(bits):
    """The lengths of the dashes and gaps in a pattern of 16 bits, starting with a dash."""
    row = f"{bits & SOLID:016b}"
    if len(set(row)) == 1:
        return ()
    size = next(size for size in (2, 4, 8, 16) if row[:size] * (16 // size) == row)
    row = row[:size]
    start = next(place for place in range(size) if row[place] == "1" and row[place - 1] == "0")
    row = row[start:] + row[:start]
    starts = [0, *(place for place in range(1, size) if row[place] != row[place - 1]), size]
    return tuple(after - before for before, after in itertools.pairwise(starts))


DASHES = tuple(map(dots, STYLES))

PIXEL = 0.47  # millimetres on paper, if the program's window is as wide as a page
TILE = 16  # pixels across a pattern, and up it
SLOPE = math.pi / 4
CROSSES = (
    "7,0 0,7/0,3 4,7/13,1 7,7/8,2 12,6",
    "6,10 0,16/1,11 5,15/13,10 7,16/9,10 13,14",
)
STONES = "11,0 1,2 6,3 10,4 5,5 1,6 12,7 7,8 3,10 13,11 9,13 2,14"  # each is 2 pixels wide and high
BRICKS = "0,6 16,6/0,14 16,14/4,6 4,14/11,-2 11,6"
WEAVE = "16,-1 0,15/24,-1 8,15/7,0 11,4/14,1 18,5/7,8 11,12/15,8 19,12"


def _marks(code):
    """Lines in a pattern, from where they start and end in its pixels, counted down from the top left."""
    found = []
    for stroke in code.split("/"):
        ends = [tuple(map(int, point.split(","))) for point in stroke.split()]
        start, end = ((x * PIXEL, (TILE - 1 - y) * PIXEL) for x, y in ends)
        found.append(ruling.Mark(start, end, (TILE * PIXEL, 0), (0, TILE * PIXEL)))
    return {"rules": ruling.marked(found)}


def _stones():
    corners = [tuple(map(int, corner.split(","))) for corner in STONES.split()]
    return "/".join(f"{x},{y + down} {x + 2},{y + down}" for x, y in corners for down in (0, 1))


def _ruled(angle, pixels):
    """Lines that are this many pixels apart along the nearest side."""
    return Rule(angle, pixels * PIXEL * (1 if angle % (math.pi / 2) == 0 else math.sqrt(0.5)), on_paper=True)


def _dotted(*rows):
    rows = rows * (8 // len(rows))
    return {"cover": sum(row.bit_count() for row in rows) / 64, "dots": rows}


# By their numbers, from 1. They're all see-through.
FILLS = tuple(
    Fill(**look)
    for look in (
        {},
        {"rules": (_ruled(SLOPE, 4),)},
        {"rules": (_ruled(3 * SLOPE, 4),)},
        {"rules": (_ruled(0, 4),)},
        _marks("/".join(CROSSES)),
        {"rules": (_ruled(0, 8), _ruled(2 * SLOPE, 8))},
        _marks(_stones()),
        _dotted(0x55, 0xAA),
        {"rules": (_ruled(SLOPE, 8),)},
        {"rules": (_ruled(3 * SLOPE, 8),)},
        {"rules": (_ruled(2 * SLOPE, 4),)},
        _marks(BRICKS),
        _dotted(0xEE, 0xDD, 0xBB, 0x77),
        {"rules": (_ruled(SLOPE, 8), _ruled(3 * SLOPE, 8))},
        _marks(WEAVE),
    )
)

ITALIC, BOLD, UNDERLINED = 4, 2, 1  # bits of a style
SLANT = math.atan(0.5)
CAPITAL = 7 / 8  # of the height of a font
LETTER = 6 / 8
FONT = b"newtopaz.font"  # which comes with the program
STEP = 7
# How many pixels it is from each letter of that to the next, from a space on, when they're 8 high.
STEPS = "53687894558747397577877777347777877777777578788778777778998595864776776774674877777767788777378"


def length(text, font, height):
    """How long a text is, if its font is known."""
    if font == FONT:
        steps = (int(STEPS[ord(letter) - 32]) if " " <= letter <= "~" else STEP for letter in text)
        return sum(steps) * height / 8
    return len(text) * height if font == b"topaz.font" else 0


def colour(number):
    """The program goes round again after 16."""
    return Colour(number % len(COLOURS), COLOURS[number % len(COLOURS)])


def pen(element):
    """How its lines look, or None if the program doesn't draw them."""
    if element.weight not in WEIGHTS or not element.dashes & SOLID:
        return None
    return Pen(element.weight, dots(element.dashes), colour=colour(element.colour))


def fill(element):
    """What it's filled with, or None if it's empty."""
    return replace(FILLS[element.fill - 1], colour=colour(element.colour)) if 0 < element.fill <= len(FILLS) else None
