"""What PC-Draft-CAD draws for a dimension. All of it was measured in its prints."""

import math

from oldcad.formats.pcdraftcad import document as raw
from oldcad.formats.pcdraftcad import letters
from oldcad.model.shapes import Dimension, Lines, named

ARROW = 32  # units along and across, and what the side lines leave free and go past the line, on its usual screen
ABOVE = 96  # how far the figures are from the line, for a text of size 1
FINEST = 16  # parts of an inch


def figure(inches, upright=False):
    """A length in feet and inches, with the spaces where the program has them."""
    parts = round(abs(inches) * FINEST)
    feet, parts = divmod(parts, 12 * FINEST)
    whole, parts = divmod(parts, FINEST)
    said = f"{feet}'- {whole}"
    if parts:
        shared = math.gcd(parts, FINEST)
        said += f" {parts // shared:{'>' if upright else '<'}2}/{FINEST // shared}"
    return said + '"'


def dimension(element, scale, size, pen, at):
    """The dimension, and the lines and text for it, given what turns the file's places into the drawing's."""
    upright = element.kind == raw.UP
    along, across = (1, 0) if upright else (0, 1)  # which of a point's numbers is which
    first, second = element.points
    line = element.width
    tall = element.style / raw.UNITS_OF_TEXT

    def point(here, there):
        """A place that's so far along the line, and so far across it."""
        return at((there, here) if upright else (here, there))

    ends = first[along], second[along]
    lines = [[point(ends[0], line), point(ends[1], line)]]
    for here, there, other in ((ends[0], first[across], ends[1]), (ends[1], second[across], ends[0])):
        way = 1 if line >= there else -1
        lines.append([point(here, there + way * ARROW), point(here, line + way * ARROW)])
        inwards = ARROW if other >= here else -ARROW
        lines += [[point(here, line), point(here + inwards, line + side)] for side in (ARROW, -ARROW)]
    said = figure((ends[1] - ends[0]) * scale * size, upright)
    middle = (ends[0] + ends[1]) / 2
    if upright:
        # It's read from below. The program doesn't put it quite in the middle.
        start = middle + (30 * len(said) - 4.5 + letters.MIDDLE) * tall
        base = line + (ABOVE if line >= first[across] else 2 - ABOVE) * tall
    else:
        start = middle + (50 - 25 * len(said) - letters.MIDDLE) * tall
        base = line - ABOVE * tall
    text = letters.text(point(start, base), said, tall * scale, math.pi / 2 if upright else 0, pen)
    kind = "vertical" if upright else "horizontal"
    shape = Dimension(kind, named(("first", "second", "line"), [at(first), at(second), point(ends[0], line)]), pen=pen)
    return shape, [Lines(lines, pen), text]
