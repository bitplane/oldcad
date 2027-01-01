"""Gardens from LandDesigner against what was clicked and typed for them.

A dot of its screen was 100/457 feet, and the lot's top left corner was at 385, 147.
"""

import math
from pathlib import Path

import pytest
from PIL import Image, ImageChops

import oldcad
from oldcad.errors import FormatError, UnknownFormat
from oldcad.formats.landdesigner.document import Document
from oldcad.model.shapes import Arc, Bezier, Dimension, Line
from oldcad.shared import raster

OURS = Path(__file__).parents[1] / "data" / "sierra-landdesigner"
FILES = sorted(OURS.rglob("*.3dl"))
DOT = 100 / 457
near = pytest.approx


def read(name):
    return oldcad.read(OURS / f"{name}.3dl")


def only(name):
    """The one thing that was drawn."""
    (found,) = [item for item in read(name).objects if item.word not in ("lot", "camera", "compass")]
    return found


def at(x, y):
    """Where a dot of the screen is on the lot."""
    return near(((x - 385) * DOT, 100 - (y - 147) * DOT), abs=0.35)


def test_there_are_files():
    assert len(FILES) == 71


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_every_file(path):
    data = path.read_bytes()
    assert oldcad.identify(data) == [oldcad.FORMATS["landdesigner"]]
    assert Document.parse(data).to_bytes() == data
    drawing = oldcad.read(path)
    assert not drawing.problem
    assert not [note for note in drawing.notes if "know" in note.text or "damaged" in note.text]


def test_the_lot():
    assert read("fine/lot-200x150").objects[0].shapes[0].boundaries == [[(0, 0), (200, 0), (200, 150), (0, 150)]]
    assert read("fine/lot-30m-20m").objects[0].shapes[0].boundaries[0][2] == near((98.43, 65.62), abs=0.01)


def test_fences():
    fence = only("fine/fence")
    assert (fence.word, fence.kind, fence.name) == ("fence", "fence", "Iron Fence")
    assert fence.shapes[0].points == [at(450, 250), at(700, 250), at(700, 400)]
    assert fence.attributes["height"].value == 6
    assert only("fine/fence-height4").attributes["height"].value == 4
    assert only("fine/fence-raised2").attributes["height above ground"].value == 2
    assert only("fine/fence-single").shapes[0].points == [at(450, 300), at(700, 300)]
    moved = only("fine/fence-moved").shapes[0].points
    assert moved[0] == at(500, 300)


def test_walls_are_as_thick_as_they_are():
    wall = only("fine/wall")
    assert (wall.kind, wall.shapes[0].pen.width, wall.attributes["height"].value) == ("wall", 1, 3)


def test_surfaces():
    (ring,) = only("fine/patio-rect").shapes[0].boundaries
    assert ring == [at(450, 250), at(600, 250), at(600, 400), at(450, 400)]
    (ring,) = only("fine/patio-polygon").shapes[0].boundaries
    assert ring == [at(450, 250), at(650, 250), at(700, 350), at(600, 450), at(450, 400)]
    (circle,) = only("fine/patio-circle").shapes[0].boundaries
    assert [type(part) for part in circle.parts] == [Bezier] * 4
    assert only("fine/patio-rect").attributes["material"].value == "Red Brick and Mortar Basketweave"


def test_surfaces_that_were_changed():
    (ring,) = only("fine/patio-resized").shapes[0].boundaries
    assert math.dist(ring[0], ring[1]) == near(43.74, abs=0.05)
    (ring,) = only("fine/patio-rotated").shapes[0].boundaries
    (x, y), (a, b) = ring[:2]
    assert abs(a - x) == near(abs(b - y))
    middle = [sum(values) / 4 for values in zip(*ring, strict=True)]
    assert tuple(middle) == at(525, 325)


def test_plants_and_accessories():
    plant = only("fine/plant")
    assert (plant.kind, plant.name) == ("plant", "Mounded")
    (circle,) = plant.shapes[0].boundaries
    assert isinstance(circle, Arc)
    assert (circle.centre, circle.radius) == (at(500, 450), 1)
    (board,), (turned,) = (
        only(f"fine/{name}").shapes[0].boundaries for name in ("diving-board", "diving-board-turned")
    )
    sizes = [(math.dist(ring[0], ring[1]), abs(ring[0][0] - ring[2][0])) for ring in (board, turned)]
    assert sizes == [near((2, 2)), near((2, 10))]


