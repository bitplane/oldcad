"""Drawings with several sheets of paper."""

import io
import json
from pathlib import Path

import pytest
from PIL import Image

import oldcad
import oldcad.pillow
from oldcad.__main__ import about
from oldcad.errors import CannotWrite
from oldcad.model.drawing import UNITS, Drawing, Layer, SavedView, Sheet, View
from oldcad.model.shapes import Area, Colour, Fill, Line, Pen, Text
from oldcad.model.solids import Mesh
from oldcad.shared import raster
from oldcad.shared.sheets import one

DATA = Path(__file__).parent / "data"
RED, GREEN, BLUE = (Colour(rgb=rgb) for rgb in ((255, 0, 0), (0, 255, 0), (0, 0, 255)))


def square(x, y, colour, size):
    return Area([[(x, y), (x + size, y), (x + size, y + size), (x, y + size)]], fill=Fill(colour=colour))


@pytest.fixture
def house():
    """A red house of 10 m, on a sheet at 1:100 with something green on the paper, and a corner of it at 1:10."""
    drawing = Drawing(unit="mm")
    drawing.add(square(0, 0, RED, 10000))
    plan = drawing.add_sheet("Plan", (420, 297))
    drawing.add_view(plan, scale=100, corner=(20, 40))
    drawing.add(square(200, 10, GREEN, 50), sheet=plan)
    detail = drawing.add_sheet("Corner", (21, 29.7), "cm")
    drawing.add_view(detail, scale=10, corner=(5, 5), size=(500, 500), origin=(-9500, 0))
    drawing.add(square(1, 1, BLUE, 2), sheet=detail)
    return drawing


def picture(drawing, show=None, dpi=25.4):
    return raster.draw(drawing, dpi=dpi, show=show)[0]


def colours(drawing, show=None):
    found = {rgb for _, rgb in raster.draw(drawing, (600, 600), show=show)[0].getcolors(1 << 24)}
    return found & {RED.rgb, GREEN.rgb, BLUE.rgb}


def test_what_shows_on_each(house):
    assert [sheet.name for sheet in house.sheets] == ["Plan", "Corner"]
    assert house.front is house.sheets[0]
    assert [found.view for found in house.walk()] == [2, 1]
    assert [found.view for found in house.on("Corner").walk()] == [4, 3]
    assert [found.view for found in house.on(None).walk()] == [None]
    assert house.on(None).extent() == ((0, 0), (10000, 10000))
    assert len(list(house.everything())) == 3


def test_the_one_in_front_can_be_set(house):
    house.front = "Corner"
    assert (house.in_front, house.millimetres) == (1, (210, 297))
    house.front = None
    assert (house.front, house.millimetres) == (None, None)
    house.front = house.sheets[0]
    assert house.in_front == 0
    with pytest.raises(ValueError, match="Attic"):
        house.front = "Attic"


def test_two_that_are_alike_arent_mixed_up():
    drawing = Drawing(unit="mm")
    first, second = drawing.add_sheet("", (100, 100)), drawing.add_sheet("", (100, 100))
    drawing.add(square(0, 0, RED, 10), sheet=second)
    assert not list(drawing.on(first).walk()) and len(list(drawing.on(second).walk())) == 1


def test_pictures(house):
    plan = picture(house)
    assert plan.size == (420, 297)
    assert plan.getpixel((70, 297 - 90)) == RED.rgb and plan.getpixel((125, 297 - 90)) == (255, 255, 255)
    assert plan.getpixel((225, 297 - 35)) == GREEN.rgb
    corner = picture(house, "corner")
    assert corner.size == (210, 297) and colours(house, "Corner") == {RED.rgb, BLUE.rgb}
    # The window cuts off the rest of the house.
    assert corner.getpixel((75, 297 - 75)) == RED.rgb
    assert corner.getpixel((75, 297 - 110)) == corner.getpixel((40, 297 - 75)) == (255, 255, 255)
    assert colours(house, "model") == colours(house.on(None)) == {RED.rgb}


def test_ways_to_ask_for_one(house):
    wanted = picture(house, "Corner").tobytes()
    assert picture(house, "2").tobytes() == picture(house, house.sheets[1]).tobytes() == wanted
    assert picture(house.on(1)).tobytes() == picture(house.on(1), "sheet").tobytes() == wanted
    for show in ("3", "0", "Attic"):
        with pytest.raises(CannotWrite, match="Plan, Corner"):
            picture(house, show)
    with pytest.raises(CannotWrite):
        picture(house.on(None), "sheet")


