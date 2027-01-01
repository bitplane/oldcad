"""Reading DXF files that other programs wrote, some of them beside a drawing that says what they should have."""

import math
import random
from pathlib import Path

import pytest

import oldcad
from oldcad.formats.dxf import Document
from oldcad.model.shapes import Arc, Area, Line, Text
from oldcad.model.solids import SOLIDS, mesh
from oldcad.shared import curves, raster

DATA = Path(__file__).parent.parent / "data"
FELIX = DATA / "felixcad-31b" / "fine"
ALLY = DATA / "allycad" / "fine"
TIGER = DATA / "tigercad" / "fine"


def places(drawing):
    """Points on everything but text, which every program has its own letters for."""
    points = []
    for found in drawing.walk():
        shape = found.shape
        if isinstance(shape, SOLIDS):
            some = mesh(shape, 1e-3).points
        elif isinstance(shape, Area):
            some = [point for points in curves.boundaries(shape, 1e-3) for point in points]
        elif hasattr(shape, "pen") and not isinstance(shape, Text):
            some = [point for points in curves.strokes(shape, 1e-3) for point in points]
        else:
            continue
        points += [found.place.point(point) for point in some] if found.place else some
    return points


def corners(drawing):
    points = places(drawing)
    xs, ys = ([point[axis] for point in points] for axis in (0, 1))
    return min(xs), min(ys), max(xs), max(ys)


@pytest.mark.parametrize(
    ("folder", "name"),
    [
        *(
            (FELIX, name)
            for name in ("line", "arc", "circle-r3", "ellipse", "part-insert-r45", "polyline-arc", "polyface")
        ),
        *((ALLY, name) for name in ("line", "circle", "arc-cw", "rectangle", "ellipse")),
        *((TIGER, name) for name in ("ell-shape", "semicircle-sloped", "hatch-hexagon")),
    ],
    ids=lambda value: value if isinstance(value, str) else value.parent.name,
)
def test_the_same_as_the_drawing_that_it_was_saved_from(folder, name):
    own = next(path for path in folder.iterdir() if path.stem == name and path.suffix in (".flx", ".drg", ".tgc"))
    dxf = next(path for path in (folder / f"{name}.dxf", folder / "dxf" / f"{name}.dxf") if path.exists())
    drawing = oldcad.read(dxf)
    assert corners(drawing) == pytest.approx(corners(oldcad.read(own)), abs=0.01)


def read(*lines, header=""):
    text = f"{header}0\nSECTION\n2\nENTITIES\n" + "\n".join(map(str, lines)) + "\n0\nENDSEC\n0\nEOF\n"
    return oldcad.read(text.encode())


def test_an_odd_entity_is_skipped_with_a_warning():
    drawing = read(0, "WOBBLE", 8, "A", 0, "LINE", 8, "A", 10, 1, 20, 2, 11, 3, 21, 4)
    (item,) = drawing.objects
    assert item.shapes[0].points == [(1, 2), (3, 4)]
    assert any("WOBBLE" in str(note) for note in drawing.notes)


def test_a_bulge_is_an_arc():
    drawing = read(0, "LWPOLYLINE", 8, 0, 90, 2, 70, 0, 10, 0, 20, 0, 42, 1, 10, 10, 20, 0)
    points = places(drawing)
    # A bulge of 1 is half a circle, anticlockwise from the first point.
    assert min(y for _, y, *_ in points) == pytest.approx(-5, abs=1e-3)
    assert max(y for _, y, *_ in points) == pytest.approx(0, abs=1e-6)


def test_an_arc_that_is_seen_from_behind():
    drawing = read(0, "ARC", 8, 0, 10, 5, 20, 0, 40, 1, 50, 0, 51, 90, 210, 0, 220, 0, 230, -1)
    points = places(drawing)
    assert min(x for x, *_ in points) == pytest.approx(-6)
    assert max(x for x, *_ in points) == pytest.approx(-5)
    assert max(y for _, y, *_ in points) == pytest.approx(1)


