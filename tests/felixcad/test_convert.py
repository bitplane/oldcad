"""FelixCAD's files as general drawings, next to its own listings and what was typed."""

import math
import re
from pathlib import Path

import pytest

import oldcad
from oldcad.formats.felixcad.document import Document
from oldcad.model.shapes import Arc, BSpline, Dimension, Line, Marker, Reference, Text
from oldcad.model.solids import Extrusion, Mesh

DATA = Path(__file__).parents[1] / "data"
FINE = DATA / "felixcad-31b" / "fine"
FILES = sorted((*(DATA / "felixcad-31b").rglob("*.flx"), *(DATA / "felixcad").rglob("*.flx")))
LISTED = sorted(path.stem for path in (FINE / "listings").glob("*.txt"))
KINDS = {
    "SOLID": "face",
    "3DFACE": "3D face",
    "ATTDEF": "attribute definition",
    "INSERT": "part",
}


def sample(name):
    return oldcad.read(FINE / f"{name}.flx")


def shape(name, place=0):
    return sample(name).objects[place].shapes[0]


def near(*numbers):
    return pytest.approx(numbers, abs=2e-6)


def deep(point):
    return (*point, 0)[:3]


def listing(name):
    """What the program says is in a drawing: the codes and values of each entity, leaving out the corners."""
    found = []
    for line in (FINE / "listings" / f"{name}.txt").read_text("cp1252").splitlines():
        if not line.startswith("ENTITY"):
            continue
        codes = {}
        line = line.split(" (-3 ")[0] + ")"
        for code, dot, value in re.findall(r"\((-?\d+)( \.)? (.*?)\)(?= \(|\)|$)", line[line.index("((") + 1 :]):
            codes[int(code)] = value if dot else tuple(map(float, value.split()))
        if codes[0] == "VERTEX":
            found[-1].setdefault("corners", []).append(codes)
        elif codes[0] not in ("SEQEND", "ATTRIB"):
            found.append(codes)
    return found


@pytest.mark.parametrize("name", LISTED)
def test_agrees_with_the_listing(name):
    drawing = sample(name)
    entities = listing(name)
    assert len(drawing.objects) == len(entities)
    for item, codes in zip(drawing.objects, entities, strict=True):
        assert item.word in ("hatch", KINDS.get(codes[0], codes[0].lower()))
        assert drawing.layers[item.layer].name == codes[8]
        colour = getattr(item.shapes[0], "pen", None) or getattr(item.shapes[0], "colour", None)
        colour = getattr(colour, "colour", colour)
        if colour is not None:
            number = int(codes.get(62, 256))
            assert (colour.by, colour.number) == {0: ("symbol", None), 256: ("layer", None)}.get(number, ("", number))
        _same(item, codes)


def _same(item, codes):
    found = item.shapes[0]
    found = found.outline if isinstance(found, Extrusion) else found
    if codes[0] == "LINE":
        assert [deep(point) for point in found.points] == [near(*codes[10]), near(*codes[11])]
    elif codes[0] in ("CIRCLE", "ARC"):
        assert deep(found.centre) == near(*codes[10])
        assert found.radius == pytest.approx(float(codes[40]), abs=2e-6)
        if codes[0] == "ARC":
            ends = float(codes[50]), float(codes[51])
            assert (math.cos(found.start), math.sin(found.end)) == near(math.cos(ends[0]), math.sin(ends[1]))
    elif codes[0] == "TEXT":
        held = codes[11] if codes.get(72) in ("1", "2") and codes.get(73, "0") == "0" else codes[10]
        assert (deep(found.position), found.height) == (near(*held), pytest.approx(float(codes[40])))
    elif codes[0] == "INSERT":
        assert found.name == codes[2]
        # The listing has the numbers of a tilted one in its own plane.
        if codes[210] == (0, 0, 1):
            assert found.place.origin == near(*codes[10])
            assert found.place.scale == near(abs(float(codes[41])), abs(float(codes[42])))
    elif codes[0] == "POLYLINE" and isinstance(found, Line):
        corners = [corner for corner in codes["corners"] if not int(corner[70]) & 16]
        assert [deep(point) for point in found.points] == [near(*corner[10]) for corner in corners]
        assert found.closed == bool(int(codes[70]) & 1)


