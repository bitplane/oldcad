"""Our pictures against the program's own front view, which has (0, 0) in the middle."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops

import oldcad
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data" / "anim8or"
BLUE = 15  # how much more of it than of red there is in the paper and its grid, at least

LABELS = 40, 20, 440, 300  # inside the words in the corners of the view


def shape_of(picture):
    """Where it isn't as blue as the paper and the grid on that."""
    red, _, blue = picture.split()
    return ImageChops.subtract(blue, red).point(lambda level: 255 * (level < BLUE))


def pair(name, scale, size):
    """The same part of the program's picture and ours."""
    path = DATA / f"{name}.an8"
    with Image.open(path.parent / "pictures" / f"{path.stem}.png") as picture:
        theirs = picture.convert("RGB").crop((0, 0, *size))
    drawing = oldcad.read(path)
    frame = raster.frame(drawing)
    across, up = (length / 2 / scale for length in size)
    frame.box = -across, -up, across, up
    return raster.render(drawing, size, (scale, scale), 1 / scale, frame), theirs


@pytest.mark.parametrize(
    "name",
    [
        "cube-base",
        "cube-red",
        "cube-tall",
        "cube-mesh-pointmoved",
        "cube-mesh-faceextruded",
        "cylinder-base",
        "group-cube-sphere",
        "ngon-fill",
        "sphere-base",
        "sphere-d60",
        "sphere-geodesic",
        "sphere-moved-x10",
        "two-objects",
        "tetrahedron",
    ],
)
def test_has_the_same_shape(name):
    ours, theirs = (shape_of(picture.crop(LABELS)).getbbox() for picture in pair(name, 2.4, (480, 338)))
    assert all(abs(a - b) <= 2 for a, b in zip(ours, theirs, strict=True))


@pytest.mark.parametrize("name", ["mat-green", "mat-emissive-green", "mat-weights", "mat-file-tab"])
def test_colours(name):
    ours, theirs = (picture.getpixel((110, 80)) for picture in pair(f"fine/{name}", 1.2, (240, 168)))
    assert all(abs(a - b) <= 60 for a, b in zip(ours, theirs, strict=True))