def test_a_name_wins_over_a_number(house):
    house.sheets[0].name = "2"
    assert GREEN.rgb in colours(house, "2")
    house.sheets[0].name = "Plan"
    house.saved_views = [SavedView("2", (0, 0, 10, 10))]
    assert colours(house, "2") == {RED.rgb}


def test_saved_views_bring_their_sheet(house):
    house.saved_views = [SavedView("Mark", (1, 1, 2, 2), sheet=1), SavedView("Wall", (0, 0, 5, 5))]
    assert colours(house, "Mark") == {BLUE.rgb}
    assert colours(house, "Wall") == {RED.rgb}


@pytest.mark.parametrize("show", [None, "Corner", "model"])
def test_svg_has_the_same(house, show):
    text = oldcad.dumps(house, "svg", show=show).decode()
    there = {colour for colour in (RED, GREEN, BLUE) if "#{:02x}{:02x}{:02x}".format(*colour.rgb) in text.lower()}
    assert {colour.rgb for colour in there} == colours(house, show)


def test_a_program_with_one_sheet_gets_the_one_in_front(house):
    lost = [note for note in oldcad.FORMATS["turbodraw"].write(house)[1] if note.about == "sheet"]
    assert [(note.code, note.count) for note in lost] == [("sheet-lost", 1)]
    data, notes = oldcad.FORMATS["draftchoice"].write(house.on(None))
    assert [note.count for note in notes if note.about == "sheet"] == [2]
    found = oldcad.read(data)
    low, high = found.extent()
    assert (high[0] - low[0]) * UNITS[found.unit] == pytest.approx(10000, rel=1e-3)


def test_what_no_window_shows_is_said(house):
    full, part = (oldcad.FORMATS["deltacad"].write(house.on(name))[1] for name in ("Plan", "Corner"))
    assert "place-lost" not in {note.code for note in full}
    assert [note.count for note in part if note.code == "place-lost"] == [1], "only a corner of the house shows"
    house.views[2].size = 15000, 12000
    assert not [note for note in oldcad.FORMATS["deltacad"].write(house)[1] if note.code == "place-lost"]
    house.add(square(20000, 0, GREEN, 50))
    [lost] = [note for note in oldcad.FORMATS["deltacad"].write(house)[1] if note.code == "place-lost"]
    assert lost.count == 1


def test_paper_that_shows_a_little_isnt_in_front():
    """TurboCAD shows the whole bench, and its DXF says that the paper was open, with a window on one corner."""
    drawing = oldcad.read(DATA / "turbocad-4/tree-bench.dxf")
    assert len(drawing.sheets) == 1 and drawing.front is None
    assert "place-info" in {note.code for note in drawing.notes}
    assert len(list(drawing.walk())) > 100
    assert oldcad.read(DATA / "turbocad-4/viewport2.dxf").front, "most of the yard is in its windows"


def test_a_sheet_without_the_drawing_isnt_what_others_get(house):
    for view in house.views.values():
        view.open = not view.of_drawing
    _, notes = oldcad.FORMATS["turbodraw"].write(house)
    assert [note.count for note in notes if note.about == "sheet"] == [2]


def test_one_sheet_is_left_alone():
    drawing = Drawing(unit="mm", sheets=[Sheet("A4", (297, 210), "mm")], views={1: View(scale=10)})
    drawing.add(square(0, 0, RED, 100), view=1)
    assert one(drawing) is drawing and not drawing.has_model
    assert colours(drawing, "model") == {RED.rgb}
    assert not [note for note in oldcad.FORMATS["turbodraw"].write(drawing)[1] if note.about == "sheet"]


def test_taking_one_shows_the_same(house):
    for sheet in (None, *house.sheets):
        alone = one(house.on(sheet))
        assert len(alone.sheets) == (sheet is not None)
        assert picture(alone).tobytes() == picture(house.on(sheet)).tobytes()
        assert len(list(alone.walk())) == len(list(house.on(sheet).walk()))