def test_groups():
    found = read("garden")
    groups = [item for item in found.everything() if item.word == "group"]
    assert [len(item.children) for item in groups] == [19, 1]
    assert len([item for item in found.everything() if item.word == "plant"]) == 20


def test_notes():
    note = only("fine/note")
    line, box, text = note.shapes
    assert (line.points[0], line.ends) == (at(500, 300), ("arrow", ""))
    assert box.boundaries[0][0] == at(650, 380)
    assert (text.text, text.font, text.bold) == ("TEST NOTE", "Arial", False)
    assert only("fine/note-red").shapes[-1].pen.colour.rgb == (255, 0, 0)
    assert only("fine/note-bg-green").shapes[1].fill.colour.rgb == (0, 128, 0)
    assert len(only("fine/note-noarrow").shapes) == 2
    bold = only("fine/note-bold-italic").shapes[-1]
    assert bold.bold
    assert bold.slant
    large = only("fine/note-courier16").shapes[-1]
    assert (large.font, large.height / text.height) == ("Courier New", near(21 / 11))
    assert only("fine/note-multiline").shapes[-1].text == "FIRST LINE\nsecond line\nThird: 0123456789"
    assert only("fine/note-accents").shapes[-1].text == "Été à côté, façade naïve; Ångström 25° ±1"
    assert len(only("fine/note-long").shapes[-1].text) == 315


def test_tape_measures_say_what_the_program_does():
    tape = only("fine/tape").shapes[0]
    assert isinstance(tape, Dimension)
    assert tape.text == "54' 8\""
    assert only("fine/note-empty").shapes[0].text == "37' 2\""
    assert [item.shapes[0].text for item in read("nursery").objects if item.word == "tape measure"] == [
        "9' 2\"",
        "6' 4\"",
    ]


def test_notes_are_on_top():
    assert [item.word for item in read("nursery").objects][-2:] == ["tape measure"] * 2


def test_sprinklers_and_pipes():
    found = {item.name: item for item in read("irrig").objects}
    assert found["360 Degree Sweep"].shapes[0].radius == 9
    assert isinstance(found["Rectangular Sprinkler"].shapes[0], Line)
    assert len(found["Three Quarter Inch"].shapes[0].points) == 3


def test_what_is_not_drawn():
    assert "building-lost" in [note.code for note in read("slope").notes]
    assert "name-lost" in [note.code for note in read("fine/plant-labels").notes]


@pytest.mark.parametrize(
    "name", ["house", "everything", "patio-rotated", "patio-freeform", "road", "deck", "wall", "raised-bed"]
)
def test_our_picture_has_the_same_things(name):
    """What isn't bare ground in the program isn't in ours either, except next to an edge."""
    with Image.open(OURS / "fine" / "pictures" / f"{name}.png") as picture:
        theirs = picture.convert("RGB").crop((390, 152, 838, 600))
    drawing = read(f"fine/{name}")
    drawing.objects = [item for item in drawing.objects if item.word not in ("camera", "compass", "note")]
    image, _ = raster.draw(drawing, (1000, 1000))
    image = image.convert("RGB")
    white = ImageChops.difference(image, Image.new("RGB", image.size, (255, 255, 255)))
    image = image.crop(white.getbbox()).resize((458, 458)).crop((5, 5, 453, 453))
    wrong = 0
    for x in range(0, 444, 8):
        for y in range(0, 444, 8):
            # The ground has some noise in it, and the other things have patterns.
            spots = [(x + a, y + b) for a in range(4) for b in range(4)]
            bare = [
                sum(_near(picture.getpixel(spot), soil) for spot in spots) > 8
                for picture, soil in ((theirs, (224, 208, 192)), (image, (231, 219, 198)))
            ]
            wrong += bare[0] != bare[1]
    assert wrong < 40


def _near(rgb, other):
    return max(abs(one - two) for one, two in zip(rgb, other, strict=True)) < 24


@pytest.mark.parametrize("name", ["nursery", "fine/everything", "garden"])
def test_damaged_files(name):
    data = (OURS / f"{name}.3dl").read_bytes()
    for size in range(30, len(data) - 1100, 97):
        with pytest.raises(FormatError):
            oldcad.read(data[:size])
        assert oldcad.read(data[:size], tolerant=True).problem
    for place in range(23, len(data), 61):
        broken = bytearray(data)
        broken[place] ^= 0xFF
        oldcad.read(bytes(broken), tolerant=True)


def test_other_files():
    with pytest.raises(UnknownFormat):
        Document.parse(b"\x98\0\0\0\x12BTW Something Else")