@pytest.mark.parametrize("path", FILES, ids=lambda path: f"{path.parent.name}-{path.stem}")
def test_every_file_reads_and_stays_the_same(path):
    data = path.read_bytes()
    document = Document.parse(data)
    assert document.to_bytes() == data
    drawing = oldcad.read(data)
    assert (drawing.program, drawing.problem) == ("FelixCAD", "")
    assert oldcad.formats.felixcad.write(drawing) == (data, [])
    list(drawing.walk())


@pytest.mark.parametrize("name", [name for name in LISTED if (FINE / f"{name}-flx21.flx").exists()])
def test_the_older_version_says_the_same(name):
    # Its own way of saving for 2.1 leaves everything out if there's a layout.
    if name in ("viewport", "viewport-model", "viewports-two", "paper-space-line"):
        return
    ends = [[repr(found.shape) for found in sample(one).walk()] for one in (name, f"{name}-flx21")]
    assert re.sub(r"target=\d+", "", str(ends[0])) == re.sub(r"target=\d+", "", str(ends[1]))


def test_solid_things():
    wall = shape("line-thick")
    assert isinstance(wall, Extrusion)
    assert wall.push == (0, 0, 1.5)
    face, hidden = shape("face3d"), shape("face3d-hidden-edge")
    assert (len(face.edges), len(hidden.edges)) == (4, 3)
    assert isinstance(shape("polyface"), Mesh)
    grid = shape("mesh3x2")
    assert (len(grid.points), len(grid.faces)) == (6, 2)


def test_a_circle_that_stands_up():
    (found,) = sample("circle-ucs").walk()
    assert isinstance(found.shape, Arc)
    assert not found.place.level


def test_a_tilted_part_is_where_it_was_put():
    assert sample("light-distant").objects[1].shapes[0].place.origin == near(5, 5, 3)


def test_a_spline_keeps_the_points_that_were_typed():
    drawing = sample("polyline-bspline")
    curve = drawing.objects[0].shapes[0]
    assert isinstance(curve, BSpline)
    assert curve.points == [(2, 2), (4, 5), (6, 2), (8, 5), (10, 2)]


def test_text():
    codes = sample("text-codes").objects[0].shapes
    assert (codes[0].text, type(codes[1])) == ("Ø20 45° ±0.1 under", Line)
    # Both of these start in the same place as the one that's typed from the left.
    middle, right = shape("text-center"), shape("text-right")
    assert (middle.align, right.align) == ("centre", "right")
    assert middle.length == pytest.approx(3.33)
    assert shape("text-upside-down").mirrored


def test_parts_and_what_is_written_on_them():
    drawing = sample("att-insert-two")
    (part,) = drawing.objects
    assert isinstance(part.shapes[0], Reference)
    assert sorted(text.text for text in part.shapes[1:]) == ["100", "red"]
    assert part.attributes["PARTNO"].value == "100"
    assert len(sample("att-insert-invisible").objects[0].shapes) == 1


def test_dimensions_hatches_and_groups():
    dimension = sample("dim-hor").objects[0]
    assert isinstance(dimension.shapes[0], Dimension)
    assert dimension.shapes[0].points[:2] == [(2, 3), (7, 3)]
    drawing = sample("hatch-hole")
    hatch = next(item for item in drawing.objects if item.word == "hatch")
    assert hatch.recipe[0].values["pattern"] == "ANSI31"
    assert {item.id for item in drawing.objects} > set(hatch.recipe[0].objects)
    (group,) = sample("group").groups
    assert (group.name, len(group.members)) == ("G1", 2)


