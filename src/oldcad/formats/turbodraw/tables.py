"""What's the same in every TurboDraw drawing, and isn't in the file."""

from dataclasses import dataclass

from oldcad.model.shapes import Colour

UNITS = 400  # to an inch
# A dot of the usual screen, an EGA, in units across and down. Letters, dots and dashes are measured in those.
ACROSS, DOWN = 356 / 64, 457 / 64
HALF_TURN = 796  # what the bulge of half a circle is
RING, DOT = 18, 14  # the radius of an open circle and a filled one
ARROW = 48, 16  # how long an arrowhead is, and half as wide
PRINTED = 400 / 150  # units to a dot of a printed drawing

WHITE, BLACK = (255, 255, 255), (0, 0, 0)
# The screen only shows white, and plotters have a pen for each. The last has blue, green and red turned on together.
NAMES = "white", "blue", "green", "cyan", "red", "magenta", "amber", "all"
RGB = (WHITE, (0, 0, 255), (0, 255, 0), (0, 255, 255), (255, 0, 0), (255, 0, 255), (255, 191, 0), WHITE)
COLOURS = tuple(Colour(number, rgb) for number, rgb in enumerate(RGB))

# How many dots across each line is, and the dots and gaps in it. The program makes the last three from the others.
LINES = (1, ()), (2, ()), (3, ()), (1, (2, 3)), (1, (9, 3)), (2, ()), (3, ()), (1, ())
DOTTED = LINES[3][1], LINES[4][1]


@dataclass(frozen=True)
class Sheet:
    name: str
    size: tuple  # inches
    room: tuple  # what can be printed of it
    height: int  # what the file says for that

    @property
    def margins(self):
        return tuple((whole - part) / 2 for whole, part in zip(self.size, self.room, strict=True))


# By their numbers in the file. The manual has the widths of what's printed for the first five.
SHEETS = (
    Sheet("A", (11, 8.5), (10.5, 8), 799),
    Sheet("B", (17, 11), (16, 10.5), 1049),
    Sheet("C", (22, 17), (21, 16), 1599),
    Sheet("D", (34, 22), (32, 21), 2099),
    Sheet("E", (44, 34), (42, 32), 3199),
    Sheet("W", (14, 11), (13.5, 10.5), 1049),
    Sheet("A'", (8.5, 11), (8, 10.5), 1049),
    Sheet("B'", (11, 17), (10.5, 16.5), 1649),
    Sheet("C'", (17, 22), (16, 21), 2099),
    Sheet("D'", (22, 34), (21, 32), 3199),
    Sheet("E'", (34, 44), (32, 42), 4198),
    Sheet("W'", (11, 14), (10.5, 13.5), 1349),
    Sheet("W2", (22, 14), (21.5, 13.5), 1349),
    Sheet("W3", (33, 14), (32.5, 13.5), 1349),
    Sheet("W4", (44, 14), (43.5, 13.5), 1349),
    Sheet("W2'", (14, 22), (13.5, 21.5), 2149),
    Sheet("W3'", (14, 33), (13.5, 32.5), 3249),
    Sheet("W4'", (14, 44), (13.5, 43.5), 4348),
)
HALF_SIZE = 4, 10  # the ones that the screen shows at half their size
