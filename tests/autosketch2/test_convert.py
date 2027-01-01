"""AutoSketch 2.0's files as general drawings, against the program's own DXF and the numbers that were typed into it."""

import itertools
import math
import random
import tracemalloc
from collections import Counter
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import autosketch2
from oldcad.formats.autosketch2 import document as raw
from oldcad.formats.autosketch2.document import Document
from oldcad.model.shapes import Arc, Area, BSpline, Line, Marker, Text
from oldcad.shared import curves, raster

DATA = Path(__file__).parents[1] / "data"
OURS = DATA / "autosketch-acorn"
FINE = OURS / "fine"
FILES = sorted(OURS.rglob("*,de9"))
near = pytest.approx


def exported(path):
    """The DXF that the program made of a drawing."""
    return path.parents[1] / "dxf" / f"{path.stem.removesuffix(',de9')},dea"


PAIRS = [path for path in FILES if exported(path).exists()]


def sample(name):
    return oldcad.read(FINE / "skd" / f"{name},de9")


def shapes(name):
    return [shape for item in sample(name).everything() for shape in item.shapes]


def only(name):
    (shape,) = shapes(name)
    return shape


def drawn(drawing):
    """What's drawn, as lists of (layer, colour, numbers) by sort. Polylines come apart into lines either way round."""
    found = {"line": [], "arc": [], "point": [], "text": [], "area": [], "curve": []}
    for step in drawing.walk():
        shape, look = step.shape, (step.layer,)
        assert not step.place or step.place.origin[:2] == (0, 0)
        if isinstance(shape, Marker):
            found["point"] += [(*look, *point[:2]) for point in shape.points if shape.kind == "point"]
            continue
        look += ((shape.fill if isinstance(shape, Area) else shape.pen).colour.number,)
        if isinstance(shape, BSpline):
            found["curve"].append((look, shape))
        elif isinstance(shape, Line):
            points = [*shape.points, shape.points[0]] if shape.closed else shape.points
            found["line"] += [(*look, *min(a, b)[:2], *max(a, b)[:2]) for a, b in itertools.pairwise(points)]
        elif isinstance(shape, Arc):
            turn = shape.end - shape.start
            found["arc"].append(
                (*look, *shape.centre[:2], shape.radius, turn, math.cos(shape.start), math.sin(shape.start))
            )
        elif isinstance(shape, Text):
            found["text"].append(
                (
                    *look,
                    *shape.position[:2],
                    shape.height,
                    math.cos(shape.angle),
                    math.sin(shape.angle),
                    shape.slant,
                    shape.text,
                )
            )
        elif isinstance(shape, Area):
            (edge,) = shape.boundaries
            size = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(edge, [*edge[1:], edge[0]], strict=True)) / 2
            found["area"].append((*look, abs(size)))
    return found


def match(ours, theirs):
    """Whether two lists have the same things, in any order. Theirs only has 6 places after the point."""
    left = list(theirs)
    for thing in ours:
        found = next((other for other in left if thing == near(other, rel=1e-5, abs=2e-5)), None)
        assert found, f"{thing} isn't in {left[:9]}"
        left.remove(found)
    assert not left


def alike(ours, theirs):
    texts = [[(*thing[:2], thing[-1]) for thing in found.pop("text")] for found in (dict(ours), dict(theirs))]
    assert Counter(texts[0]) == Counter(texts[1])
    match(*([thing[:-1] for thing in found["text"]] for found in (ours, theirs)))
    for sort in ("arc", "point"):
        match(ours[sort], theirs[sort])
    # They cut up a fill into triangles.
    sizes = [Counter() for _ in range(2)]
    for size, found in zip(sizes, (ours, theirs), strict=True):
        for *look, area in found["area"]:
            size[tuple(look)] += area
    assert sizes[0] == near(sizes[1], rel=1e-5)


@pytest.mark.parametrize("path", PAIRS, ids=lambda path: path.stem)
def test_the_same_as_its_dxf(path):
    ours, theirs = drawn(oldcad.read(path)), drawn(oldcad.read(exported(path)))
    alike(ours, theirs)
    if not ours["curve"]:
        match(ours["line"], theirs["line"])
        return
    # The DXF has some points on a curve, and doesn't have its frame.
    lines = [tuple(line[2:4]) for line in theirs["line"]] + [tuple(line[4:]) for line in theirs["line"]]
    for look, curve in ours["curve"]:
        points = [point for piece in curves.flatten(curve, 1e-4) for point in [piece[:2]]]
        on = [line for line in lines if min(_far(line, a, b) for a, b in itertools.pairwise(points)) < 1e-3]
        assert len(on) >= 2 * (len(curve.points) - 3) and look[0] in range(1, 11)
        assert path.stem.startswith("mix") or len(on) == len(lines)


