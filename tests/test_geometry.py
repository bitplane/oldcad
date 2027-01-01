import itertools
import math

import pytest

from oldcad.shared import geometry

SQUARE = [(0, 0), (10, 0), (10, 10), (0, 10), (0, 0)]


def rounded(points):
    return [tuple(round(value, 6) + 0 for value in point) for point in points]


def test_ellipses_stay_within_the_tolerance():
    points = geometry.flatten_ellipse((5, 5), (100, 100), 0, 0, math.tau, 0.1)
    assert points[0] == (105, 5)
    middles = [((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) for a, b in itertools.pairwise(points)]
    assert min(math.dist(middle, (5, 5)) for middle in middles) > 99.89
    assert len(points) < 80


def test_ellipses_turn_and_can_go_backwards():
    points = geometry.flatten_ellipse((0, 0), (20, 10), math.pi / 2, math.pi / 2, 0, 1)
    assert rounded([points[0], points[-1]]) == [(-10, 0), (0, 20)]
    # Going round more than once doesn't make any more.
    assert len(geometry.flatten_ellipse((0, 0), (9, 9), 0, 0, 1e9, 1)) < 20
    assert len(geometry.flatten_ellipse((0, 0), (1e12, 1), 0, 0, 6, 1e-9)) == geometry.MOST_STEPS + 1


def test_splines():
    assert geometry.flatten_spline([(0, 0), (5, 5)], False, 0.1) == [(0, 0), (5, 5)]
    # Through the corners of a square and back, they're all the same circle.
    circle = geometry.flatten_spline(SQUARE, True, 0.01)
    assert all(math.dist(point, (5, 5)) == pytest.approx(math.sqrt(50)) for point in circle)
    assert rounded(geometry.flatten_spline([(0, 0), (4, 0), (8, 0)], False, 0.01))[-1] == (8, 0)


def test_splines_go_evenly_from_one_circle_to_the_next():
    # An open one starts out straight, with no point before it to make a circle with.
    curve = geometry.flatten_spline([(0, 0), (10, 0), (10, 10)], False, 1e-3)
    depth = math.sqrt(50) - 5
    assert min(math.dist(point, (5, -depth / 2)) for point in curve) < 0.1
    assert (10, 0) in curve


def test_follows():
    assert geometry.follows([(0, 0), (5, 0.1), (10, 0), (10, 10)], SQUARE[:3], 0.2)
    assert not geometry.follows([(0, 0), (5, 5), (10, 10)], SQUARE[:3], 0.2)
    assert not geometry.follows([(0, 0), (10, 0)], SQUARE[:3], 0.2)
    assert not geometry.follows([(1, 0), (10, 10)], SQUARE[:3], 0.2)
    assert geometry.follows([(0, 0), (9, 9)], [(0, 0), (0, 0), (9, 9)], 0.1)


def test_dashes():
    line = [(0, 0), (10, 0), (10, 10)]
    dashes = geometry.split_dashes([line], (6, 2), 100)
    assert dashes == [[(0, 0), (6, 0)], [(8, 0), (10, 0), (10, 4)], [(10, 6), (10, 10)]]
    assert geometry.split_dashes([[(0, 0), (7, 0)]], (6, 2), 100) == [[(0, 0), (6, 0)]]
    assert geometry.split_dashes([line], (6, 2), 4) == [line]
    assert geometry.split_dashes([line], (0, 0), 100) == [line]


def test_hatching():
    lines = geometry.hatch_lines([SQUARE], 4, 0, 1000)
    assert [sorted(line) for line in lines] == [[(0, 4), (10, 4)], [(0, 8), (10, 8)]]
    hole = [(4, 0), (6, 0), (6, 10), (4, 10)]
    lines = geometry.hatch_lines([SQUARE, hole], 6, 0, 1000)
    assert [sorted(line) for line in lines] == [[(0, 6), (4, 6)], [(6, 6), (10, 6)]]
    across = geometry.hatch_lines([SQUARE], 5, math.pi / 2, 1000)
    assert rounded(across[0]) in ([(5, 0), (5, 10)], [(5, 10), (5, 0)])
    assert geometry.hatch_lines([SQUARE], 0, 0, 1000) == []
    assert geometry.hatch_lines([SQUARE], 0.9, 0, 1000) == []


def test_wide_lines():
    assert geometry.widen([(0, 0), (0, 0), (10, 0)], 2) == [(0, 1), (10, 1), (10, -1), (0, -1), (0, 1)]
    corner = geometry.widen([(0, 0), (10, 0), (10, 10)], 2)
    assert (9, 1) in rounded(corner)
    assert (11, -1) in rounded(corner)
    # Turning back doesn't leave a long spike.
    assert max(x for x, _ in geometry.widen([(0, 0), (10, 0), (0, 0.1)], 2)) < 12
    # A line that goes nowhere is a dot.
    assert geometry.widen([(3, 3), (3, 3)], 2) == [(2, 2), (4, 2), (4, 4), (2, 4), (2, 2)]
    assert geometry.widen([], 2) == []


def test_wide_line_above_the_paper():
    assert geometry.widen([(0, 0, 5), (10, 0, 7)], 2) == geometry.widen([(0, 0), (10, 0)], 2)
    assert geometry.widen([(3, 3, 0), (3, 3, 9)], 2) == geometry.widen([(3, 3)], 2)


def test_wide_lines_with_round_ends():
    edge = geometry.widen([(0, 0), (10, 0)], 2, 0.01)
    assert min(x for x, _ in edge) == pytest.approx(-1, abs=0.02) and max(x for x, _ in edge) == pytest.approx(
        11, abs=0.02
    )
    for x, y in edge:
        assert math.dist((x, y), (min(10, max(0, x)), 0)) == pytest.approx(1)
    dot = geometry.widen([(3, 3)], 2, 0.01)
    assert len(dot) > 8 and all(math.dist(point, (3, 3)) == pytest.approx(1) for point in dot)
    # Ends that meet have none, as they'd be on top of each other.
    ring = [*SQUARE, SQUARE[0]]
    assert geometry.widen(ring, 1, 0.01) == geometry.widen(ring, 1)


def test_clipping():
    box = 2, 2, 8, 8
    assert geometry.clip_line([(0, 5), (10, 5), (10, 9), (5, 9), (5, 0)], box) == [[(2, 5), (8, 5)], [(5, 8), (5, 2)]]
    assert geometry.clip_line([(3, 3), (4, 4), (5, 3)], box) == [[(3, 3), (4, 4), (5, 3)]]
    assert sorted(geometry.clip_area(SQUARE[:4], box)) == [(2, 2), (2, 8), (8, 2), (8, 8)]
    assert geometry.clip_area([(0, 0), (1, 0), (1, 1)], box) == []


def test_a_circle_too_big_to_count_its_steps():
    assert geometry.turn_steps(1e200, 1, 1e-200) == geometry.MOST_STEPS
