"""Drawings that oldcad made or changed, saved for MTcad. The ones in written/ were opened in the program itself."""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import mtcad
from oldcad.formats.mtcad import document as raw
from oldcad.formats.mtcad import tables
from oldcad.formats.mtcad.document import Document
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Colour, Fill, Line, Marker, Pen, Reference, Text
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "mtcad"
DRAWINGS = sorted(MINE.rglob("*.dra"))
FILES = sorted(path for path in MINE.rglob("*") if path.suffix in oldcad.FORMATS["mtcad"].extensions)
RED, WHITE = Pen(colour=Colour(4)), Pen(colour=Colour(7))
near = pytest.approx


def made(*shapes, unit="mm", layers=None, **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    layers = layers or {1: model.Layer(1, Colour(7), "One", scale=100)}
    return model.Drawing(
        "test", objects, unit, layers=layers, paper=tables.BLACK, **{"palette": tables.PALETTE, **more}
    )


def written(drawing):
    data, notes = mtcad.write(drawing)
    return Document.parse(data), [note.text for note in notes]


def values(drawing):
    return [item.values for item in written(drawing)[0].items]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem + path.suffix)
def test_an_unchanged_file_is_the_same(path):
    data, notes = mtcad.write(oldcad.read(path))
    assert data == path.read_bytes() and not notes


def shape_of(item, document):
    """What matters in a record, with its numbers in the drawing's own unit."""
    step = document.unit[1]
    sizes = [round(value * step, 4) for value in item.values[:4]]
    look = item.colour, item.layer, item.style, item.values[4] if item.kind != raw.LINE else 0
    if item.kind != raw.TEXT:
        return item.kind, sizes, look
    gap, _, _, font, *_ = item.about
    # The text's base point can be another one for the same place, so only what it says counts.
    return item.kind, sizes[2:], look[:2], look[3], item.text, round(gap * step, 4), font


SIMPLE = ("arcs", "circles", "curves", "dims", "edits", "hatch", "layers", "lines", "metre", "p0001", "plan", "text")


@pytest.mark.parametrize("name", SIMPLE)
def test_the_same_records_from_the_shapes_alone(name):
    drawing = oldcad.read(MINE / f"{name}.dra")
    source = drawing.source
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    new, notes = written(drawing)
    assert not notes
    assert [shape_of(item, new) for item in new.items] == [shape_of(item, source) for item in source.items]
    assert new.scale == source.scale and new.layer_lists == source.layer_lists
    assert all(new.layer_name(number) == source.layer_name(number) for number in range(256))


def test_what_did_not_change_stays():
    drawing = oldcad.read(MINE / "lines.dra")
    source = drawing.source.items
    drawing.objects[2].shapes[0].points[1] = (12500, 4100)
    del drawing.objects[0]
    new, notes = written(drawing)
    assert not notes
    assert new.items[0] == source[1] and new.items[2:] == source[3:]
    assert new.items[1] == replace(source[2], values=(2000, 4000, 12500, 4100, 0))


def test_copies_follow_what_they_are_of():
    """The program draws the copies of a group from the number of its first record."""
    drawing = oldcad.read(MINE / "copies.dra")
    drawing.objects.insert(0, model.Object(900, "line", 1, shapes=[Line([(0, 0), (1, 1)], RED)]))
    drawing.objects[2].children.append(model.Object(901, "line", 1, shapes=[Line([(5, 5), (9, 9)], RED)]))
    new, notes = written(drawing)
    assert not notes
    copies = [item for item in new.items if item.kind == raw.TEXT]
    assert len(copies) == 8 and {item.copied[:2] for item in copies} == {(2, 5)}
    assert len([item for item in new.items if item.group == 2]) == 5
    again = mtcad.read(new.to_bytes())
    assert len(list(again.walk())) == len(list(oldcad.read(MINE / "copies.dra").walk())) + 1 + 9


