"""How EPANET 2 draws a map, measured from its screen and its metafiles."""

from oldcad.deltacad import tables as arial

BLACK, WHITE = (0, 0, 0), (255, 255, 255)
WINDOW = 893, 642  # the dots that a whole map is fitted in, in the usual window. Signs and letters are in dots too
PAPERS = BLACK, WHITE, WHITE, (192, 192, 192)  # the backgrounds to choose from
POINT = 96 / 72  # dots

# Each of these is in sizes of a node, which is 3 dots unless somebody changed that.
RESERVOIR = (-2, -1), (2, 1)
WALLS = 2  # how far up the sides of a reservoir go
TANK = (-2, 0), (2, 2)
STEM = (-1, -2), (1, 0)

# And these are always in dots.
PUMP = 4.5  # from the middle of its circle to the edge
SPOUT = 10, 5  # how long and how high what's beside that is
VALVE = 5  # from its middle to each end and side
NAME = 9  # the size of the font for names of nodes and links
NODE_NAME = 11  # from the edge of a node to the top of its name
LINK_NAME = 11  # from the middle of a link to the top of its name

CAPITAL, LETTER = arial.CAPITAL, arial.LETTER  # in sizes of the font
SLANT = arial.SLANT  # of an italic letter
ABOVE = 0.905  # from the line that letters stand on to the top of their box


def width(text, bold=False):
    """How long a line of text is in Arial, in sizes of the font."""
    return arial.width(text, bold)
