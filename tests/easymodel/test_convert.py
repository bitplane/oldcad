"""Models against the numbers that were typed for them, and the program's own VRML and DXF of the same ones."""

import random
import re
import struct
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import easymodel
from oldcad.formats.easymodel.document import FACE, Document
from oldcad.formats.easymodel.write import _volume
from oldcad.model.solids import SMOOTH
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data" / "easymodel"
FINE = DATA / "fine"
MODELS = sorted(path for path in DATA.rglob("*") if path.suffix in (".emd", ".obq"))
RED, BLUE = (255, 0, 0), (0, 0, 255)
near = pytest.approx


def triangles(drawing):
    """The corners of every face, in the order of the file."""
    found = []
    for item in drawing.objects:
        for mesh in item.shapes:
            found += [[mesh.points[place] for place in face] for face in mesh.faces]
    return found


def extent(item):
    points = [point for mesh in item.shapes for point in mesh.points]
    return [(min(values), max(values)) for values in zip(*points, strict=True)]


def vrml(name):
    """Three points for each face, as the program writes them."""
    text = (DATA / f"{name}.wrl").read_text("latin-1")
    found = []
    for block in re.findall(r"point\s*\[(.*?)\]", text, re.DOTALL):
        points = [tuple(map(float, row.split())) for row in block.split(",") if row.strip()]
        if len(points[0]) < 3:
            continue  # these are places on a picture
        found += [points[place : place + 3] for place in range(0, len(points) - 2, 3)]
    return found


@pytest.mark.parametrize("path", MODELS, ids=lambda path: path.stem)
def test_every_model_is_known_and_its_parts_are_all_read(path):
    data = path.read_bytes()
    assert oldcad.identify(data) == [oldcad.FORMATS["easymodel"]]
    document = Document.parse(data)
    assert document.to_bytes() == data
    for number, record in enumerate(document.records):
        faces = document.faces[record.first : record.last + 1]
        assert {face.number for face in faces} == {number}
        places = list(zip(*(corner for face in faces for corner in face.corners), strict=True))
        assert record.least == near([min(values) for values in places])
        assert record.most == near([max(values) for values in places])


@pytest.mark.parametrize(
    ("name", "faces", "objects"),
    [
        ("box", 12, 1),
        ("two-objects", 562, 2),
        ("sphere-deg10", 1258, 1),
        ("sphere-deg45", 54, 1),
        ("cone", 47, 1),
        ("ring", 1152, 1),
        ("polygon-closed", 8, 1),
        ("polygon-open", 4, 1),
        ("mirrored", 36, 2),
        ("stacker", 14500, 8),
        ("fine/OBJ3", 25, 3),
        ("fine/OBJ1", 25, 1),
        ("fine/OBJDEL", 13, 2),
    ],
)
def test_counts(name, faces, objects):
    drawing = oldcad.read(DATA / f"{name}.emd")
    assert (len(triangles(drawing)), len(drawing.objects)) == (faces, objects)


def test_its_models_stand_up():
    assert oldcad.read(DATA / "stacker.emd").up == "y"


def test_places():
    box, other, triangle = oldcad.read(FINE / "OBJ3.emd").objects
    assert extent(box) == [(320, 400), (-360, -300), (near(330), near(370))]
    assert extent(other)[0] == (420, 500)
    assert set(triangle.shapes[0].points) == {(520, -300, 370), (600, -300, 370), (520, -360, 370)}
    (box,) = oldcad.read(DATA / "box-deep.emd").objects
    assert extent(box)[2] == (near(370 - 84.85, abs=0.01), 370)


@pytest.mark.parametrize("name", ["box-vrml2", "box-vrml1", "two-objects-vrml2", "stacker-v2", "fine/TRI-v2"])
def test_corners_are_where_the_programs_vrml_has_them(name):
    drawing = oldcad.read(DATA / f"{re.sub('-(v|vrml)[12]$', '', name)}.emd")
    ours, theirs = triangles(drawing), vrml(name)
    if name == "stacker-v2":  # which has objects with more than one look
        ours = [[(x, 0 - y, z) for x, y, z in reversed(face.corners)] for face in drawing.source.faces]
    left = min(x for face in ours for x, _, _ in face)
    top = max(y for face in ours for _, y, _ in face)
    assert len(ours) == len(theirs)
    for face, other in zip(ours, theirs, strict=True):
        for (x, y, z), corner in zip(face[::-1], other, strict=True):
            assert (x - left, y - top, z) == near(corner, abs=0.002)