def _far(point, start, end):
    """How far a point is from a line."""
    (x, y), (ax, ay), (bx, by) = point, start, end
    size = (bx - ax) ** 2 + (by - ay) ** 2
    along = max(0, min(1, ((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / size)) if size else 0
    return math.dist(point, (ax + along * (bx - ax), ay + along * (by - ay)))


def test_every_sample_has_its_check_values():
    assert len(FILES) > 150
    for path in FILES:
        data = path.read_bytes()
        document = Document.parse(data)
        assert document.to_bytes() == data and not document.problem
        assert not document.records or raw.sealed(document.records[0].data[: -raw.CHECK]) == document.records[0].data


def test_curves():
    assert only("curve4").points == [(1, 1), (3, 4), (5, 1), (7, 4)]
    assert only("curve3").points == [(1, 1), (3, 4), (3, 4), (5, 1)]
    shut = only("curve_shut")
    assert shut.points[:4] == [(2, 2), (6, 2), (6, 6), (2, 6)] and not shut.knots
    frame = [step.shape for step in sample("curve_fram").walk() if isinstance(step.shape, Line)]
    assert sum(len(line.points) - 1 for line in frame) == 3


def test_text():
    text = only("t_base")
    assert (text.text, text.position, text.height, text.length) == ("TEST123", (2, 3), near(0.3), near(1.9))
    assert only("t_ang90").angle == near(math.pi / 2) and only("t_oblneg").slant == near(math.radians(-15))
    assert only("t_wide05").length == near(0.95)
    assert only("t_symbols").text == '45° ±0.1 Ø12 &"@!'
    assert [shape.font for shape in shapes("t_2fonts")] == ["AutoSketch monotxt", "AutoSketch romanc"]


def test_dimensions():
    """What was typed: both ends, and a point on the line."""
    shape = only("d_h")
    assert (shape.kind, shape.text) == ("horizontal", "4.000")
    assert shape.points[:2] == [(2, 2), (6, 2)] and shape.points[2][1] == 4
    assert only("d_v").kind == "vertical"
    assert only("d_al").kind == "aligned"
    assert only("d_h_feet").text == "2'-6 1/8\""
    angle = next(shape for shape in shapes("d_ang45") if hasattr(shape, "kind"))
    assert (angle.kind, angle.text, angle.points[0]) == ("angle", "45.000°", (2, 2))


def test_layers_and_groups():
    drawing = sample("l_2hidden")
    assert [item.layer for item in drawing.objects] == [1, 2]
    assert [drawing.layers[number].visible for number in (1, 2, 3)] == [True, False, True]
    assert len(list(drawing.walk())) == 1
    (group,) = sample("g_nested").objects
    assert sorted(item.word for item in group.children) == ["group", "polygon"]
    assert sample("s_units").unit == "mm"


def test_a_damaged_file():
    data = (FINE / "skd" / "mix,de9").read_bytes()
    whole = len(list(oldcad.read(FINE / "skd" / "mix,de9").walk()))
    with pytest.raises(oldcad.FormatError):
        autosketch2.read(data[:-100])
    part = autosketch2.read(data[:-100], tolerant=True)
    assert 0 < len(list(part.walk())) < whole
    assert autosketch2.accepts(data) and not autosketch2.accepts(b"") and not autosketch2.accepts(data[4:])


def test_any_damage():
    """Whatever is in a file, it's read or it's a FormatError, soon and without a lot of memory."""
    chance = random.Random(2)
    data = (FINE / "skd" / "mix,de9").read_bytes()
    tracemalloc.start()
    for number in range(300):
        broken = bytearray(data)
        for _ in range(chance.choice((1, 4, 30))):
            place = chance.randrange(16, len(broken) - 4)
            broken[place : place + 4] = chance.choice((b"\xff" * 4, bytes(4), chance.randbytes(4), b"\0\0\x80\x7f"))
        try:
            drawing = autosketch2.read(bytes(broken), tolerant=True)
            if number % 10 == 0:
                raster.draw(drawing, (80, 60))
        except oldcad.FormatError:
            pass
    assert tracemalloc.get_traced_memory()[1] < 2e8
    tracemalloc.stop()


def test_deep_groups():
    """Groups in groups, thousands deep, are damage and not a crash."""
    data = (FINE / "skd" / "g_nested,de9").read_bytes()
    document = Document.parse(data)
    group = document.records[0].data
    with pytest.raises(oldcad.FormatError):
        autosketch2.read(document.head + group * 20000)


def test_no_other_programs_file_is_taken():
    others = [path for path in DATA.rglob("*") if path.is_file() and OURS not in path.parents]
    assert len(others) > 100
    for path in others:
        with path.open("rb") as file:
            assert not autosketch2.accepts(file.read(64)), path
