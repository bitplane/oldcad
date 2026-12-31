"""What DesignCAD's numbers stand for."""

import math
from dataclasses import dataclass

# What the text files call each colour. The number is only the nearest one if the red, green and blue are there too.
COLOURS = (
    (0, 0, 0),
    (0, 0, 0),
    (128, 0, 0),
    (0, 128, 0),
    (0, 0, 128),
    (128, 128, 0),
    (0, 128, 128),
    (128, 0, 128),
    (128, 128, 128),
    (192, 192, 192),
    (255, 0, 0),
    (0, 255, 0),
    (0, 0, 255),
    (255, 255, 0),
    (0, 255, 255),
    (255, 0, 255),
)


def nearest(rgb):
    """The number of the most similar colour."""
    return min(range(1, len(COLOURS)), key=lambda number: math.dist(rgb, COLOURS[number]))


# Dashes and gaps, which are made to fit in the line's scale. The first is a plain line.
STYLES = (
    (),
    (21, 12),
    (12, 6, 12, 6),
    (21, 6, 3, 6),
    (14, 6, 3, 6, 3, 6),
    (1, 12, 1, 12, 1, 12),
    (23, 6, 1, 6),
    (9, 6, 9, 6, 1, 6),
    (18, 6, 1, 6, 1, 6),
    (14, 6, 3, 6, 8, 6, 3, 6),
    (20, 6, 3, 3, 3, 6),
    (14, 4, 14, 4, 6, 4),
    (32, 6, 6, 6, 1, 6, 1, 6, 6, 6),
)
STYLE_NAMES = (
    "",
    "DCAD_Dashed",
    "DCAD_Hidden",
    "DCAD_Center",
    "DCAD_Phantom",
    "DCAD_Dotted",
    "DCAD_Dashdot",
    "DCAD_Border",
    "DCAD_Divide",
    "DCAD_Custom-1",
    "DCAD_Custom-2",
    "DCAD_Custom-3",
    "DCAD_Custom-4",
)
USUAL_SCALE = 16  # of dashes

MATERIALS = (
    *("Aluminum", "Army", "Black", "Brass", "Brick", "Cherry", "Chrome", "Cobalt", "Concrete", "CrystalB"),
    *("General", "Gold", "Leaves", "Marble", "Oak", "Pearl", "Roof", "RoyalB", "Ruby", "Steel", "Turq"),
    *("Walnut", "White"),
)
GENERAL = 10  # the usual one


@dataclass(frozen=True)
class Head:
    """An arrowhead with its tip at 0,0 and its tail to the left, for a size of 1."""

    points: tuple = ()
    closed: bool = False
    filled: bool = False
    radius: float = 0  # of a circle in place of the points


NARROW, WIDE = 0.22, 0.6  # half of how wide they are
ARROW, SLASH, DOT, NO_HEAD = 1, 2, 3, 6
HEADS = {
    ARROW: Head(((-1, NARROW), (0, 0), (-1, -NARROW))),
    SLASH: Head(((-0.36, -0.36), (0.36, 0.36))),
    DOT: Head(radius=0.25, filled=True),
    4: Head(((0, 0), (-1, NARROW), (-1, -NARROW)), True, True),
    5: Head(((0, 0), (-1.5, 0.17), (-1.5, -0.17)), True, True),
    NO_HEAD: Head(),
    7: Head(radius=0.27),
    8: Head(((0, 0), (-1, NARROW), (-1, -NARROW)), True),
    9: Head(((0, 0), (-1.5, 0.17), (-1.5, -0.17)), True),
    10: Head(((-1, WIDE), (0, 0), (-1, -WIDE))),
    11: Head(((0, 0), (-1, WIDE), (-1, -WIDE)), True, True),
    12: Head(((0, 0), (-1, WIDE), (-1, -WIDE)), True),
}
MARK_SIDE = 0.65  # how big the square or circle on a mark is, next to its cross

# The hatches that are simple enough to measure in a picture of them: the angle of each set of lines in degrees, a point
# that one goes through, how far along the next one starts, how far away that is, and its dashes and gaps.
LINES_APART = 1.25
STEP = LINES_APART * math.sqrt(2)
HATCHES = {
    "ANSI31": [(45, (0, 0), 0, 1.25, ())],
    "ANSI32": [(45, (0, 0), 0, 3.75, ()), (45, (-STEP, 0), 0, 3.75, ())],
    "ANSI33": [(45, (0, 0), 0, 2.5, ()), (45, (STEP, 0), 0, 2.5, (1.25, -0.625))],
    "ANSI34": [(45, (-STEP * place, 0), 0, 7.5, ()) for place in range(4)],
    "ANSI37": [(45, (0, 0), 0, 1.25, ()), (135, (0, 0), 0, 1.25, ())],
    "BRICK": [(0, (0, 0), 0, 2.5, ()), (90, (0, 0), 2.5, 2.5, (2.5, -2.5))],
    "DASH": [(0, (0, 0), 1.25, 1.25, (1.25, -1.25))],
    "LINES": [(0, (0, 0), 0, LINES_APART, ())],
    "NET": [(0, (0, 0), 0, 1.25, ()), (90, (0, 0), 0, 1.25, ())],
    "NET3": [(0, (0, 0), 0, 1.25, ()), (60, (0, 0), 0, 1.25, ()), (120, (0, 0), 0, 1.25, ())],
}

# How wide letters of Arial are, next to a capital's height. The program doesn't say how long some of its texts are.
CAPITAL = 0.716
WIDTHS = {
    letter: width
    for letters, width in (
        ("'ijl", 0.21),
        (" .,:;/|!ftI", 0.278),
        ("r-()", 0.333),
        ('"', 0.355),
        ("°", 0.4),
        ("ckJsvxyz", 0.5),
        ("+=±", 0.57),
        ("FTZ", 0.611),
        ("ABEKPSVXY&", 0.667),
        ("CDHNRUw", 0.722),
        ("GOQ", 0.778),
        ("Mm", 0.833),
        ("W", 0.944),
    )
    for letter in letters
}
STROKE_STEP = 0.77  # from one letter to the next in the program's own font, next to their height


def length_of(text, strokes=False):
    """How long a line of text is, in heights of a capital."""
    if strokes:
        return len(text) * STROKE_STEP
    return sum(WIDTHS.get(letter, 0.556) for letter in text) / CAPITAL
