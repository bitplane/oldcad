"""Drawings that oldcad made or changed, saved for DynaCADD. The program on the Atari opened files like these."""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import dynacadd
from oldcad.formats.dynacadd import document as raw
from oldcad.formats.dynacadd import settings
from oldcad.model.drawing import Drawing, Group, Layer, Object, Sheet, View
from oldcad.model.shapes import Arc, Area, Bezier, Colour, Ellipse, Fill, Line, Marker, Pen, Place, Text
from oldcad.model.solids import Mesh
from oldcad.shared import raster
from tests.dimension_sheet import sheet
from tests.hatching import hatched
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data"
ATARI, AMIGA = (DATA / f"dynacadd-{name}" for name in ("atari", "amiga"))
DRAWINGS = [
    *sorted((ATARI / "fine").glob("*.DEF")),
    *sorted((AMIGA / "fine").glob("*/Sheet.DPT")),
    *(ATARI / name for name in ("ferry-bell/BELL.DEF", "extrusion/X4.DEF", "dimensions/DIMS.DEF")),
    AMIGA / "views" / "Views" / "Sheet.DPT",
]
BLACK, RED, TEAL = (Colour(rgb=rgb) for rgb in ((0, 0, 0), (255, 0, 0), (12, 99, 111)))
PAPER = {"sheets": [Sheet("", (297, 210), "mm")], "views": {1: View()}}


def near(value, off=0.001):
    return pytest.approx(value, abs=off)


def made(*shapes, **more):
    objects = [Object(number, "", 1, 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return Drawing("test", objects, "mm", **{"layers": {1: Layer(1, BLACK)}, **PAPER, **more})


def model(*shapes, **more):
    drawing = made(*shapes, **{"sheets": [], "views": {}, **more})
    drawing.objects = [replace(item, view=None) for item in drawing.objects]
    return drawing


def again(drawing, version=None):
    data, _ = dynacadd.write(drawing, version)
    assert oldcad.identify(data) == [oldcad.FORMATS["dynacadd"]]
    return oldcad.read(data)


def bare(drawing):
    """Without what it was read from."""
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    return drawing


@pytest.mark.parametrize("path", DRAWINGS, ids=lambda path: f"{path.parent.name}-{path.name}")
def test_a_new_file_has_the_same_things(path):
    drawing = bare(oldcad.read(path))
    after = again(drawing)
    assert len(after.objects) == len(drawing.objects) and len(after.groups) == len(drawing.groups)
    pictures = (raster.draw(each, size=(600, 440))[0].convert("L") for each in (drawing, after))
    assert wrong_pixels(*pictures) < 0.5


def test_changes_leave_the_rest_alone():
    path = ATARI / "prims" / "PRIMS" / "SHEET.DPT"
    drawing, before = oldcad.read(path), raw.Objects.parse(path.read_bytes())
    drawing.objects.pop(0)
    drawing.add(Line([(1, 2), (3, 4)], Pen(colour=BLACK)), layer=0)
    files = dynacadd.write_files(drawing)[0]
    after = raw.Objects.parse(files[".dpt"])
    assert [entity.data for entity in after.entities[:-1]] == [entity.data for entity in before.entities[1:]]
    assert (after.entities[-1].kind, after.entities[-1].layer) == (raw.LINE, 0)
    assert after.entities[-1].numbers == near([value / 2.54 for value in (1, 2, 3, 4)])


def test_each_kind_of_file_has_its_part(tmp_path):
    drawing = oldcad.read(ATARI / "ferry-bell" / "BELL.DEF")
    oldcad.write(drawing, tmp_path / "BELL.PRT", "dynacadd")
    (tmp_path / "BELL").mkdir()
    oldcad.write(drawing, tmp_path / "BELL" / "SHEET.DPT", "dynacadd")
    assert (tmp_path / "BELL" / "SHEET.dwg").exists() or (tmp_path / "BELL" / "SHEET.DWG").exists()
    after = oldcad.read(tmp_path / "BELL" / "SHEET.DPT")
    assert len(after.objects) == len(drawing.objects)
    assert [view.name for view in after.views.values()] == [view.name for view in drawing.views.values()]
    before = raw.Objects.parse((ATARI / "ferry-bell" / "BELL.PRT").read_bytes())
    wrote = raw.Objects.parse((tmp_path / "BELL.PRT").read_bytes())
    assert sorted(entity.kind for entity in wrote.entities) == sorted(entity.kind for entity in before.entities)
    for one, other in zip(wrote.entities[:9], before.entities[:9], strict=True):
        assert one.numbers == near(other.numbers, 1e-6)


def test_a_part_says_what_it_leaves_out():
    drawing = oldcad.read(ATARI / "ferry-bell" / "BELL.DEF")
    for version in ("prt", "dpt"):
        assert "object-lost" in {note.code for note in dynacadd.write(drawing, version)[1]}


def test_what_shapes_become():
    after = again(
        made(
            Line([(0, 0), (9, 0), (9, 9)], Pen(), closed=True),
            Arc((50, 50), 20, 1, 3),
            Ellipse((90, 50), (20, 10), 0.5, 0, math.tau),
            Bezier([(0, 50), (10, 90), (20, 10), (30, 50)], Pen()),
            Marker("plus", [(5, 5), (6, 6)]),
        )
    )
    assert [type(item.shapes[0]) for item in after.objects] == [Line] * 3 + [Arc, Ellipse, Bezier, Marker, Marker]
    assert [len(group.members) for group in after.groups] == [3, 2]
    arc, oval, curve = (after.objects[place].shapes[0] for place in (3, 4, 5))
    assert (arc.centre, arc.radius, arc.start, arc.end) == (near((50, 50)), near(20), near(1), near(3))
    assert (oval.radii, oval.angle) == (near((20, 10)), near(0.5))
    assert [point[:2] for point in curve.points] == [near(point) for point in [(0, 50), (10, 90), (20, 10), (30, 50)]]


def test_an_area_is_pieces_that_cover_it():
    ring = Area(
        [Line([(0, 0), (40, 0), (40, 40), (0, 40)], Pen()), Line([(10, 10), (30, 10), (30, 30), (10, 30)], Pen())],
        Fill(RED),
    )
    areas = [shape.boundaries[0] for item in again(made(ring)).objects for shape in item.shapes]

    def size(points):
        return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(points, [*points[1:], points[0]], strict=True))) / 2

    assert sum(map(size, areas)) == near(1200, 0.1)


