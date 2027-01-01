"""Our pictures against the program's screen, where a dot is half a millimetre in the normal view."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageDraw

import oldcad
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data" / "arcade-atari"
LEFT, TOP = 19, 35  # dots beside the sheet, which patterns are measured from
SIZE = 598, 332  # as the lines of the pointer are behind that
ZOOMED = {"SHOP": 5}  # dots to a millimetre, where that isn't 2
# How many dots can be on their own, without any of the other's beside them. The others don't have any.
ODD = {
    "ALL": 86,
    "CARCA": 7,
    "CIRCLE": 2,
    "LDASH": 20,  # the Atari starts the dashes of level lines at the edge of the screen
    "RECTDASH": 31,
    "RLINE3": 83,
    "RLINE6": 35,
    "RWIDTH5": 13,
    "SHAPES": 4,
    "SHOP": 310,  # lines that go down are wider, as the program thinks that dots are higher than they're wide
    "TANGLE": 8,
    "TLONG": 2,
}
# Nothing of these can be compared: one wasn't finished, one has rulers in inches, and one has the sheet's edge in it.
LEFT_OUT = {"MANY", "PAGEINCH", "PAGEA4"}
FILES = [
    path
    for path in sorted([*DATA.rglob("*.BID"), *DATA.rglob("*.ZNG")])
    if path.stem not in LEFT_OUT and "written" not in path.parts
]


def screen_of(path):
    """The picture of the program's screen with a file."""
    return path.parent / ("pictures" if path.parent.name == "fine" else "") / f"{path.stem}.png"


def picture(path, monkeypatch, dots=2):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)
    drawing = oldcad.read(path)
    view = raster.frame(drawing)
    high = drawing.front.size[1]
    view.box = -LEFT / dots, high - SIZE[1] / dots, SIZE[0] / dots, high + TOP / dots
    found = raster.render(drawing, (LEFT + SIZE[0], TOP + SIZE[1]), (dots, dots), 1 / dots, view)
    return black(found.crop((LEFT, TOP, LEFT + SIZE[0], TOP + SIZE[1])))


def black(image):
    return image.convert("L").point(lambda value: 255 * (value > 127))


def alone(one, other):
    """How many black dots of one picture have none of the other's beside them."""
    wide = ImageChops.offset(other, 0, 0)
    for across in (-1, 0, 1):
        for down in (-1, 0, 1):
            wide = ImageChops.darker(wide, ImageChops.offset(other, across, down))
    return ImageChops.logical_and(ImageChops.invert(one).convert("1"), wide.convert("1")).histogram()[-1]


@pytest.mark.parametrize("path", [path for path in FILES if screen_of(path).exists()], ids=lambda path: path.stem)
def test_the_picture_is_like_the_screen(path, monkeypatch):
    ours = picture(path, monkeypatch, ZOOMED.get(path.stem, 2))
    with Image.open(screen_of(path)) as screen:
        theirs = black(screen.crop((LEFT, TOP, LEFT + SIZE[0], TOP + SIZE[1])))
    if path.stem in ZOOMED:
        # The pointer is in the middle of the drawing here.
        for image in (ours, theirs):
            pencil = ImageDraw.Draw(image)
            pencil.rectangle((0, 163, SIZE[0], 165), 255)
            pencil.rectangle((580, 0, 582, SIZE[1]), 255)
    assert max(alone(ours, theirs), alone(theirs, ours)) <= ODD.get(path.stem, 0)


@pytest.mark.parametrize(
    "name, odd",
    [("WINDPUMP", 1), ("EGGS", 29), ("WAGON", 8), ("HIVE", 9), ("SHOP1", 0)],
)
def test_what_oldcad_wrote_looks_the_same_in_the_program(name, odd, monkeypatch):
    path = DATA / "written" / f"{name}.BID"
    ours = picture(path, monkeypatch)
    with Image.open(path.with_suffix(".png")) as screen:
        theirs = black(screen.crop((LEFT, TOP, LEFT + SIZE[0], TOP + SIZE[1])))
    assert max(alone(ours, theirs), alone(theirs, ours)) <= odd


def test_a_file_of_symbols_has_a_picture():
    image, missing = raster.draw(oldcad.read(DATA / "fine/MINE.SMD"), dpi=80)
    assert missing == [] and image.convert("L").getextrema()[0] == 0


def test_every_letter_has_lines():
    from oldcad.formats.arcade import letters

    font = letters.KNOWN[letters.FONT]
    assert set(font.letters) == {chr(code) for code in range(33, 127)}
    points = [point for letter in font.letters.values() for line in letter for point in line]
    assert {value % 1 for point in points for value in point} == {0}
    assert letters.length_of("iW |") == 5 + 6 + 6 + 4
