"""What's the same in every 3D Home Architect plan, and isn't in the file: its colours, dashes, letters and signs."""

import math

from oldcad.shapes import Colour

WHITE, BLACK = (255, 255, 255), (0, 0, 0)
# The colours that the program draws with, in the order of their numbers.
PALETTE = (
    WHITE, WHITE, WHITE, BLACK, (170, 0, 85), (255, 0, 0), (255, 255, 0), (0, 255, 0),
    (0, 255, 255), (0, 170, 85), (170, 85, 170), (85, 170, 170), (85, 85, 85), (0, 0, 170), (0, 0, 255), (170, 170, 85),
)  # fmt: skip

# Each kind of thing is on a layer of its own, which the program can show or hide, and where its colour is in the file.
WALLS, HIDDEN, BEAMS, DOORS, WINDOWS, CABINETS, FURNITURE, ELECTRICAL = range(1, 9)
STAIRS, MANUAL, AUTOMATIC, ROOMS, TEXTS = range(9, 14)
LAYERS = {
    WALLS: "Walls",
    HIDDEN: "Invisible walls",
    BEAMS: "Beams",
    DOORS: "Doors",
    WINDOWS: "Windows",
    CABINETS: "Cabinets and fixtures",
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
    MANUAL: 0, AUTOMATIC: 0, ROOMS: 1, TEXTS: 2, WALLS: 3, HIDDEN: 3, BEAMS: 5, WINDOWS: 7, DOORS: 8,
    CABINETS: 9, FURNITURE: 11, ELECTRICAL: 12, STAIRS: 3,
}  # fmt: skip

# The numbers that the program has for directions. Each is the other way round when it's less than 0.
WAYS = {
    number: math.radians(angle)
    for number, angle in {
        1: 0, 2: 90, 3: -45, 4: 45, 7: -30, 8: 60, 9: -15, 10: 75, 11: 15, 12: 105, 13: 30, 14: 120,
    }.items()
}  # fmt: skip

DASHES = (4, 4)  # dots of the screen
WIRES = (8, 4, 2, 4)
SIGN_LETTERS = 3.4
EM = 4 / 3  # the size of the font, in the heights that the program gives its letters
CAPITAL = 0.716 * EM
LETTER = 0.556 * EM
LINE = 1.5018  # from one line of a text to the next, in heights
BASELINE = 1.2  # from the top of a text to the line that its letters stand on, in heights
FONT = "Arial"

LETTERS_ON_SIGNS = {1: "GFI", 2: "WP", 40: "SD", 46: "3", 47: "4", 48: "5", 56: "TV", 58: "T"}


def colour(number):
    return Colour(number, PALETTE[number & 15])
