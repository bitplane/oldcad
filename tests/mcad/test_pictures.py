"""Our pictures against mCAD's screen with the same drawings."""

import math
from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter

import oldcad
from oldcad.formats.mcad import tables
from oldcad.shared import raster

OURS = Path(__file__).parents[1] / "data" / "mcad-amiga"
SHOWN = sorted(path for path in (OURS / "fine").glob("*.cad") if path.with_suffix(".png").exists())
SHOWN = [path for path in SHOWN if path.stem != "LINEVERT"]  # which stopped the program
ACROSS = 640  # dots of the screen that a drawing is fitted in, if it isn't too tall
WIDER = 1.21  # that things are in these pictures, as the dots of that screen aren't square
NEAR = 7  # pixels across that a line can be off in, as each has its own way to round
FAINT = 30  # how different a colour is from the paper, at least. The grid is less


def ink(picture):
    """What isn't paper or the grid."""
    flat = Image.new("RGB", picture.size, tables.PAPER)
    red, green, blue = ImageChops.difference(picture.convert("RGB"), flat).split()
    apart = ImageChops.lighter(ImageChops.lighter(red, green), blue).point(lambda level: 255 * (level > FAINT))
    return apart


def missing(one, other):
    """How many pixels of one have nothing near them in the other."""
    return ImageChops.subtract(one, other.filter(ImageFilter.MaxFilter(NEAR))).histogram()[255]


@pytest.mark.parametrize("path", SHOWN, ids=lambda path: path.stem)
def test_a_picture_is_like_the_program(path):
    with Image.open(path.with_suffix(".png")) as picture:
        theirs = ink(picture)
    # There's a border, and a dot for the pointer that's always in the same place.
    for box in ((0, 0, 2, 720), (0, 0, 922, 2), (920, 0, 922, 720), (0, 718, 922, 720), (540, 543, 551, 549)):
        theirs.paste(0, box)
    theirs = theirs.crop(theirs.getbbox())
    drawing = oldcad.read(path)
    drawing.objects = [
        item for item in drawing.objects if item.children or item.shapes[0].pen.colour.number not in (0, 2)
    ]
    frame = raster.frame(drawing)
    pixels = 900 / max(frame.millimetres)
    size = tuple(round(length * pixels) for length in frame.millimetres)
    # A dot is as long as it is in the program, for the dashes.
    dot = frame.millimetres[0] / (1 + 2 * raster.BORDER) / ACROSS
    ours = ink(raster.render(drawing, size, (pixels, pixels), dot, frame))
    ours = ours.crop(ours.getbbox())
    if min(theirs.size) > NEAR:
        assert ours.width / ours.height == pytest.approx(theirs.width / theirs.height / WIDER, rel=0.02)
    ours = ours.resize(theirs.size).point(lambda level: 255 * (level > 0))
    lost = missing(ours, theirs), missing(theirs, ours)
    print(path.stem, lost)
    assert max(lost) <= 15, lost


def test_the_colours_are_the_ones_on_its_screen():
    """There's a line in each pen, up the screen. They're all mixed with some of the paper, as the picture was resized."""
    with Image.open(OURS / "fine" / "PENS.png") as picture:
        column = picture.convert("RGB").crop((300, 0, 301, 540))
    for number in range(3, 16):
        middle = round(510 - (number - 1) * 35.45)
        near = [column.getpixel((0, y)) for y in range(max(0, middle - 3), middle + 4)]
        rgb = max(near, key=lambda colour: math.dist(colour, tables.PAPER))
        shares = [share / 100 for share in range(50, 101)]
        mixes = [
            [round(a * share + b * (1 - share)) for a, b in zip(tables.PENS[number], tables.PAPER, strict=True)]
            for share in shares
        ]
        assert min(math.dist(rgb, mix) for mix in mixes) < 30, number
