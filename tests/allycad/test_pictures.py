"""Our pictures against what AllyCAD showed for the same drawings, zoomed to fit in the same way."""

import re
from pathlib import Path

import pytest
from PIL import Image, ImageChops

import oldcad
from oldcad.shared import raster
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data" / "allycad" / "fine"
WHITE = 255, 255, 255
PAPER_EDGE = 255, 0, 255
ROOM = 1.1  # how much more than the drawing it shows
# These only have something without a size, or with none in the list, or that isn't in the file.
NOTHING = re.compile("block|data-item.*|empty|geometry-.*|point.*|text-blank|bitmap.*")
NAMES = [
    name for name in sorted(path.stem for path in (DATA / "pictures").glob("*.png")) if not NOTHING.fullmatch(name)
]
# How many pixels in a thousand can be wrong. Ours have Pillow's letters, and dashes for paper and not for the screen.
MOST = 2.6
MORE = {
    "balloon": 20,
    "balloon-size2": 9,
    "circle-pen8-type2-width5": 10,
    "dim-ordinate": 11,
    "dim-survey": 75,
    "dim-text-height50": 10,
    "everything": 6,
    "text": 30,
    "text-courier": 70,
    "text-lines-spacing2": 21,
    "text-long": 1,
    "text-times": 75,
}
KINDS = {"dim": 6, "text-lines": 75, "text": 80}


@pytest.fixture(autouse=True)
def rough(monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)


def box(name):
    """The edges of everything, from the program's own list."""
    text = (DATA / "dump" / f"{name}.txt").read_text("cp1252").split("ENDBLOCK")[-1]
    found = [list(map(float, line.split()[:4])) for line in re.findall(r"objectbox (.*)", text)]
    found = [edges for edges in found if abs(edges[0]) < 1e90]
    lefts, bottoms, rights, tops = zip(*found, strict=True)
    return min(lefts), min(bottoms), max(rights), max(tops)


def on_paper(drawing):
    """How many millimetres on the paper there are to one of its units."""
    return drawing.source.unit / drawing.layers[drawing.objects[0].layer].scale


def pictures(name):
    """Ours and theirs."""
    with Image.open(DATA / "pictures" / f"{name}.png") as picture:
        theirs = picture.convert("RGB")
    wide, high = theirs.size
    drawing = oldcad.read(DATA / f"{name}.drg")
    edges = [edge * on_paper(drawing) for edge in box(name)]
    if drawing.source.negated:
        edges = [-edge for edge in edges]
    left, bottom, right, top = (*map(min, edges[:2], edges[2:]), *map(max, edges[:2], edges[2:]))
    scale = min(wide / (right - left or 1e-9), high / (top - bottom or 1e-9)) / ROOM
    x, y = (left + right) / 2, (bottom + top) / 2
    frame = raster.frame(drawing)
    frame.box = x - wide / 2 / scale, y - high / 2 / scale, x + wide / 2 / scale, y + high / 2 / scale
    ours = raster.render(drawing, theirs.size, (scale, scale), 1 / scale, frame)
    # There's a cross at 0,0 on the screen, and dashes around the paper.
    cross = round(wide / 2 - x * scale), round(high / 2 + y * scale)
    for image in (ours, theirs):
        image.paste(WHITE, (cross[0] - 6, cross[1] - 6, cross[0] + 7, cross[1] + 7))
    edge = (
        ImageChops.difference(theirs, Image.new("RGB", theirs.size, PAPER_EDGE))
        .convert("L")
        .point(lambda d: 255 * (d == 0))
    )
    theirs.paste(WHITE, (0, 0), edge)
    return ours, theirs


def ink(image):
    return ImageChops.difference(image, Image.new("RGB", image.size, WHITE)).convert("L").point(lambda d: 255 * (d > 9))


@pytest.mark.parametrize("name", NAMES)
def test_matches_what_it_shows(name):
    kinds = (most for kind, most in KINDS.items() if name.startswith(f"{kind}-"))
    most = MORE.get(name) or next(kinds, MOST)
    ours, theirs = pictures(name)
    share = wrong_pixels(ink(ours), ink(theirs))
    print(f"{name}: {share:.2f} wrong in a thousand, {most} allowed")
    assert share <= most


@pytest.mark.parametrize(
    "name", ["everything", "hatch-pen8", "line-pen200", "polyline-hatched", "solid-blue", "solid-red"]
)
def test_colours(name):
    ours, theirs = ({colour: count for count, colour in image.getcolors(100000)} for image in pictures(name))
    # Letters have soft edges, so there are a few pixels of other colours.
    assert {colour for colour, count in theirs.items() if count > 200} <= set(ours)
