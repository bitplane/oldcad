"""Our pictures against the program's window, showing the same drawings."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops

import oldcad
from oldcad.shared import raster
from tests.pictures import wrong_pixels

FINE = Path(__file__).parents[1] / "data" / "risccad-8" / "fine"
SCALE = 5  # pixels to a millimetre
# How many pixels in a thousand can be wrong. The program's texts and arrows are a little thinner than ours.
SHOWN = {
    "arc-270deg": 1,
    "circle": 1,
    "dim-diameter-internal": 1,
    "dim-linear-internal": 1,
    "dim-pointer-4-bubble": 1,
    "dim-vertical-external": 1,
    "hatch-ring": 1,
    "line-style-2": 1,
    "line-style-4": 1,
    "line-thickness-1p3": 1,
    "objects": 1,
    "one-of-everything": 1,
    "setup-paper-colour": 1,
    "symbol-resistor-30deg": 1,
    "text-angle-30": 2,
    "two-layers": 1,
}


def ink(picture, paper):
    return (
        ImageChops.difference(picture, Image.new("RGB", picture.size, paper))
        .convert("L")
        .point(lambda v: 255 * (v > 12))
    )


@pytest.mark.parametrize("name", SHOWN)
def test_pictures_are_like_the_programs(name, monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)
    drawing = oldcad.read(FINE / f"{name},020")
    with Image.open(FINE / "pictures" / f"{name}.png") as screen:
        theirs = ink(screen.convert("RGB"), drawing.paper)
    size = tuple(round(length * SCALE) for length in drawing.millimetres)
    ours = ink(raster.render(drawing, size, (SCALE, SCALE), 1 / SCALE), drawing.paper)
    # The screens were cut down to what's drawn, so that's what puts them in the same place.
    left, top = (a - b for a, b in zip(ours.getbbox()[:2], theirs.getbbox()[:2], strict=True))
    places = [(left + x, top + y) for x in range(-2, 3) for y in range(-2, 3)]
    wrong = min(wrong_pixels(ours.crop((x, y, x + theirs.width, y + theirs.height)), theirs) for x, y in places)
    assert wrong <= SHOWN[name]


def test_the_picture_of_a_whole_drawing():
    drawing = oldcad.read(FINE.parent / "coach,020")
    picture, missing = raster.draw(drawing, size=(840, 594))
    assert (picture.size, missing) == ((840, 594), [])
    colours = {colour for _, colour in picture.getcolors(100000)}
    assert {(255, 255, 255), (221, 0, 0), (0, 0, 0)} <= colours
