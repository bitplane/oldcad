"""What's the same in every TurboCAD drawing, and isn't in the file."""

from dataclasses import dataclass

UNITS = {
    b"in": "in",
    b"ft": "ft",
    b"yd": "yd",
    b"mi": "mi",
    b"mm": "mm",
    b"cm": "cm",
    b"m": "m",
    b"km": "km",
}
INCH = 25.4  # millimetres
# Colours that aren't red, green and blue.
OLD_BY_LAYER, BY_LAYER, BY_BLOCK, LIKE_PEN = -2, -3, -4, -5
# What a width and the lengths of dashes are in: inches on paper, or the units of the drawing.
ON_PAPER = 2
# Line styles and fills that mean something.
CONTINUOUS, INVISIBLE, STYLE_BY_LAYER, STYLE_BY_BLOCK = b"CONTINUOUS", b"$INVISIBLE", b"BYLAYER", b"BYBLOCK"
NO_FILL, SOLID = b"None", b"Solid"
FIRST_LAYER, GUIDES = b"0", b"$CONSTRUCTION"
# Kinds of fill pattern.
PICTURE, WINDOWS, FAMILIES = 0, 2, 3
# The angles in degrees of the lines in each of the patterns that Windows has.
WINDOWS_ANGLES = (0,), (90,), (135,), (45,), (0, 90), (45, 135)
WINDOWS_STEP = 8 / 89.5 * INCH  # on paper from one line to the next, across or up, as it's 8 dots of the screen
# Bits of a fill.
CROSSED, WINDINGS, FROM_BOX = 1, 4, 16
# Bits of a text.
ITALIC, BOLD, STRUCK, HIDDEN, CAPITALS, UNDERLINED, BOXED = 1, 2, 4, 8, 64, 256, 4096
STRETCHED = 2  # the way of drawing a text that fits it in its box
OUTLINES = 3  # the way of drawing a text that keeps its letters in the file
STRIKE = 0.26  # how far above its line the one through a text is, in sizes
ALIGNS = "left", "centre", "right"
# What draws an object.
CURVE, DOUBLE, SPOT = b"TCW30CURVE", b"TCW25DblLine", b"TCW30POINT"
DIMENSIONS = {
    b"TCW25DimLin": "linear",
    b"TCW25DimAng": "angle",
    b"TCW25DimRad": "radius",
    b"TCW25DimDia": "diameter",
    b"TCW25DimDat": "datum",
    b"TCW25DimLead": "leader",
}
SPOTS = "dot", "star", "square", "cross", "circle"
# The numbers of what's stored for them.
CURVE_KIND, B_SPLINE, BEZIER = 3, 0, 1
SPOT_KIND = 1
DISTANCE = 1


@dataclass(frozen=True)
class Font:
    """The measures of a font, in sizes."""

    above: float
    below: float
    capital: float
    letter: float  # how wide a figure is

    @property
    def cell(self):
        return self.above + self.below


ARIAL = Font(0.905, 0.212, 0.716, 0.556)
FONTS = {"times new roman": Font(0.891, 0.216, 0.662, 0.5)}


def font(name):
    """The measures of a font, or of one that's like most of them."""
    return FONTS.get(name.lower(), ARIAL)


def dashes(lengths):
    """Dashes and gaps in turn, from lengths that are less than 0 for a gap."""
    found = []
    for length in lengths:
        if len(found) % 2 == (length < 0):
            found.append(abs(length))
        elif found:
            found[-1] += abs(length)
        else:
            found += [0, abs(length)]
    return tuple(found) if sum(found[1::2]) > 0 else ()
