"""What's the same in every Thinking2D drawing, and isn't in the file: line styles, fills and the size of letters."""

import math

from oldcad.formats.svg import WIDTHS
from oldcad.model.shapes import Colour, Fill
from oldcad.shared import ruling

UNIT = 100  # of the file's numbers in a millimetre
PIXEL = 25.4 / 96  # millimetres, on the screen that the program thinks it has
BLACK, WHITE, GREY = (0, 0, 0), (255, 255, 255), (192, 192, 192)

# The dashes and gaps of each line style, in pixels. A line that's wider than one has none.
SOLID, INVISIBLE = 0, 5
STYLES = {1: (18, 6), 2: (3, 3), 3: (9, 6, 3, 6), 4: (9, 3, 3, 3, 3, 3)}
DASHES = {style: tuple(round(length * PIXEL, 9) for length in lengths) for style, lengths in STYLES.items()}

CROSS = 1.25  # millimetres from the middle of a cross to its ends
CROSS_COLOUR = Colour(rgb=(130, 90, 190))
ROUND = 12  # times smaller than its width and height together are the corners of a round rectangle

# The ruled ones, as angles and how many pixels apart the lines are.
APART = 8
SLOPE = APART / math.sqrt(2)
UP, DOWN = math.pi / 4, 3 * math.pi / 4
RULED = {
    2: ((UP, SLOPE),),
    3: ((0, APART), (math.pi / 2, APART)),
    4: ((UP, SLOPE), (DOWN, SLOPE)),
    5: ((DOWN, SLOPE),),
    6: ((0, APART),),
    7: ((math.pi / 2, APART),),
}
# The small pictures that repeat, where + is always grey and # has the colour of the shape. The program's are 15 dots
# high, except for the diamond, and here one of their rows is there twice.
PICTURES = {
    8: """++....#....+++++ ++.....#...+++++ ++....#....+++++ ++...#.....+++++ ++..#......+++++ ++.#.......+++++
        ++.....+++++++++ ++.....+++++++++ ++.....+++++++++ ++++++++++++++++ ++++++++++++++++ ++++++++++++++++
        ++++++++++++++++ ++++++++++++++++ ++..#......+++++ ++...#.....+++++""",
    9: """..#......#...... ..#......#...... ..#......#...... ..#......#...... ...#....#....... ....####........
        ................ ................ ................ ................ ................ ................
        ................ ................ ....####........ ...#....#.......""",
    10: """++####.....+++++ ++####.....+++++ ++..........++++ ++..........++++ ++..........++++ ++..........++++
        ++..........++++ ++++++++++++++++ ++++++++++++++++ ++++++++++++++++ ++++++++++++++++ ++++++++++++++++
        ++++++++++++++++ ++++++++++++++++ ++####.....+++++ ++####.....+++++""",
    11: ".#.#.#.#.#.#.#.# ###.###.###.###. .#.#.#.#.#.#.#.# #####.###.###.## " * 4,
    12: """++#...#...#...++ ++#...#...#...++ ++.....###....++ ++............++ ++............++ ++............++
        ++............++ ++............++ ++............++ ++............++ ++............++ +++++.........++
        +++++.........++ +++++.........++ ++.###.....#..++ ++#...#...#...++""",
    13: """.#....#####..... .#....#####..... .#####.......... .#####.......... .#####.......... .#####..........
        .#####.......... .#.............. .#.............. .#.............. .#.............. .#..............
        .#.............. .###########.... .#....#####..... .#....#####.....""",
    14: """++....#.......++ ++....#.......++ ++.###........++ ++#...........++ ++#...........++ ++#...........++
        ++.###.....+++++ ++.........+++++ ++++++++++++++++ ++++++++++++++++ ++++++++++++++++ ++++++++++++++++
        ++++++++++++++++ ++++++++++++++++ ++.###........++ ++....#.......++""",
}


def _bits(picture, ink):
    rows = (int("".join("01"[dot == ink] for dot in row), 2) for row in picture.split())
    return tuple(byte for row in rows for byte in row.to_bytes(2, "big"))


DOTS = {style: _bits(picture, "#") for style, picture in PICTURES.items()}
GREYS = {style: _bits(picture, "+") for style, picture in PICTURES.items() if "+" in picture}
FILLED = 1  # with one colour


def fill(style, colour):
    """What's in an area with a style and a colour. The ones that there aren't are white."""
    if style == FILLED:
        return Fill(colour)
    if style in RULED:
        return Fill(colour, rules=ruling.ruled((angle, apart * PIXEL) for angle, apart in RULED[style]))
    if style in DOTS:
        return Fill(colour, back=Colour(rgb=WHITE), dots=DOTS[style])
    return Fill(Colour(rgb=WHITE))


def rgb(colour):
    """The red, green and blue of a colour as it's stored."""
    return colour & 255, colour >> 8 & 255, colour >> 16 & 255


def stored(rgb):
    return rgb[0] | rgb[1] << 8 | rgb[2] << 16


# The letters. The file has nothing about them, so these are the sizes on the program's screen, in millimetres.
FONT = "Thinking2D"
MOST_LETTERS = 20  # that the program lets somebody type for a text
HEIGHT, WIDTH, DROP = 9 * PIXEL, 8 * PIXEL, 10 * PIXEL  # of a text, and how far its bottom is under its place
LABEL_HEIGHT, LABEL_SIZE, LABEL_SPACE = 7.5 * PIXEL, 9 * PIXEL, 12 * PIXEL  # of what's on a measured line
LABEL_SLANT = 0.2
ARROW, HALF_ARROW = 2.5, 1.15  # how long it is, and half its width


def width(text):
    """How long the text on a measured line is."""
    sizes = (WIDTHS[ord(letter) - 32] if " " <= letter <= "~" else WIDTHS[ord("0") - 32] for letter in text)
    return sum(sizes) / 1000 * LABEL_SIZE