def test_layers():
    drawing = oldcad.read(MINE / "layers.dra")
    drawing.layers[5].visible = True
    drawing.layers[3] = replace(drawing.layers[3], name="A very long name for a layer")
    drawing.layer_lists["New"] = [3, 40]
    new, notes = written(drawing)
    assert notes == ["A name was cut to 18 letters, or half as many Japanese ones"]
    assert new.shown(5) and new.layer_name(3) == "A very long name f" and new.layer_name(5) == "壁"
    assert new.layer_lists[-1][1:] == ("New", [3, 40])
    assert new.items == drawing.source.items


def test_an_overlay_taken_away():
    drawing = oldcad.read(MINE / "fine" / "ovtwo.dra")
    drawing.objects.remove(next(item for item in drawing.objects if item.kind == "overlay"))
    assert [overlay.name for overlay in written(drawing)[0].overlays] == ["s50"]


def test_a_changed_file_keeps_its_decimals():
    drawing = oldcad.read(MINE / "s100.dra")
    drawing.objects[0].shapes[0].points[0] = (1000.4, 500)
    assert values(drawing)[0][0] == 1000  # as the file has no decimals


# The program opened these, showed them right and saved them again, with the same records.


def records(name):
    return Document.parse((MINE / "written" / f"{name}.dra").read_bytes()).items


def test_changed_copies_in_the_program():
    drawing = oldcad.read(MINE / "copies.dra")
    drawing.objects[1].children.append(
        model.Object(900, "line", 1, shapes=[Line([(4000, 2000), (4000, 4000)], Pen(colour=Colour(6)))])
    )
    line = Line([(1000, 20000), (9000, 20000)], Pen(colour=Colour(5)))
    drawing.objects.insert(1, model.Object(901, "line", 1, shapes=[line]))
    assert written(drawing)[0].items == records("copies-edited")


def test_changed_layers_in_the_program():
    drawing = oldcad.read(MINE / "layers.dra")
    drawing.layers[5] = replace(drawing.layers[5], visible=True, name="Now shown 壁")
    drawing.layers[3] = replace(drawing.layers[3], visible=False)
    drawing.objects.pop()
    drawing.layer_lists = {"New list": [3, 5], **drawing.layer_lists}
    new, saved = written(drawing)[0], Document.parse((MINE / "written" / "layers-edited.dra").read_bytes())
    assert (new.items, new.names, new.bits(raw.SHOWN)) == (saved.items, saved.names, saved.bits(raw.SHOWN))


def test_a_changed_text_in_the_program():
    drawing = oldcad.read(MINE / "plan.dra")
    text = next(shape for item in drawing.objects for shape in item.shapes if isinstance(shape, Text))
    text.text = "Changed 変更"
    text.length = text.width * 2 * len(text.text)
    assert written(drawing)[0].items == records("plan-edited")


def test_a_drawing_from_another_program_in_this_one():
    drawing = oldcad.read(DATA / "jw-cad" / "plan.jwc")
    assert written(drawing)[0].items == records("jw-plan")


# New drawings


def test_shapes():
    found = values(
        made(
            Line([(0, 0), (100, 0), (100, 50)], RED, closed=True),
            Arc((10, 20), 5, 0, math.tau, RED),
            Arc((10, 20), 5, math.radians(90), math.radians(-45), RED),
            Marker("point", [(7, 8)]),
        )
    )
    whole = raw.DEGREE * 360
    assert found[:3] == [(0, 0, 100, 0, 0), (100, 0, 100, 50, 0), (100, 50, 0, 0, 0)]
    assert found[3:] == [(10, 20, 5, 0, whole), (10, 20, 5, 315 * raw.DEGREE, 90 * raw.DEGREE), (7, 8, 0, 0, whole)]


def test_lines_that_belong_together_are_a_group():
    new, _ = written(made(Line([(0, 0), (10, 0), (10, 5)], RED), Line([(0, 0), (1, 1)], RED)))
    groups = [item.group for item in new.items]
    assert groups[0] == groups[1] != 0 and groups[2] == 0


