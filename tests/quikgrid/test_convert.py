"""Surfaces against the numbers that were typed for them, and the program's own DXF, VRML and points of the same ones."""

import itertools
import math
import random
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import quikgrid
from oldcad.formats.quikgrid import contours
from oldcad.formats.quikgrid.convert import cells
from oldcad.formats.quikgrid.document import Document
from oldcad.model.shapes import Lines, Text
from oldcad.model.solids import Mesh
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data" / "quikgrid"
FINE = DATA / "fine"
GRIDS = sorted(path for path in DATA.rglob("*") if path.suffix.lower() in (".qg", ".grd"))
NATIVE = [path for path in GRIDS if path.suffix.lower() == ".qg"]
POINTS = sorted(path for path in DATA.rglob("*") if path.suffix.lower() == ".xyz")
near = pytest.approx


def name_of(path):
    return "/".join(path.relative_to(DATA).parts)


def read(name):
    return quikgrid.read((FINE / name).read_bytes())


def heights(name):
    return read(name).source.columns


def dxf(path):
    """The program's own lines, by layer, as pairs of points. The ones with no length are left out."""
    drawing = oldcad.read(path)
    found = {}
    for seen in drawing.walk():
        points = [(*point, 0)[:3] for point in getattr(seen.shape, "points", ())]
        layer = drawing.layers[seen.layer].name
        for one, other in itertools.pairwise(points):
            if math.dist(one, other) > 1e-4 * max(1, *map(abs, one)):
                found.setdefault(layer, []).append((one, other))
    return found


def length(pairs):
    return sum(math.dist(one, other) for one, other in pairs)


@pytest.mark.parametrize("path", GRIDS, ids=name_of)
def test_every_grid_is_known(path):
    data = path.read_bytes()
    assert oldcad.identify(data) == [oldcad.FORMATS["quikgrid"]]
    drawing = oldcad.read(path)
    assert not drawing.problem
    whole = path.stem not in ("cutoff", "hole-checker")
    assert sum(isinstance(shape, Mesh) for item in drawing.objects for shape in item.shapes) == whole


@pytest.mark.parametrize("path", [path for path in POINTS if "latlon" not in path.stem], ids=name_of)
def test_points_open_but_are_not_claimed(path):
    data = path.read_bytes()
    assert oldcad.identify(data) == []
    drawing = quikgrid.read(data)
    lines = [line.split(maxsplit=3) for line in data.decode().splitlines() if line.strip()]
    assert [item.shapes[0].points[0] for item in drawing.objects] == [tuple(map(float, row[:3])) for row in lines]
    assert [item.name for item in drawing.objects] == [row[3].strip() if len(row) > 3 else "" for row in lines]


def test_latitudes_need_all_their_digits():
    with pytest.raises(FormatError, match="digits"):
        read("latlon-west.xyz")
    drawing = quikgrid.read(b"N4506.00 W07330.00 5 peg\r\nS3430.00 E15100.00 6\r\n")
    assert [item.shapes[0].points[0] for item in drawing.objects] == [near((-73.5, 45.1, 5)), near((151, -34.5, 6))]


def test_typed_heights():
    base = read("base.qg").source
    assert (base.across, base.up) == ([0, 10, 20, 30, 40], [0, 10, 20, 30])
    typed = [[10 * column + row for row in range(4)] for column in range(5)]
    assert base.columns == typed
    for name, change in (("z-negative", -25), ("z-all-negative", -100)):
        assert heights(f"{name}.qg") == [[height + change for height in column] for column in typed]
    assert heights("z-decimals.qg")[4][3] == near(1234.56789, abs=0.01)
    assert heights("z-decimals.qg")[0][0] == 0.125
    assert heights("z-flat.qg") == [[7] * 4] * 5
    assert heights("hole-one.qg")[2] == [20, None, 22, 23]
    assert read("axes-uneven.qg").source.across == [0, 1, 3, 7, 15]


@pytest.mark.parametrize("path", sorted(FINE.glob("*.grd")), ids=lambda path: path.stem)
def test_both_kinds_of_grid_agree(path):
    one, other = (Document.parse(file.read_bytes()) for file in (path, path.with_suffix(".qg")))
    for ours, theirs in zip(itertools.chain(*one.columns), itertools.chain(*other.columns), strict=True):
        assert ours == theirs or ours == near(theirs, rel=1e-4, abs=1e-3 * (path.stem != "z-tiny"))
    if path.stem != "axes-uneven":  # which a `.grd` can't say
        assert (one.across, one.up) == (near(other.across), near(other.up))


def test_another_number_for_a_gap():
    assert b"-99999" not in (FINE / "xyz-tab-null.grd").read_bytes()
    assert heights("xyz-tab-null.grd")[2][1] is None


