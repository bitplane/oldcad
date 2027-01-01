"""Our pictures against the program's screen, without the letters, as it had other fonts there than it was made for."""

from dataclasses import replace
from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter

import oldcad
from oldcad.formats.mtcad import document as raw
from oldcad.model import drawing as model
from oldcad.model.shapes import Text
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data" / "mtcad"
WINDOW = 1100, 800  # the whole of the program's
TOP, SIZE = 115, (1100, 659)  # where the drawing is in it

SCREENS = [
    path.relative_to(DATA).with_suffix("").as_posix()
    for path in sorted(DATA.rglob("*.dra"))
    if (path.parent / "screen" / f"{path.stem}.png").exists()
]

# How many pixels can have nothing of the same colour near them in the other picture: ours, and then the program's.
# Dashes start at another place round a circle. The linked picture in extras is only a frame for us.
SHOWN = {"arcs": (15, 0), "circles": (45, 15), "curves": (2, 0), "extras": (400, None)}


def window(drawing, size):
    """The frame for the part of the drawing that the program shows, and how many pixels a millimetre is."""
    left, low, right, high = raw.WINDOW.unpack_from(drawing.source.head, raw.SEEN)
    step = drawing.source.unit[1] * model.UNITS[drawing.unit] / drawing.source.scale
    zoom = min(size[0] / (right - left), size[1] / (high - low))
    x, y = (left + right) / 2, (low + high) / 2
    wide, high = size[0] / 2 / zoom, size[1] / 2 / zoom
    frame = raster.frame(drawing)
    return replace(frame, box=tuple(value * step for value in (x - wide, y - high, x + wide, y + high))), zoom / step


def pictures(name):
    """Ours and the program's, without what the smaller one doesn't show."""
    folder, _, stem = name.rpartition("/")
    with Image.open(DATA / folder / "screen" / f"{stem}.png") as picture:
        theirs = picture.convert("RGB")
    if theirs.size == WINDOW:
        theirs = theirs.crop((0, TOP, SIZE[0], TOP + SIZE[1]))
    drawing = oldcad.read(DATA / folder / f"{stem}.dra")
    frame, zoom = window(drawing, SIZE)
    for item in drawing.everything():
        item.shapes = [shape for shape in item.shapes if not isinstance(shape, Text)]
    ours = raster.render(drawing, SIZE, (zoom, zoom), 1 / zoom, frame).convert("RGB")
    size = 0, 0, *map(min, ours.size, theirs.size)
    return ours.crop(size), theirs.crop(size)


def alone(one, other):
    """How many pixels have a colour that nothing within two pixels has in the other picture."""
    bands = [
        ImageChops.subtract(a, b.filter(ImageFilter.MaxFilter(5))).point(lambda level: 255 * (level > 128))
        for a, b in zip(one.split(), other.split(), strict=True)
    ]
    return ImageChops.lighter(ImageChops.lighter(*bands[:2]), bands[2]).histogram()[255]


@pytest.mark.parametrize("name", SCREENS)
def test_matches_the_screen(name, monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)
    ours, theirs = pictures(name)
    most, their_most = SHOWN.get(name, (0, 0))
    drawing = oldcad.read(DATA / f"{name}.dra")
    shapes = [found.shape for found in drawing.walk()]
    assert ours.getbbox() or not [shape for shape in shapes if not isinstance(shape, Text)]
    assert alone(ours, theirs) <= most
    if their_most is not None and not any(isinstance(shape, Text) for shape in shapes):
        assert alone(theirs, ours) <= their_most


def test_letters_take_the_places_that_the_file_gives_them():
    """Each one has a place as wide as a Japanese one, also if it's Latin."""
    drawing = oldcad.read(DATA / "s100.dra")
    [text] = [shape for item in drawing.everything() for shape in item.shapes if isinstance(shape, Text)]
    for item in drawing.objects:
        item.shapes = [replace(text, text="HHHH", length=text.length * 2) for shape in item.shapes if shape is text]
    size = 400, 100
    box = (40, 9, 48.5, 13)  # millimetres on the paper, where the text is 8 wide
    frame = replace(raster.frame(drawing), box=box)
    zoom = size[0] / (box[2] - box[0])
    image = raster.render(drawing, size, (zoom, zoom), 1 / zoom, frame).convert("L")
    left, _, right, _ = image.point(lambda level: 255 * (level > 90)).getbbox()
    # In its plots each stands in the middle of its place, which is 2 wide.
    assert (left / zoom, right / zoom) == pytest.approx((0.5, 7.5), abs=0.1)
