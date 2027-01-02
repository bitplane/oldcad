"""DesignCAD files that we make or change.

DesignCAD 3D MAX 12 opened files like these, showed them as they are here, and saved the same numbers again.
"""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import designcad
from oldcad.formats.designcad.document import Document
from oldcad.model.drawing import Drawing, Group, Layer, Object
from oldcad.model.shapes import Arc, Area, Bezier, Colour, Dimension, Ellipse, Fill, Line, Pen, Text, named
from oldcad.model.solids import Mesh
from oldcad.shared.dimensions import measure_of, picture
from tests.dimension_sheet import SHEET, STRAIGHT, found, sheet
from tests.hatching import hatched, hatches

DATA = Path(__file__).parents[1] / "data" / "designcad"
TEXTS = sorted(path for path in DATA.rglob("*") if path.suffix in (".dc2", ".dc3"))
RED = Colour(rgb=(255, 0, 0))
PEN = Pen()


def drawing(*shapes, **fields):
    objects = [Object(number, "thing", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return Drawing("test", objects, layers={1: Layer(1, Colour(rgb=(0, 0, 0)), "Outline")}, **fields)


def again(made, version="dc3"):
    data, notes = designcad.write(made, version)
    assert oldcad.identify(data) == [oldcad.FORMATS["designcad"]]
    return designcad.read(data), [note.text for note in notes]


def shapes(made, kind=object):
    return [shape for item in made.objects for shape in item.shapes if isinstance(shape, kind)]


@pytest.mark.parametrize("path", TEXTS, ids=lambda path: path.name)
def test_unchanged_files_come_back(path):
    data = path.read_bytes()
    assert designcad.write(designcad.read(data)) == (data, [])
    assert designcad.write(designcad.read(data), path.suffix[1:]) == (data, [])


@pytest.mark.parametrize("name", ("lines", "text", "curves", "dimension-styles", "solids", "surfaces", "marks"))
def test_a_dcd_becomes_what_the_program_makes_of_it(name):
    """The records of our text file are those of the program's own."""
    ours = Document.parse(designcad.write(oldcad.read(DATA / f"{name}.dcd"))[0]).records
    theirs = Document.parse((DATA / f"{name}.dc3").read_bytes()).records
    assert len(ours) == len(theirs)
    for one, other in zip(ours, theirs, strict=True):
        for field in ("kind", "rgb", "text", "font", "look", "style", "layer"):
            assert getattr(one, field) == getattr(other, field), field
        for point, there in zip(one.points, other.points, strict=True):
            assert point == pytest.approx(there, abs=1e-3)


def test_text_in_a_flat_file_has_its_corners_in_place():
    source = oldcad.read(DATA / "text.dcd")
    made = Document.parse(designcad.write(source, "dc2")[0]).records
    theirs = {record.text: record for record in Document.parse((DATA / "text.dc2").read_bytes()).records if record.text}
    for name in ("Left", "Centre", "Right", "Angle 30", "Angle 90", "Slope"):
        ours = next(record for record in made if record.text == name)
        for point, there in zip(ours.points, theirs[name].points, strict=True):
            assert point[:2] == pytest.approx(there[:2], abs=0.1)


@pytest.mark.parametrize("version", ("dc2", "dc3"))
def test_shapes(version):
    made = drawing(
        Line([(0, 0), (10, 0), (10, 5)], Pen(colour=RED, width=0.5), True),
        Line([(0, 0), (10, 0)], Pen(dashes=(21 / 33 * 4, 12 / 33 * 4))),
        Arc((5, 5), 2, 0.5, 4, PEN),
        Arc((5, 5), 2, 0, math.tau, PEN),
        Ellipse((20, 5), (6, 3), 0.4, 0, math.tau, PEN),
        Ellipse((20, 5), (6, 3), 0.4, 1, 4, PEN),
        Bezier([(0, 0), (1, 3), (4, 3), (5, 0), (6, -3), (9, 1), (10, 0)], PEN),
        Bezier([(0, 0), (1, 3), (4, 3), (5, 0), (9, 1), (9, 2), (10, 0)], PEN),
        Text((1, 2), "Größe Ø5", "Arial", 2, 1.5, 0.5, align="right"),
        hatched([[(0, 0), (5, 0), (5, 5)], [(3, 1), (4, 1), (4, 2)]], 0.5, 0.3, PEN),
    )
    back, notes = again(made, version)
    assert notes == []
    triangle, dashed, arc, circle, whole, part, wave, *kinked, text, hatch = shapes(back)
    assert triangle.points[1][:2] == pytest.approx((10, 0))
    assert (triangle.pen.width, triangle.pen.colour.rgb) == (pytest.approx(0.5), (255, 0, 0))
    assert dashed.pen.dashes == pytest.approx((21 / 33 * 4, 12 / 33 * 4))
    assert (arc.start, arc.end) == pytest.approx((0.5, 4))
    assert circle.end - circle.start == pytest.approx(math.tau)
    assert (*whole.radii, whole.angle) == pytest.approx((6, 3, 0.4))
    assert part.end - part.start == pytest.approx(3)
    assert [point[:2] for point in wave.points] == [pytest.approx(point) for point in made.objects[6].shapes[0].points]
    assert len(kinked) == 2  # a control point is for both sides, so a curve with a corner is in two
    assert (text.text, text.align, text.position[:2]) == ("Größe Ø5", "right", pytest.approx((1, 2)))
    assert text.angle == pytest.approx(0.5)
    (hatch,) = hatches([hatch])
    assert (hatch.spacing, hatch.angle) == pytest.approx((0.5, 0.3))
    assert len(hatch.boundaries) == 2


def test_a_filled_area_is_a_close_hatch():
    back, notes = again(drawing(Area([[(0, 0), (9, 0), (9, 9)]], Fill(RED), PEN)))
    assert notes == ["DesignCAD doesn't fill areas, so they have a very close hatch"]
    (hatch,), (edge,) = hatches(shapes(back, Area)), shapes(back, Line)
    assert hatch.pen.colour.rgb == (255, 0, 0) and hatch.spacing < 0.02 and len(edge.points) >= 3


def test_solids_need_a_dc3():
    points = [(0, 0, 0), (4, 0, 0), (0, 4, 0), (0, 0, 4)]
    made = drawing(Mesh(points, [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)], fill=Fill(RED)))
    back, notes = again(made)
    (mesh,) = shapes(back, Mesh)
    assert notes == [] and len(mesh.faces) == 4
    back, notes = again(made, "dc2")
    assert not shapes(back, Mesh) and shapes(back, Line) and notes


def test_layers_and_groups():
    made = drawing(*(Line([(0, y), (9, y)], PEN) for y in range(4)), groups=[Group("", [2, 3])])
    made.layers[7] = Layer(7, Colour(rgb=(0, 0, 0)), "Seven")
    made.objects[3].layer = 7
    back, notes = again(made)
    assert notes == []
    assert [item.layer for item in back.objects] == [1, 1, 1, 7]
    assert (back.layers[1].name, back.layers[7].name) == ("Outline", "Seven")
    assert [group.members for group in back.groups] == [[2, 3]]


@pytest.mark.parametrize("name", ("dimension-styles.dc3", "hatches.dc3", "text-vector.dc3", "marks.dcd", "mixed.dc2"))
def test_only_what_changed_is_made_again(name):
    made = oldcad.read(DATA / name)
    before = made.source.records
    first = made.objects[0]
    made.objects = [*made.objects[1:], replace(first, id=1000, shapes=[Line([(0, 0), (1, 1)], PEN)], drawn=None)]
    data, _ = designcad.write(made, "dc2" if name.endswith("dc2") else "dc3")
    after = Document.parse(data).records
    kept = before[len(first.source) :]
    assert after[-1].kind == 1 and len(after) == len(kept) + 1
    for one, other in zip(after, kept, strict=False):
        assert (one.kind, one.text, one.rgb) == (other.kind, other.text, other.rgb)
        for point, there in zip(one.points, other.points, strict=True):
            assert point == pytest.approx(there, abs=1e-3)


@pytest.mark.parametrize("size", (1e-6, 1e-3, 1, 1e6))
def test_any_size(size):
    made = drawing(Line([(0, 0), (3 * size, size)], PEN), Text((0, 0), "a", "Arial", size, size))
    back, notes = again(made)
    assert notes == []
    assert shapes(back, Line)[0].points[1][:2] == pytest.approx((3 * size, size), rel=1e-4)


def test_an_empty_drawing():
    back, notes = again(drawing())
    assert not back.objects and not notes


def test_white_on_black_still_shows():
    line = Line([(0, 0), (9, 5)], Pen(colour=Colour(rgb=(255, 255, 255))))
    data, notes = designcad.write(Drawing("", [Object(1, "line", shapes=[line])], unit="mm", paper=(0, 0, 0)))
    ((found,),) = (item.shapes for item in designcad.read(data).objects)
    assert found.pen.colour.rgb == (0, 0, 0)
    assert "Something has another colour, because the paper does" in [note.text for note in notes]


NUMBERED = [name for name in SHEET if name != "only words"]


@pytest.mark.parametrize("version", ("dc2", "dc3"))
def test_dimensions_of_another_program_stay_dimensions(version):
    after, notes = again(sheet(*NUMBERED), version)
    assert not any("dimension" in note for note in notes)
    assert found(after) == [
        *(("100", "100"), ("80", "80"), ("100", "100"), ("85.29", "85.2925")),
        *(("R50", "R50"), ("Ø100", "Ø100"), ("60.26°", "60.2551°"), ("100", "about 100")),
    ]


@pytest.mark.parametrize("name", NUMBERED)
def test_a_dimension_without_a_picture(name):
    after, _ = again(sheet(name, drawn=False))
    assert found(after) == found(again(sheet(name))[0])


def test_a_dimension_always_has_its_number():
    """The program works it out, so one that says something else has to be lines and a text."""
    after, notes = again(sheet("only words"))
    assert not found(after) and "A dimension became lines and text" in notes
    assert [text.text for text in shapes(after, Text)] == ["see note"]


def test_an_angle_with_its_text_outside_is_lines():
    """The program would take it for the rest of the way round."""
    drawing = sheet("angle")
    item = drawing.objects[1]
    item.drawn = [replace(shape, position=(60, 220)) if isinstance(shape, Text) else shape for shape in item.drawn]
    assert not found(again(drawing)[0])


@pytest.mark.parametrize("text", ("35.50", "35 1/2", "35.5 mm", "2 x 35.5", "35' 6\""))
def test_a_number_is_written_the_same_way(text):
    shape = Dimension("linear", named(STRAIGHT, [(0, 0), (35.5, 0), (0, 15), (1, 15)]), text=text, pen=PEN)
    after, _ = again(drawing(shape))
    assert [said for _, said in found(after)] == [text]


def test_arrows_go_outside_when_there_is_no_room():
    shape = Dimension("linear", named(STRAIGHT, [(0, 0), (3, 0), (0, 15), (1, 15)]), pen=PEN)
    new = drawing(shape)
    new.objects[0].drawn = picture(measure_of(shape), "", 2, PEN)
    [record] = [record for record in Document.parse(designcad.write(new)[0]).records if record.kind == 75]
    xs = [point[0] / 8 for point in record.points[6:10]]
    assert xs[0] < xs[1] == pytest.approx(0) and xs[3] == pytest.approx(3) and xs[2] > 3
