"""Our pictures against the program's screen."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter, ImageOps

import oldcad
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data" / "thinking2d"
ZOOM = 96 / 25.4  # pixels to a millimetre
SHEET = 3, 115, 1019, 815  # what shows of it on the screen, under where the program puts a hint about a button
SMALL = 3, 115, 735, 520  # the same in a small window

# How many dark pixels can have none next to them in the other picture: ours first and then the program's.
FIRST = {
    "arcs": (30, 60),
    "bezier-trial": (5, 5),
    "black-solid": (0, 5),
    "capture-drag": (5, 10),
    "concentric-pairs": (5, 15),
    "connected-lines": (0, 10),
    "freehand": (40, 30),
    "hatch": (0, 10),
    "invert-x": (5, 5),
    "invert-y": (5, 5),
    "knuckle-joint": (15, 5),
    "parallel-lines": (0, 10),
    "pen-styles": (0, 0),
    "plate": (10, 15),
    "red-box": (0, 0),
    "red-dash": (20, 20),
    "red-solid": (0, 5),
    "rubber-stroke": (5, 10),
    "shapes": (5, 15),
    "threads": (15, 120),
    "zoom-in": (5, 20),
}
FINE = {
    **dict.fromkeys(("cen-on", "cen-off2", "col-blk", "col-org", "flood-a", "polygon", "polyoff", "two"), (0, 0)),
    **dict.fromkeys(("fchord", "fpie", "polydash", "polywide", "thr-a", "thr-b", "thr-c", "thr-flip"), (20, 15)),
    **dict.fromkeys(("meas-d", "meas-h", "meas-v", "meas-lbl"), (12, 25)),
    "rfchord": (50, 5),
}
SHOWN = FIRST | {f"fine/{name}": most for name, most in FINE.items()}


def dark(picture):
    return ImageOps.invert(picture.convert("L")).point(lambda level: 255 * (level > 60))


def without_grid(picture):
    """The program's picture without the dots of its grid, which are one pixel each."""
    near = picture.filter(ImageFilter.Kernel((3, 3), [1, 1, 1, 1, 0, 1, 1, 1, 1], scale=8))
    return ImageChops.multiply(picture, near.point(lambda level: 255 * (level > 0)))


def theirs(name):
    folder, _, stem = name.rpartition("/")
    with Image.open(DATA / folder / "pictures" / f"{stem}{'' if folder else '-reopened'}.png") as picture:
        return picture.convert("RGB")


def ours(name, size):
    drawing = oldcad.read(DATA / f"{name}.2d")
    # The sheet starts under the menus and buttons.
    left, top = -2 / ZOOM, (88 if "/" in name else 90) / ZOOM
    frame = raster.frame(drawing)
    frame.box = left, top - size[1] / ZOOM, left + size[0] / ZOOM, top
    return raster.render(drawing, size, (ZOOM, ZOOM), 1 / ZOOM, frame).convert("RGB")


def part(picture):
    return picture.crop(SHEET if picture.width > 1000 else SMALL)


def alone(one, other):
    """How many dark pixels have none within a pixel of them in the other picture."""
    return ImageChops.subtract(one, other.filter(ImageFilter.MaxFilter(3))).histogram()[255]


@pytest.mark.parametrize("name", SHOWN)
def test_matches_the_screen(name, monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)
    screen = theirs(name)
    one, other = dark(part(ours(name, screen.size))), without_grid(dark(part(screen)))
    counts = alone(one, other), alone(other, one)
    assert one.getbbox()
    assert all(count <= most for count, most in zip(counts, SHOWN[name], strict=True)), counts


@pytest.mark.parametrize("name", ["fill-styles", "piesafe", "written/made", "written/edit"])
def test_as_dark_as_the_screen(name):
    """The patterns and dashes start at another place, so only how dark each part of the picture is can be compared."""
    screen = theirs(name)
    one, other = (picture.convert("L").crop(SHEET) for picture in (ours(name, screen.size), screen))
    apart = ImageChops.difference(*(picture.reduce(24) for picture in (one, other)))
    assert one.reduce(24).getextrema()[0] < 200
    assert sorted(apart.get_flattened_data() if hasattr(apart, "get_flattened_data") else apart.getdata())[-20] < 40


def test_colours():
    for name in ("red-box", "fine/col-org", "knuckle-joint"):
        screen = theirs(name)
        mine = {colour for _, colour in ours(name, screen.size).getcolors(1 << 20)}
        solid = {(255, 0, 0)} if name != "fine/col-org" else {(255, 128, 64)}
        assert solid <= mine and solid <= {colour for _, colour in part(screen).getcolors(1 << 20)}
