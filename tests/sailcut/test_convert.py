"""Sails from Sailcut CAD, against the numbers typed for them and the panels that it exported."""

import math
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import DamagedFile, FormatError, UnknownFormat
from oldcad.formats.sailcut.document import Document, accepts
from oldcad.model.shapes import Line, Text
from oldcad.model.solids import Mesh
from oldcad.shared import raster

OURS = Path(__file__).parents[1] / "data" / "sailcut-cad"
KINDS = ".saildef", ".sail3d", ".sailrig", ".txt", ".sp4"
FILES = sorted(path for path in OURS.rglob("*") if path.suffix in KINDS)
NAMES = sorted(path.stem for path in (OURS / "fine").glob("*.saildef"))
near = pytest.approx


def read(name):
    return oldcad.read(OURS / name)


def panels(name):
    return [panel for sail in Document.parse((OURS / name).read_bytes()).sails for panel in sail.panels]


def points_of(name):
    found = {point for panel in panels(name) if not panel.empty for side in panel.sides.values() for point in side}
    return sorted(found)


def test_there_are_files():
    assert len(FILES) == 298
    assert len(NAMES) == 38


def test_every_file():
    for path in FILES:
        data = path.read_bytes()
        assert oldcad.identify(data) == [oldcad.FORMATS["sailcut"]], path
        drawing = oldcad.read(path)
        assert (drawing.unit, drawing.problem) == ("mm", ""), path
        empty = path.stem == "rig-empty"
        assert bool(drawing.extent()) != empty, path