def test_a_hatch_is_lines_in_a_group():
    after = again(made(hatched([[(0, 0), (40, 0), (40, 40), (0, 40)]], 5, 0, Pen())))
    assert all(isinstance(item.shapes[0], Line) for item in after.objects) and len(after.groups) == 1


def test_looks():
    pens = [
        Pen(colour=RED),
        Pen(colour=TEAL),
        Pen(colour=BLACK, weight=3),
        Pen(colour=BLACK, dashes=(6, 2, 1, 2), on_paper=True),
    ]
    after = again(made(*(Line([(0, place), (90, place)], pen) for place, pen in enumerate(pens))))
    red, teal, thick, dashed = (item.shapes[0].pen for item in after.objects)
    assert red.colour.rgb == (255, 0, 0) and teal.colour.rgb == near((12, 99, 111), 1)
    assert thick.weight == 3
    assert [round(dash, 1) for dash in dashed.dashes] == [near(dash, 0.2) for dash in (6, 2, 1, 2)]


def test_more_colours_than_there_are():
    colours = [Colour(rgb=(place * 12, 255 - place * 12, 40)) for place in range(20)]
    drawing = made(*(Line([(0, 0), (place, 9)], Pen(colour=colour)) for place, colour in enumerate(colours)))
    assert "colour-changed" in {note.code for note in dynacadd.write(drawing)[1]}


def test_a_text_of_another_font_keeps_its_length():
    before = Text(text="Shaft 12", position=(20, 30), height=5, width=4, font="Arial", length=33, pen=Pen())
    (text,) = (item.shapes[0] for item in again(made(before)).objects)
    assert (text.text, text.font, text.height, text.length) == (
        "Shaft 12",
        "LEROY_R",
        near(5),
        near(33 + 20 - text.position[0], 0.01),
    )
    assert text.proportional and text.position[0] < 20