def test_a_block_that_has_itself_in_it():
    blocks = (
        "0\nSECTION\n2\nBLOCKS\n0\nBLOCK\n2\nA\n10\n0\n20\n0\n0\nINSERT\n2\nA\n10\n1\n20\n1\n0\nENDBLK\n0\nENDSEC\n"
    )
    drawing = read(0, "INSERT", 2, "A", 10, 0, 20, 0, header=blocks)
    assert len(list(drawing.walk())) < 100


def test_a_binary_file():
    drawing = oldcad.read(DATA / "designcad" / "fine" / "asymmetric-binary.dxf")
    text = oldcad.read(DATA / "designcad" / "fine" / "asymmetric.dxf")
    assert corners(drawing) == pytest.approx(corners(text), abs=1e-3)


def test_an_arc_and_a_text():
    drawing = read(
        *(0, "ARC", 8, "WALL", 62, 1, 10, 0, 20, 0, 40, 2, 50, 350, 51, 10),
        *(0, "TEXT", 8, "WALL", 10, 0, 20, 0, 40, 3, 50, 30, 72, 2, 11, 9, 21, 8, 1, "50%%d %%uA%%u \\U+0416"),
    )
    arc, text = (item.shapes[0] for item in drawing.objects)
    assert isinstance(arc, Arc)
    assert arc.end - arc.start == pytest.approx(math.radians(20))
    assert arc.pen.colour.rgb == (255, 0, 0)
    assert (text.align, text.position[:2], text.height) == ("right", (9, 8), 3)
    assert math.degrees(text.angle) == pytest.approx(30)
    assert text.text == "50° A Ж"
    assert [layer.name for layer in drawing.layers.values()] == ["WALL"]


SOME = [
    DATA / "felixcad-31b" / "fine" / "all.dxf",
    DATA / "designcad" / "fine" / "asymmetric-binary.dxf",
    DATA / "allycad" / "BUSLOOP.DXF",
]


@pytest.mark.parametrize("path", SOME, ids=lambda path: path.name)
def test_damaged_files_do_not_crash(path):
    whole = path.read_bytes()
    chance = random.Random(path.name)
    for _ in range(40):
        copy = bytearray(whole[: chance.randrange(len(whole))] if chance.random() < 0.3 else whole)
        for _ in range(chance.choice((1, 20, 200))):
            copy[chance.randrange(len(copy))] = chance.choice((0, 10, 45, 57, 255, chance.randrange(256)))
        try:
            raster.draw(oldcad.read(bytes(copy), tolerant=True), size=(64, 64))
        except oldcad.FormatError:
            pass


def test_a_file_that_is_cut_short():
    whole = SOME[0].read_bytes()
    with pytest.raises(oldcad.FormatError):
        oldcad.read(whole[: len(whole) // 2])
    drawing = oldcad.read(whole[: len(whole) * 9 // 10], tolerant=True)
    assert drawing.problem
    assert drawing.objects


def test_what_looks_like_a_dxf():
    assert Document.parse(SOME[0].read_bytes()).entities
    assert not any(format.name == "dxf" for format in oldcad.identify(b"0\nLINE\n"))
    assert not any(format.name == "dxf" for format in oldcad.identify(b""))


def test_lines_only():
    drawing = read(0, "LINE", 10, 0, 20, 0, 30, 5, 11, 1, 21, 1, 31, 6)
    assert isinstance(drawing.objects[0].shapes[0], Line)
    assert drawing.objects[0].shapes[0].points == [(0, 0, 5), (1, 1, 6)]


def test_a_picture():
    """A9CAD made it, from a picture of 64 by 64 dots."""
    folder = DATA / "a9cad"
    drawing = oldcad.read(folder / "image.dxf")
    (picture,) = drawing.objects[0].shapes
    assert [pytest.approx(point, abs=1e-9) for point in ((0, 0), (2, 0), (2, 2), (0, 2))] == [
        point[:2] for point in picture.corners
    ]
    assert (picture.name, picture.data) == ("C:\\t\\check.bmp", (folder / "check.bmp").read_bytes())
