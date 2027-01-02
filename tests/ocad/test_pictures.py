"""Our pictures against OCAD's screen, where 12.5 dots are a millimetre on paper unless it's another size."""

from pathlib import Path

import pytest
from PIL import Image

import oldcad
from oldcad.shared import raster
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data" / "ocad"
OLD = [(DATA / f"{path.stem}.ocd", path, (444, 335)) for path in sorted(DATA.glob("screen/*.png"))]
FINE = [(DATA / "fine" / f"{path.stem}.ocd", path, (434, 335)) for path in sorted(DATA.glob("fine/pictures/*.png"))]
# These have a closer grid, another place in the middle, a picture from another file, or letters as big on any screen.
OTHERS = ("farm-water", "farm-water-hidden", "far-line", "imported-dxf", "imported-map", "scale-changed", "template")
SHOWN = [row for row in OLD + FINE if row[0].stem not in OTHERS]
SIZES = {"tiny-line": 8}
# How many pixels in a thousand can be different. Our letters aren't quite those of Arial.
WRONG = 0.6
LETTERS = {
    "camp-site": 3.2,
    "frames": 2.4,
    "frames-bottom": 2.4,
    "linetexts": 1.7,
    "rect-grid": 3.5,
    "rect-grid-all-numbered": 3.5,
    "text-accents": 8.5,
    "text-font": 1,
    "text-lines": 1.8,
    "text-long": 4.3,
    "text-size": 0.8,
    "texts": 21,
}


def without_grid(picture, middle):
    """Only the map, where the dotted lines of the grid look like what's beside them."""
    wide, high = picture.size
    for x in range(middle[0] % 125, wide, 125):
        picture.paste(picture.crop((x - 1, 0, x, high)), (x, 0))
    for y in range(middle[1] % 125, high, 125):
        picture.paste(picture.crop((0, y - 1, wide, y)), (0, y))
    return picture.crop((14, 14, wide - 22, high - 24))


def test_there_are_pictures():
    assert len(SHOWN) == 85


@pytest.mark.parametrize(("path", "screen", "middle"), SHOWN, ids=lambda value: getattr(value, "stem", ""))
def test_a_picture_is_like_the_screen(path, screen, middle):
    with Image.open(screen) as picture:
        theirs = picture.convert("L")
    drawing = oldcad.read(path)
    dots = 12.5 * SIZES.get(path.stem, 1)
    wide, high = theirs.size
    box = (-middle[0] / dots, (middle[1] - high) / dots, (wide - middle[0]) / dots, middle[1] / dots)
    frame = raster.frame(drawing)
    ours = raster.render(drawing, theirs.size, (dots, dots), 1 / dots, raster.Frame(box, frame.turn, frame.solid))
    ours, theirs = without_grid(ours.convert("L"), middle), without_grid(theirs, middle)
    assert wrong_pixels(ours, theirs, 90) <= LETTERS.get(path.stem, WRONG)