@pytest.mark.parametrize("name", ["box", "two-objects", "box-blue"])
def test_colours_are_the_ones_in_the_programs_dxf(name):
    drawing = oldcad.read(DATA / f"{name}.emd")
    flat = oldcad.read(DATA / f"{name}.dxf")
    numbers = {shape.fill.colour.number for item in flat.objects for shape in item.shapes if shape.fill}
    shown = {mesh.fill.colour.rgb for item in drawing.objects for mesh in item.shapes}
    assert shown == ({BLUE} if name == "box-blue" else {RED})
    assert len(numbers) <= 1


def test_faces_look_outwards():
    for name, side in (("box", 1), ("sphere-deg15", 1), ("fine/TURN1", -1), ("fine/TURN2", 1), ("fine/MIRRBOX", -1)):
        assert _volume(triangles(oldcad.read(DATA / f"{name}.emd"))) * side > 1000, name


def test_looks():
    shines = [
        oldcad.read(DATA / f"{name}.emd").objects[0].shapes[0].fill.shine
        for name in ("fine/BOXSEL", "fine/REFNORM", "fine/REFMIN", "box-reflection-none")
    ]
    assert shines == [0.9, 0.67, 0.54, 0]
    smooth, sharp = (oldcad.read(DATA / f"box-{name}.emd").objects[0].shapes[0].smooth for name in ("blue", "unsmooth"))
    assert (smooth, sharp) == (SMOOTH, 0)
    drawing = oldcad.read(FINE / "TWOTEXB.emd")
    assert [item.shapes[0].fill.texture.name.split("\\")[-1] for item in drawing.objects] == [
        "wood16t[1].jpg",
        "metal27t[1].jpg",
    ]
    assert raster.missing_parts(drawing) == ["texture C:\\em\\metal27t[1].jpg", "texture C:\\em\\wood16t[1].jpg"]
    assert [str(note) for note in drawing.notes] == [
        "There's a plain colour in place of a picture, as its file isn't here or can't be read (2 times)"
    ]


def test_objects_saved_by_themselves():
    assert len(oldcad.read(FINE / "TWOOBJ.obq").objects) == 2
    drawing = oldcad.read(DATA / "object-box.obq")
    (across, up, deep) = extent(drawing.objects[0])
    assert [b - a for a, b in (across, up, deep)] == near([80, 80, 40], abs=0.01)


def test_damaged_files():
    data = (FINE / "OBJ3.emd").read_bytes()
    short = data[: 8 + 5 * FACE + 10]
    assert oldcad.identify(short) == [oldcad.FORMATS["easymodel"]]
    with pytest.raises(FormatError, match="cut short"):
        oldcad.read(short)
    drawing = oldcad.read(short, tolerant=True)
    assert (len(triangles(drawing)), drawing.problem) == (5, "The file is cut short")
    with pytest.raises(FormatError, match="after the end"):
        easymodel.read(data + b"more")
    nowhere = data[:8] + struct.pack("<f", float("nan")) + data[12:]
    with pytest.raises(FormatError, match="nowhere"):
        easymodel.read(nowhere)
    assert len(triangles(easymodel.read(nowhere, tolerant=True))) == 24
    many = struct.pack("<ii", 1, 2**31 - 1) + data[8:]
    with pytest.raises(FormatError, match="can't be right"):
        easymodel.read(many)


def test_any_damage():
    """It's read, or it's a FormatError, whatever is wrong with it."""
    chance = random.Random(1)
    for path in (FINE / "OBJ3.emd", FINE / "TWOTEXB.emd", FINE / "TWOOBJ.obq"):
        for _ in range(150):
            data = bytearray(path.read_bytes())
            for _ in range(chance.choice((1, 3, 20))):
                data[chance.randrange(len(data))] = chance.randrange(256)
            data = bytes(data[: chance.randrange(len(data))] if chance.random() < 0.3 else data)
            easymodel.accepts(data)
            drawing = easymodel.read(data, tolerant=True)
            raster.draw(drawing, size=(40, 30))
            try:
                easymodel.write(drawing)
                easymodel.read(data)
            except FormatError:
                pass


@pytest.mark.parametrize(
    "data", [b"", b"\1\0\0\0", struct.pack("<3i", 1, 0, 0), bytes(300), struct.pack("<2i", 1, 50), b"\xff" * 400]
)
def test_what_could_be_anything_is_left_alone(data):
    assert not easymodel.accepts(data)
