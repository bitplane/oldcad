"""What each kind of item looks like on the program's plan, in Windows' 16 colours.

The patterns are its brushes, as 8 rows of 8 dots that were copied from pictures of its screen.
"""

from dataclasses import dataclass

from oldcad.shapes import Colour, Fill, Pen

BLACK, WHITE = (0, 0, 0), (255, 255, 255)
GREY, DARK_GREY = (195, 199, 203), (134, 138, 142)
GREEN, OLIVE, YELLOW = (0, 170, 85), (170, 170, 85), (255, 255, 0)
BLUE, NAVY, CYAN = (0, 0, 255), (0, 0, 170), (0, 255, 255)
CRIMSON, RED = (170, 0, 85), (255, 0, 0)
LEAVES = 97, 159, 96  # what the dots of a tree look like from further off
GAZEBO = 119, 190, 168

LINE = Pen(colour=Colour(rgb=BLACK))


def colour(rgb):
    return Colour(rgb=rgb)


def solid(rgb):
    return Fill(colour(rgb))


def brush(rgb, back, *rows):
    """A pattern of dots. What's behind it can be seen if it has no other colour."""
    cover = sum(row.bit_count() for row in rows) / 64
    return Fill(colour(rgb), cover=cover, back=back and colour(back), dots=rows)


BRICKS = brush(DARK_GREY, (198, 0, 59), 0x20, 0x20, 0x20, 0xFF, 0x02, 0x02, 0x02, 0xFF)
TIMBER = brush(OLIVE, CRIMSON, 0x28, 0x88, 0x88, 0x84, 0x41, 0x21, 0x21, 0x28)
BOARDS = brush(BLACK, GREY, 0x10, 0x20, 0x40, 0x80, 0x01, 0x02, 0x04, 0x08)
LATTICE = brush(BLACK, WHITE, 0x18, 0x18, 0x24, 0x42, 0x81, 0x81, 0x42, 0x24)
WATER = brush(BLUE, CYAN, 0x48, 0x80, 0x00, 0x48, 0x04, 0x10, 0x02, 0x90)
DEEP_WATER = brush(DARK_GREY, BLUE, 0x12, 0x80, 0x12, 0x08, 0x10, 0x20, 0x10, 0x02)
LOW_PLANTS = brush(DARK_GREY, GREEN, 0xA1, 0x10, 0x40, 0xA0, 0x18, 0x01, 0x04, 0x0A)
SPRAY = brush(BLUE, None, 0x30, 0x48, 0x84, 0x03, 0x03, 0x84, 0x48, 0x30)


@dataclass(frozen=True)
class Surface:
    """An area, by its type if the program has several. Any that isn't here has never been seen."""

    fills: dict
    line: tuple = BLACK


SURFACES = {
    "Road": Surface({0: solid(BLACK)}),
    "Sidewalk": Surface({0: solid(GREY)}),
    "Driveway": Surface({0: solid(GREY)}),
    "Ground Cover": Surface({0: LOW_PLANTS}, DARK_GREY),
    "Lawn": Surface({0: solid(GREEN)}, DARK_GREY),
    "Patio": Surface({0: solid(GREY), 1: BRICKS}),
    "Walkway": Surface({2: BRICKS}),
    "Stairs": Surface({0: TIMBER}),
    "Raised Bed": Surface({0: solid(CRIMSON)}),
    "Planting Bed": Surface({0: solid(CRIMSON)}),
    "Planter Box": Surface({0: solid(CRIMSON)}),
    "Arbor": Surface({0: LATTICE}),
    "Deck": Surface({0: BOARDS}),
    "Bench": Surface({0: BOARDS}),
    "Pool": Surface({0: WATER}, DARK_GREY),
    "Pond": Surface({0: DEEP_WATER}, DARK_GREY),
}
STRIPS = {
    "Retaining Wall": {2: GREY},
    "Garden Wall": {0: CRIMSON},
    "Edging": {2: CRIMSON},
    "Fence": {1: OLIVE, 3: DARK_GREY},
    "Gate": {0: YELLOW},
    "Trellis": {0: OLIVE},
}
WIRES = {"Overhead Utility": BLUE, "Underground Utility": GREEN}
ROOFED = "House", "Garage", "Shed"
PLANTED = "Plant", "Vine", "Hedge"
ON_WALL = {"Door": OLIVE, "Garage Door": OLIVE, "Window": WHITE, "Steps": WHITE, "Downspout": WHITE}
SUNLIT = 1, 0.97, 0.93, 0.88  # how bright the left, top, bottom and right sides of a roof are

# Dots of the screen to a foot, in a window that shows a plot of 100 by 80 feet.
ZOOM = 5.375

# The plants that are only a shape. The others are in a book of 437, which comes with the program.
PLANTS = {
    161: "Arching shrub",
    162: "Broad-spreading tree",
    163: "Columnar tree",
    164: "Ground cover",
    165: "Hedge",
    166: "Horizontal shrub",
    167: "Irregular tree",
    168: "Mounded shrub",
    169: "Pyramidal shrub",
    170: "Oval tree",
    171: "Prostrate shrub",
    172: "Pyramidal tree",
    173: "Round shrub",
    174: "Round tree",
    175: "Trailing shrub",
    176: "Vase shrub",
    177: "Vase tree",
    178: "Vine",
    179: "Weeping tree",
}

# What the writer makes: the program's number for when it draws each kind, and the one for the menu that hides it.
KINDS = {
    "Lawn": (0, 1),
    "Planting Bed": (2, 1),
    "Edging": (5, 1),
    "Driveway": (7, 1),
    "Road": (8, 1),
    "Pond": (12, 1),
    "Pool": (13, 1),
    "Garden Wall": (25, 1),
    "Bubble": (42, 16),
    "Note": (45, 16),
}
GROUND = {
    "Lawn": GREEN,
    "Planting Bed": CRIMSON,
    "Driveway": GREY,
    "Road": BLACK,
    "Pond": BLUE,
    "Pool": CYAN,
}
WET = "Pond", "Pool"