@pytest.mark.parametrize("name", NAMES)
def test_the_surface_goes_through_the_programs_panels(name):
    """How far each of their points is from the surface, as a share of the sail's size."""
    faces = [
        [shape.points[place] for place in face]
        for shape in read(f"fine/{name}.saildef").objects[0].drawn
        for face in shape.faces
    ]
    found = points_of(f"fine/{name}-3d.sail3d")
    size = math.dist(*(tuple(pick(axis) for axis in zip(*found, strict=True)) for pick in (min, max)))
    boxes = [[(min(axis), max(axis)) for axis in zip(*face, strict=True)] for face in faces]
    for point in found[:: max(1, len(found) // 60)]:
        close = [
            face
            for face, box in zip(faces, boxes, strict=True)
            if all(low - size / 30 <= value <= high + size / 30 for value, (low, high) in zip(point, box, strict=True))
        ]
        assert close, point
        assert min(_away(point, face) for face in close) < size / 150, point


def _away(point, face):
    """How far a point is from a triangle, from the nearest of many points in it."""
    steps = [step / 8 for step in range(9)]
    return min(
        math.dist(point, [x + (y - x) * a + (z - x) * b for x, y, z in zip(*face, strict=True)])
        for a in steps
        for b in steps
        if a + b <= 1
    )


def test_the_corners_of_the_base_sail():
    """Its foot and luff are 2000, its gaff 500, and its leech 2500."""
    (sail,) = read("fine/base.saildef").objects
    assert (sail.name, sail.word, sail.kind) == ("Base", "sail", "solid")
    points = sail.drawn[0].points
    for corner in ((1000, 500, 0), (1000, 2500, 0), (1500, 2500, 0), (3000, 500, 0)):
        assert min(math.dist(corner, point) for point in points) < 1e-6
    assert len(sail.drawn[0].edges) == 4 * 24
    assert sail.attributes["luffL"].value == 2000
    assert (sail.attributes["twistDeg"].unit, sail.attributes["luffRP"].unit) == ("°", "%")


def test_how_deep_a_sail_is():
    """A tenth of its chord, which is 2000 at the foot."""
    assert max(z for _, _, z in read("fine/depth.saildef").objects[0].drawn[0].points) == near(200)
    assert max(z for _, _, z in points_of("fine/depth-3d.sail3d")) == near(199.69, abs=0.01)


def test_the_angle_of_a_jib_head_does_not_matter():
    """Three others that we opened in the program were also 10 degrees above level."""
    points = read("fine/jib.saildef").objects[0].drawn[0].points
    top = max(points, key=lambda point: point[1])
    assert top == near((1291.53, 2484.19, 0), abs=0.01)
    assert min(math.dist(point, (799.12, 2397.37, 0)) for point in points) < 0.01


def test_a_wing_has_two_halves():
    assert len(read("fine/wing.saildef").objects[0].drawn) == 2
    (sail,) = read("fine/wing-3d.sail3d").objects
    assert len(sail.children) == 10
    assert [panel.empty for panel in panels("fine/wing-3d.sail3d")].count(True) == 13


def test_sewn_panels():
    (sail,) = read("main-3d.sail3d").objects
    assert sail.name == "Small crosscut main (3D)"
    assert [item.name for item in sail.children] == ["0", "1", "2", "3"]
    (mesh,) = sail.children[0].shapes
    assert isinstance(mesh, Mesh)
    sides = panels("main-3d.sail3d")[0].sides
    for name, points in sides.items():
        assert all(min(math.dist(point, other) for other in mesh.points) < 1e-5 for point in points), name


@pytest.mark.parametrize("name", ["main-flat.sail3d", "main-flat.txt", "main-hand.txt", "main-flat.sp4"])
def test_flat_panels_are_the_same_in_every_format(name):
    (sail,) = read(name).objects
    assert len(sail.children) == 4
    lines = [shape for shape in sail.children[0].shapes if isinstance(shape, Line)]
    assert [line.pen.colour.rgb for line in lines] == [(0, 0, 255), (255, 0, 0)]
    finished, cut = lines
    assert finished.points[0] == (13.2292, 633.869)
    assert cut.points[0] == (0, 629.14)
    lows = [item.place.point((0, 0, 0))[1] for item in sail.children]
    assert lows == sorted(set(lows))


def test_labels():
    (text,) = (shape for shape in read("main-flat.sp4").objects[0].children[1].shapes if isinstance(shape, Text))
    assert (text.text, text.position, text.height) == ("1", (132.247, 5.34655), 5)


def test_rigs():
    one, two = read("main-rig.sailrig").objects
    assert (one.attributes["file"].value, one.attributes["type"].value) == ("main.saildef", "SAILDEF")
    assert two.name == "Offset copy"
    assert two.place.origin == Document.parse((OURS / "main-rig.sailrig").read_bytes()).sails[1].origin
    assert len(read("fine/rig-two.sailrig").objects) == 2


def test_names():
    assert read("fine/idmark-3d.sail3d").objects[0].name == "A<B> & \"C\" 'D' 1,2 (3D)"
    assert read("fine/idutf-flat.txt").objects[0].name == "Voilé Ø Δ (flat)"


@pytest.mark.parametrize(
    "name", ["main.saildef", "main-3d.sail3d", "main-rig.sailrig", "main-flat.txt", "main-flat.sp4"]
)
def test_damaged_files(name):
    data = (OURS / name).read_bytes()
    for size in range(200, len(data) - 30, len(data) // 23):
        if name.endswith(".txt") and not accepts(data[:size]):
            continue
        with pytest.raises(DamagedFile):
            oldcad.read(data[:size])
        assert oldcad.read(data[:size], tolerant=True).problem
    for place in range(150, len(data), len(data) // 41):
        broken = data[:place] + b"9" + data[place + 1 :]
        oldcad.read(broken, tolerant=True)


def test_numbers_that_make_no_sail():
    data = (OURS / "main.saildef").read_bytes().replace(b'value="3000" name="luffL"', b'value="90000" name="luffL"')
    drawing = oldcad.read(data)
    assert [note.code for note in drawing.notes] == ["solid-lost"]
    assert "don't meet" in drawing.notes[0].text


@pytest.mark.parametrize("bad", [b"nan", b"inf", b"1e999", b"", b"many"])
def test_odd_numbers(bad):
    data = (OURS / "main-3d.sail3d").read_bytes().replace(b'value="1150"', b'value="' + bad + b'"', 1)
    with pytest.raises(FormatError):
        oldcad.read(data)


def test_other_files():
    for data in (b"<!DOCTYPE Sailcut>\n<CSailDoc>\n <CPrefs name='prefs'/>", b"<svg/>", b"Sail\nnothing\n"):
        with pytest.raises(UnknownFormat):
            Document.parse(data)
    bomb = b'<!DOCTYPE Sailcut>\n<CSailDoc>\n <CSail name="sail"/></CSailDoc><!ENTITY a "a">'
    with pytest.raises(FormatError):
        Document.parse(bomb)


def test_pictures():
    """Blue seams, and two colours of cloth that take turns."""
    image, _ = raster.draw(read("main-3d.sail3d"), (300, 600))
    colours = {rgb for _, rgb in image.convert("RGB").getcolors(100000)}
    assert (0, 0, 255) in colours
    assert any(red - blue > 50 for red, _, blue in colours)
    assert any(0 <= red - blue < 30 and 120 < red < 220 for red, _, blue in colours)