def test_layouts():
    drawing = sample("viewports-two")
    assert drawing.front.size == (12, 9)
    assert [view.of_drawing for view in drawing.views.values()] == [False, True, True]
    seen = [found.view for found in drawing.walk() if isinstance(found.shape, Arc)]
    assert seen == [3, 4]
    other = sample("viewport-model")
    assert other.front is None and other.sheets == drawing.sheets
    assert {type(found) for found in other.find()} == {Line, Arc}


def test_a_drawing_in_another_file():
    drawing = sample("xref")
    outside = next(symbol for symbol in drawing.symbols if "file" in symbol.attributes)
    assert outside.children == []
    assert any(isinstance(item.shapes[0], Reference) and item.shapes[0].target is None for item in drawing.objects)


def test_points_have_the_look_that_is_set():
    assert [type(found.shape) for found in sample("point").walk()] == [Line]
    assert isinstance(sample("point").objects[0].shapes[0], Marker)
    assert any(isinstance(found.shape, Arc) for found in sample("point-style").walk())


def test_version_5():
    """What was typed for these is in their README."""
    folder = DATA / "felixcad"
    (line,) = oldcad.read(folder / "line_xy.flx").objects
    assert line.shapes[0].points == [near(5, 10), near(45, 30)]
    (closed,) = oldcad.read(folder / "polyline.flx").objects
    assert (closed.shapes[0].points, closed.shapes[0].closed) == (
        [near(10, 8), near(55, 8), near(45, 40), near(10, 35)],
        True,
    )
    texts = [found.shape for found in oldcad.read(folder / "annotated.flx").walk() if isinstance(found.shape, Text)]
    assert {"TWIN HOLE", "60.00"} <= {text.text for text in texts}
    places = [item.shapes[0].place.origin for item in oldcad.read(folder / "parts.flx").objects]
    assert places == [near(20, 18, 0), near(54, 32, 0)]
    grip = oldcad.read(folder / "HANDHOLD.flx").objects[0].shapes[0]
    assert sorted(round(part.radius, 6) for part in grip.parts if isinstance(part, Arc)) == [16, 16]


@pytest.mark.parametrize("name", ["all", "viewport", "att-insert-two", "hatch-a0", "group"])
def test_damaged_files(name):
    """Each one gives what's there, or says what's wrong."""
    data = (FINE / f"{name}.flx").read_bytes()
    # Most of the file is the picture and the settings, so more of these are near its end.
    for size in (0, 7, 40, 100, 400, 17000, *range(17800, len(data) - 40, 211)):
        with pytest.raises(oldcad.FormatError):
            list(oldcad.read(data[:size]).walk())
        try:
            drawing = oldcad.read(data[:size], tolerant=True)
        except oldcad.FormatError:
            continue
        assert drawing.problem
        list(drawing.walk())
    for place in range(18000, len(data), 37):
        broken = data[:place] + b"\xff\xff\xff\xff" + data[place + 4 :]
        try:
            list(oldcad.read(broken, tolerant=True).walk())
        except oldcad.FormatError:
            pass


def test_odd_numbers_in_a_drawing():
    """Each of these once stopped the reader."""
    upright = Document.parse((FINE / "point-thick.flx").read_bytes())
    upright.entities[0].values |= {"direction": (0.0, 0.0, 1.0), "flags": upright.entities[0]["flags"] | 64}
    upright.entities[0].data = b""
    assert oldcad.read(upright.to_bytes()).objects[0].shapes[1].points[1][2] > 0
    wide = Document.parse((FINE / "poly-taper.flx").read_bytes())
    (line,) = wide.entities
    line.data = b""
    for corner in line.items:
        corner.values["at"] = line.items[0]["at"]
        corner.values["bulge"] = 1e-300
    list(oldcad.read(wide.to_bytes()).walk())
    solid = Document.parse((FINE / "polyface.flx").read_bytes())
    solid.entities[0].data = b""
    for place in range(1, 5):
        solid.entities[0].items[-1].values[f"corner {place}"] = 0
    assert len(oldcad.read(solid.to_bytes()).objects[0].shapes[0].faces) == len(shape("polyface").faces) - 1
