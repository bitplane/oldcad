"""Numbers that mean something in CADKEY."""

from oldcad.model.shapes import Colour, Pen

UNITS = "in", "mm", "ft", "cm", "yd", "m"
BLACK = (0, 0, 0)
# The first colours of a new part, for a pattern, which doesn't have any. A part can have 256 of its own.
COLOURS = dict(
    enumerate(
        (
            BLACK, (0, 255, 0), (255, 0, 0), (160, 96, 0), (255, 255, 0), (0, 255, 255), (255, 0, 255), (96, 96, 96),
            (0, 0, 255), (160, 160, 255), (160, 255, 160), (160, 255, 255), (255, 160, 160), (255, 160, 255),
            (160, 160, 160), (255, 255, 255),
        )
    )
)  # fmt: skip
# The dashes of each type of line, in dots of the screen, whatever the scale is. They begin with a part of a gap.
SOLID = 1
STYLES = {
    SOLID: (),
    2: (0, 5, 6, 1),
    3: (0, 5, 30, 6, 6, 1),
    4: (0, 3, 16, 12, 8, 12, 8, 5),
}
WIDTHS = 1, 3, 5, 7, 9, 11, 13, 15
PENS = range(1, 9)
OPEN, FILLED, SLASH, DOT = range(4)  # what's on the end of a dimension's line
USUAL = 1  # the colour of something without one
BETWEEN = 0.6  # the usual space between two lines of text, in heights
MOST_RULES = 5000  # lines in one piece of hatching
HALF = 6  # an arrow is this many times as long as half its width, and so are a slash and a dot
TALL = 0.5  # how wide a letter is for its height, and the space that it's in
MATERIALS = {1: "iron", 6: "brass"}


def palette(record):
    """The red, green and blue of each colour, as the file has them."""
    parts = [record.body[place : place + 4] for place in range(4, min(len(record.body), 4 + 4 * 256) - 3, 4)]
    return {part[0]: tuple(part[1:]) for part in reversed(parts)}


def pen(record, colours):
    """How the lines of an object look."""
    return look(record.colour, record.style, record.width, colours)


def look(colour, style, width, colours):
    return Pen(max(1, width), STYLES.get(style, ()), colour=ink(colour, colours))


def ink(number, colours):
    """A colour of a line, as there are only 16 of them, and they're always the same."""
    return Colour(number, COLOURS[number % len(COLOURS)])


def paint(number, colours):
    """A colour of an area, which can be one that the part has for itself."""
    if number < len(COLOURS):
        return Colour(number, COLOURS[number])
    return Colour(number, colours.get(number, (255, 255, 255)))
