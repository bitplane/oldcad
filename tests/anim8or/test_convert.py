"""Models against the numbers that were typed for them, and what the program itself made of them."""

import math
import random
import re
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import anim8or
from oldcad.formats.anim8or import document
from oldcad.model.shapes import Bezier, Line, Text
from oldcad.model.solids import Mesh
from oldcad.shared.hiding import normal_of

DATA = Path(__file__).parents[1] / "data" / "anim8or"
MODELS = sorted(DATA.rglob("*.an8"))
near = pytest.approx


def seen(name, kind=Mesh):
    return [found for found in oldcad.read(DATA / f"{name}.an8").walk() if isinstance(found.shape, kind)]


def points(name):
    """Every corner of the solids in the first object, where they're seen."""
    return [found.place.point(point) if found.place else point for found in seen(name) for point in found.shape.points]


def extent(name):
    return [value for side in zip(*points(name), strict=True) for value in (min(side), max(side))]


@pytest.mark.parametrize("path", MODELS, ids=lambda path: path.stem)
def test_reads_everything(path):
    assert [reader.__name__ for reader in oldcad.identify(path.read_bytes())] == ["oldcad.formats.anim8or"]
    drawing = oldcad.read(path)
    assert not drawing.problem
    assert drawing.up == "y"


@pytest.mark.parametrize(
    ("name", "sides"),
    [
        ("cube-base", (-20, 20, -20, 20, -20, 20)),
        ("cube-tall", (-20, 20, -30, 30, -20, 20)),
        ("sphere-base", (-20, 20, -20, 20, -20, 20)),
        ("sphere-d60", (-30, 30, -30, 30, -30, 30)),
        ("sphere-geodesic", (-20, 20, -20, 20, -20, 20)),
        ("sphere-moved-x10", (-10, 30, -20, 20, -20, 20)),
        ("cylinder-base", (-10, 10, 0, 40, -10, 10)),
        ("fine/box-negative", (-45, -5, -20, 0, -10, 0)),
        ("fine/box-fraction", (-6.125, 6.375, -3.875, 3.375, 3.083, 3.583)),
        ("fine/box-scale2", (-40, 40, -20, 20, -10, 10)),
        ("fine/box-rot-x90", (-20, 20, -5, 5, -10, 10)),
        ("fine/box-rot-z90", (-10, 10, -20, 20, -5, 5)),
        ("fine/box-huge", (-50000, 50000, -25000, 25000, -12500, 12500)),
        ("fine/group-boxes", (-40, 35, -10, 10, -15, 15)),
        ("fine/mesh-box-mirrored", (-50, 50, -10, 10, -5, 5)),
        ("mailbox", (-9.5, 9.5, 0, 39.25, -3.25, 3.25)),
    ],
)
def test_sizes(name, sides):
    assert extent(name) == near(sides, abs=0.005)


@pytest.mark.parametrize("name", ["fine/group-boxes", "fine/boxes-joined"])
def test_groups_are_where_they_were(name):
    """The README says that all of these are the same two blocks."""
    there = sorted(points("fine/group-ungrouped"))
    assert [value for point in sorted(points(name)) for value in point] == near(
        [value for point in there for value in point]
    )


def test_twist_is_what_the_program_makes_of_it():
    """Its own Effect Modifier wrote the corners of the twisted cylinder."""
    theirs = points("fine/mod-twist90-effected")
    ours = points("fine/mod-twist90")
    assert len(ours) == len(theirs)
    assert all(min(math.dist(point, other) for other in theirs) < 0.001 for point in ours)


def test_cylinders():
    (found,) = seen("cylinder-base")
    assert len(found.shape.faces) == 12 * 8 + 2
    (found,) = seen("cylinder-open-end")
    assert len(found.shape.faces) == 12 * 8 + 1
    (found,) = seen("fine/cylinder-lon24-lat2")
    assert len(found.shape.faces) == 24 * 2 + 2
    (found,) = seen("cylinder-taper")
    assert max(x for x, y, _ in found.shape.points if y == 40) == 5


