"""Our pictures against the program's screen, showing the same drawings."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter, ImageOps

import oldcad
from oldcad.formats import drafix
from oldcad.formats.drafix import tables
from oldcad.model import drawing as model
from oldcad.model.shapes import Area, Colour, Fill, Text
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data" / "drafix-atari"
CORNER = 109, 354.5  # where the bottom left of the sheet is on the screen
ZOOM = 28.35 / 25.4  # pixels to a millimetre on paper
WINDOW = 77, 37, 632, 362
CROSS = 334, 182, 367, 215  # the mark in the middle, which turns what's under it white

# How many pixels can have nothing like them near by: ours first and then the program's.
SHOWN = {
    "ARCS": (30, 30),
    "BOX": (0, 0),
    "GUARD": (80, 600),  # it has some letters, and a part in the working group, which is drawn thicker
    "HATCH2": (0, 460),  # the same for the edge of it
    "LINETOOL": (20, 20),
    "SHAPES": (0, 10),
    "fine/ARC0": (5, 5),
    "fine/B1F": (0, 0),
    "fine/CIRC": (5, 5),
    "fine/LAYHID": (0, 0),
    "fine/LT1": (0, 0),
    # The dashes start at another place in the pattern.
    "fine/LT3": (20, 5),
    "fine/LT4": (0, 0),
    "fine/LT5": (0, 0),
    "fine/LT7": (0, 0),
    "fine/MANY256": (0, 0),
    "fine/MKALL": (5, 5),
    "fine/PEN5": (0, 0),
    "fine/SSCALE": (0, 0),
    "fine/SYMMIR": (0, 0),
    "fine/SYMNEST": (0, 0),
    "fine/SYMSC": (0, 0),
}


@pytest.fixture(autouse=True)
def rough(monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)


def screen(name):
    """The dark pixels of a picture of the screen."""
    with Image.open(DATA / f"{name}.png") as picture:
        return ImageOps.invert(picture.convert("L")).point(lambda level: 255 * (level > 128))


def ours_and_theirs(name):
    drawing = oldcad.read(DATA / f"{name}.DWG")
    for item in drawing.everything():
        # The letters are another font, so they're not compared.
        item.shapes = [shape for shape in item.shapes if not isinstance(shape, Text)]
    theirs = ImageChops.subtract(screen(name), screen("fine/EMPTY"))
    frame = raster.frame(drawing)
    left, bottom = -CORNER[0] / ZOOM, -(theirs.height - CORNER[1]) / ZOOM
    frame.box = left, bottom, left + theirs.width / ZOOM, bottom + theirs.height / ZOOM
    ours = raster.render(drawing, theirs.size, (ZOOM, ZOOM), 1 / ZOOM, frame)
    return ImageOps.invert(ours.convert("L")).point(lambda level: 255 * (level > 128)), theirs


def alone(one, other):
    """How many dark pixels have none within a pixel of them in the other picture."""
    left = ImageChops.subtract(one, other.filter(ImageFilter.MaxFilter(3)))
    left.paste(0, CROSS)
    return left.crop(WINDOW).histogram()[255]


@pytest.mark.parametrize("name", SHOWN)
def test_matches_the_screen(name):
    ours, theirs = ours_and_theirs(name)
    grid = ImageChops.lighter(theirs, screen("fine/EMPTY"))
    counts = alone(ours, grid), alone(theirs, ours)
    assert theirs.crop(WINDOW).getbbox()
    assert all(count <= most for count, most in zip(counts, SHOWN[name], strict=True)), counts


def test_where_letters_are():
    """The program's letters are thinner, but they're in the same place and as long."""
    for name in ("fine/NTBASE", "fine/NTC", "fine/NTR", "fine/NTSIZE", "fine/NT2"):
        note = oldcad.read(DATA / f"{name}.DWG").objects[0].shapes[0]
        lines = note.text.split("\n")
        left = note.position[0] - {"left": 0, "centre": note.length / 2, "right": note.length}[note.align]
        bottom = note.position[1] - (len(lines) - 1) * note.line_spacing * note.height
        ours = left, bottom, left + note.length, note.position[1] + note.height
        inch = ZOOM * 25.4
        # The middle of the sheet is 0, 0.
        across, down = CORNER[0] + 8.5 * inch, CORNER[1] - 5.5 * inch
        box = across + ours[0] * inch, down - ours[3] * inch, across + ours[2] * inch, down - ours[1] * inch
        marks = ImageChops.subtract(screen(name), screen("fine/EMPTY"))
        marks.paste(0, CROSS)
        # The program puts a dot after the last letter.
        found = marks.crop((*WINDOW[:2], round(box[2]) + 1, WINDOW[3])).getbbox()
        found = [found[place] + WINDOW[place % 2] for place in range(4)]
        assert found == pytest.approx(box, abs=3), name


def test_what_is_on_top():
    """Something white hides what was drawn before it."""
    square = [(0, 0), (4, 0), (4, 4), (0, 4)]
    white, black = (Fill(Colour(number, tables.PENS[number])) for number in (0, 1))
    dark = []
    for fills in ((black, white), (white, black)):
        objects = [model.Object(number, "", 0, shapes=[Area([square], fill)]) for number, fill in enumerate(fills, 1)]
        again = drafix.read(drafix.write(model.Drawing("test", objects, "in"))[0])
        picture, _ = raster.draw(again, (170, 110))
        dark.append(picture.convert("L").histogram()[0])
    assert dark[0] == 0
    assert dark[1] == pytest.approx(40 * 40, rel=0.1)
