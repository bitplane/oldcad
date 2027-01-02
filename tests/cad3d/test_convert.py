"""What's read from CAD-3D's files, against what was drawn in them."""

import math
import random
import struct
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import cad3d
from oldcad.formats.cad3d import document as raw
from oldcad.model.shapes import Area, Lines
from oldcad.shared.strips import volume

DATA = Path(__file__).parents[1] / "data" / "cad-3d"
MODELS = sorted(path for path in DATA.rglob("*.3d") if path.parent.name != "written")
FILMS = sorted(DATA.rglob("*.ani"))


def near(value, off=0.001):
    return pytest.approx(value, abs=off)


def read(name):
    return oldcad.read(DATA / (name if "." in name else f"{name}.3d"))


def box(item):
    """The least and the most of x, y and z."""
    points = [point for shape in item.shapes for point in shape.points]
    return [(min(values), max(values)) for values in zip(*points, strict=True)]


def inside(item):
    return volume([[shape.points[place] for place in face] for shape in item.shapes for face in shape.faces]) / 6


def test_there_are_files():
    assert len(MODELS) == 86 and len(FILMS) == 8


@pytest.mark.parametrize("path", [*MODELS, *FILMS], ids=lambda path: path.stem)
def test_every_file(path):
    data = path.read_bytes()
    assert oldcad.identify(data) == [oldcad.FORMATS["cad3d"]]
    drawing = oldcad.read(path)
    assert drawing.objects and not drawing.problem
    assert cad3d.write(drawing) == (data, [])


@pytest.mark.parametrize("path", MODELS, ids=lambda path: path.stem)
def test_numbers_are_written_as_the_program_does(path):
    document = raw.parse(path.read_bytes())
    for solid in document.solids:
        solid.data = b""
    assert document.to_bytes() == path.read_bytes()


def test_numbers():
    assert raw.real(11.2) == bytes.fromhex("B3333344") and raw.real(0) == bytes(4)
    for value in (-45, 0.1, -0.005, 2**24 - 1, 1 - 2**-30):
        assert raw.number(int.from_bytes(raw.real(value), "big")) == pytest.approx(value, rel=1e-7)


def test_where_things_are():
    blue, corner = read("two").objects
    assert (blue.name, corner.name) == ("BLUE", "CORNER")
    assert box(blue) == [near((-6.4, 6.4)), near((-6.4, 5.6)), near((-6, 6))]
    assert box(corner) == [near((0, 10.4)), near((1.6, 12)), near((-6, 6))]
    assert inside(blue) == near(12.8 * 12 * 12, 0.1)
    (turned,) = read("fine/box-turn-top30").objects
    assert any(point[:2] == near((8.93, -0.54), 0.01) for point in turned.shapes[0].points)


@pytest.mark.parametrize(
    ("name", "volumes"), [("knob0", [5582.8, 126.4, 15122.9, 104.0, 11520]), ("knob1", [5468.2, 15122.9, 104, 11520])]
)
def test_faces_look_outwards(name, volumes):
    assert [inside(item) for item in read(name).objects] == near(volumes, 0.1)


def test_colours():
    drawing = read("shades")
    found = [drawing.rgb(item.shapes[0].fill.colour, 0) for item in drawing.objects]
    assert found == [(34 * shade, 0, 0) for shade in range(1, 8)] + [(0, 0, 34 * shade) for shade in range(1, 8)]
    # A hole has the colour of what it was cut with.
    assert [len(shape.faces) for shape in read("fine/pocket").objects[0].shapes] in ([24, 18], [18, 24])


def test_sides():
    """The lines across a flat face don't show when only edges do."""
    (solid,) = read("fine/box").objects[0].shapes
    assert len(solid.faces) == 12 and len(solid.edges) == 12


def test_sides_that_an_object_hasnt_got():
    """The program gives them all to an object where none show, and saves it so."""
    data = bytearray((DATA / "fine" / "box.3d").read_bytes())
    for place in range(12):
        data[-8 * place - 2] = 0
    (solid,) = oldcad.read(bytes(data)).objects[0].shapes
    assert len(solid.edges) == 18


def test_names():
    assert [item.name for item in read("names").objects] == ["A", "small", "two w", "a-b_c.1", "12345678", "(x&y)#"]


def test_what_a_modem_left():
    data = (DATA / "two.3d").read_bytes() + b"\x1a" * 20
    drawing = oldcad.read(data)
    assert len(drawing.objects) == 2 and cad3d.write(drawing) == (data, [])


def test_animations():
    drawing = read("fine/six-pictures.ani")
    assert [item.visible for item in drawing.objects] == [True] + [False] * 5
    assert [len(item.shapes) for item in drawing.objects] == [6, 6, 4, 6, 6, 4]
    assert "picture-lost" in [note.code for note in drawing.notes]
    kinds = {name: {type(shape) for shape in read(f"{name}.ani").objects[0].shapes} for name in ("wire", "solid")}
    assert kinds == {"wire": {Lines}, "solid": {Area}}
    assert {type(shape) for shape in read("outlined.ani").objects[0].shapes} == {Area, Lines}


def test_other_files_arent_taken():
    assert not any(cad3d.accepts(data) for data in (b"", b"==", b"=" * 100, b"3D\2", bytes(100)))
    head = raw.HEAD.pack(b"==", 21, *raw.LIGHTS)
    assert not cad3d.accepts(head) and not cad3d.accepts(bytes(36) + b"\xff")
    picture = struct.pack(">17H", 0, *[0x700] * 16)
    assert not cad3d.accepts(picture + bytes(32000))


def test_damaged_files():
    data = (DATA / "two.3d").read_bytes()
    with pytest.raises(FormatError):
        oldcad.read(data[:-5])
    assert len(cad3d.read(data[:-5], tolerant=True).objects) == 1
    chance = random.Random(1)
    films = (DATA / "outlined.ani").read_bytes()
    for number in range(400):
        bad = bytearray(films if number % 4 == 0 else data)
        for _ in range(chance.choice((1, 3, 30))):
            bad[chance.randrange(len(bad))] = chance.randrange(256)
        bad = bytes(bad[: chance.randrange(len(bad))] if number % 3 == 0 else bad)
        try:
            drawing = cad3d.read(bad, tolerant=True)
        except FormatError:
            continue
        assert all(math.isfinite(value) for item in drawing.walk() for value in (item.layer or 0,))
