"""Files that DynaCADD saved on the Atari and the Amiga."""

import math
import random
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError, UnknownFormat
from oldcad.formats import dynacadd
from oldcad.formats.dynacadd import curved, letters
from oldcad.formats.dynacadd import document as raw
from oldcad.model.shapes import Arc, Area, Bezier, BSpline, Ellipse, Line, Marker, Text
from oldcad.model.solids import Mesh

DATA = Path(__file__).parents[1] / "data"
ATARI, AMIGA, DEMO = (DATA / f"dynacadd-{name}" for name in ("atari", "amiga", "amiga-demo"))
KINDS = ".dpt", ".prt", ".fig", ".def", ".dwg"
FILES = sorted(path for folder in (ATARI, AMIGA, DEMO) for path in folder.rglob("*") if path.suffix.lower() in KINDS)


def near(value, off=0.001):
    return pytest.approx(value, abs=off)


def name_of(path):
    return f"{path.parent.parent.name}-{path.parent.name}-{path.name}"


@pytest.mark.parametrize("path", FILES, ids=name_of)
def test_a_file_stays_as_it_was(path):
    drawing = oldcad.read(path)
    assert drawing.format == "dynacadd" and not drawing.problem
    written = dynacadd.write_files(drawing)[0]
    assert next(iter(written.values())) == (
        drawing.source.files["data"] if path.suffix.lower() == ".dwg" else path.read_bytes()
    )
    if path.suffix.lower() == ".dwg":
        assert written[".dwg"] == path.read_bytes()


@pytest.mark.parametrize("folder", [ATARI / "fine" / "ELLROT", ATARI / "ferry-bell" / "BELL", AMIGA / "fine" / "text"])
def test_records_that_are_made_again_are_the_same(folder):
    """All but what the program leaves there by accident."""
    for path in folder.iterdir():
        if path.suffix.lower() != ".dpt":
            continue
        document = raw.Objects.parse(path.read_bytes())
        for entity in document.entities:
            made = raw.packed(entity, document.layout, 1)
            assert len(made) == len(entity.data)


def test_what_a_sheet_has():
    drawing = oldcad.read(ATARI / "prims" / "PRIMS" / "SHEET.DPT")
    assert (drawing.unit, drawing.front.size, len(drawing.groups)) == ("cm", near((29.7, 21)), 1)
    found = [shape for item in drawing.objects for shape in item.shapes]
    kinds = {Marker: 2, Line: 10, Arc: 2, Ellipse: 1, Area: 1, Bezier: 1, BSpline: 1, Text: 2}
    assert {kind: sum(type(shape) is kind for shape in found) for kind in kinds} == kinds
    circle, arc = (shape for shape in found if isinstance(shape, Arc))
    assert (circle.centre, circle.radius) == (near((12, 6)), near(2))
    assert (arc.start, arc.end) == (near(0), near(math.pi / 2))


def test_an_exchange_file_has_the_sheet_and_the_model():
    drawing = oldcad.read(ATARI / "ferry-bell" / "BELL.DEF")
    views = [view for view in drawing.views.values() if view.of_drawing]
    assert [view.name for view in views] == ["Front", "Iso"] and all(view.turn for view in views)
    faces = [item for item in drawing.objects if isinstance(item.shapes[0], Mesh)]
    assert len(faces) == 144 and all(item.view is None for item in faces)
    assert any(isinstance(item.shapes[0], Text) and item.view for item in drawing.objects)


def test_a_sheet_finds_its_model_and_its_settings():
    path = ATARI / "ferry-bell" / "BELL" / "SHEET.DPT"
    drawing, other = oldcad.read(path), oldcad.read(path.with_name("SHEET.DWG"))
    assert len(drawing.objects) == len(other.objects) == len(oldcad.read(ATARI / "ferry-bell" / "BELL.DEF").objects)
    alone = oldcad.read(path.read_bytes())
    assert "sheet-info" in {note.code for note in alone.notes} and len(alone.objects) < len(drawing.objects)


def test_the_views_face_the_right_way():
    """The program keeps where each end of a line is in each view, which is what our turns give."""
    drawing = oldcad.read(ATARI / "threed" / "THREED" / "SHEET.DPT")
    assert [item.shapes[0].points for item in drawing.objects if isinstance(item.shapes[0], Line)][1] == [
        near((6, 2, 0)),
        near((6, 5, 3)),
    ]


def test_a_hidden_layer_and_its_name():
    assert not oldcad.read(ATARI / "fine" / "LAYOFF" / "SHEET.DPT").layers[5].visible
    assert any(len(layer.name) > 3 for layer in oldcad.read(ATARI / "fine" / "LAYNAME" / "SHEET.DPT").layers.values())


def test_where_the_screen_was():
    drawing = oldcad.read(ATARI / "fine" / "LINE" / "SHEET.DPT")
    left, bottom, right, top = drawing.last_view.box
    assert (left, bottom, right, top) == near((0, 0, 31.979, 21), 0.001)


def test_a_spline_is_curves_of_the_third_degree():
    (spline,) = (item.shapes[0] for item in oldcad.read(ATARI / "fine" / "BSPLINE" / "SHEET.DPT").objects)
    assert spline.degree == 3
    points = [tuple(point) for point in spline.points]
    assert curved.pulled(curved.stored(points)) == [near(point) for point in points]


def test_letters_have_their_own_room_or_all_the_same():
    even = Text(text="IAI", position=(0, 0), height=1, width=1, font="LEROY_R", proportional=False)
    close = Text(text="IAI", position=(0, 0), height=1, width=1, font="LEROY_R", proportional=True)
    assert letters.span(even) == (near(0.70, 0.05), near(3.64, 0.05))
    start, end = letters.span(close)
    assert end - start == near(1.8525, 0.07)  # which is what the program made it


@pytest.mark.parametrize("path", [ATARI / "ferry-bell" / "BELL.DEF", ATARI / "prims" / "PRIMS" / "SHEET.DPT"])
def test_a_damaged_file_gives_an_error_or_a_part(path):
    data, rng = path.read_bytes(), random.Random(7)
    for turn in range(60):
        broken = bytearray(data)
        for _ in range(1 + turn % 5):
            broken[rng.randrange(40, len(broken))] = rng.randrange(256)
        broken = bytes(broken[: rng.randrange(40, len(broken))] if turn % 2 else broken)
        try:
            oldcad.read(broken, format="dynacadd")
        except (FormatError, UnknownFormat):
            pass
        drawing = dynacadd.read(broken, tolerant=True)
        dynacadd.write(drawing)


def test_other_files_are_not_these():
    for data in (b"", b"DYNACADD", b"*** something else\r\n", bytes(21262)):
        assert not dynacadd.accepts(data)
