"""How WinRail draws what's in a plan, measured from its screen."""

from oldcad.formats.deltacad import tables as arial

BLACK, WHITE = (0, 0, 0), (255, 255, 255)
ZOOM = 10  # how many times smaller things are on the screen, which is how the program opens most plans
PIXEL = 25.4 / 96

CAPITAL = arial.CAPITAL  # how high one is, in sizes of the font
LETTER = arial.LETTER
SERIFS = "times", "roman", "liberation serif"
TIMES = 0.93  # how long words are in Times, in lengths of them in Arial
ABOVE = 0.905  # from the line that letters stand on to the top of their box
STEP = 1.149  # from one line to the next
SLANT = arial.SLANT
BOLD = 600

# The labels and the numbers of dimensions are always as big on the screen, whatever the zoom is.
LABEL = 14.5 * PIXEL  # the size of their font, in millimetres on paper
ASIDE = 4.5 * PIXEL  # from what a dimension measures to its line, on one side
ABOVE_LINE = 10.5 * PIXEL  # and to its number, on the other
END = 4 * PIXEL  # how far the ends of that line stick out

WIDE = 30  # millimetres from one side of an H0 track to the other
LEAST_JOINT = 3  # from the middle of the circle where two tracks meet to its edge, which is usually a third of that
RAILS = 0.275  # from the middle of a track to a rail, in widths of its bed
SLEEPERS = 0.42  # and to the end of a sleeper
SLEEPER, SLEEPER_STEP = 9, 24.2  # how wide one is, and how far it is to the next. They're closer if you zoom in
TICK = 50  # millimetres that the line across the end of a track goes to each side


def rgb(stored):
    return stored & 255, stored >> 8 & 255, stored >> 16 & 255


def stored(colour):
    red, green, blue = colour
    return red | green << 8 | blue << 16


def width(text, bold=False):
    """How long a line of text is in the program's usual font, in sizes of that."""
    return arial.width(text, bold)