@pytest.mark.parametrize("path", sorted(FINE.glob("*.xyz")), ids=lambda path: path.stem)
def test_grids_agree_with_the_points_that_the_program_made_of_them(path):
    grid = path.with_suffix(".qg")
    if "latlon" in path.stem or not grid.exists():
        pytest.skip("It isn't the points of a grid")
    rows = [tuple(map(float, line.split()[:3])) for line in path.read_text().splitlines() if line.strip()]
    drawing = quikgrid.read(grid.read_bytes())
    ours = sorted(point for item in drawing.objects for shape in item.shapes for point in shape.points)
    left_out = -1 if path.stem == "xyz-tab-null" else -99999
    assert ours == [near(row, rel=1e-4, abs=1e-5) for row in sorted(rows) if row[2] != left_out]


@pytest.mark.parametrize("path", sorted(FINE.glob("*.3df")), ids=lambda path: path.stem)
def test_cells_are_where_the_program_has_faces(path):
    """It cuts each cell in two from its bottom left. Half a cell is there too, though not on its screen."""
    if path.stem == "z-flat":
        pytest.skip("The program stopped in the middle of it")
    document = read(f"{path.stem}.qg").source
    halves = 0
    for left, right in itertools.pairwise(document.columns):
        for row in range(len(left) - 1):
            cut = left[row], right[row + 1]
            halves += sum(None not in (*cut, corner) for corner in (left[row + 1], right[row]))
    assert path.read_text().count("3DFACE") == halves


def test_grid_lines():
    surface = read("view-gridlines.qg").objects[0].shapes[0]
    theirs = dxf(FINE / "view-gridlines.dxf")["GRID"]
    assert len(theirs) == len(surface.edges) == 31
    assert {frozenset(edge) for edge in theirs} == {frozenset(edge) for edge in surface.edges}


CONTOURS = [
    path
    for path in [*FINE.glob("*.dxf"), DATA / "clay-pit" / "levels.dxf"]
    if path.stem not in ("dxf-polyline", "everything")  # which have gaps where the labels are
]


@pytest.mark.parametrize("path", sorted(CONTOURS), ids=lambda path: path.stem)
def test_contours_match_the_dxf(path):
    """It has its own choice of heights, and we draw ours at the same ones."""
    grid = DATA / "clay-pit" / "pit.qg" if path.stem == "levels" else path.with_suffix(".qg")
    document = Document.parse(grid.read_bytes())
    found = cells(document)
    for layer, theirs in dxf(path).items():
        if not layer.startswith("CONTOUR"):
            continue
        level = theirs[0][0][2]
        lines = contours.trace(document, found, level)
        ours = [pair for line in lines for pair in itertools.pairwise(line)]
        size = document.across[-1] - document.across[0]
        for one in theirs:
            middle = [(a + b) / 2 for a, b in zip(*one, strict=True)]
            assert min(_away(middle, *pair) for pair in ours) < 2e-3 * size, layer
        assert length(theirs) <= length(ours) * 1.001


def _away(point, one, other):
    """How far a point is from a line between two others, from above."""
    (px, py), (ax, ay), (bx, by) = point[:2], one[:2], other[:2]
    size = (bx - ax) ** 2 + (by - ay) ** 2
    part = max(0, min(1, ((px - ax) * (bx - ax) + (py - ay) * (by - ay)) / size)) if size else 0
    return math.hypot(px - ax - part * (bx - ax), py - ay - part * (by - ay))


@pytest.mark.parametrize(
    ("name", "every", "bold"),
    # These are counted on the program's screen, after it opened the grid.
    [
        ("fine/base", 4, [20, 40]),
        ("fine/z-large", 4e5, [2e6, 4e6]),
        ("fine/z-tiny", 4e-5, [2e-4, 4e-4]),
        ("fine/z-all-negative", 4, [-80, -60]),
        ("fine/z-negative", 4, [0]),
        ("fine/z-decimals", 120, [600, 1200]),
        ("fine/z-one-changed", 8, [40, 80]),
        ("fine/min-4x4", 2, [10, 20, 30]),
        ("fine/many-nodes", 10, [50, 100, 150]),
        ("fine/z-flat", 0, []),
        ("5.4/rise", 1, [5]),
        ("clay-pit/pit", 2, [100, 110, 120, 130]),
    ],
)
def test_it_opens_with_the_same_contours(name, every, bold):
    columns = Document.parse((DATA / f"{name}.qg").read_bytes()).columns
    found = [height for column in columns for height in column if height is not None]
    assert contours.step(min(found), max(found)) == near(every)
    assert [level for level, thick in contours.levels(min(found), max(found)) if thick] == near(bold)


