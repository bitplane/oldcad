"""Drawings that oldcad made or changed, saved for Campus CAD. The program opened files like these."""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import campus
from oldcad.formats.campus import document as raw
from oldcad.formats.campus.document import Document
from oldcad.model.drawing import Drawing, Layer, Object, Sheet, View
from oldcad.model.shapes import Arc, Area, Colour, Dimension, Ellipse, Fill, Line, Lines, Pen, Text
from oldcad.shared import raster
from oldcad.shared.ruling import ruled
from tests.dimension_sheet import found, sheet
from tests.hatching import hatched
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data"
CAD, DRAFT, DRAFTER = (DATA / name for name in ("campus-cad-12es", "campus-draft-atari", "technobox-drafter-atari"))
DRAWINGS = sorted([*CAD.rglob("*.CAD"), *DRAFT.rglob("*.DRA"), *DRAFTER.rglob("*.TDR")])
BLACK, RED, WHITE = (Colour(rgb=rgb) for rgb in ((0, 0, 0), (255, 0, 0), (255, 255, 255)))
PAPER = {"sheets": [Sheet("", (297, 210), "mm")], "views": {1: View()}}
LEADERS = (
    "DIMARROW",
    "DIMS",
    "DIMS2",
    "SCHEIBE",
    "DLEADER",
)  # with arrows that come apart, as they don't measure anything


def near(value, off=0.001):
    return pytest.approx(value, abs=off)


