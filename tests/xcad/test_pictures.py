"""Our pictures against the ones that X-CAD 2000 made from the same drawings."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter, ImageOps

import oldcad.pillow

DATA = Path(__file__).parents[1] / "data" / "xcad"
# How many pixels in a thousand can be wrong in what it printed.
PRINTED = {
    "lines": 1.5,  # a dash is half as long when it's printed as it is on the screen
    "softfonts": 1,
    "curves": 1,
    "fills": 2.5,
    "text": 0.5,
    "paragraphs": 0.5,
    "symbols": 0.1,
    "edited": 0.1,
    "upright": 1.5,  # the bottom of the sheet is on another page
    "inches": 1.5,
    "viewports": 0.1,
    "dimensions": 1,
    "labels": 0.5,
    "windpump": 3.5,  # has no blank rows, so it's all one block and only fits to the nearest pixel
}
# The same, in what it showed on the screen, where there are half as many rows.
SCREEN = {
    "lines": 7,
    "softfonts": 4,
    "curves": 3,  # has a dashed line
    "fills": 3,
    "text": 1.5,  # has marks for construction points
    "paragraphs": 0.5,
    "symbols": 3.5,  # has marks for the origins of symbols
    "layers": 2.5,  # has thick lines, which are a row away
    "edited": 0.5,
    "upright": 0.5,
    "inches": 0.5,
    "viewports": 0.5,
    "dimensions": 0.5,
    "labels": 0.5,
    "small": 0.5,
    "windpump": 0.5,
}
# The same, in drawings saved without strokes. There are more in the ones that need X-CAD's letters.
PLAIN = {"softfonts": 0.5, "curves": 0.1, "fills": 0.5}


@pytest.fixture(autouse=True)
def rough(monkeypatch):
    """Draw as X-CAD does, without smooth edges."""
    monkeypatch.setattr(oldcad.pillow, "SUPERSAMPLE", 1)


def wrong_pixels(ours, theirs, tolerance=128):
    """How many pixels in a thousand are lighter or darker than anything next to them in the other picture."""
    counts = []
    for one, other in ((ours, theirs), (theirs, ours)):
        darker = ImageChops.subtract(one.filter(ImageFilter.MinFilter(3)), other)
        lighter = ImageChops.subtract(other, one.filter(ImageFilter.MaxFilter(3)))
        counts.append(sum(ImageChops.lighter(darker, lighter).histogram()[tolerance + 1 :]))
    return max(counts) * 1000 / (ours.width * ours.height)


def printed_blocks(picture):
    """The rows with something in them, eight at a time as the printer does them."""
    ink = ImageOps.invert(picture)
    start = None
    for top in range(0, picture.height + 8, 8):
        full = ink.crop((0, top, picture.width, top + 8)).getbbox()
        if full and start is None:
            start = top
        elif not full and start is not None:
            yield start, top
            start = None


def settle(printed, ours):
    """Put each printed block where it fits best, as X-CAD sometimes leaves a blank row out between them."""
    page = Image.new("L", ours.size, 255)
    margin = 7
    for top, bottom in printed_blocks(printed):
        block = Image.new("L", (ours.width, bottom - top), 255)
        block.paste(printed.crop((0, top, printed.width, bottom)))
        places = [top - margin + missing * 8 + nudge for missing in (0, 1, 2) for nudge in (-1, 0, 1)]
        place = min(places, key=lambda y: wrong_pixels(ours.crop((0, y, ours.width, y + bottom - top)), block))
        page.paste(block, (0, place))
        margin = top - place
    return page


@pytest.mark.parametrize("name", PRINTED)
def test_matches_what_it_prints(name):
    with Image.open(DATA / "printed" / f"{name}.png") as printed, Image.open(DATA / f"{name}.xdr") as image:
        image.load(dpi=72)
        ours = image.convert("L").point(lambda level: 255 * (level > 250))
        share = wrong_pixels(ours, settle(printed.convert("L"), ours))
    print(f"{name}: {share:.2f} wrong in a thousand, {PRINTED[name]} allowed")
    assert share <= PRINTED[name]


@pytest.mark.parametrize("name", SCREEN)
def test_matches_what_it_shows(name):
    with Image.open(DATA / "screen" / f"{name}.png") as screen, Image.open(DATA / f"{name}.xdr") as image:
        theirs = screen.convert("RGB")
        # Lines are as many pixels wide however big the sheet is on the screen.
        image._dot = min(length / side for length, side in zip(image.drawing.millimetres, theirs.size, strict=True))
        image.load(size=theirs.size)
        shares = [wrong_pixels(*pair) for pair in zip(image.split(), theirs.split(), strict=True)]
    print(f"{name}: {max(shares):.2f} wrong in a thousand, {SCREEN[name]} allowed")
    assert max(shares) <= SCREEN[name]


@pytest.mark.parametrize("name", PLAIN)
def test_draws_the_same_without_strokes(name):
    with Image.open(DATA / f"{name}.xdr") as full, Image.open(DATA / "plain" / f"{name}.xdr") as plain:
        share = wrong_pixels(full.convert("L"), plain.convert("L"))
    print(f"{name}: {share:.2f} wrong in a thousand, {PLAIN[name]} allowed")
    assert share <= PLAIN[name]
