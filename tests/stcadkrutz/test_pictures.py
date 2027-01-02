"""Our pictures against the screen of ST-CAD, with the whole sheet in its window.

Its fonts there could only be level and have their usual width, and the crosses of points were missing. All its lines are
thin on the screen, and a dimension's arrows are too small for it.
"""

from dataclasses import replace
from pathlib import Path

import pytest
from PIL import Image, ImageDraw

import oldcad
from oldcad.shared import raster
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data" / "st-cad"
EDGE = 40, 2, 835, 564  # where the sheet is, which has an edge of dashes that isn't ours
EDGES = {"16SCALE": (238, 2, 635, 564), "sheet-a4-upright": (238, 1, 635, 563)}
WRONG = 0.1  # pixels in a thousand
WORDED = 2  # for texts, as its font has other letters
TEXTS = {"08TEXT1": 5, "09TEXT2": 7}  # with some that are turned or wide
OTHERS = {"07PENS": 0.4, "13FILLS": 6}  # where a dash ends, and dots for a pale area
SHOWN = ["02LINES", "03CIRCLE", "06LAYERS", "07PENS", "10DIMS", "11DIMS2", "12DIMS3", "13FILLS", "14HATCH", "15SYMBOL"]
SHOWN += ["18COPIES", "20DOOR", "21FLANGE", "22EDIT", *TEXTS]


def thin(shape):
    """A shape with a line that's as thin as they all are on the screen."""
    return replace(shape, pen=replace(shape.pen, width=0)) if getattr(shape, "pen", None) else shape


@pytest.mark.parametrize("name", SHOWN)
def test_a_picture_is_like_the_screen(name):
    with Image.open(DATA / "screen" / f"{name}.png") as picture:
        theirs = picture.convert("L")
    drawing = oldcad.read(DATA / f"{name}.DVG")
    for item in drawing.everything():
        item.shapes = [thin(shape) for shape in item.shapes]
        item.drawn = item.drawn and [thin(shape) for shape in item.drawn]
    left, top, right, bottom = EDGES.get(name, EDGE)
    wide, tall = drawing.front.size
    dots = (right - left) / wide, (bottom - top) / tall
    low = (bottom + 0.5 - theirs.height) / dots[1]
    box = (-(left + 0.5) / dots[0], low, (theirs.width - left - 0.5) / dots[0], low + theirs.height / dots[1])
    frame = raster.frame(drawing)
    ours = raster.render(drawing, theirs.size, dots, 1 / dots[0], raster.Frame(box, frame.turn, frame.solid))
    pictures = []
    for picture in (ours.convert("L"), theirs):
        pen = ImageDraw.Draw(picture)
        pen.rectangle([(left - 1, top - 2), (right + 1, bottom + 1)], outline=255, width=3)
        pen.rectangle([(0, 0), (picture.width - 1, picture.height - 1)], outline=255, width=3)
        pictures.append(picture)
    has_words = any(type(seen.shape).__name__ == "Text" for seen in drawing.walk())
    assert wrong_pixels(*pictures) <= {**TEXTS, **OTHERS}.get(name, WORDED if has_words else WRONG)