def made(*shapes, **more):
    objects = [Object(number, "", 1, 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return Drawing("test", objects, "mm", **{"layers": {1: Layer(1, BLACK)}, **PAPER, **more})


def written(drawing, version=None):
    data, notes = campus.write(drawing, version)
    assert oldcad.identify(data) == [oldcad.FORMATS["campus"]]
    return Document.parse(data), [note.text for note in notes]


def again(drawing, version=None):
    return oldcad.read(written(drawing, version)[0].to_bytes())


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


@pytest.mark.parametrize("path", DRAWINGS, ids=lambda path: f"{path.parent.name}-{path.name}")
def test_a_new_file_has_the_same_things(path):
    drawing, before = bare(oldcad.read(path)), Document.parse(path.read_bytes())
    after = written(drawing, path.suffix[1:].lower())[0]
    assert (after.kind, after.scale, after.sheet) == (before.kind, near(before.scale, 1e-6), before.sheet)
    if path.stem in LEADERS:
        return

    def kinds(document):
        records = [record for layer in document.layers for record in layer.records]
        return sorted((record.kind, len(record.members)) for record in records)

    lost = [
        record for layer in before.layers for record in layer.records if record.kind == raw.TEXT and not record.text
    ]
    if not lost:
        assert abs(len(kinds(after)) - len(kinds(before))) <= 2
    pictures = (raster.draw(each, size=(600, 440))[0].convert("L") for each in (drawing, oldcad.read(after.to_bytes())))
    assert wrong_pixels(*pictures) < 0.5


def test_changes_leave_the_rest_alone():
    path = CAD / "DIMS.CAD"
    drawing, before = oldcad.read(path), Document.parse(path.read_bytes())
    drawing.objects.pop(0)
    drawing.add(Line([(1, 2), (3, 4)], Pen(colour=BLACK)), layer=1, view=1)
    after = written(drawing)[0]
    assert [record.data for record in after.layers[0].records[:-1]] == [
        record.data for record in before.layers[0].records[1:]
    ]
    assert after.layers[0].records[-1].numbers == [1, 2, 3, 4]
    assert after.layers[0].head[:4] == before.layers[0].head[:4]
    assert after.layers[0].head[8:] == before.layers[0].head[8:]


@pytest.mark.parametrize(("version", "kind"), [("cad", raw.CAD), ("dra", raw.DRAFT), ("tdr", raw.DRAFTER)])
def test_each_program_has_its_own_number(version, kind):
    assert written(oldcad.read(CAD / "SYMB3.CAD"), version)[0].kind == kind


def test_the_ending_says_which_program(tmp_path):
    oldcad.write(made(Line([(0, 0), (1, 1)])), tmp_path / "one.dra", "campus")
    assert Document.parse((tmp_path / "one.dra").read_bytes()).kind == raw.DRAFT


def test_symbols_of_the_drafter_have_their_box_twice():
    after = written(oldcad.read(CAD / "SYMB3.CAD"), "tdr")[0]
    symbols = [record for layer in after.layers for record in layer.records if record.kind == raw.SYMBOL]
    assert symbols and all(record.data[1] == raw.NAMED for record in symbols)
    assert all(len(record.data) == 38 and record.data[8:22] == record.data[24:] for record in symbols)


def test_lines_and_curves():
    assert [item.kind for item in again(made(Line([(0, 0), (9, 0), (9, 9)], Pen(), closed=True))).objects] == [
        "line"
    ] * 3
    arc = one(made(Arc((50, 50), 20, 1, 3)))
    assert (arc.centre, arc.radius, arc.start, arc.end) == ((50, 50), near(20), near(1), near(3))
    assert one(made(Arc((50, 50), 20, 0, math.tau))).end == near(math.tau)
    after, notes = written(made(Ellipse((50, 50), (20, 10), 0, 0, math.tau)))
    assert len(after.layers[0].records) > 20
    assert any(note.startswith("curve-changed") or "short lines" in note for note in notes)


def test_types_of_line():
    def style(**pen):
        (record,) = written(made(Line([(0, 0), (90, 0)], Pen(colour=BLACK, **pen))))[0].layers[0].records
        return record.style

    assert [style(), style(dots=(12, 4)), style(dots=(8, 8)), style(dots=(2, 6))] == [1, 2, 5, 3]


def test_colours_and_widths_are_pens():
    pens = Pen(colour=BLACK), Pen(colour=RED), Pen(colour=BLACK, width=0.7, on_paper=True), Pen(colour=BLACK)
    after, notes = written(made(*(Line([(0, y), (90, y)], pen) for y, pen in enumerate(pens))))
    assert [record.pen for record in after.layers[0].records] == [1, 2, 3, 1]
    assert len(notes) == 2
    many = [Line([(0, y), (90, y)], Pen(colour=Colour(rgb=(y * 10, 0, 0)))) for y in range(20)]
    assert {record.pen for record in written(made(*many))[0].layers[0].records} == set(range(1, 9))


def test_white_on_black_paper_shows():
    drawing = made(Line([(0, 0), (90, 0)], Pen(colour=WHITE)), paper=(0, 0, 0))
    assert len(written(drawing)[0].layers[0].records) == 1
    assert not written(replace(drawing, paper=(255, 255, 255)))[0].layers[0].records


def test_texts():
    text = Text((50, 60), "Größe", "", 5, 5, 0.5, 0.2, "centre", pen=Pen(colour=BLACK), length=25, underlined=True)
    after = one(made(text))
    assert (after.text, after.height, after.underlined) == ("Größe", near(5, 0.02), True)
    assert (after.angle, after.slant) == (near(0.5), near(0.2, 0.01))
    middle = after.position[0] + 12.5 * math.cos(0.5), after.position[1] + 12.5 * math.sin(0.5)
    assert middle == near((50, 60), 0.3)
    narrow = one(made(replace(text, slant=0, length=20)))
    assert (narrow.height, narrow.length) == (near(4.4), near(22))
    assert len(again(made(replace(text, text="one\n\nthree", line_spacing=2))).objects) == 2


def test_areas():
    def lines(fill, pen=None):
        records = written(made(Area([[(0, 0), (40, 0), (40, 20), (0, 20)]], fill, pen)))[0].layers[0].records
        return [len(record.members) for record in records]

    assert lines(Fill(BLACK), Pen(colour=BLACK)) == [57, 0, 0, 0, 0]
    assert lines(Fill(BLACK, cover=0.5)) == [28]
    assert lines(Fill(BLACK, rules=ruled(((0, 5),)))) == [3]
    assert not lines(Fill(WHITE))
    hatch = one(made(hatched([[(0, 0), (40, 0), (40, 20), (0, 20)]], 5, 0, Pen(colour=BLACK))))
    assert isinstance(hatch, Lines)


def test_dimensions():
    after = found(again(sheet()))
    before = found(sheet())
    assert len(after) == len(before)
    assert after == [(value, said.replace("Ø", "ø")) for value, said in before]


def test_symbols_for_each_program():
    drawing = oldcad.read(CAD / "SYMB3.CAD")
    for version, groups in ("cad", True), ("tdr", True), ("dra", False):
        records = [record for layer in written(drawing, version)[0].layers for record in layer.records]
        assert any(record.kind == raw.SYMBOL for record in records) == groups, version


def test_an_angle_without_sides():
    drawing = sheet("angle")
    kinds = [
        [record.kind for record in written(drawing, version)[0].layers[0].records][-1] for version in ("cad", "dra")
    ]
    assert kinds == [raw.PLAIN_ANGLE, raw.ANGLE]
    assert found(again(drawing, "dra")) == found(again(drawing))


def test_a_moved_dimension_stays_one():
    drawing = oldcad.read(CAD / "fine" / "DIMCOUT.CAD")
    moved = bare(drawing)
    for item in moved.objects:
        item.place = None
    (item,) = [item for item in again(moved).objects if isinstance(item.shapes[0], Dimension)]
    (was,) = [item for item in drawing.objects if isinstance(item.shapes[0], Dimension)]
    assert item.shapes[0].kind == "diameter"
    assert [type(part) for part in item.drawn] == [type(part) for part in was.drawn]


def test_limits_and_slashes_stay():
    for name in ("DIMTOL", "DIMTICK", "DIMDOT"):
        drawing = bare(oldcad.read(CAD / "fine" / f"{name}.CAD"))
        ((before,), (after,)) = (
            [item for item in each.objects if isinstance(item.shapes[0], Dimension)]
            for each in (drawing, again(drawing))
        )
        assert [type(part) for part in after.drawn] == [type(part) for part in before.drawn]


def test_groups_and_copies_are_symbols():
    box = Object(5, "symbol", name="A BOX", children=[Object(6, shapes=[Line([(0, 0), (10, 0)], Pen(colour=BLACK))])])
    drawing = made(symbols=[box])
    drawing.copy(box, (20, 30), layer=1, view=1)
    drawing.objects.append(
        Object(20, "group", 1, 1, name="OUTER", children=[Object(21, "group", 1, children=list(box.children))])
    )
    copy, outer = again(drawing).objects
    assert (copy.word, copy.name, copy.children[0].shapes[0].points) == ("symbol", "A BOX", [(20, 30), (30, 30)])
    assert outer.name == "OUTER" and outer.children[0].children


def test_something_in_a_group_on_another_layer():
    lines = [Object(n, "", n, shapes=[Line([(0, n), (9, n)], Pen(colour=BLACK))]) for n in (1, 2)]
    drawing = made(layers={n: Layer(n, BLACK, visible=n == 1) for n in (1, 2)})
    drawing.objects = [Object(9, "group", 1, 1, name="BOTH", children=lines)]
    after = written(drawing)[0]
    assert [[record.name for record in layer.records] for layer in after.layers] == [[b"BOTH"], [b"BOTH"]]
    assert [layer.state for layer in after.layers] == [raw.ACTIVE, raw.HIDDEN]


def test_scales_units_and_places():
    inches = made(Line([(0, 0), (10, 0)], Pen(colour=BLACK)), sheets=[], views={})
    inches.unit = "in"
    after = written(inches)[0]
    assert after.scale == 1 and after.layers[0].records[0].numbers[2] == near(254)
    far = made(Line([(-5000, 0), (5000, 0)], Pen(colour=BLACK)), sheets=[], views={})
    far.objects[0].view = None
    after = written(far)[0]
    assert after.scale == near(0.025) and after.layers[0].origin[0] == near(after.sheet[0] / 2)
    assert again(far).objects[0].shapes[0].points == [near((-5000, 0), 0.01), near((5000, 0), 0.01)]


def test_a_changed_library_becomes_a_drawing():
    drawing = oldcad.read(DRAFT / "fine" / "SYMTWO.SYM")
    drawing.objects.pop()
    (layer,) = written(drawing)[0].layers
    assert [record.name for record in layer.records] == [drawing.objects[0].shapes[0].name.encode()]


def test_something_far_too_big():
    with pytest.raises(FormatError):
        campus.write(made(Line([(0, 0), (1e25, 0)], Pen(colour=BLACK))))


def test_nothing_at_all():
    assert not again(made()).objects
    assert not again(Drawing("test", [], "mm")).objects


def test_a_turned_symbol():
    box = Object(5, "symbol", name="B", children=[Object(6, shapes=[Arc((0, 0), 5, 0, 1, Pen(colour=BLACK))])])
    drawing = made(symbols=[box])
    drawing.copy(box, (20, 30), angle=math.pi / 2, layer=1, view=1)
    ((arc,),) = (item.children[0].shapes for item in again(drawing).objects)
    assert (arc.start % math.tau, arc.centre) == (near(math.pi / 2), (20, 30))