@pytest.mark.parametrize(
    "name",
    ["sphere-base", "sphere-geodesic", "cube-base", "cube-divx2", "cylinder-base", "cube-mesh", "cube-to-subdiv"],
)
def test_faces_look_outwards(name):
    for found in seen(name):
        middle = [sum(values) / len(found.shape.points) for values in zip(*found.shape.points, strict=True)]
        for face in found.shape.faces:
            corners = [found.shape.points[corner] for corner in face]
            normal = normal_of(corners)
            assert sum(n * (p - m) for n, p, m in zip(normal, corners[0], middle, strict=True)) > 0


@pytest.mark.parametrize(
    ("name", "rgb", "cover"),
    [
        ("cube-base", (224, 224, 224), 1),
        ("cube-red", (255, 0, 0), 1),
        ("cube-red-trans", (255, 0, 0), 127 / 255),
        ("fine/mat-green", (0, 255, 0), 1),
        ("fine/mat-file-tab", (255, 255, 0), 1),
        ("fine/mat-trans", (224, 224, 224), 63 / 255),
        ("fine/mat-not-applied", (224, 224, 224), 1),
    ],
)
def test_materials(name, rgb, cover):
    (found,) = seen(name)
    assert found.shape.fill.colour.rgb == rgb
    assert found.shape.fill.cover == near(cover)


def test_a_mesh_with_two_materials():
    faces = [len(found.shape.faces) for found in seen("fine/solid-truncated-icosahedron")]
    assert sorted(faces) == [12, 20]


def test_lines():
    (line,) = seen("ngon", Line)
    assert line.shape.closed
    assert len(line.shape.points) == 6
    (curve,) = seen("spline-curve", Bezier)
    assert len(curve.shape.points) == 7
    assert len(seen("fine/spline-joined", Line)) == 2


def test_texts():
    """A capital is as high as in the mesh that the program makes of the same letters."""
    (text,) = seen("fine/text-size100", Text)
    height = max(y for _, y, _ in seen("fine/text-extruded")[0].shape.points)
    assert text.shape.height == near(height, abs=0.001)
    assert text.shape.text == "AB8"
    assert seen("fine/text-accents", Text)[0].shape.text == "éàçñß µ°"
    assert seen("fine/text-bold", Text)[0].shape.bold
    assert seen("fine/text-italic", Text)[0].shape.slant
    assert seen("fine/text-courier", Text)[0].shape.font == "Courier New"


def test_only_the_first_object_shows():
    drawing = oldcad.read(DATA / "mailbox.an8")
    assert [item.name for item in drawing.objects] == ["object01", "object02"]
    assert [view.open for view in drawing.views.values()] == [True, False]
    assert any("figure" in note.text for note in drawing.notes)


@pytest.mark.parametrize(
    "data", [b"", b"header", b"header { }", b"scene { }", b'object { "a" }', b"header { version 1 }", b"0\nHEADER\n"]
)
def test_refuses_other_texts(data):
    assert not document.accepts(data)
    with pytest.raises(FormatError):
        anim8or.read(data)


def test_damaged_files():
    """They're read, or it's a FormatError, whatever is wrong with them."""
    chance = random.Random(8)
    for path in chance.sample([path for path in MODELS if path.stat().st_size < 20000], 40):
        data = bytearray(path.read_bytes())
        cut = data[: chance.randrange(len(data))]
        for _ in range(8):
            data[chance.randrange(40, len(data))] = chance.choice(b'(){}"9-. e\\')
        for damaged in (cut, data):
            for tolerant in (False, True):
                try:
                    list(anim8or.read(damaged, tolerant).walk())
                except FormatError:
                    pass


def test_a_file_that_is_cut_short():
    data = (DATA / "mailbox.an8").read_bytes()
    data = data[: data.index(b"cylinder01")]
    with pytest.raises(FormatError):
        anim8or.read(data)
    drawing = anim8or.read(data, tolerant=True)
    assert drawing.problem
    assert len(list(drawing.walk())) >= 3


def test_huge_numbers_dont_fill_the_memory():
    data = (DATA / "sphere-base.an8").read_bytes()
    drawing = anim8or.read(re.sub(rb"longlat \{.*?\}", b"longlat { 99999999 1e99 }", data))
    assert not list(drawing.walk())
    assert drawing.notes
    data = (DATA / "cube-to-subdiv.an8").read_bytes()
    drawing = anim8or.read(re.sub(rb"working \{.*?\}", b"working { 99999 }", data))
    assert sum(len(found.shape.faces) for found in drawing.walk()) < 100000
