"""Solids that are only an outline that goes straight up."""

from oldcad.model.solids import Mesh
from oldcad.shared.prisms import prisms

SIDES = [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]


def box(x=0, low=0, high=2, lean=0):
    return [(x + a + lean * (z == high), b, z) for z in (low, high) for a, b in ((0, 0), (3, 0), (3, 1), (0, 1))]


def area(outline):
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(outline, [*outline[1:], outline[0]], strict=True))) / 2


def test_a_box():
    ((outline, low, high),) = prisms(Mesh(box(1, 2, 5), SIDES))
    assert (sorted(point[:2] for point in outline), low, high) == ([(1, 0), (1, 1), (4, 0), (4, 1)], 2, 5)


def test_parts_that_are_apart():
    faces = [*SIDES, *([number + 8 for number in face] for face in SIDES)]
    found = list(prisms(Mesh([*box(), *box(10, 0, 4, lean=1)], faces)))
    assert len(found) == 2
    assert found[0][1:] == (0, 2)
    assert found[1][0] is None
    assert len(found[1][1]) == 6, "one that leans only has its faces"
