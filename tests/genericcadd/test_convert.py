"""What's read from files that Generic CADD wrote, whose contents their README says."""

import math
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import DamagedFile, FormatError
from oldcad.formats.genericcadd import document as raw
from oldcad.formats.genericcadd.document import Document
from oldcad.model.shapes import (
    Arc,
    Area,
    Bezier,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Lines,
    Marker,
    Reference,
    Spline,
    Text,
)
from oldcad.shared import dimensions
from tests.hatching import hatches

DATA = Path(__file__).parents[1] / "data" / "generic-cadd"
LANDSCAPE = DATA.parent / "autodesk-landscape"
FILES = sorted(path for folder in (DATA, LANDSCAPE) for path in folder.rglob("*") if path.suffix == ".GCD")
OTHERS = [DATA / name for name in ("PAD.CMP", "TAG.ATB", "SIGN.FNT", "LINE.DWG", "PULLJIG.DWG")]
near = pytest.approx


def shapes(name):
    return [shape for item in oldcad.read(DATA / name).objects for shape in item.shapes]


@pytest.mark.parametrize("path", FILES + OTHERS, ids=lambda path: path.name)
def test_every_file_is_read_and_written_the_same(path):
    data = path.read_bytes()
    assert [found.name for found in oldcad.identify(data)] == ["genericcadd"]
    drawing = oldcad.read(path)
    assert not drawing.problem and not drawing.notes
    assert oldcad.dumps(drawing, "genericcadd") == data


def test_lines():
    (line,) = shapes("LINE.GCD")
    assert line == Line([(0, 0), (12, 4)], line.pen) and line.pen.colour.number == 11 and line.pen.weight == 1
    assert shapes("LINECOL.GCD")[0].pen.colour.number == 14
    assert shapes("LINEWID.GCD")[0].pen.weight == 3
    assert shapes("LINETYPE.GCD")[0].pen.dots == (23.8, 12.7)


def test_curves():
    (circle,), (arc,), (ellipse,) = shapes("CIRC3.GCD"), shapes("ARC3.GCD"), shapes("ELLIPSE.GCD")
    assert (circle.centre, circle.radius) == ((5, 4), 3)
    assert isinstance(arc, Arc) and arc.centre == near((5, 4)) and (arc.start, arc.end) == near((0, math.pi), abs=1e-6)
    assert isinstance(ellipse, Ellipse) and (ellipse.centre, ellipse.radii) == ((6, 4), (5, 3))
    (curve,), (bezier,) = shapes("SPLINE.GCD"), shapes("BEZIER.GCD")
    assert isinstance(curve, Spline) and curve.points == [(0, 0), (3, 5), (6, 2), (9, 4)]
    assert isinstance(bezier, Bezier) and bezier.points == [(0, 0), (3, 7), (8, -2), (12, 4)]
    assert shapes("POINT.GCD") == [Marker("point", [(1, 2)])]


def test_areas():
    """The pattern is made of parallel lines, an inch apart."""
    (hatch,), (area,) = shapes("HATCH.GCD"), shapes("FILL.GCD")
    corners = {(0, 0), (10, 0), (10, 6), (0, 6)}
    (hatch,) = hatches([hatch])
    assert set(hatch.boundaries[0]) == corners
    assert (hatch.angle, hatch.spacing) == near((math.pi / 4, 1), rel=1e-3)
    assert isinstance(area, Area) and set(area.boundaries[0]) == corners and area.fill == Fill(area.fill.colour)
    assert area.fill.colour.number == 3


def test_patterns_keep_their_lines():
    drawing = oldcad.read(LANDSCAPE / "fine" / "SF-CONCR.GCD")
    (area,) = (item for item in drawing.objects if item.word == "hatch")
    assert area.shapes[0].fill.pattern and not area.worked_out
    assert sum(len(part.lines) for part in area.drawn if isinstance(part, Lines)) > 400


def test_text():
    (text,) = shapes("TEXT.GCD")
    assert isinstance(text, Text) and (text.text, text.font, text.height, text.position) == (
        "PANEL A",
        "MAIN",
        1,
        (0, 0),
    )
    item = oldcad.read(DATA / "objects" / "TEXTROT.GCD").objects[0]
    assert item.shapes[0].angle == near(math.radians(30)) and item.drawn and item.worked_out