def test_two_windows_on_a_sheet_and_one_with_its_own(house):
    window = house.add_view(house.sheets[0], scale=200, corner=(300, 40), size=(10000, 10000))
    both = one(house)
    assert sum(view.same_as is not None for view in both.views.values()) == 1
    assert len(list(both.walk())) == len(list(house.walk())) == 3
    house.add(square(0, 0, BLUE, 1000), view=window)
    both = one(house)
    assert len(list(both.walk())) == len(list(house.walk())) == 4
    assert colours(both) == {RED.rgb, GREEN.rgb, BLUE.rgb}


def test_a_second_sheet_leaves_what_was_on_the_first():
    drawing = Drawing(unit="mm", sheets=[Sheet("", (200, 100), "mm")], layers={1: Layer(1, RED, scale=50)})
    drawing.add(square(0, 0, RED, 2000), layer=1)
    before = picture(drawing).tobytes()
    drawing.add_sheet("Second", (100, 100))
    assert picture(drawing).tobytes() == before
    assert not colours(drawing, "Second")


def test_writing_on_the_only_sheet_leaves_what_was_on_it():
    drawing = Drawing(unit="mm", sheets=[Sheet("", (200, 100), "mm")])
    drawing.add(square(0, 0, RED, 20))
    drawing.add(square(50, 50, BLUE, 20), sheet=0)
    assert colours(drawing) == {RED.rgb, BLUE.rgb}


def test_a_new_sheet_is_empty():
    drawing = Drawing(unit="mm")
    drawing.add(square(0, 0, RED, 20))
    drawing.add_sheet("A4", (297, 210))
    assert not colours(drawing) and colours(drawing, "model") == {RED.rgb}


def test_groups_with_things_on_several_sheets(house):
    group = house.add(name="Both")
    house.add(Line([(0, 0), (5, 5)], Pen()), inside=group, sheet="Plan")
    house.add(Text((0, 0), "Hello", height=3), inside=group, sheet="Corner")
    assert [text.text for text in house.on(1).find(Text)] == ["Hello"]
    assert not list(house.find(Text))
    kinds = [type(shape) for item in one(house).everything() for shape in item.shapes]
    assert Line in kinds and Text not in kinds


def test_a_model_is_better_than_its_sheet_in_gltf():
    drawing = Drawing(unit="mm")
    drawing.add(Mesh([(0, 0, 0), (10, 0, 0), (0, 10, 0), (0, 0, 10)], [[0, 2, 1], [0, 1, 3], [1, 2, 3], [2, 0, 3]]))
    sheet = drawing.add_sheet("Paper", (100, 100))
    drawing.add_view(sheet)
    drawing.add(square(0, 0, GREEN, 5), sheet=sheet)
    data, notes = oldcad.FORMATS["gltf"].write(drawing, "gltf")
    assert any(note.code == "sheet-lost" for note in notes)
    assert "Paper" not in {node.get("name") for node in json.loads(data)["nodes"]}


def test_info_says_which(house):
    assert "Sheet: Plan, 420 x 297 mm, in front\nSheet: Corner, 21 x 29.7 cm\n" in about(house)


@pytest.fixture
def opened(house, monkeypatch):
    """The house as if it came from a file, as not every program can hold it."""

    def open_(front):
        reader = oldcad.FORMATS["draftchoice"]
        data, _ = reader.write(house.on(None))
        monkeypatch.setattr(type(reader), "read", lambda *_, **__: house.on(front))
        return Image.open(io.BytesIO(data))

    return open_


def test_each_sheet_is_a_frame(opened):
    with opened(1) as image:
        assert (image.n_frames, image.is_animated, image.tell(), image.size[0] < image.size[1]) == (2, True, 0, True)
        image.seek(1)
        assert image.tell() == 1 and image.size[0] > image.size[1]
        assert GREEN.rgb in {rgb for _, rgb in image.convert("RGB").getcolors(1 << 24)}
        with pytest.raises(EOFError):
            image.seek(2)
        file = io.BytesIO()
        image.seek(0)
        image.save(file, "TIFF", save_all=True)
        with Image.open(file) as pages:
            assert pages.n_frames == 2


def test_the_drawing_itself_is_a_frame_if_its_in_front(opened):
    with opened(None) as image:
        assert image.n_frames == 3 and image.size[0] == image.size[1]


def test_a_drawing_with_one_sheet_is_one_frame(opened, house):
    house.sheets.pop()
    with opened(0) as image:
        assert (image.n_frames, image.is_animated) == (1, False)
