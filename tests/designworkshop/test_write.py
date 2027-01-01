"""Models that we make or change.

DesignWorkshop Lite 1.8 opened files like these, showed them as they are here, and saved the same places again. It
turned some faces round when it did.
"""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import designworkshop
from oldcad.formats.designworkshop.document import Group as Grouped
from oldcad.model.drawing import Drawing, Group, Layer, Object
from oldcad.model.shapes import Arc, Area, Colour, Fill, Line, Pen, Place, Text
from oldcad.model.solids import Extrusion, Mesh
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data"
MODELS = sorted((DATA / "designworkshop").rglob("*.dw"))
BLACK, RED, WHITE = (Colour(rgb=rgb) for rgb in ((0, 0, 0), (200, 40, 30), (255, 255, 255)))


def read(name):
    return oldcad.read(DATA / "designworkshop" / f"{name}.dw")


def parts(drawing):
    return [item for item in drawing.everything() if item.shapes]


def drawing(*shapes, unit="m", **fields):
    objects = [Object(number, "thing", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return Drawing("test", objects, unit, layers={1: Layer(1, BLACK, "Outline")}, **fields)


def again(made):
    data, notes = designworkshop.write(made)
    assert oldcad.identify(data) == [oldcad.FORMATS["designworkshop"]]
    return designworkshop.read(data), [note.text for note in notes]


def square(x, y, size):
    return [(x, y), (x + size, y), (x + size, y + size), (x, y + size)]


def ink(drawing):
    image = raster.draw(drawing, (200, 200))[0].convert("L")
    return sum(image.histogram()[:200])


@pytest.mark.parametrize("path", MODELS, ids=lambda path: path.stem)
def test_unchanged_files_come_back(path):
    data = path.read_bytes()
    assert designworkshop.write(oldcad.read(path)) == (data, [])


@pytest.mark.parametrize("path", MODELS, ids=lambda path: path.stem)
def test_a_new_file_has_the_same_in_it(path):
    """One that's made from the drawing alone, without what the file said."""
    old = oldcad.read(path)
    for item in old.everything():
        item.attributes = {}
    new, notes = again(replace(old, source=None, program="test"))
    assert notes == []
    assert new.unit == old.unit
    assert [layer.name for layer in new.layers.values()] == [layer.name for layer in old.layers.values()]
    assert len(parts(new)) == len(parts(old))
    for one, other in zip(parts(new), parts(old), strict=True):
        assert (one.name, one.layer) == (other.name, other.layer)
        assert one.shapes[0].points == other.shapes[0].points
        if isinstance(one.shapes[0], Mesh):
            assert (one.shapes[0].faces, one.shapes[0].fill) == (other.shapes[0].faces, other.shapes[0].fill)
            assert len(one.shapes[0].edges) == len(other.shapes[0].edges)
        else:
            assert one.shapes[0] == other.shapes[0]


def test_saved_views_are_kept_in_a_new_file():
    old = read("11-views")
    new = again(replace(old, source=None))[0]
    saved = {view.name: view.turn for view in new.views.values()}
    for view in old.views.values():
        for point in ((1, 2, 3), (-4, 5, 6)):
            ours, theirs = (turn.point(point) for turn in (saved[view.name], view.turn))
            assert ours[:2] == pytest.approx(theirs[:2], abs=1e-3)
    kinds = [view.kind for view in new.source.views]
    assert kinds[:3] == ["Perspective", "Plan", "NorthElevation"]


def test_a_change_leaves_the_rest_as_it_was():
    path = DATA / "designworkshop" / "08-materials.dw"
    old = oldcad.read(path)
    item = parts(old)[1]
    item.shapes[0].fill.colour = Colour(rgb=(0, 0, 255))
    item.name = "Blue"
    data, notes = designworkshop.write(old)
    assert notes == []
    before, after = path.read_bytes().split(b"\r\n"), data.split(b"\r\n")
    changed = [(a, b) for a, b in zip(before, after, strict=True) if a != b]
    assert changed == [(b"Name:", b"Name: Blue"), (b"Color: 65535 64250 56026", b"Color: 0 0 65535")]


def test_a_wall_keeps_its_openings_when_it_is_moved():
    old = read("05-openings")
    old.objects[0].place = Place((1, 2, 3))
    new, notes = again(old)
    assert notes == []
    wall = new.source.items[0]
    assert [hole.kind for hole in wall.openings] == ["Opening", "PolyOpening"]
    assert wall.points[0] == (-9, -2, 3)
    assert wall.openings[0].points[0] == (-5, -1, 6)


def test_only_sliding_keeps_the_way_it_was_turned():
    for place, kept in ((Place((1, 2, 3)), True), (Place.at((0, 0), angle=1), False)):
        old = read("fine/rot-s")
        old.objects[0].place = place
        assert bool(again(old)[0].source.items[0].turn) == kept


def test_groups_and_phases_can_change():
    old = read("09-groups")
    old.objects[0].children[0].name = "Two"
    old.layers[2].name, old.layers[3].visible = "Yard", False
    old.objects[1].layer = 2
    old.objects[1].attributes = {}
    new, notes = again(old)
    assert notes == []
    assert new.objects[0].children[0].name == "Two"
    assert (new.layers[2].name, new.layers[3].visible) == ("Yard", False)
    assert new.objects[1].layer == 2
    assert [item.count for item in new.source.items if isinstance(item, Grouped)] == [2, 2]
    assert new.source.head[2].endswith(f" {len(new.source.items)}")


def test_a_locked_phase_stays_locked():
    old = read("07-phases")
    old.layers[1].name = "First"
    assert [phase.name for phase in again(old)[0].source.phases if not phase.unlocked] == ["Vegetation"]


def test_lines_and_curves():
    made = drawing(
        Line([(0, 0), (10, 0), (10, 5, 2)], Pen(colour=BLACK)),
        Arc((20, 0), 4, 0, math.tau, Pen(colour=BLACK)),
        Line([(1, 1), (1, 1)], Pen(colour=BLACK)),
    )
    new, notes = again(made)
    line, circle = parts(new)
    assert line.shapes[0].points == [(0, 0, 0), (10, 0, 0), (10, 5, 2)]
    assert circle.shapes[0].closed
    assert all(math.dist(point, (20, 0, 0)) == pytest.approx(4, abs=0.01) for point in circle.shapes[0].points)
    assert "A dot was left out, as it has no size" in notes


def test_lines_are_half_as_light_as_their_colour():
    new, notes = again(drawing(Line([(0, 0), (1, 0)], Pen(colour=Colour(rgb=(100, 20, 0))))))
    assert new.source.items[0].colour == (51400, 10280, 0)
    assert (parts(new)[0].shapes[0].pen.colour.rgb, notes) == ((100, 20, 0), [])
    notes = again(drawing(Line([(0, 0), (1, 0)], Pen(colour=RED))))[1]
    assert notes == ["A light line is darker, as all the program's lines are"]


def test_an_area_with_a_hole_and_something_in_it():
    edges = [square(3, 3, 1), square(0, 0, 8), square(2, 2, 4), square(20, 0, 2)]
    new, notes = again(drawing(Area(edges, Fill(RED), Pen(colour=BLACK))))
    meshes = [item.shapes[0] for item in parts(new)]
    assert sorted(len(mesh.points) for mesh in meshes) == [4, 4, 8]
    assert sum(len(mesh.edges) for mesh in meshes) == 16
    assert all(mesh.fill.colour == RED for mesh in meshes)
    assert notes == []
    assert new.objects[0].kind == "group"


def test_text_is_lines():
    new, notes = again(drawing(Text((0, 0), "Café", "Arial", 2, 1, pen=Pen(colour=BLACK))))
    assert "A text became lines" in notes
    points = [point for item in parts(new) for point in item.shapes[0].points]
    assert max(point[1] for point in points) >= 2


def test_solids():
    outline = Line([(0, 0), (4, 0), (0, 3)], Pen(), True)
    new = again(drawing(Extrusion(outline, (0, 0, 5), Pen(colour=BLACK), Fill(RED))))[0]
    (solid,) = new.source.items
    assert (solid.kind, len(solid.points), len(solid.edges), len(solid.faces)) == ("Extrusion", 6, 9, 5)


def test_faces_look_outwards():
    """The program doesn't show a face that looks away from you, unless there's another one on the back of it."""
    outline, fill = Line(square(0, 0, 2), Pen(), True), Fill(RED)
    for push in (5, -5):
        (solid,) = again(drawing(Extrusion(outline, (0, 0, push), Pen(), fill)))[0].source.items
        # The one at the bottom is clockwise from above, where y goes down the page.
        bottom = min(solid.faces, key=lambda face: sum(solid.points[place][2] for place in face))
        (ax, ay, _), (bx, by, _), (cx, cy, _) = (solid.points[place] for place in bottom[:3])
        assert (bx - ax) * (cy - by) - (by - ay) * (cx - bx) > 0
    sheet = again(drawing(Area([square(0, 0, 2)], fill)))[0].source.items[0]
    assert [sorted(face) for face in sheet.faces] == [[0, 1, 2, 3]] * 2
    assert sheet.faces[0] == sheet.faces[1][::-1]
    wall = Line([(0, 0), (2, 0), (2, 2)], Pen())
    assert len(again(drawing(Extrusion(wall, (0, 0, 5), Pen(), fill)))[0].source.items[0].faces) == 4


def test_a_solid_without_a_colour_is_white():
    outline = Line(square(0, 0, 2), Pen(), True)
    new, notes = again(drawing(Extrusion(outline, (0, 0, 5), Pen(colour=BLACK))))
    assert new.source.items[0].kind == "Cube"
    assert parts(new)[0].shapes[0].fill.colour == WHITE
    assert "A solid that could be seen through isn't any more" in notes


def test_groups_from_other_programs():
    lines = [Line([(0, place), (5, place)], Pen(colour=BLACK)) for place in range(4)]
    made = drawing(*lines, groups=[Group("Pair", [1, 3]), Group("Other", [3, 4])])
    new, notes = again(made)
    assert [(item.name, len(item.children)) for item in new.objects if item.children] == [("Pair", 2)]
    assert notes == ["The groups were left out"]


def test_white_lines_on_black_paper_can_be_seen():
    for colour in (WHITE, Colour()):
        made = drawing(Line([(0, 0), (5, 5)], Pen(colour=colour)), paper=(0, 0, 0))
        new = again(made)[0]
        assert parts(new)[0].shapes[0].pen.colour.rgb == (0, 0, 0)
        assert ink(new) > 50


@pytest.mark.parametrize(("unit", "known", "size"), [("yd", "ft", 3), ("", "mm", 1), ("in", "in", 1)])
def test_units(unit, known, size):
    new = again(drawing(Line([(0, 0), (5, 5)], Pen(colour=BLACK)), unit=unit))[0]
    assert new.unit == known
    assert parts(new)[0].shapes[0].points[1] == pytest.approx((5 * size, 5 * size, 0))


def test_the_floor_is_as_big_as_the_model():
    for reach, floor in ((0.3, "5"), (1000, "2000"), (20, "50")):
        new = again(drawing(Line([(0, 0), (reach, 0)], Pen(colour=BLACK)), unit="ft"))[0]
        assert new.source.settings["BackgroundGridSizeAndSpacing"].split(",")[0] == floor


def test_something_small_has_a_view_of_its_own():
    """The program doesn't show a floor that's only a few inches across."""
    new = again(drawing(Line([(0, 0), (50, 20, 10)], Pen(colour=BLACK)), unit="mm"))[0]
    (view,) = new.source.views
    assert (view.name, view.kind) == ("Close", "Perspective")
    assert view.look == (25, -10, 5)
    assert math.dist(view.eye, view.look) == pytest.approx(304.8)


def test_something_too_big():
    notes = again(drawing(Line([(0, 0), (4, 2)], Pen(colour=BLACK)), unit="km"))[1]
    assert notes == ["It's so big that the program might not show it"]


@pytest.mark.parametrize(
    "name", ("designcad/solids.dcd", "minicad-mac-1/extrude.mcd", "draftchoice/shapes.dch", "felixcad/primitives.flx")
)
def test_drawings_from_other_programs(name):
    new = again(oldcad.read(DATA / name))[0]
    assert parts(new)
    assert ink(new) > 50


def test_an_empty_drawing():
    new, notes = again(Drawing("test", [], "m"))
    assert (new.objects, notes, len(new.layers)) == ([], [], 1)


def test_numbers_that_are_too_big():
    with pytest.raises(oldcad.FormatError):
        designworkshop.write(drawing(Line([(0, 0), (1e12, 0)], Pen(colour=BLACK))))
