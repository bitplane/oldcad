"""Curves, and moving things about."""

import itertools
import math

import pytest

from oldcad.model import shapes
from oldcad.model.shapes import Arc, Area, Bezier, BSpline, Conic, Ellipse, Fill, Line, Outline, Pen, Place, Text
from oldcad.shared import curves

PEN = Pen()
FINE = 1e-4


def close(points, others, within=FINE):
    assert len(points) == len(others)
    assert max(math.dist(a, b) for a, b in zip(points, others, strict=True)) <= within


def distances(shape, centre=(0, 0)):
    return [math.dist(point, centre) for point in curves.flatten(shape, FINE)]


def test_quarter_circles_from_three_kinds_of_curve():
    corner = math.sqrt(0.5)
    conic = Conic((1, 0), (1, 1), (0, 1), corner, PEN)
    spline = BSpline([(1, 0), (1, 1), (0, 1)], PEN, 2, (0, 0, 0, 1, 1, 1), (1, corner, 1))
    for shape in (conic, spline):
        assert distances(shape) == pytest.approx([1] * len(distances(shape)))
        close(curves.flatten(shape, FINE)[::1000], [(1, 0)])
    k = 0.5522847498
    bezier = Bezier([(1, 0), (1, k), (k, 1), (0, 1), (-k, 1), (-1, k), (-1, 0)], PEN)
    assert max(abs(distance - 1) for distance in distances(bezier)) < 3e-4


def test_an_even_b_spline_goes_between_the_middles_of_its_sides():
    points = curves.flatten(BSpline([(0, 0), (2, 0), (2, 2), (4, 2)], PEN, 2), FINE)
    close([points[0], points[-1]], [(1, 0), (3, 2)])
    assert min(math.dist(point, (2, 1)) for point in points) < FINE


@pytest.mark.parametrize("tolerance", [1, 1e-2, 1e-5])
def test_curves_are_as_close_as_asked(tolerance):
    shape = Bezier([(0, 0), (0, 10), (10, 10), (10, 0)], PEN)
    exact = [(30 * t * t * (1 - t) + 10 * t**3, 30 * t * (1 - t)) for t in (step / 1000 for step in range(1001))]
    curve = curves.flatten(shape, tolerance)
    assert all(
        min(curves.geometry._distance(point, a, b) for a, b in itertools.pairwise(curve)) <= tolerance * 1.01
        for point in exact[::50]
    )


def test_an_outline_joins_lines_and_curves():
    slot = Outline(
        [
            Line([(0, 0), (4, 0)], PEN),
            Arc((4, 1), 1, -math.pi / 2, math.pi / 2, PEN),
            Line([(4, 2), (0, 2)], PEN),
            Arc((0, 1), 1, math.pi / 2, 3 * math.pi / 2, PEN),
        ],
        PEN,
        closed=True,
    )
    points = curves.flatten(slot, FINE)
    area = sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(points, [*points[1:], points[0]], strict=True)) / 2
    assert area == pytest.approx(8 + math.pi, abs=1e-3)


PLACES = [
    Place.at((5, 6)),
    Place.at((5, 6), (2, 2), 0.7),
    Place.at((5, 6), (2, 2), 0.7, mirrored=True),
    Place.at((5, 6), (3, 0.5), -2),
    Place((1, 2, 0), (1, 0, 0), (0.8, 1, 0)),
    Place((1, 2, 3), (1, 0, 0), (0, 0.6, 0.8), (0, -0.8, 0.6)),
]
SHAPES = [
    Line([(0, 0), (3, 1), (2, 2)], PEN, closed=True),
    Arc((1, 2), 3, 0.5, 2.5, PEN),
    Arc((1, 2), 3, 2.5, 0.5, PEN),
    Ellipse((1, 2), (3, 1), 0.4, 0.5, 5, PEN),
    Bezier([(0, 0), (1, 3), (4, 3), (3, 0)], PEN),
    Conic((0, 0), (1, 3), (4, 0), 2, PEN),
]


@pytest.mark.parametrize("place", PLACES)
@pytest.mark.parametrize("shape", SHAPES)
def test_moving_a_shape_moves_its_points(shape, place):
    there = curves.flatten(curves.moved(shape, place, FINE), FINE)
    here = [place.point(point) for point in curves.flatten(shape, FINE)]
    ends = math.dist(here[0], there[0]), math.dist(here[-1], there[-1])
    assert max(ends) < 1e-6
    middle = there[len(there) // 2]
    assert min(math.dist(middle, point) for point in here) < 0.1


def test_what_stays_a_curve():
    arc = SHAPES[1]
    kinds = [type(curves.moved(arc, place, FINE)) for place in PLACES]
    assert kinds == [Arc, Arc, Arc, Ellipse, Ellipse, Line]


def test_places_in_places():
    inner, outer = PLACES[2], PLACES[4]
    point = outer.point(inner.point((3, 4)))
    assert inner.inside(outer).point((3, 4)) == pytest.approx(point)
    assert (inner.mirrored, inner.even, inner.scale) == (True, True, pytest.approx((2, 2)))
    assert not outer.square


def test_moving_text():
    text = Text((1, 0), "A", "", 2, 1, angle=0.5)
    found = curves.moved(text, Place.at((5, 5), (3, 3), 0.25, mirrored=True), FINE)
    assert (found.height, found.width, found.angle, found.mirrored) == (
        pytest.approx(6),
        pytest.approx(3),
        pytest.approx(-0.25),
        True,
    )
    paper = curves.moved(Text((1, 0), "A", "", 2, 1, on_paper=True), Place.at((0, 0), (3, 3)), FINE)
    assert (paper.height, paper.width) == (2, 1)


def test_moving_an_area_keeps_its_curves():
    area = Area([Arc((0, 0), 2, 0, math.tau, PEN), [(0, 0), (1, 0), (0, 1)]], Fill())
    found = curves.moved(area, Place.at((1, 1), (2, 2)), FINE)
    assert (found.boundaries[0].radius, found.boundaries[1][1]) == (4, (3, 1))
    assert isinstance(area.boundaries[0], shapes.Arc)


def test_what_is_far_away_is_smaller():
    place = Place(eye=(0, 0, 100))
    assert place.point((10, 20, 0)) == pytest.approx((10, 20, 0))
    assert place.point((10, 20, -100)) == pytest.approx((5, 10, -50))
    assert place.point((10, 20, 50)) == pytest.approx((20, 40, 100))
    # From an eye that's to one side, things go towards that.
    assert Place(eye=(10, 0, 100)).point((0, 0, -100)) == pytest.approx((5, 0, -50))


def test_places_that_you_are_close_to():
    inner, outer = PLACES[2], Place((1, 2, 3), (1, 0, 0), (0, 0.6, 0.8), (0, -0.8, 0.6), eye=(1, 1, 50))
    assert inner.inside(outer).point((3, 4, 5)) == pytest.approx(outer.point(inner.point((3, 4, 5))))
    text = curves.moved(Text((10, 0, -100), "A", "", 2, 1), Place(eye=(0, 0, 100)), FINE)
    assert (text.position[:2], text.height) == (pytest.approx((5, 0)), pytest.approx(1))
    circle = curves.moved(Arc((10, 0, -100), 4, 0, math.tau, PEN), Place(eye=(0, 0, 100)), FINE)
    assert (type(circle), circle.radius) == (Arc, pytest.approx(2))
    leaning = curves.moved(SHAPES[4], outer, FINE)
    assert leaning.points[-1] == pytest.approx(outer.point((3, 0)))
