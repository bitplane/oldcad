"""Shapes with some depth."""

import itertools
import math

import pytest

from oldcad import solids
from oldcad.hiding import Piece, back_to_front
from oldcad.shapes import Arc, Line, Pen

PEN = Pen()
SQUARE = Line([(1, 0), (2, 0), (2, 1), (1, 1)], PEN, True)


def volume(mesh):
    """How much is inside, which is only right if every face looks outwards."""
    total = 0
    for face in mesh.faces:
        a, *others = (mesh.points[place] for place in face)
        for b, c in itertools.pairwise(others):
            total += sum(a[n] * (b[n - 2] * c[n - 1] - b[n - 1] * c[n - 2]) for n in range(3)) / 6
    return total


def test_extrusions():
    mesh = solids.Extrusion(SQUARE, (0, 0, 3)).mesh(0.01)
    assert (len(mesh.points), len(mesh.faces), len(mesh.edges)) == (8, 6, 12)
    assert volume(mesh) == pytest.approx(3)
    tube = solids.Extrusion(Arc((0, 0), 1, 0, math.tau, PEN), (0, 0, 2)).mesh(1e-4)
    assert volume(tube) == pytest.approx(math.tau, rel=1e-3)
    assert sum(map(sum, tube.sides())) == 4 * (len(tube.faces) - 2)  # only its two rims, from both sides
    wall = solids.Extrusion(Line([(0, 0), (1, 0), (1, 1)], PEN), (0, 0, 1)).mesh(0.01)
    assert len(wall.faces) == 2


@pytest.mark.parametrize("end", [math.tau, math.pi, -math.pi / 2])
def test_turned_outlines(end):
    mesh = solids.Turned(SQUARE, (0, 0), (0, 1), 0, end).mesh(1e-4)
    # The middle of the square goes round a circle of 1.5.
    assert abs(volume(mesh)) == pytest.approx(1.5 * abs(end), rel=1e-3)


def test_a_turned_outline_with_flat_sides():
    mesh = solids.Turned(SQUARE, (0, 0), (0, 1), step=math.pi / 3).mesh(1)
    assert (len(mesh.points), len(mesh.faces)) == (24, 24)


def test_the_other_half():
    half = solids.Extrusion(SQUARE, (0, 0, 3)).mesh(0.01)
    other = solids.mirrored(half, (0, 0, 0), (5, 0, 0))
    assert volume(other) == pytest.approx(3)
    assert min(x for x, _, _ in other.points) == -2


def test_the_order_of_many_faces():
    pieces = [
        Piece([(0, 0, z / 50), (1, 0, z / 50), (0, 1, z / 50)], [True] * 3, z) for z in sorted(range(50), key=str)
    ]
    assert [piece.look for piece in back_to_front(pieces)] == list(range(50))


def test_sides_that_are_left_out():
    points = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)]
    mesh = solids.Mesh(points, [[0, 1, 2], [0, 2, 3]], hidden=[[False, False, True], [True, False, True]])
    assert mesh.edges == [[(0, 0, 0), (1, 0, 0)], [(1, 0, 0), (1, 1, 0)], [(1, 1, 0), (0, 1, 0)]]
    # The same faces keep the same sides in a mirror.
    other = solids.mirrored(mesh, (0, 0, 0), (1, 0, 0))
    assert {frozenset((-x + 0.0, y) for x, y, _ in edge) for edge in other.edges} == {
        frozenset((x, y) for x, y, _ in edge) for edge in mesh.edges
    }
