"""What's the same in every 3D Home Architect plan, and isn't in the file: its colours, dashes, letters and signs."""

import math

from oldcad.model.shapes import Colour

WHITE, BLACK, GREY = (255, 255, 255), (0, 0, 0), (195, 199, 203)
# The colours that the program draws with, in the order of their numbers.
PALETTE = (
    WHITE, WHITE, GREY, BLACK, (255, 0, 0), (170, 0, 85), (255, 255, 0), (170, 170, 85), (0, 255, 0),
    (0, 170, 85), (0, 255, 255), (85, 170, 170), (0, 0, 255), (0, 0, 170), (255, 0, 255), (170, 85, 170),
)  # fmt: skip

# Each kind of thing is on a layer of its own, which the program can show or hide, and where its colour is in the file.
WALLS, HIDDEN, BEAMS, DOORS, WINDOWS, CABINETS, FIXTURES, FURNITURE, ELECTRICAL = range(1, 10)
STAIRS, MANUAL, AUTOMATIC, ROOMS, TEXTS = range(10, 15)
LAYERS = {
    WALLS: "Walls",
    HIDDEN: "Invisible walls",
    BEAMS: "Beams",
    DOORS: "Doors",
    WINDOWS: "Windows",
    CABINETS: "Cabinets",
    FIXTURES: "Fixtures",
    FURNITURE: "Furniture",
    ELECTRICAL: "Electrical",
    STAIRS: "Stairs",
    MANUAL: "Manual dimensions",
    AUTOMATIC: "Automatic dimensions",
    ROOMS: "Room labels",
    TEXTS: "Text",
}

# Where the colour of each is in the settings, after the first of them.
COLOUR_PLACES = {
    MANUAL: 0, AUTOMATIC: 0, ROOMS: 1, TEXTS: 2, WALLS: 3, BEAMS: 3, WINDOWS: 4, DOORS: 5, CABINETS: 6,
    FIXTURES: 7, FURNITURE: 8, ELECTRICAL: 9,
}  # fmt: skip
SAME_COLOURS = {HIDDEN: 2, STAIRS: 3}  # the ones that are the same in every plan

# The numbers that the program has for directions. Each is the other way round when it's less than 0.
ANGLES = {1: 0, 2: 90, 3: -45, 4: 45, 7: -30, 8: 60, 9: -15, 10: 75, 11: 15, 12: 105, 13: 30, 14: 120}
WAYS = {number: math.radians(angle) for number, angle in ANGLES.items()}

DASHES = (4, 4)  # dots of the screen
WIRES = (8, 4, 2, 4)
SIGN_LETTERS = 3.4
EM = 4 / 3  # the size of the font, in the heights that the program gives its letters
CAPITAL = 0.716 * EM
LETTER = 0.556 * EM
LINE = 1.5018  # from one line of a text to the next, in heights
BASELINE = 1.2  # from the top of a text to the line that its letters stand on, in heights
TALL = 2.2866  # a text with one line, in heights
AREA_LINE, AREA_HEIGHT = 1.63, 0.757  # of how big a house is, below its label, in heights
FONT = "Arial"

LETTERS_ON_SIGNS = {1: "GFI", 2: "WP", 40: "SD", 46: "3", 47: "4", 48: "5", 56: "TV", 58: "T"}


def colour(number):
    return Colour(number, PALETTE[number & 15])


USUAL_COLOURS = 13, 11, 9, 3, 3, 7, 5, 5, 15, 4  # which the program gives a new plan

# What a new plan has in its settings, by where it goes: how the program draws, and the sizes that it offers for new
# things. It's from an empty plan, without the colours.
SETTINGS = {
    0x010: "6c",
    0x094: "000080bf",
    0x0CE: "14",
    0x0DA: "32",
    0x0E6: "3c",
    0x0F2: "b043",
    0x10E: (
        "0507a929060000000507a429040000000507a02905000000050799290600000005078f290400000005078b29050000000507"
        "62290600000005075e290500000005075a2905"
    ),
    0x15E: (
        "1640000000000000164020004000600080000500000000000700240050002c00c03f2113001864000c00122910001800c000"
        "2600120001000100100000060000400200063858000000000200000400000704181820"
    ),
    0x1C0: "030303030303",
    0x1D8: "06007600303031002fd7000115021a030400000506190708090a0b0c0d18171614",
    0x202: (
        "1100f9f2d3bb8549a27c4bc1a267ffffa2fff9dae3c68affffff939393ffffffc1c1c1c79b70e6daaec1431b57aea2c69656"
        "c78b4f9ebba88e8e8effd3c0eeeeeefff9da936c41ffffffa88651e3c88ac69665fff9da00c1e0ffffffb5b5b5c79b706464"
        "64aa5a0057aea27589aec78b4f9ebba8c1a238ffd3c0060b0304050605060d05110a06140a0a0a0a0d0a0a0a0a0a0a040a0a"
        "0a0a0a0a"
    ),
    0x2A8: "14000000ffff00000000a711000000001e000900301810100000600340024005400580018001800180018001c0",
}

WINDOW = 772, 372  # pixels of the usual one
