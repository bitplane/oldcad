"""Our pictures against MicroCAD's screen with the same diagrams."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter

import oldcad
from oldcad.formats.microcad.convert import UNITS as STEPS
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Text
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data" / "micro-cad"
SIZE = 640, 480
PART = 62, 12, 570, 468  # without the icons, the top line and the program's name
USUAL = 4, 28  # how many pixels can have nothing like them near by: ours first, and then the program's
# Where two lines of the same colour cross or are on top of each other the program shows the paper, and we don't.
CROSSED = {
    "DIAGRAM#.018": 80,
    **{f"fine/DIAGRAM#.{number:03}": 130 for number in range(53, 59)},
    "fine/DIAGRAM#.084": 15,
}
# These were taken with more windows or with lines through the middle, or the dashes start again at each corner.
OTHER = {"DIAGRAM#.014": (5, 40), "fine/DIAGRAM#.076": (40, 25)}
WITHOUT = ("fine/DIAGRAM#.044", "fine/DIAGRAM#.045")
NAMES = [str(path.relative_to(DATA)) for path in sorted([*DATA.glob("DIAGRAM#.*"), *DATA.glob("fine/DIAGRAM#.*")])]


def ours(drawing):
    """A picture with the same dots as the program's screen, whose middle isn't in the middle."""
    view = drawing.source.view
    size = STEPS.get(view.units, ("", 1))[1] * UNITS.get(drawing.unit, 1) * 2.0**view.zoom
    box = tuple(place * size for place in (-352.5, -239.5, 287.5, 240.5))
    frame = raster.frame(drawing)
    frame = raster.Frame(box, frame.turn, frame.solid, 0, 1)
    return raster.render(drawing, SIZE, (1 / size, 1 / size), size, frame)


def ink(picture):
    """What isn't paper."""
    paper = Image.new("RGB", picture.size, picture.getpixel((630, 60)))
    return ImageChops.difference(picture, paper).convert("L").point(lambda level: 255 * (level > 20)).crop(PART)


def missing(one, other):
    """How many pixels of one have nothing near them in the other."""
    return ImageChops.subtract(one, other.filter(ImageFilter.MaxFilter(3))).histogram()[255]


@pytest.mark.parametrize("name", [name for name in NAMES if name not in WITHOUT])
def test_a_picture_is_like_the_screen(name):
    path = DATA / name
    with Image.open(path.parent / "pictures" / f"DIAGRAM-{path.suffix[1:]}.png") as picture:
        theirs = picture.convert("RGB")
    drawing = oldcad.read(path)
    mine = ours(drawing)
    assert mine.getpixel((630, 60)) == theirs.getpixel((630, 60))
    lost = missing(ink(mine), ink(theirs)), missing(ink(theirs), ink(mine))
    most = OTHER.get(name, (CROSSED.get(name, USUAL[0]), USUAL[1]))
    assert all(count <= limit for count, limit in zip(lost, most, strict=True)), lost


def test_colours_are_the_ones_on_the_screen():
    drawing = oldcad.read(DATA / "DIAGRAM#.015")
    with Image.open(DATA / "pictures" / "DIAGRAM-015.png") as picture:
        theirs = picture.convert("RGB")
    lines = [item.shapes[0] for item in drawing.objects if not isinstance(item.shapes[0], Text)]
    for line in lines:
        x, y = line.points[0]
        assert theirs.getpixel((round(x) + 382, 240 - round(y))) == line.pen.colour.rgb
