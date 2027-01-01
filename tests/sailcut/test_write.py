"""Panels and rigs that oldcad made or changed, saved for Sailcut CAD."""

import math
from pathlib import Path

import pytest

import oldcad
from oldcad.formats.sailcut.document import RIG, SAIL, Document
from oldcad.model.drawing import Drawing
from oldcad.model.shapes import Arc, Line, Place, Text

OURS = Path(__file__).parents[1] / "data" / "sailcut-cad"
WRITTEN = OURS / "written"
XML = sorted(path for path in OURS.rglob("*") if path.suffix in (".sail3d", ".sailrig"))
near = pytest.approx


def read(name):
    return oldcad.read(OURS / name)


def saved(drawing, version=None):
    return oldcad.read(oldcad.dumps(drawing, "sailcut", version))


def made():
    """A sheet of lines, which has nothing to do with sails."""
    sheet = Drawing(unit="mm")
    sheet.add(Line([(0, 0), (1000, 0), (1000, 600), (0, 600)], closed=True))
    sheet.add(Line([(0, 0), (1000, 600)]))
    sheet.add(Arc((500, 300), 200))
    sheet.add(Text((50, 650), "Sail loft 12", height=80, width=50))
    return sheet


def changed():
    """A rig that lost a panel, with its second sail moved and given another name, and a line for the deck."""
    rig = read("main-rig.sailrig")
    rig.objects[0].children.pop(1)
    rig.objects[1].place = Place((2500, 300, 400))
    rig.objects[1].name = 'Moved "copy" <& more>'
    rig.add(Line([(0, 0, 0), (4000, 0, 0), (4000, 0, 500)]))
    return rig


@pytest.mark.parametrize("path", XML, ids=lambda path: path.stem)
def test_the_xml_is_written_as_the_program_does(path):
    document = Document.parse(path.read_bytes())
    assert document.to_bytes() == path.read_bytes()


@pytest.mark.parametrize("name", ["main.saildef", "main-3d.sail3d", "main-flat.txt", "main-flat.sp4"])
def test_an_unchanged_file_is_the_same(name):
    assert oldcad.dumps(read(name), "sailcut") == (OURS / name).read_bytes()


def test_lines_are_panels_with_no_width():
    found = saved(made()).objects[0].children
    box, diagonal, circle = (item.shapes[0].points for item in found[:3])
    assert [point[:2] for point in box] == [(0, 0), (1000, 0), (1000, 600), (0, 600), (0, 0)]
    assert [point[:2] for point in diagonal] == [(0, 0), (1000, 600)]
    assert all((x - 500) ** 2 + (y - 300) ** 2 == near(200**2, rel=1e-4) for x, y, *_ in circle)
    letters = [point for item in found[3:] for point in item.shapes[0].points]
    assert min(y for _, y, *_ in letters) == near(650)
    assert max(y for _, y, *_ in letters) == near(730)


def test_a_rig_keeps_the_rest():
    data = oldcad.dumps(changed(), "sailcut")
    before, after = Document.parse((OURS / "main-rig.sailrig").read_bytes()), Document.parse(data)
    assert after.kind == RIG
    one, two, lines = after.sails
    panels = before.sails[0].panels
    assert one.panels == [panels[0], *panels[2:]]
    assert (two.panels, two.origin) == (before.sails[1].panels, (2500, 300, 400))
    assert (two.name, two.file, two.kind) == ('Moved "copy" <& more>', "main-3d.sail3d", "SAIL3D")
    assert lines.panels[0].sides["top"] == [(0, 0, 0), (4000, 0, 0), (4000, 0, 500)]


def test_a_rig_as_one_sail():
    before = Document.parse((OURS / "main-rig.sailrig").read_bytes())
    after = Document.parse(oldcad.dumps(read("main-rig.sailrig"), "sailcut", "sail3d"))
    assert after.kind == SAIL
    assert len(after.sails[0].panels) == 8
    origin, was = before.sails[1].origin, before.sails[1].panels[0].sides["top"][5]
    now = after.sails[0].panels[4].sides["top"][5]
    assert now == near(tuple(a + b for a, b in zip(was, origin, strict=True)), rel=1e-5)


def test_sails_as_a_rig():
    after = Document.parse(oldcad.dumps(read("main-3d.sail3d"), "sailcut", "sailrig"))
    assert after.kind == RIG
    assert after.sails[0].panels == Document.parse((OURS / "main-3d.sail3d").read_bytes()).sails[0].panels


def test_flat_panels_go_back_to_their_own_places():
    drawing = read("main-flat.sail3d")
    drawing.objects[0].children = drawing.objects[0].children[1:]
    was = Document.parse((OURS / "main-flat.sail3d").read_bytes()).sails[0].panels
    assert Document.parse(oldcad.dumps(drawing, "sailcut")).sails[0].panels == was[1:]


def test_a_definition_becomes_its_edges():
    drawing = read("main.saildef")
    drawing.source = None
    data, notes = oldcad.FORMATS["sailcut"].write(drawing)
    assert "solid-changed" in [note.code for note in notes]
    (edge,) = Document.parse(data).sails[0].panels
    points = edge.sides["top"]
    assert points[0] == points[-1]
    corners = (1150, 350), (1180, 3349.8), (1196.5, 3361.2)
    assert all(min(math.dist(corner, point[:2]) for point in points) < 1 for corner in corners)


def test_nothing():
    data, notes = oldcad.FORMATS["sailcut"].write(Drawing(unit="mm"))
    assert [note.code for note in notes] == ["object-info"]
    assert Document.parse(data).sails[0].panels == []


@pytest.mark.parametrize(("name", "make"), [("lines", made), ("rig", changed)])
def test_the_program_kept_what_was_written(name, make):
    """It opened these and saved them again, as the files with -kept."""
    ours, kept = ((WRITTEN / f"{name}{end}.sailrig").read_bytes() for end in ("", "-kept"))
    assert oldcad.dumps(make(), "sailcut", "sailrig") == ours
    assert Document.parse(kept).sails == Document.parse(ours).sails
