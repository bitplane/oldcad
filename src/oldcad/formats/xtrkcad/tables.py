"""How XTrkCad draws what's in a plan, measured from its pictures."""

from oldcad.formats.deltacad import tables as arial

BLACK, WHITE = (0, 0, 0), (255, 255, 255)
CAPITAL = arial.CAPITAL  # how high one is, in sizes of the font
LETTER = arial.LETTER
width = arial.width
FONT = "Arial"  # which isn't in the file, as the program has one for all its texts
POINTS = 72  # to an inch, for the size of a text
LIFT = 0.125  # from the place of a text to the line that it stands on, in sizes of the font
DOTS = 96  # to an inch, for the width of a line
ZOOM = 8  # how many times smaller things are on the screen in a new plan

GAUGES = {"N": 0.3531, "HO": 0.6486, "Nn3": 0.2559}  # inches between the rails, for the scales in the test files


def rgb(stored):
    return stored >> 16 & 255, stored >> 8 & 255, stored & 255


def stored(colour):
    red, green, blue = colour
    return red << 16 | green << 8 | blue
