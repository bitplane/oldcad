"""Compares where things are in a picture with the program's own screen."""

from pathlib import Path

import pytest
from PIL import Image

import oldcad
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data" / "designworkshop"
LINE = (127, 0, 0)  # on the screen, for something red
WINDOW = (66, 50, 440, 430)


@pytest.mark.parametrize("name", ("colour", "corner", "open-e", "poly", "trim2", "phase"))
def test_the_first_view_is_the_same(name):
    """Every line that we'd draw is on the screen, in the window that the program opened the model in.

    It's stretched there, as the window isn't as wide as the program thinks.
    """
    screen = Image.open(DATA / "fine" / "screen" / f"{name}.png").convert("RGB").crop(WINDOW)
    drawing = oldcad.read(DATA / "fine" / f"{name}.dw")
    turn = drawing.views[1].turn
    edges = [edge for found in drawing.walk() for edge in found.shape.edges]
    seen = [[turn.point(point)[:2] for point in edge] for edge in edges]
    red = {(x, y) for x in range(screen.width) for y in range(screen.height) if screen.getpixel((x, y)) == LINE}
    places = []
    for axis, way in ((0, 1), (1, -1)):
        ours = [point[axis] * way for edge in seen for point in edge]
        theirs = [point[axis] for point in red]
        size = (max(theirs) - min(theirs)) / (max(ours) - min(ours))
        places.append((size * way, min(theirs) - min(ours) * size))
    (wide, left), (high, top) = places
    for (ax, ay), (bx, by) in seen:
        for share in range(11):
            x = (ax + (bx - ax) * share / 10) * wide + left
            y = (ay + (by - ay) * share / 10) * high + top
            assert any((round(x) + i, round(y) + j) in red for i in (-1, 0, 1) for j in (-1, 0, 1)), (x, y)


def test_the_shelter():
    """Its colours are where they are on the screen, with the shading on."""
    image = raster.draw(oldcad.read(DATA / "13-shelter.dw"), (480, 400))[0]
    red, green, blue = image.getpixel((240, 60))
    assert red > 2 * green
    assert red > 2 * blue
    # The window in the back wall lets the paper through, and the wall is beside it.
    assert image.getpixel((270, 130)) == (255, 255, 255)
    assert image.getpixel((365, 180)) not in ((255, 255, 255), (0, 0, 0))


def test_nothing_is_missing():
    for path in DATA.rglob("*.dw"):
        drawing = oldcad.read(path)
        assert raster.missing_parts(drawing) == []
        assert drawing.notes == []
