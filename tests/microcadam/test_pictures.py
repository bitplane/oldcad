"""Our pictures against what Micro CADAM showed for the same drawings."""

import pytest
from PIL import Image, ImageDraw

from oldcad.model.shapes import Marker
from oldcad.shared import raster
from tests.microcadam.files import FINE, NAMES, fine
from tests.pictures import wrong_pixels

INCHES = {"in": 1, "mm": 1 / 25.4, "cm": 1 / 2.54, "m": 1 / 0.0254, "ft": 12}
SCALE = 75  # pixels to an inch
MIDDLE = 320, 242  # where 0,0 is
BOX = 2, 58, 638, 424  # the inside of the window
CROSS = 312, 234, 328, 250
# How many pixels in a thousand can be wrong. The program has letters of its own.
MOST = {
    "point-grid": 5.5,  # we don't show its dots
    "note-size": 3.4,
    "origin-moved": 1.3,  # nor the arrows at an origin
    "origin-turned": 1.3,
    "origin-scale2": 1.3,
    "note-wide": 1,
    "note-signs": 0.9,
    "notes-two": 0.9,
    "mixed": 0.6,
    "sy-special-scl3": 0.5,
    "ditto-hatch-45": 0.3,
    "ditto-hatch-135": 0.35,
    "sy-special-hatch": 0.25,
    "line-brk": 0.3,
}


@pytest.fixture(autouse=True)
def rough(monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)


def ours(drawing):
    frame = raster.frame(drawing)
    scale = SCALE / 25.4
    frame.box = -MIDDLE[0] / scale, -(480 - MIDDLE[1]) / scale, (640 - MIDDLE[0]) / scale, MIDDLE[1] / scale
    image = raster.render(drawing, (640, 480), (scale, scale), 1 / scale, frame).convert("L")
    draw = ImageDraw.Draw(image)
    for found in drawing.walk():
        if isinstance(found.shape, Marker) and found.shape.kind == "point":
            # Points are only on the screen, and every one is this big.
            point = found.place.point(found.shape.points[0]) if found.place else found.shape.points[0]
            x, y = (
                round(m + s * SCALE * INCHES[drawing.unit] * p) for m, s, p in zip(MIDDLE, (1, -1), point, strict=False)
            )
            draw.rectangle((x - 1, y - 1, x + 1, y + 1), outline=255)
    return image


@pytest.mark.parametrize("name", NAMES)
def test_matches_what_it_shows(name):
    with Image.open(FINE / "pictures" / f"{name}.png") as screen:
        images = [ours(fine(name)), screen.convert("RGB").convert("L")]
    for place, image in enumerate(images):
        ImageDraw.Draw(image).rectangle(CROSS, 0)
        images[place] = image.crop(BOX).point(lambda level: 255 * (level > 20))
    share = wrong_pixels(*images)
    most = MOST.get(name, 0.6 if name.startswith("note") else 0.35 if name.startswith(("dim", "plot")) else 0.15)
    print(f"{name}: {share:.2f} wrong in a thousand, {most} allowed")
    assert share <= most


def test_colours_are_its_own():
    for name in ("line-color1", "line-color2", "line-color3", "line-color7", "line-color11", "note-red"):
        with Image.open(FINE / "pictures" / f"{name}.png") as screen:
            seen = {colour for _, colour in screen.convert("RGB").crop(BOX).getcolors(1000)}
        drawing = fine(name)
        used = {
            drawing.rgb(found.shape.pen.colour, found.layer) for found in drawing.walk() if hasattr(found.shape, "pen")
        }
        used -= {(255, 255, 255)}
        assert used
        for colour in used:
            assert min(max(abs(a - b) for a, b in zip(colour, other, strict=True)) for other in seen) < 12, name