def test_decimals():
    for value, decimals in ((1000, 0), (10.5, 1), (1.2345, 4), (1 / 3, 4)):
        new, _ = written(made(Line([(0, 0), (value, 0)], RED)))
        assert new.head[raw.DECIMALS] == decimals
        assert new.items[0].values[2] * new.unit[1] == near(value, abs=1e-4)
    large, _ = written(made(Line([(0.5, 0), (2e9, 0)], RED)))
    assert large.items[0].values[2] * large.unit[1] == near(2e9)
    with pytest.raises(FormatError):
        mtcad.write(made(Line([(0, 0), (1e12, 0)], RED)))


def test_scales():
    for scale, written_as, notes in ((50, 50, 0), (0.5, -2, 0), (70.6, 71, 1)):
        layers = {1: model.Layer(1, Colour(7), "", scale=scale)}
        new, found = written(made(Line([(0, 0), (1, 1)], RED), layers=layers))
        assert int.from_bytes(new.head[raw.SCALE : raw.SCALE + 4], "little", signed=True) == written_as
        assert len(found) == notes


def test_texts():
    shown = {}
    for align in ("left", "centre", "right"):
        text = Text((100, 50), "Ab 小屋", "Gothic", 42, 30, angle=0.5, align=align, length=500, pen=RED)
        new, notes = written(made(text))
        assert not notes
        [again] = [shape for item in mtcad.read(new.to_bytes()).objects for shape in item.shapes]
        assert again.position == near(text.position, abs=1) and again.length == near(500, abs=5)
        assert (again.text, again.align, again.font) == ("Ab 小屋", align, "Gothic")
        assert again.height == near(42, abs=0.5) and again.angle == near(0.5)
        shown[align] = new.items[0].values[:2]
    assert len(set(shown.values())) == 1  # the base point is at another side, and not the place


def test_long_and_odd_texts():
    new, notes = written(made(Text((0, 0), "x" * 600, "", 42, 30, pen=RED)))
    assert sum(len(item.text) for item in new.items) == 600 and max(len(item.text) for item in new.items) <= 255
    new, notes = written(made(Text((0, 0), "5 m² ☃", "", 42, 30, pen=RED)))
    assert new.items[0].text.startswith("5 ㎡") and notes


def test_white_lines_on_black_paper():
    """A pen that's the colour of the paper in the program would be lost, and lines mustn't become filled."""
    data, notes = mtcad.write(made(Line([(0, 0), (100, 0), (100, 50)], WHITE, closed=True)))
    assert not notes and {item.colour for item in Document.parse(data).items} == {7}
    image = raster.draw(mtcad.read(data), (200, 200))[0].convert("L")
    dark, light = image.histogram()[0], sum(image.histogram()[129:])
    assert 0 < light < dark / 4


def test_filled_areas_and_black_lines():
    """It has no fills, and black is the paper."""
    square = [(0, 0), (100, 0), (100, 100), (0, 100)]
    new, notes = written(made(Area([square], Fill(Colour(4)))))
    assert new.items and "A filled area became lines" in notes
    drawing = made(Line([(0, 0), (1, 1)], Pen(colour=Colour(None, (0, 0, 0)))), palette=())
    drawing.paper = (255, 255, 255)
    new, notes = written(drawing)
    assert [item.colour for item in new.items] == [7] and len(notes) == 1


def test_symbols_become_groups():
    symbol = model.Object(50, "symbol", 1, name="S", shapes=[Line([(0, 0), (5, 0)], RED), Line([(5, 0), (5, 5)], RED)])
    drawing = made(Reference("S", target=50), Reference("S", model.Place.at((20, 0)), 50), symbols=[symbol])
    new, _ = written(drawing)
    assert sorted(item.values[:4] for item in new.items) == [(0, 0, 5, 0), (5, 0, 5, 5), (20, 0, 25, 0), (25, 0, 25, 5)]


@pytest.mark.parametrize("name", ["jw-cad/plan.jwc", "minicad-mac-1/millwheel.mcd", "felixcad/TROUGHCOVER.flx"])
def test_drawings_from_other_programs(name):
    data, _ = mtcad.write(oldcad.read(DATA / name))
    again = oldcad.read(data)
    assert mtcad.accepts(data) and len(oldcad.identify(data)) == 1
    assert raster.draw(again, (200, 200))[0].convert("L").getextrema()[1] > 100
    assert mtcad.write(again)[0] == data
