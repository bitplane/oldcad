"""What's read from T-CAD-Y's files, against what was clicked and typed when they were drawn."""

import itertools
import random
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import tcady
from oldcad.formats.tcady.convert import BLACK, TALL, outlines, pieces
from oldcad.formats.tcady.document import SHEET_HEADER, Materials, Picture, Polygon, parse
from oldcad.model.shapes import Line

DATA = Path(__file__).parents[1] / "data" / "t-cad-y-atari"
FILES = sorted(path for path in DATA.rglob("*") if path.suffix in (".TEX", ".PEX", ".POL", ".MAT"))
near = pytest.approx


def read(name):
    return oldcad.read(DATA / name)


def box(item):
    """The columns and rows of pixels that an object goes over, as the README has them."""
    points = [point for shape in item.shapes for edge in shape.boundaries for point in edge]
    xs, ys = zip(*points, strict=True)
    left, top, right, low = min(xs), 175 - max(ys) / TALL, max(xs), 175 - min(ys) / TALL
    return tuple(round(value) for value in (left, top, right - 1, low - 1))


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.name)
def test_every_file(path):
    data = path.read_bytes()
    assert oldcad.identify(data) == [oldcad.FORMATS["tcady"]]
    assert parse(data).to_bytes() == data


@pytest.mark.parametrize(
    ("name", "place"),
    [
        ("DOT", (100, 40, 100, 40)),
        ("LINE", (100, 39, 300, 89)),
        ("LINEW3", (99, 39, 301, 89)),
        ("BOX", (100, 39, 220, 79)),
        ("CIRCLE", (140, 62, 260, 116)),
        ("ELLIPSE", (100, 69, 300, 109)),
        ("TRIANGLE", (100, 40, 300, 109)),
        ("FILLSOL", (100, 39, 220, 79)),
        ("BRICKS", (100, 65, 300, 114)),
    ],
)
def test_one_thing_is_one_object(name, place):
    drawing = read(f"fine/{name}.TEX")
    assert [item.word for item in drawing.objects] == ["edge", "pixels"]
    assert box(drawing.objects[1]) == place


def test_an_empty_sheet_only_has_its_edge():
    drawing = read("fine/EMPTY.TEX")
    (edge,) = drawing.objects
    assert edge.word == "edge"
    assert box(edge) == (0, 0, 549, 174)
    assert drawing.sheet.size == (550, near(175 * 2.236))
    assert drawing.unit == ""


def test_shapes_that_do_not_touch_are_apart():
    items = read("fine/COPIED.TEX").objects[1:]
    assert sorted(map(box, items)) == [(120, 40, 180, 79), (320, 40, 380, 79)]


def test_grid_dots():
    """One for each foot, 12 columns apart."""
    dots = {box(item)[:2] for item in read("fine/GRID45.TEX").objects[1:]}
    columns = sorted({x for x, _ in dots})
    assert {after - before for before, after in itertools.pairwise(columns)} == {12}
    assert len(columns) == 46


def test_a_hole():
    shape = read("fine/FILLSOL.TEX").objects[1].shapes[0]
    assert len(shape.boundaries) == 1
    shape = read("fine/BOX.TEX").objects[1].shapes[0]
    assert [len(edge) for edge in shape.boundaries] == [4, 4]


@pytest.mark.parametrize(("name", "size"), [("PART16", (16, 21)), ("PART17", (17, 21)), ("PARTBOX", (141, 50))])
def test_parts(name, size):
    """Each is a rectangle of PARTS.TEX."""
    part, whole = (parse((DATA / "fine" / file).read_bytes()) for file in (f"{name}.PEX", "PARTS.TEX"))
    left, top = (90, 35) if name == "PARTBOX" else (100, 39)
    assert (part.width, part.height) == size
    assert [row[: size[0]] for row in part.rows] == [
        row[left : left + size[0]] for row in whole.rows[top : top + size[1]]
    ]
    assert not [item for item in read(f"fine/{name}.PEX").objects if item.word == "edge"]


def test_polygon():
    """It goes through the middles of the pixels at the corners of the same polygon on a sheet."""
    (item,) = read("fine/POLY5.POL").objects
    (line,) = item.shapes
    assert isinstance(line, Line) and not line.closed
    corners = [(x - 0.5, 174.5 - y / TALL) for x, y in line.points]
    assert corners == [
        (near(x), near(y, abs=0.01)) for x, y in [(100, 39), (250, 20), (350, 69), (300, 129), (140, 110)]
    ]
    rows = parse((DATA / "fine/POLY5.TEX").read_bytes()).rows
    assert all(rows[round(y)][round(x)] == BLACK for x, y in corners)


