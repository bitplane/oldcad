"""Drawings that oldcad made or changed, saved for ST-CAD. The program opened files like these."""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import stcadkrutz
from oldcad.formats.stcadkrutz import document as raw
from oldcad.formats.stcadkrutz import tables
from oldcad.formats.stcadkrutz.document import Document
from oldcad.model.drawing import Drawing, Layer, Object, Sheet, View
from oldcad.model.shapes import Arc, Area, BSpline, Colour, Dimension, Ellipse, Fill, Line, Marker, Pen, Text
from oldcad.shared import raster
from tests.dimension_sheet import found, sheet
from tests.hatching import hatched
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "st-cad"
DRAWINGS = sorted(MINE.rglob("*.DVG"))
BLACK, RED = Colour(rgb=(0, 0, 0)), Colour(rgb=(255, 0, 0))
PAPER = {"sheets": [Sheet("", (297, 210), "mm")], "views": {1: View()}}


def near(value, off=0.001):
    return pytest.approx(value, abs=off)


def made(*shapes, **more):
    objects = [Object(number, "", 1, 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return Drawing("test", objects, "mm", **{"layers": {1: Layer(1, BLACK)}, **PAPER, **more})


def written(drawing):
    data, notes = stcadkrutz.write(drawing)
    assert oldcad.identify(data) == [oldcad.FORMATS["stcadkrutz"]]
    return Document.parse(data), [note.text for note in notes]


def again(drawing):
    return oldcad.read(written(drawing)[0].to_bytes())


def one(drawing):
    """The one shape that there is after it's written and read."""
    ((shape,),) = (item.shapes for item in again(drawing).objects)
    return shape


def bare(drawing):
    """Without what it was read from."""
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    return drawing


@pytest.mark.parametrize("path", DRAWINGS, ids=lambda path: path.stem)
def test_a_new_file_has_the_same_things(path):
    drawing, before = bare(oldcad.read(path)), Document.parse(path.read_bytes())
    if not before.records:
        return
    after = written(drawing)[0]
    assert sorted(record.kind for record in after.records) == sorted(
        record.kind for symbol in [before, *before.symbols] for record in symbol.records
    )
    if path.name.startswith(("05POINT", "clipboard")):
        return  # as how points look isn't something that a drawing has, and there's no sheet on the clipboard
    pictures = (raster.draw(one, size=(600, 440))[0].convert("L") for one in (drawing, oldcad.read(after.to_bytes())))
    assert wrong_pixels(*pictures) < 0.3


def test_changes_leave_the_rest_alone():
    path = MINE / "20DOOR.DVG"
    drawing, before = oldcad.read(path), Document.parse(path.read_bytes())
    gone = drawing.objects.pop(0)
    layer = next(iter(drawing.layers))
    drawing.objects.append(
        Object(999, "line", layer, 1, shapes=[Line([(5, 5), (100, 50), (150, 50)], Pen(colour=RED))])
    )
    after, notes = written(drawing)
    assert not notes and after.settings == before.settings and after.layers == before.layers
    count = len(after.records) - 2
    lost = len(gone.source or ()) + sum(len(child.source) for child in gone.children)
    assert count == len(before.records) - lost
    assert sorted(record.data for record in after.records[:count]) < sorted(record.data for record in before.records)
    assert {record.data for record in after.records[:count]} <= {record.data for record in before.records}
    first, second = after.records[count:]
    assert first.group == second.group and first.group not in {record.group for record in before.records}
    assert first.pen == 2 and after.values[19] > first.group


def test_everything_that_is_drawn():
    line = one(made(Line([(10, 20), (60, 20)], Pen(width=0.7, colour=RED))))
    assert line.points == [(10, 20), (60, 20)] and line.pen.width == near(0.7) and line.pen.colour.rgb == (255, 0, 0)
    circle = one(made(Arc((100, 50), 20, 0, math.tau)))
    assert circle.radius == 20 and circle.end == math.tau
    arc = one(made(Arc((100, 50), 20, 1, 3)))
    assert (arc.start, arc.end) == near((1, 3))
    ellipse = one(made(Ellipse((100, 50), (40, 20), 0.3, 1, 2)))
    assert ellipse.radii == (40, 20) and (ellipse.angle, ellipse.start, ellipse.end) == near((0.3, 1, 2))
    text = one(made(Text((10, 100), "Plan ±5° Größe", height=5, width=4, angle=0.5, slant=0.2, align="centre")))
    assert text.text == "Plan ±5° Größe" and text.height == near(5) and text.width == near(4)
    assert text.angle == near(0.5, 0.001) and text.slant == near(0.2, 0.001) and text.align == "centre"
    upside = one(made(Text((10, 100), "Rx", height=5, width=4, mirrored=True)))
    assert upside.mirrored and math.remainder(upside.angle, math.tau) == near(0)


def test_what_becomes_groups_of_lines():
    drawing = again(made(Line([(0, 0), (50, 0), (50, 50)], closed=True)))
    assert [len(item.children) for item in drawing.objects] == [3]
    curve = again(made(BSpline([(0, 0), (0, 0), (0, 0), (30, 40), (60, 0), (60, 0), (60, 0)])))
    assert len(curve.objects) == 1 and len(curve.objects[0].children) > 5
    square = [(0, 0), (40, 0), (40, 40), (0, 40)]
    (hatching,) = again(made(hatched([square], 5, 0))).objects
    assert hatching.word == "hatching" and len(hatching.shapes[0].lines) >= 7


def test_points_in_a_group():
    (group,) = again(made(Marker("point", [(10, 10), (20, 10)]))).objects
    assert [item.shapes[0].points for item in group.children] == [[(10, 10)], [(20, 10)]]


def test_types_of_line():
    """Their dashes have one size in the drawing, whatever its scale is."""
    line = Line([(0, 0), (900, 0)], Pen(dashes=(3, 4)))
    for scale in (1, 10):
        new = one(made(line, views={1: View(scale=scale, ratio=scale)}))
        assert new.pen.dashes == near((3 / scale, 4 / scale))
    _, notes = written(made(Line([(0, 0), (100, 0)], Pen(dashes=(20, 9)))))
    assert "A line has the nearest style that the program has" in notes


def test_areas():
    square = [(0, 0), (100, 0), (100, 100), (0, 100)]
    hole = [(40, 40), (60, 40), (60, 60), (40, 60)]
    area = one(made(Area([square], Fill(RED), Pen(colour=RED))))
    assert area.boundaries == [square] and area.pen and area.fill.cover == 1
    paper = {"sheets": [Sheet("", (100, 100), "mm")]}
    after = again(made(Area([square, hole], Fill(RED)), **paper))
    picture = raster.draw(after, size=(200, 200))[0].convert("RGB")
    assert picture.getpixel((100, 100)) == (255, 255, 255)
    assert all(picture.getpixel(place) == (255, 0, 0) for place in ((30, 100), (170, 30), (100, 190)))
    bow = one(made(Area([[(0, 0), (40, 30), (40, 0)]], Fill(RED))))
    assert len(bow.boundaries[0]) == 3


@pytest.mark.parametrize("rgb", [(255, 128, 128), (255, 0, 0), (200, 200, 200), (128, 128, 255), (20, 20, 20)])
def test_pale_colours_are_a_strength_of_the_ones_there_are(rgb):
    after = again(made(Area([[(0, 0), (9, 0), (9, 9)]], Fill(Colour(rgb=rgb)))))
    fill = after.objects[0].shapes[0].fill
    seen = [value * fill.cover + 255 * (1 - fill.cover) for value in after.rgb(fill.colour, 0)]
    assert seen == near(rgb, 2)


def test_dimensions():
    after = again(sheet())
    told = [text for _, text in found(after)]
    assert len(told) == 9 and {"100", "80", "R50", "about 100", "see note"} <= set(told)
    assert [real for real, _ in found(after)] == [real for real, _ in found(sheet())]


def test_one_way_of_writing_numbers_for_each_dimension():
    after = written(oldcad.read(DATA / "designcad" / "dimensions.dc3"))[0]
    own = [record for record in after.records if record.kind in (raw.LENGTH, raw.RADIUS, raw.ANGLE)]
    assert own and any(not record.style & raw.NO_NUMBER for record in own)


def test_no_angle_is_less_than_nothing():
    """The program measures a length along the wrong way if it is."""
    for record in written(bare(oldcad.read(MINE / "11DIMS2.DVG")))[0].records:
        place = {raw.LENGTH: 5, raw.RADIUS: 5, raw.ANGLE: 3}.get(record.kind)
        assert place is None or 0 <= record.numbers[place] < 6.2832


def test_outside_arrows_and_the_ways_of_a_radius():
    """Every kind of end is the same after its dimension is made again from what was drawn."""
    for name in ("11DIMS2", "12DIMS3", "fine/dim-no-ends", "fine/dim-dots", "fine/dim-arrows-outside"):
        before = Document.parse((MINE / f"{name}.DVG").read_bytes())
        after = written(bare(oldcad.read(MINE / f"{name}.DVG")))[0]
        flags = [
            [record.flags for record in one.records if record.kind in (raw.LENGTH, raw.RADIUS, raw.ANGLE)]
            for one in (before, after)
        ]
        assert flags[0] == flags[1], name


def test_a_drawing_that_isnt_at_its_corner():
    """The sheet goes round it, and its places stay the same."""
    drawing = made(Line([(-500, -300), (-400, -250)]), sheets=[], views={})
    drawing.objects[0].view = None
    document = written(drawing)[0]
    after = oldcad.read(document.to_bytes())
    assert after.objects[0].shapes[0].points == [near((-500, -300), 0.01), near((-400, -250), 0.01)]
    assert all(0 < number < 297 for number in document.records[0].numbers)


def test_scales_units_and_sheets():
    drawing = made(Line([(0, 0), (20000, 0), (20000, 9000)]), sheets=[], views={})
    drawing.objects[0].view = None
    after = again(drawing)
    wide, tall = after.front.size
    assert wide * after.views[1].scale > 20000 and tall * after.views[1].scale > 9000
    line = one(replace(made(Line([(0, 0), (3, 4)])), unit="in"))
    assert line.points[1] == (3, 4)
    a3 = written(made(Line([(0, 0), (3, 4)]), sheets=[Sheet("", (297, 420), "mm")]))[0]
    assert a3.values[9:11] == (3, tables.UPRIGHT)


def test_layers():
    layers = {7: Layer(7, RED, "Walls"), 9: Layer(9, BLACK, "Hidden", visible=False)}
    drawing = made(Line([(0, 0), (9, 9)]), Line([(0, 0), (9, 5)]), layers=layers)
    drawing.objects[0].layer, drawing.objects[1].layer = 7, 9
    after = again(drawing)
    assert [(layer.name, layer.visible) for layer in after.layers.values()] == [("Walls", True), ("Hidden", False)]
    assert after.layers[0].colour.rgb == (255, 0, 0) and after.objects[0].shapes[0].pen.colour.by == "layer"
    assert written(drawing)[0].records[1].state == raw.OFF


def test_a_changed_library_becomes_a_drawing():
    library = oldcad.read(MINE / "PARTS.SYM")
    library.objects.pop()
    after = again(library)
    assert after.source.start == b"STCAD0110" and len(list(after.walk())) >= 7


def test_something_far_too_big():
    with pytest.raises(FormatError):
        stcadkrutz.write(made(Line([(0, 0), (1e39, 0)])))


def test_nothing_at_all():
    assert not written(made())[0].records


def test_a_moved_dimension_stays_one():
    drawing = bare(oldcad.read(MINE / "10DIMS.DVG"))
    assert sum(isinstance(shape, Dimension) for item in again(drawing).everything() for shape in item.shapes) == 4


def test_the_program_opened_what_is_written_now():
    """These are the files that were tried in it, with the font that it had there."""
    bell = DATA / "technobox-cad4-win" / "bell-crank" / "BELLCRNK.TCD"
    made = {
        "bell-crank": oldcad.read(bell),
        "dimensions": sheet(),
        "flange": bare(oldcad.read(MINE / "21FLANGE.DVG")),
        "dimensions-again": bare(oldcad.read(MINE / "11DIMS2.DVG")),
    }
    for name, drawing in made.items():
        opened = (MINE / "written" / f"{name}.dvg").read_bytes()
        data = stcadkrutz.write(drawing)[0]
        assert data.replace((5003).to_bytes(2, "big"), (5693).to_bytes(2, "big")) == opened, name
