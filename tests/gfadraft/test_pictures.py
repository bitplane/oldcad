"""Our pictures against the screens of all three programs."""

from dataclasses import dataclass
from pathlib import Path

import pytest
from PIL import Image, ImageDraw

import oldcad
from oldcad.shared import raster
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data"
SIZE = 640, 400


@dataclass(frozen=True)
class Screen:
    """Where a drawing is on a screen: its corner, how many dots a millimetre has, and the part that only has that."""

    corner: tuple
    dots: int
    window: tuple


SCREENS = {
    "gfa-draft": Screen((71.5, 398.5), 2, (74, 42, 636, 394)),
    "gfa-draft-plus-15e": Screen((1.5, 376.5), 4, (6, 22, 614, 374)),
    "gfa-draft-20-fr": Screen((1.5, 376.5), 4, (4, 22, 614, 374)),
}
# Most of the screens had wide lines and the lines that help to draw switched off, or something else isn't as usual.
OTHERS = {"W09", "W45", "W15T4", "WID06", "WID45", "WIDE15", "MIX", "MANY", "GUIDEX", "GUIDEY", "TXTSET2", "TXT2ND"}
ACROSS = 0.6  # of the window, that one of the lines through the pointer covers at least
WRONG = 0.6  # pixels in a thousand that can be different
MORE = {"TXTSIZES": 0.7, "TSIZES": 0.9, "BARROW": 1, "FRONT": 1.3}  # the same for some with a lot of small letters


def screens():
    for name, screen in SCREENS.items():
        folder = DATA / name
        pictures = {(path.stem, "fine" in path.parts): path for path in folder.rglob("*.png")}
        for path in sorted(folder.rglob("*")):
            picture = pictures.get((path.stem, "fine" in path.parts))
            if path.suffix in ("", ".000") and path.is_file() and picture and path.stem not in OTHERS:
                with Image.open(picture) as image:
                    if image.size == SIZE:
                        yield pytest.param(path, picture, screen, id=f"{name}-{path.stem}")


FOUND = list(screens())


def seen(picture, screen):
    return picture.convert("L").point(lambda light: 255 * (light > 127)).crop(screen.window)


def crossing(picture):
    """The boxes around the two lines through the pointer, which go all the way across the window."""
    wide, high = picture.size
    rows = [y for y in range(high) if picture.crop((0, y, wide, y + 1)).histogram()[0] > wide * ACROSS]
    columns = [x for x in range(wide) if picture.crop((x, 0, x + 1, high)).histogram()[0] > high * ACROSS]
    return [(0, y - 2, wide, y + 2) for y in rows] + [(x - 2, 0, x + 2, high) for x in columns]


def test_there_are_pictures():
    assert len(FOUND) > 200


@pytest.mark.parametrize(("path", "picture", "screen"), FOUND)
def test_a_picture_is_like_the_screen(path, picture, screen):
    with Image.open(picture) as image:
        theirs = seen(image, screen)
    left, top = -screen.corner[0] / screen.dots, screen.corner[1] / screen.dots
    frame = raster.Frame((left, top - SIZE[1] / screen.dots, left + SIZE[0] / screen.dots, top))
    ours = raster.render(oldcad.read(path), SIZE, (screen.dots,) * 2, 1 / screen.dots, frame)
    ours = seen(ours, screen)
    for box in crossing(theirs):
        for image in (ours, theirs):
            ImageDraw.Draw(image).rectangle(box, 255)
    assert wrong_pixels(ours, theirs) <= MORE.get(path.stem, WRONG)
