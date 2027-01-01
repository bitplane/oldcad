"""What's read from 3D Studio files, against the lists that the program printed of them."""

import re

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import cobra
from oldcad.formats.cobra.document import Animation, Document
from oldcad.model.shapes import Lines, Marker
from oldcad.model.solids import Mesh
from tests.cobra.samples import DATA

OBJECTS = sorted([*DATA.rglob("*.OBJ"), *DATA.rglob("*.BAK")])
ANIMATIONS = sorted(DATA.rglob("*.ANI"))
PRINTED = sorted((DATA / "fine").glob("*.txt"))
POINT = re.compile(r"(\S)\(([^,)]+),([^,)]+),([^,)]+)\)")


def fine(name):
    return DATA / "fine" / f"{name}.OBJ"


@pytest.mark.parametrize("path", OBJECTS + ANIMATIONS, ids=lambda path: path.name)
def test_every_file(path):
    data = path.read_bytes()
    assert oldcad.identify(data) == [oldcad.FORMATS["cobra"]]
    drawing = oldcad.read(path)
    assert not drawing.problem and drawing.objects
    assert cobra.write(drawing) == (data, [])


@pytest.mark.parametrize("path", OBJECTS, ids=lambda path: path.name)
def test_numbers_are_written_as_the_program_does(path):
    """What comes after the object in a file is left over from something else."""
    data = path.read_bytes()
    assert data.startswith(Document.parse(data).to_text())


def test_there_are_files():
    assert (len(OBJECTS), len(ANIMATIONS), len(PRINTED)) >= (40, 7, 38)


@pytest.mark.parametrize("path", PRINTED, ids=lambda path: path.stem)
def test_matches_the_printed_list(path):
    printed = path.read_bytes().decode("latin-1").replace("\r\n", "\n")
    _, faces, edges, points = re.split(r"\n *\d+ (?:face|arete|point)s?\n", printed)
    found = Document.parse(path.with_suffix(".OBJ").read_bytes())
    names = [point.name for point in found.points]
    assert ["".join(names[number - 1] for number in face) for face in found.faces] == faces.split()
    assert ["".join(names[number - 1] for number in edge) for edge in found.edges] == edges.split()
    listed = POINT.findall(points)
    assert [name for name, *_ in listed] == names
    for point, (_, *place) in zip(found.points, listed, strict=True):
        # The program prints as many decimals as it was told to.
        for value, text in zip(point.place, place, strict=True):
            decimals = len(text.strip().partition(".")[2]) if "E" not in text else 0
            assert value == pytest.approx(float(text), rel=1e-8, abs=0.51 * 10**-decimals if decimals else 1e-2)


def test_a_solid():
    drawing = oldcad.read(fine("solid-pyramid"))
    (item,) = drawing.objects
    (mesh,) = item.shapes
    assert drawing.up == "z" and mesh.points == [(0, 0, 0), (2, 0, 0), (2, 2, 0), (0, 2, 0), (1, 1, 2)]
    assert mesh.faces == [[0, 3, 2, 1], [0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4]]
    assert len(mesh.edges) == 8


def test_edges_without_a_face():
    mesh, lines = oldcad.read(fine("faces-one-deleted")).objects[0].shapes
    assert len(mesh.faces) == 1 and lines.lines == [
        [(0, 0, 0), (1, 0, 0)],
        [(1, 0, 0), (1, 1, 0)],
        [(0, 1, 0), (0, 0, 0)],
    ]


def test_points_without_an_edge():
    lines, marker = oldcad.read(fine("point-delete-before")).objects[0].shapes
    assert isinstance(lines, Lines) and isinstance(marker, Marker) and marker.points == [(1, 0, 0)]


def test_a_face_without_one_of_its_edges():
    data = fine("face-square").read_bytes().replace(b"4            4            1", b"4            3            1", 1)
    (mesh,) = cobra.read(data.replace(b" 4            1 \r\n", b"", 1)).objects[0].shapes
    assert isinstance(mesh, Mesh) and len(mesh.edges) == 3


def test_an_animation():
    drawing = oldcad.read(DATA / "CUBE.ANI")
    assert [item.visible for item in drawing.objects] == [True] + [False] * 5
    assert [note.text for note in drawing.notes] == ["It's an animation with 6 pictures, and only the first one shows"]
    for count in (4, 8):
        assert len(oldcad.read(DATA / "fine" / f"turn-z-360-{count}pics.ANI").objects) == count


# Damage.


@pytest.mark.parametrize("name", ["fine/solid-pyramid.OBJ", "CUBE.ANI"])
def test_files_that_were_cut_off(name):
    data = (DATA / name).read_bytes()
    found = (
        Document.parse(data).to_text() if name.endswith("OBJ") else data[: 128 + int.from_bytes(data[24:26], "little")]
    )
    assert cobra.accepts(found)
    for size in range(len(found) - 1, 0, -7):
        if not cobra.accepts(data[:size]):
            continue
        with pytest.raises(FormatError):
            cobra.read(data[:size])
        drawing = cobra.read(data[:size], tolerant=True)
        assert drawing.problem
    assert cobra.read(data[:200], tolerant=True).objects


def test_a_point_that_isnt_there():
    data = fine("line").read_bytes().replace(b" 1            2 \r\n", b" 1            9 \r\n")
    with pytest.raises(FormatError, match="a point that isn't there"):
        cobra.read(data)
    assert cobra.read(data, tolerant=True).problem


@pytest.mark.parametrize(
    "data",
    [
        b"",
        b"\0" * 400,
        b"v 0 0 0\r\nv 1 0 0\r\nf 1 2 3\r\n",
        b"30 40 20 8 0 0 0 0\r\n",
        b"30 40 20 8 31 0 0 0\r\na\r\n0 0 0\r\n",
        b"30 40 20 8 2 1 0 0\r\nab\r\n0 0 0\r\n",
        b"30 40 20 8 1 0 0 0\r\na\r\nnan 0 0\r\n",
    ],
)
def test_not_one(data):
    """Wavefront's files have the same ending."""
    assert not cobra.accepts(data)
    with pytest.raises(FormatError):
        cobra.read(data, tolerant=True)


def test_an_animation_with_half_a_point():
    data = bytearray((DATA / "CUBE.ANI").read_bytes())
    data[128 + 4] = 0xFF
    with pytest.raises(FormatError):
        Animation.parse(bytes(data))
