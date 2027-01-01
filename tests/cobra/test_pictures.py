"""Our pictures against the program's screen, which makes everything as big as fits."""

from dataclasses import replace

import pytest
from PIL import Image, ImageChops, ImageFilter

import oldcad
from oldcad.model.solids import Mesh
from oldcad.shared import raster
from tests.cobra.samples import DATA

SCREEN = 64, 70, 704, 470
KEYS = 0, 360, 90, 400  # what it says about them
PICTURES = [
    path
    for path in sorted([*(DATA / "fine" / "pictures").glob("*.png"), *(DATA / "written").glob("*.png")])
    # Without an edge there's only the list of points.
    if path.stem not in ("point", "points-two")
]


def screen(path):
    with Image.open(path) as picture:
        found = picture.convert("L").crop(SCREEN).point(lambda level: 0 if level < 60 else 255)
    found.paste(255, KEYS)
    return found


def ours(drawing, box):
    """A drawing where the program has it, and as big."""
    frame = raster.frame(drawing)
    frame.box = (0, 0, 1, 1)
    lens = raster._Lens(drawing, frame, (1, 1), 0)
    edges = [lens.box(shape, found) for found in drawing.walk() for shape in [found.shape]]
    left, low, right, high = (
        way(values) for way, values in zip((min, min, max, max), zip(*filter(None, edges)), strict=True)
    )
    across = right - left > high - low
    size = (box[2] - box[0] - 2) / (right - left) if across else (box[3] - box[1] - 2) / (high - low)
    start = left - (box[0] + 1) / size, low - (400 - box[3] + 1) / size
    frame.box = (*start, start[0] + 640 / size, start[1] + 400 / size)
    return raster.render(drawing, (640, 400), (size, size), 2 / size, frame).convert("L")


def missing(one, other):
    """How many dark dots of a picture have nothing dark near them in the other, in a hundred."""
    near = other.filter(ImageFilter.MinFilter(7)).point(lambda level: 255 if level > 60 else 0)
    dark = one.point(lambda level: 255 if level < 60 else 0)
    return 100 * ImageChops.multiply(near, dark).histogram()[255] / max(1, dark.histogram()[255])


@pytest.mark.parametrize("path", PICTURES, ids=lambda path: path.stem)
def test_matches_the_screen(path):
    theirs = screen(path)
    box = ImageChops.invert(theirs).getbbox()
    folder = DATA / "fine" if path.parent.name == "pictures" else path.parent
    animation = folder / f"{path.stem}.ANI"
    if not animation.exists():
        drawing = oldcad.read(animation.with_suffix(".OBJ"))
        assert missing(ours(drawing, box), theirs) < 1
        # Hidden edges are dotted there.
        for item in drawing.objects:
            item.shapes = [replace(shape, fill=None) if isinstance(shape, Mesh) else shape for shape in item.shapes]
        assert missing(theirs, ours(drawing, box)) < 1
        return
    drawing, found = oldcad.read(animation), []
    for item in drawing.objects:
        for other in drawing.objects:
            other.visible = other is item
        picture = ours(drawing, box)
        found.append(max(missing(theirs, picture), missing(picture, theirs)))
    assert min(found) < 1


def test_hidden_edges_dont_show():
    """The program leaves them out too, unless it's told otherwise."""
    drawing = oldcad.read(DATA / "CUBE.OBJ")
    box = 100, 50, 400, 350
    hidden = sum(ours(drawing, box).histogram()[:60])
    drawing.objects[0].shapes[0].fill = None
    assert hidden < 0.85 * sum(ours(drawing, box).histogram()[:60])


def test_the_picture_is_black_on_the_programs_paper():
    picture, warnings = raster.draw(oldcad.read(DATA / "CUBE.OBJ"), (300, 300))
    assert not warnings and picture.getpixel((1, 1)) == (0, 128, 128)
