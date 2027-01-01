"""Our pictures against what ProtoCAD 3D showed for the same drawings."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops

import oldcad
from oldcad.formats.protocad import views
from oldcad.formats.protocad.convert import PAPER
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Place
from oldcad.shared import raster
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data" / "protocad-3d"
# The dots to a unit, and where 0,0 is. These were scaled to fit, so it isn't in the file.
FITTED = {
    "holes": (1.294, -1.7, 297.4),
    "layers": (2.146, 133.9, 449.6),
    "patch": (3.419, -1173.6, 1066.7),
    "shapes": (1.036, 3.4, 367.9),
    "solids": (1.088, 2.4, 384),
    "surfaces": (1.103, 2.1, 411.1),
    "text": (1.018, 14, 366.5),
    "triangle": (0.771, 70.3, 405.7),
    "wheelf": (1.206, -51.8, 429.9),
}
SAVED = (
    *("arc", "bind", "block", "box", "boxtop", "cone", "hello", "hemi", "lcolor", "lhide", "mesh", "prism", "rev90"),
    *("r3base", "r3iso", "r3right", "r3top", "sphere", "splclose", "spline", "tetra", "txtrotx", "txtroty", "txtrotz"),
    *("bezier", "uft", "xtr", "zdouble", "zhalf", "zpan"),
)


@pytest.fixture(autouse=True)
def rough(monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)


def ink(image):
    """What's in a bright colour. That leaves out the grey paper, the white crosshairs and the arrows in the corner."""
    image.paste(PAPER, (0, image.height - 85, 80, image.height))
    red, green, blue = image.split()
    light = ImageChops.lighter(ImageChops.lighter(red, green), blue)
    dark = ImageChops.darker(ImageChops.darker(red, green), blue)
    return ImageChops.subtract(light, dark).point(lambda level: 255 * (level > 60))


def wrong(drawing, screen, zoom, left, base):
    with Image.open(screen) as image:
        theirs = image.convert("RGB")
    frame, unit = raster.frame(drawing), UNITS[drawing.unit]
    (width, height), half, zoom = theirs.size, 0.5, zoom / unit
    box = -left - half, base + half - height, width - left - half, base + half
    frame.box = tuple(value / zoom for value in box)
    return wrong_pixels(ink(raster.render(drawing, theirs.size, (zoom, zoom), 1 / zoom, frame)), ink(theirs))


@pytest.mark.parametrize("name", FITTED)
def test_from_the_front(name):
    drawing = oldcad.read(DATA / f"{name}.pcf")
    drawing.views[0].turn = Place((0, 0, 0), *views.FLAT[views.FRONT])
    assert wrong(drawing, DATA / "screen" / f"{name}.png", *FITTED[name]) < 0.5


@pytest.mark.parametrize("name", SAVED)
def test_as_it_was_last_looked_at(name):
    drawing = oldcad.read(DATA / "fine" / f"{name}.pcf")
    looking = drawing.source.looking
    left, down = looking.origin
    assert wrong(drawing, DATA / "fine" / "screen" / f"{name}.png", looking.zoom, left, 427 + down) < 0.5
