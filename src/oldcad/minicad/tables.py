"""What the numbers in MiniCAD+'s records stand for."""

from oldcad.shapes import Colour, Fill

POINT = 25.4 / 72  # millimetres
MIL = 0.0254  # millimetres in the thousandths of an inch that pens are measured in
THIN = 14  # thousandths that are no more than a dot on the screen
CAPITALS = 0.75  # how much of the size of some text its capitals are tall
FONTS = {0: "Chicago", 2: "New York", 3: "Geneva", 4: "Monaco", 20: "Times", 21: "Helvetica", 22: "Courier"}
UNITS = {1: "in", 25.4: "mm", 2.54: "cm", 0.0254: "m", 1 / 12: "ft", 1 / 36: "yd"}  # by how many there are to an inch

NOTHING, WHITE, BLACK, HATCH = 0, 1, 2, 13
# The dots of the patterns that are in our test drawings, from the screen. The first six are in a rendered solid.
DOTS = {
    3: "dd77dd77dd77dd77",
    4: "aa55aa55aa55aa55",
    5: "2288228822882288",
    6: "2200880022008800",
    7: "2000020020000200",
    8: "2000000002000000",
    HATCH: "e070381c0e0783c1",
}
DOTS = {number: tuple(bytes.fromhex(rows)) for number, rows in DOTS.items()}


def _colours():
    """The Mac's usual 256: every mix of 6 levels, and then more reds, greens, blues and greys."""
    levels = range(255, -1, -51)
    mixes = [(red, green, blue) for red in levels for green in levels for blue in levels][:-1]
    more = [level * 17 for level in (14, 13, 11, 10, 8, 7, 5, 4, 2, 1)]
    ramps = [tuple(level if part in (place, 3) else 0 for part in range(3)) for place in range(3) for level in more]
    return tuple(mixes + ramps + [(level,) * 3 for level in more] + [(0, 0, 0)])


COLOURS = _colours()


def colour(number):
    return Colour(number, COLOURS[number])


def fill(pattern, front, back):
    """How something is filled, or None if it isn't."""
    if pattern == NOTHING:
        return None
    if pattern in (WHITE, BLACK):
        return Fill(colour(back if pattern == WHITE else front))
    dots = DOTS.get(pattern, ())
    cover = sum(row.bit_count() for row in dots) / 64 or 0.35
    return Fill(colour(front), "" if dots else f"number {pattern}", cover=cover, back=colour(back), dots=dots)