def test_a_drawing_gets_a_sheet_and_a_scale():
    plan = again(sheet()).source.settings
    assert plan.scale == near(1 / 1.5, 1e-6)
    assert all(
        0 < (value + by) * plan.scale < size
        for entity in again(sheet()).source.flat
        if entity.kind == raw.LINE
        for point in entity.points
        for value, by, size in zip(point, plan.origin, (plan.width, plan.height), strict=True)
    )


def test_a_model_gets_four_views():
    box = [(x, y, z) for z in (0, 30) for x, y in ((0, 0), (50, 0), (50, 40), (0, 40))]
    faces = [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    after = again(model(Mesh(box, faces, fill=Fill(RED))))
    assert [view.name for view in after.views.values() if view.of_drawing] == ["Top", "Iso", "Front", "Right"]
    assert len(after.objects) == 6 and len(after.groups) == 1


def test_something_round_keeps_the_way_it_is_turned():
    place = Place((10, 20, 30), (1, 0, 0), (0, 0, 1), (0, -1, 0))
    drawing = model(Arc((5, 0), 8, 0.5, 2))
    drawing.objects[0].place = place
    (item,) = again(drawing).objects
    shape = item.shapes[0]
    for angle in (shape.start, shape.end):
        x, y = (at + shape.radius * turn(angle) for at, turn in zip(shape.centre, (math.cos, math.sin), strict=False))
        found = item.place.point((x, y, (*shape.centre, 0)[2]))
        assert min(math.dist(found, place.point((5 + 8 * math.cos(a), 8 * math.sin(a), 0))) for a in (0.5, 2)) < 1e-3


def test_groups_and_hidden_layers():
    drawing = made(*(Line([(0, place), (9, place)], Pen()) for place in range(4)))
    drawing.groups, drawing.layers[1].visible = [Group("a", [2, 3])], False
    after = again(drawing)
    assert [group.members for group in after.groups] == [[2, 3]] and not after.layers[1].visible
    assert "layer-info" in {note.code for note in dynacadd.write(drawing)[1]}
    assert "layer-info" not in {note.code for note in dynacadd.write(drawing, "dpt")[1]}


def test_a_place_that_is_no_number():
    for value in (math.nan, math.inf, 1e300):
        with pytest.raises(FormatError):
            dynacadd.write(made(Line([(0, 0), (value, 1)], Pen())))


def test_new_settings_are_the_size_that_the_program_wants():
    data = dynacadd.write_files(made(Line([(0, 0), (9, 1)], Pen())), "dpt")[0][".dwg"]
    plan = settings.read(data)
    assert len(data) == 21262 and (plan.width, plan.height) == near((297, 210))


def test_a_drawing_that_moves_to_another_file_keeps_its_sheet():
    path = ATARI / "ferry-bell" / "BELL.DEF"
    drawing = oldcad.read(path)
    drawing.layers[3] = Layer(3, BLACK, "Three")
    drawing.objects[0] = replace(drawing.objects[0], layer=3)
    after = again(drawing)
    assert after.objects[0].layer == 3 and after.views == drawing.views


def test_an_arc_past_the_right_ends_over_a_whole_turn():
    """As the program swaps angles that go down, and then it's the other part of the circle."""
    for shape in (Arc((50, 50), 20, 5, 7), Ellipse((50, 50), (20, 10), 0, -1, 1)):
        (entity,) = again(made(shape)).source.flat
        start, end = entity.numbers[-2:]
        assert 0 <= start < math.tau < end and end - start == near(2)


def test_a_sheet_says_if_its_model_changed_too():
    for place, lost in ((-1, False), (0, True)):
        drawing = oldcad.read(ATARI / "ferry-bell" / "BELL" / "SHEET.DPT")
        drawing.objects.pop(place)
        assert ("object-lost" in {note.code for note in dynacadd.write(drawing)[1]}) is lost