def test_letters_by_themselves_are_a_text():
    """A drawing of Level 3 only has single letters, and no spaces."""
    found = [shape for shape in shapes("PULLJIG.DWG") if isinstance(shape, Text)]
    wanted = [shape for shape in shapes("PULLJIG.GCD") if isinstance(shape, Text)]
    assert {shape.text for shape in wanted} <= {shape.text for shape in found}


def test_components():
    drawing = oldcad.read(DATA / "COMPS.GCD")
    (pad,) = drawing.symbols
    assert pad.name == "PAD" and [type(item.shapes[0]) for item in pad.children] == [Line] * 4 + [Arc]
    assert [shape.place.origin[:2] for item in drawing.objects for shape in item.shapes] == [(0, 0), (5, 0)]
    assert all(shape.target == pad.id for item in drawing.objects for shape in item.shapes)
    alone = oldcad.read(DATA / "PAD.CMP")
    assert alone.objects[0].word == "definition" and isinstance(alone.objects[0].shapes[0], Reference)


def test_attributes():
    drawing = oldcad.read(DATA / "TAGPAD.GCD")
    (tag,) = (item for item in drawing.objects if item.word == "attribute")
    assert tag.name == "TAG" and tag.attributes["ID"].value == "A17" and tag.shapes[0].text == "ID: A17"


@pytest.mark.parametrize(
    ("name", "kind", "value", "said"),
    [
        ("DIMS.GCD", "horizontal", 9, '9.000"'),
        ("ANG45.GCD", "angle", math.pi / 4, "45.000°"),
        ("RADIAL.GCD", "radius", 3, '3.000"'),
        ("DIAMETR.GCD", "diameter", 6, '6.000"'),
        ("objects/DIMVER.GCD", "vertical", 8, '8.000"'),
    ],
)
def test_dimensions(name, kind, value, said):
    (item,) = (item for item in oldcad.read(DATA / name).objects if isinstance(item.shapes[0], Dimension))
    assert item.shapes[0].kind == kind and item.worked_out
    assert dimensions.measure_of(item.shapes[0]).value == near(value, rel=1e-6)
    assert dimensions.wording(item.drawn) == said


def test_layers_and_views():
    drawing = oldcad.read(DATA / "LAYVIEW.GCD")
    assert drawing.objects[0].layer == 7 and drawing.layers[7].name == "OUTLINE"
    assert [view.name for view in drawing.saved_views] == ["OVERALL"] and not drawing.last_view
    assert oldcad.read(LANDSCAPE / "DIM01.GCD").last_view.box == near((0, 0, 751.62, 600), abs=0.01)


def test_units():
    """Landscape has feet and inches, and measures in inches."""
    drawing = oldcad.read(LANDSCAPE / "DIM01.GCD")
    said = [dimensions.wording(item.drawn) for item in drawing.objects if isinstance(item.shapes[0], Dimension)]
    assert drawing.unit == "in" and "23' 6 3/8\"" in said


def test_a_damaged_file():
    data = (DATA / "PULLJIG.GCD").read_bytes()
    with pytest.raises(FormatError):
        oldcad.read(data[:3000])
    drawing = oldcad.read(data[:3000], tolerant=True)
    assert drawing.objects and "cut short" in drawing.problem
    strange = bytearray(data)
    strange[len(Document.parse(data).head) + 2] = 200
    with pytest.raises(DamagedFile):
        oldcad.read(bytes(strange))


def test_a_copy_of_itself_is_left_out():
    document = Document.parse((DATA / "COMPS.GCD").read_bytes())
    place = next(number for number, one in enumerate(document.records) if one.kind == raw.COMPONENT_END)
    copy = next(one for one in document.records if one.kind == raw.PLACED_COMPONENT)
    document.records.insert(place, copy)
    drawing = oldcad.read(document.to_bytes())
    assert [note.code for note in drawing.notes] == ["symbol-lost"] and len(list(drawing.walk())) == 10