def test_polygon_with_fewer_entries():
    polygon = parse((DATA / "fine/POLYCLOS.POL").read_bytes())
    assert polygon.corners == [(101, 49), (201, 49), (201, 99), (101, 50), (401, 149)]


def test_materials():
    drawing = read("GLASS.MAT")
    assert [item.name for item in drawing.objects] == ["GLASS", "TIMBER LENGTHS"]
    cells = [drawing.objects[place].shapes[1].cells for place in (0, 1)]
    assert [cells[0][1, column].value for column in range(5)] == ["plain", "0", "63 s.ft", "£00.68", "£42.84"]
    assert [cells[1][1, column].value for column in range(5)] == ["pine", "4*2", "25 ft", "£00.44", "£11"]
    assert len(read("fine/MATTWO.MAT").objects[0].shapes[1].heights) == 3


@pytest.mark.parametrize(
    "data",
    [
        b"",
        b"\\documentclass{article}\n\\begin{document}\nHello\n\\end{document}\r\n",
        b"% a comment\r\n" * 2000,
        b"TYPE                     SIZE           AMOUNT      COST         TOTAL\r\n",
        b"1" * 300 + b"\r\n",
        b"\x06100049\r\n",
        bytes(24508),
    ],
)
def test_other_files(data):
    assert not tcady.accepts(data)
    with pytest.raises(FormatError):
        tcady.read(data)


def test_a_sheet_that_ends_early():
    whole = (DATA / "fine/BOX.TEX").read_bytes()
    data = whole[: 6 + 140 * 60 + 9]
    with pytest.raises(FormatError, match="60 of its 175 rows"):
        oldcad.read(data)
    drawing = oldcad.read(data, tolerant=True)
    assert "60 of its 175 rows" in drawing.problem
    assert box(drawing.objects[1])[:3] == (100, 39, 220)
    for length in range(6, 30):
        assert oldcad.read(whole[:length], tolerant=True).problem


def test_a_list_that_ends_early():
    data = (DATA / "GLASS.MAT").read_bytes()
    with pytest.raises(FormatError):
        oldcad.read(data[:-30])
    assert oldcad.read(data[:-30], tolerant=True).objects[0].name == "GLASS"


def test_damage():
    """Nothing but a drawing or a FormatError comes out of files with a few wrong bytes."""
    dice = random.Random(1)
    for name in ("fine/PART17.PEX", "fine/POLY5.POL", "fine/MATTWO.MAT"):
        data = (DATA / name).read_bytes()
        for _ in range(200):
            broken = bytearray(data)
            for _ in range(dice.randint(1, 4)):
                broken[dice.randrange(len(broken))] = dice.randrange(256)
            try:
                tcady.read(bytes(broken[: dice.randint(1, len(broken))] if dice.random() < 0.3 else broken), True)
            except FormatError:
                continue


def test_noise():
    """The most pieces that a sheet can be in."""
    data = SHEET_HEADER + random.Random(2).randbytes(24500) + b"\r\n"
    drawing = oldcad.read(data)
    assert len(drawing.objects) > 1000
    drawing.objects[0].name = "changed"
    assert tcady.write(drawing)[0] == data


def test_edges_do_not_cross_at_a_corner():
    two = {(0, 0), (1, 1)}
    assert sorted(map(sorted, outlines(two))) == [
        [(0, 0), (0, 1), (1, 0), (1, 1)],
        [(1, 1), (1, 2), (2, 1), (2, 2)],
    ]
    ring = {(x, y) for x in range(3) for y in range(3)} - {(1, 1)}
    assert [len(edge) for edge in outlines(ring)] == [4, 4]
    assert [found for _, found in pieces(dict.fromkeys(two, BLACK))] == [two]
    assert len(list(pieces({(0, 0): 1, (1, 0): 3}))) == 2


def test_kinds():
    kinds = {".TEX": Picture, ".PEX": Picture, ".POL": Polygon, ".MAT": Materials}
    for path in FILES:
        assert type(parse(path.read_bytes())) is kinds[path.suffix]
