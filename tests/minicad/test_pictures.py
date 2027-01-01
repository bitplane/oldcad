"""Our pictures against what MiniCAD+ showed for the same drawings."""

from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageDraw, ImageFilter

import oldcad
from oldcad.formats.minicad import tables
from oldcad.formats.minicad.document import Document
from oldcad.model.drawing import Object
from oldcad.model.shapes import Line, Pen
from oldcad.shared import raster
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data" / "minicad-mac-1"
MIDDLE = 333, 251  # of the drawing on the screen, which has 72 dots to an inch of paper
SCALE = 72 / 25.4
INSIDE = 48, 60, 618, 460  # of the window, below the pointer
# How many pixels in a thousand can be wrong. The program has its own letters, and marks for what's picked.
SHOWN = {
    "box3": 1.3,
    "box4": 1.3,
    "dim": 2,
    "free": 1.3,
    "group": 1.3,
    "layers": 1.3,
    "line": 1.3,
    "fill": 1.3,
    "oval": 1.3,
    "plate": 2,
    "poly": 1.3,
    "qarc": 1.3,
    "rrect": 1.3,
    "symbol": 1.3,
    "text": 1,
}
# The same for the fine ones, with 1.3 allowed for all of them. An empty one has 0.6.
FINE = """
arc-30-120 arc-ellipse arc-minutes classes-eight-hidden25 dim-angular extrude-from1to3 extrude-moved
extrude-view-back extrude-view-bottom extrude-view-front extrude-view-left extrude-view-right line-arrow3
line-arrow6 line-dash1 line-dash2 line-dash3 line-dash4 line-dash5 line-dash6 line-pen10 line-pen72 mesh-from-extrude
multi-extrude origin-moved poly-closed-bezier poly-closed-cubic poly-open-bezier poly3d rect-class-hidden
rect-fill13 rect-fill36 rrect-unequal scale-1to48 scale-2to1 sweep-line-seg90 symbol-fliphor symbol-folder
symbol-nested symbol-rot30 text-bold-italic text-flip1 text-flip2 text-font-times text-just-centre
text-just-right text-rot270 text-rot90 text-space3 text-space4 text-underline units-mm units-type5
"""


@pytest.fixture(autouse=True)
def rough(monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)


def ours(name, *more, mode="L"):
    drawing = oldcad.read(DATA / f"{name}.mcd")
    drawing.objects += more
    frame = raster.frame(drawing)
    size = 640, 480
    x, y = MIDDLE
    frame.box = -x / SCALE, (y - size[1]) / SCALE, (size[0] - x) / SCALE, y / SCALE
    return raster.render(drawing, size, (SCALE, SCALE), 1 / SCALE, frame).convert(mode).crop(INSIDE)


def screen(name):
    """What it showed, without the dots of the grid, which are alone."""
    with Image.open(DATA / "pictures" / f"{name}.png") as image:
        image = image.convert("L").crop(INSIDE)
    dots, clean = image.load(), image.copy()
    around = [(x, y) for x in (-1, 0, 1) for y in (-1, 0, 1) if x or y]
    for x in range(1, image.width - 1):
        for y in range(1, image.height - 1):
            if all(dots[x + a, y + b] > 128 for a, b in around):
                clean.putpixel((x, y), 255)
    return clean


@pytest.mark.parametrize("name", SHOWN)
def test_matches_what_it_shows(name):
    share = wrong_pixels(ours(name), screen(name))
    print(f"{name}: {share:.2f} wrong in a thousand, {SHOWN[name]} allowed")
    assert share <= SHOWN[name]


@pytest.mark.parametrize("name", FINE.split())
def test_the_fine_ones_match_what_it_shows(name, monkeypatch):
    monkeypatch.setattr("tests.minicad.test_pictures.DATA", DATA / "fine")
    share = wrong_pixels(ours(name), screen(name))
    print(f"{name}: {share:.2f} wrong in a thousand, 1.3 allowed")
    assert share <= 1.3


def test_hides_what_the_program_hides():
    """The program's own rendering is in the file, with its lines and faces, for the way that the wheel is turned."""
    document = Document.parse((DATA / "millwheel.mcd").read_bytes())
    faces, lines = Image.new("L", (640, 480), 0), Image.new("L", (640, 480), 255)
    step = SCALE * 25.4 / 24 / document.steps

    def on_screen(values):
        return [(MIDDLE[0] + x * step, MIDDLE[1] - y * step) for y, x in zip(values[::2], values[1::2], strict=True)]

    for record in document.layers[1].children[1].children:
        if record.kind == 5:
            ImageDraw.Draw(faces).polygon(on_screen(record.numbers(46, 2 * record.number(44))), 255)
        else:
            ImageDraw.Draw(lines).line(on_screen(record.numbers(26, 4)), 0)
    wheel, faces = ours("millwheel"), faces.crop(INSIDE)
    painted = [level < 250 for level, face in zip(wheel.tobytes(), faces.tobytes(), strict=True) if face]
    assert sum(painted) / len(painted) > 0.97
    share = wrong_pixels(wheel.point(lambda level: 255 * (level > 60)), lines.crop(INSIDE))
    print(f"millwheel: {share:.2f} wrong in a thousand")
    assert share < 4


def test_shows_the_same_colours():
    with Image.open(DATA / "pictures" / "colours.png") as image:
        theirs = image.convert("RGB").crop(INSIDE)
    mine = ours("colours", mode="RGB")
    # The middle of the two solid ones, and half of each colour in the two patterns.
    for middle in ((213, 191), (393, 191)):
        assert mine.getpixel(middle) == theirs.getpixel(middle)
    for box in ((160, 355, 270, 395), (360, 365, 420, 395)):
        for colour in ((255, 0, 0), (0, 255, 0)):
            counts = [{c: n for n, c in one.crop(box).getcolors()}.get(colour, 0) for one in (mine, theirs)]
            assert counts[0] == pytest.approx(counts[1], rel=0.2)


def test_a_line_that_is_added_goes_over_the_solids():
    """It isn't turned as they are. Above the pointer, the program's two pictures only differ where the line is."""
    line = Object(9999, "line", 1, shapes=[Line([(0, 0), (30, 20)], Pen())])
    pictures = []
    for name in ("millwheel", "millwheel-with-line"):
        with Image.open(DATA / "pictures" / f"{name}.png") as image:
            pictures.append(image.convert("L").crop(INSIDE))
    theirs, mine = (
        ImageChops.difference(*pair).crop((270, 120, 390, 188)).point(lambda level: 255 * (level > 60))
        for pair in (pictures, (ours("millwheel"), ours("millwheel", line)))
    )
    assert mine.getbbox() == pytest.approx(theirs.getbbox(), abs=2)
    near = mine.filter(ImageFilter.MaxFilter(3))
    missed = ImageChops.subtract(theirs, near).histogram()[255]
    assert missed < 0.05 * theirs.histogram()[255]


def test_the_colours_of_a_mac():
    assert len(tables.COLOURS) == 256
    found = [tables.COLOURS[number] for number in (0, 1, 35, 215, 255)]
    assert found == [(255, 255, 255), (255, 255, 204), (255, 0, 0), (238, 0, 0), (0, 0, 0)]