@pytest.mark.parametrize(
    ("steps", "every"),
    # What 5.4 exported as a DXF, for sloping grids with these differences from the lowest to the highest.
    [
        ((10,), 0.8),
        ((11, 12, 12.2), 1),
        ((13, 14), 1.2),
        ((15, 16), 1.4),
        ((17, 18), 1.6),
        ((19, 20, 20.5, 21), 1.8),
        ((21.5, 22, 25, 30, 32.5), 2),
        ((33.5, 40, 55), 4),
        ((56, 70, 77.5), 6),
        ((78, 99, 100), 8),
        ((105, 110, 121), 10),
    ],
)
def test_how_far_apart_contours_are(steps, every):
    for size in steps:
        assert contours.step(0, size) == near(every)
        assert contours.step(-size * 1000, 0) == near(every * 1000)


def written(name):
    found = {}
    for item in read(name).objects:
        for shape in item.drawn or ():
            if isinstance(shape, Text):
                found.setdefault(shape.text, []).append(shape)
    return found


@pytest.mark.parametrize(
    ("name", "numbers"),
    # These are counted on the program's screen too.
    [
        ("many-nodes", {"50": 5, "100": 13, "150": 6}),
        ("z-one-changed", {"40": 7, "80": 1}),
        ("hole-one", {"20": 1, "40": 3}),
        ("z-large", {"2e+06": 3, "4e+06": 3}),
        ("z-decimals", {"600": 1}),
        ("z-negative", {"0": 3}),
        ("z-flat", {}),
    ],
)
def test_numbers_on_contours(name, numbers):
    assert {words: len(places) for words, places in written(f"{name}.qg").items()} == numbers


def test_numbers_are_in_gaps_in_the_line():
    (contour,) = [item for item in read("base.qg").objects if item.name == "20"]
    lines, *numbers = contour.drawn
    middles = [(shape.position[0], shape.position[1] + shape.height / 2) for shape in numbers]
    # Each is where the line crosses from one triangle to the next.
    assert middles == [near(place) for place in [(210 / 11, 100 / 11), (200 / 11, 200 / 11), (190 / 11, 300 / 11)]]
    assert len(lines.lines) == 4
    for x, y in middles:
        assert min(math.dist((x, y), point[:2]) for line in lines.lines for point in line) > numbers[0].height / 2


def test_contours_are_marked_as_ours():
    surface, *lines = read("base.qg").objects
    assert not surface.worked_out
    assert all(item.worked_out and isinstance(item.drawn[0], Lines) for item in lines)
    assert [item.name for item in lines if item.drawn[0].pen.weight > 1] == ["20", "40"]


def test_no_whole_cell():
    drawing = read("hole-checker.qg")
    assert len(drawing.objects[0].shapes[0].points) == 10
    assert "Some heights aren't drawn" in drawing.notes[0].text
    raster.draw(drawing, (100, 100))


@pytest.mark.parametrize("path", [FINE / "base.qg", FINE / "hole-one.grd", DATA / "3.1" / "RISE31.QG"], ids=name_of)
def test_damaged_files(path):
    data = path.read_bytes()
    dice = random.Random(1)
    for _ in range(300):
        broken = bytearray(data[: dice.randrange(len(data))] if dice.random() < 0.5 else data)
        for _ in range(dice.randrange(4)):
            if broken:
                broken[dice.randrange(len(broken))] = dice.choice(b"0123456789 .-eN\n\xff")
        quikgrid.accepts(broken)
        for tolerant in (False, True):
            try:
                quikgrid.read(bytes(broken), tolerant)
            except FormatError:
                pass


def test_cut_short():
    data = (FINE / "base.qg").read_bytes()
    with pytest.raises(FormatError, match="cut short"):
        oldcad.read(data[:-20])
    drawing = oldcad.read(data[:-20], tolerant=True)
    assert "cut short" in drawing.problem
    assert drawing.source.columns[1] == [10, 11, 12, 13]
    assert drawing.source.columns[4][3] is None


@pytest.mark.parametrize(
    "data",
    [b"", b"5 4\r\n", b"999999 999999 0\r\n1 2 3\r\n", b"DSAA\r\n999999 999999\r\n0 1\r\n0 1\r\n0 1\r\n",
     b"2 2 0\r\n5 1\r\n0 1\r\n0 0 0 0\r\n", b"2 2 0\r\n0 1\r\n0 1\r\n0 0 0 0 0\r\n", b"10 20 -2\r\n30 20 0\r\n10 35 3\r\n"],
)  # fmt: skip
def test_other_things(data):
    assert not quikgrid.accepts(data)
