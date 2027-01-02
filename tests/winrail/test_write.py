"""Plans that oldcad made or changed, saved for WinRail. The program opened and saved some of them again."""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import winrail
from oldcad.formats.winrail import document as raw
from oldcad.formats.winrail.document import Document
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Colour, Dimension, Fill, Line, Marker, Pen, Picture, Place, Text
from oldcad.model.solids import Mesh
from oldcad.shared import curves, raster
from tests.dimension_sheet import sheet

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "winrail"
FILES = sorted(path for path in MINE.rglob("*") if path.suffix.lower() == ".ral")
BLACK, WHITE, RED = (Colour(rgb=rgb) for rgb in ((0, 0, 0), (255, 255, 255), (255, 0, 0)))
INK = Pen(colour=BLACK)
near = pytest.approx


def made(*shapes, unit="mm", **more):
    objects = [model.Object(number, "", 0, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    more.setdefault("layers", {0: model.Layer(0, BLACK, scale=10)})
    return model.Drawing("test", objects, unit, **more)


def written(*shapes, **more):
    data, notes = winrail.write(made(*shapes, **more))
    return Document.parse(data), [note.text for note in notes]


FRAME = Line([(0, 0), (1000, 0), (1000, -1000), (0, -1000)], INK, True)  # so a place moves by (100, -100)


def read(name):
    return oldcad.read(MINE / name)


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_unchanged(path):
    data = path.read_bytes()
    assert winrail.write(winrail.read(data)) == (data, [])


@pytest.mark.parametrize("name", ["shapes", "bridge"])
def test_the_program_kept_it(name):
    """It opened one of our files and saved it again. `shapes` was all made here, and `bridge` was changed."""
    ours, theirs = (read(f"written/{stem}.ral") for stem in (name, f"{name}-saved"))
    assert ours.layers == theirs.layers
    assert len(ours.objects) == len(theirs.objects)
    for one, other in zip(ours.objects, theirs.objects, strict=True):
        assert one == other
    assert ours.source.settings == theirs.source.settings


def test_changed_plan():
    """Tracks that haven't changed stay tracks, and know what they're joined to by its new number."""
    drawing = read("OVERPASS.RAL")
    tracks = [item for item in drawing.objects if item.word == "track"]
    before = [[connector.element for connector in track.source.connectors] for track in tracks]
    gone = tracks[3]
    drawing.objects.remove(gone)
    drawing.objects.append(model.Object(99, "line", 0, shapes=[Line([(100, -100), (900, -100)], INK)]))
    tracks[0].layer = 1
    data, notes = winrail.write(drawing)
    assert not notes
    again = winrail.read(data)
    after = [item for item in again.objects if item.word == "track"]
    assert len(after) == len(before) - 1
    assert after[0].layer == 1 and after[1].layer == 0
    joints = [[connector.element for connector in track.source.connectors] for track in after]
    lost = gone.id - 1
    expected = [[-1 if to == lost else to - (to > lost) for to in ends] for ends in before]
    del expected[3]
    assert joints == expected
    solids = [sum(isinstance(shape, Mesh) for shape in item.shapes) for item in again.objects]
    assert sum(solids) > 30
    assert again.objects[-1].shapes[0].points == [(100, -100), (900, -100)]


def test_changed_track_is_lines():
    drawing = read("TRACK.RAL")
    del drawing.objects[0].shapes[-1]
    data, notes = winrail.write(drawing)
    assert "A track that was changed is only lines now" in [note.text for note in notes]
    assert {element.kind for element in Document.parse(data).elements} <= {raw.WIRE, raw.TEXT, raw.HOUSE}


def test_lines_and_curves():
    shapes = (
        Line([(100, -100), (300, -200)], Pen(width=12, colour=RED)),
        Arc((500, -500), 100, math.pi / 2, 0, INK),
        Arc((500, -500), 50, 0, math.tau, INK),
    )
    document, notes = written(FRAME, *shapes)
    assert not notes and document.size == (4000, 2000)
    frame, line, arc, circle = document.elements
    assert [element.kind for element in document.elements] == [raw.WIRE, raw.WIRE, raw.HOUSE, raw.HOUSE]
    assert len(frame.strokes) == 4 and line.at == near((200, -200)) and line.width == 12 and line.colour == 255
    # It's anticlockwise now, as the program needs.
    [stroke] = arc.strokes
    assert stroke.kind == raw.ARC and stroke.sweep == near(math.pi / 2) and stroke.heading == near(math.pi / 2)
    assert arc.at == near((700, -600)) and stroke.end == near((-100, 100))
    assert circle.strokes[0].kind == raw.CIRCLE and circle.strokes[0].radius == 50


def test_dashes_are_lines():
    document, notes = written(FRAME, Line([(0, 0), (100, 0)], Pen(dashes=(15, 5), colour=BLACK)))
    assert not notes and len(document.elements[1].strokes) == 5


def test_areas():
    """They only show if the plan is filled and there are lines round them."""
    square = [(0, 0), (100, 0), (100, -100), (0, -100)]
    document, _ = written(
        FRAME, Area([square], Fill(RED)), Area([Arc((500, -500), 50, 0, math.tau, INK)], Fill(RED), INK)
    )
    assert document.settings[raw.FILLED] == 1 and document.settings[raw.DISPLAY] == raw.FULL
    _, area, disc = document.elements
    assert area.patches[0].points == [(0, 0), (100, 0), (100, -100), (0, -100)]
    assert len(area.strokes) == 4 and area.colour == area.patches[0].colour == 255
    assert disc.patches[0].radius == 50 and disc.strokes[0].kind == raw.CIRCLE and disc.colour == 0


def test_texts():
    text = Text((100, -500), "Größe", "Arial", 71.6, 50, math.radians(30), bold=True, pen=Pen(colour=RED))
    document, notes = written(FRAME, text)
    element = document.elements[1]
    assert not notes and element.text == "Größe" and element.text_colour == 255
    font = element.font
    assert (font.name, font.height, font.angle, font.weight) == ("Arial", -100, 3300, 700)
    again = winrail.read(document.to_bytes()).objects[1].shapes[0]
    assert (
        again.position == near((200, -600))
        and again.height == near(71.6)
        and (again.font, again.bold) == ("Arial", True)
    )


def test_dimensions():
    drawing = read("fine/dim.ral")
    drawing.objects.append(model.Object(9, "line", 0, shapes=[Line([(0, 0), (9, 0)], INK)]))
    drawing.objects[0].shapes[0].pen = Pen(colour=RED)
    data, _ = winrail.write(drawing)
    [item] = [item for item in winrail.read(data).objects if item.word == "dimension"]
    assert isinstance(item.shapes[0], Dimension) and item.drawn[1].text == "401.0 mm"


def test_size():
    _, notes = written(Line([(0, 0), (90000, 0)], INK))
    assert notes == ["It's 5 times smaller, to fit on the board"]
    document, notes = written(Area([[(0, 0), (20, 0), (20, 10)]], Fill(RED)))
    assert notes == ["It's 50 times bigger, as WinRail only has whole millimetres for some things"]
    document, _ = written(Line([(0, 0), (9000, 7000)], INK))
    assert document.size == (9200, 7200)
    assert document.ground.across == [0, 9200]


def test_white_on_black():
    line = Line([(0, 0), (1000, 500)], Pen(colour=WHITE))
    data, _ = winrail.write(made(line, paper=(0, 0, 0)))
    picture, _ = raster.draw(winrail.read(data))
    assert picture.convert("L").getextrema()[0] < 128


def test_nothing_and_marks():
    document, _ = written()
    assert not document.elements
    document, notes = written(FRAME, Marker("centre", [(0, 0)]), Marker("point", [(5, -5)]))
    assert len(document.elements) == 2 and "A mark for the screen was left out" in notes


def test_layers():
    layers = {0: model.Layer(0, BLACK, "base"), 3: model.Layer(3, RED, "extra", False, False)}
    drawing = made(FRAME, Line([(0, 0), (500, -500)], Pen()), layers=layers)
    drawing.objects[1].layer = 3
    again = winrail.read(winrail.write(drawing)[0])
    assert [(layer.name, layer.visible) for layer in again.layers.values()] == [("base", True), ("extra", False)]
    assert again.objects[1].layer == 3 and again.objects[1].shapes[0].pen.colour == RED


@pytest.mark.parametrize(
    "name",
    [
        "thinking2d/shapes.2d",
        "claris-cad/seed-drying-screen.cad.bin",
        "deltacad/DIM.DC",
        "turbocad-4/tree-bench.tcw",
        "home-plan-pro",
        "winrail/LINEBOX.DXF",
    ],
)
def test_other_programs(name):
    path = DATA / name
    if path.is_dir():
        path = next(one for one in sorted(path.glob("*.pln")))
    data, _ = winrail.write(oldcad.read(path))
    assert oldcad.identify(data) == [oldcad.FORMATS["winrail"]]
    again = winrail.read(data)
    assert again.objects
    picture, _ = raster.draw(again, (400, 400))
    assert picture.convert("L").getextrema()[0] < 128


@pytest.mark.parametrize("target", ["dxf", "svg", "turbocad"])
def test_as_other_formats(target):
    """What's seen from the side doesn't go on a plan."""
    _, notes = oldcad.writer("", target).write(read("OVERPASS.RAL"))
    assert not any("solid" in note.text for note in notes)


def test_pictures():
    """WinRail opened one of these and saved it again with the same picture."""
    data = (DATA / "home-plan-pro" / "test.bmp").read_bytes()
    picture = Picture(Place.at((100, -400), (64, 48)), data, "test.bmp")
    found, notes = written(FRAME, picture, replace(picture, place=Place.at((500, -400), (64, 48), 0.5)))
    (element,) = (element for element in found.elements if element.kind == raw.PICTURE)
    assert (element.size, element.at) == ([64, -48], near((200, -452)))
    assert (element.picture, element.picture_name) == (data, "test.bmp")
    assert notes == ["A picture became only a frame"]


def measured(size, text="", **more):
    """A level, an upright and a leaning dimension, with a hundredth of their size for each millimetre in the sheet."""
    new = sheet("level", "upright", "aligned", size=6)
    place = Place.at((0, 0, 0), (size / 100, size / 100), 0)
    for item in new.objects:
        item.shapes, item.drawn = [curves.moved(shape, place, 0.01) for shape in item.shapes], None
        for shape in item.shapes:
            if isinstance(shape, Dimension):
                shape.text = text
    return replace(new, **more)


def test_dimensions_from_elsewhere():
    drawing = measured(500)
    data, notes = winrail.write(drawing)
    after = winrail.read(data)
    found = [(item, shape) for item in after.everything() for shape in item.shapes if isinstance(shape, Dimension)]
    assert [item.drawn[-1].text for item, _ in found] == ["500.0 mm", "400.0 mm", "500.0 mm"]
    assert all(math.cos(item.drawn[-1].angle) > -1e-6 for item, _ in found)  # so none is upside down
    assert not [note for note in notes if "dimension" in note.text]


@pytest.mark.parametrize(
    "drawing",
    [measured(500, "about 500"), measured(500, unit="in"), measured(20), measured(12345)],
    ids=["words", "inches", "small", "large"],
)
def test_dimensions_that_it_cannot_say(drawing):
    data, _ = winrail.write(drawing)
    assert not [1 for item in winrail.read(data).everything() for shape in item.shapes if isinstance(shape, Dimension)]
