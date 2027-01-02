"""The lines that areas are hatched with."""

import math

import pytest

from oldcad.model.shapes import Area, Fill, Place, Rule
from oldcad.shared import curves, ruling


@pytest.mark.parametrize("dashes", [(), (2, 1)])
@pytest.mark.parametrize("origin", [None, (3, 1)])
def test_lines_on_an_area_go_with_it(dashes, origin):
    """They're the same whether they're drawn and then moved, or moved and then drawn."""
    if dashes and not origin:
        return  # as the dashes would start from another corner
    square = [(0, 0), (20, 0), (20, 20), (0, 20)]
    rule = Rule(0.4, 2, dashes=dashes, shift=0.7 if dashes else 0, origin=origin)
    for place in (Place.at((5, 6), (2, 2), 0.5), Place((1, 2, 0), (3, 1, 0), (0.5, 2, 0)), Place.at((0, 0), (-1, 1))):
        if not origin and place.mirrored:
            continue
        drawn = [[place.point(end)[:2] for end in line] for line in ruling.lines([square], rule, 1)]
        area = curves.moved(Area([square], Fill(rules=(rule,))), place, 0.001)
        again = ruling.lines([[point[:2] for point in area.boundaries[0]]], area.fill.rules[0], 1)
        ends = [sorted(tuple(round(value, 6) + 0.0 for value in end) for end in line) for line in again]
        assert len(ends) > 5
        for line in drawn:
            found = sorted(line)
            near = min(ends, key=lambda other: math.dist(other[0], found[0]) + math.dist(other[1], found[1]))
            assert math.dist(near[0], found[0]) + math.dist(near[1], found[1]) < 1e-4 or math.dist(*found) < 1e-4
