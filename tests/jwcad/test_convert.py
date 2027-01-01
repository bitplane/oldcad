"""Jw_cad's files as general drawings. The numbers were typed into the program, or are in its own exports."""

import itertools
import math
import random
import struct
import tracemalloc
from collections import Counter
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import jwcad
from oldcad.formats.jwcad import document as raw
from oldcad.formats.jwcad import tables
from oldcad.formats.jwcad.document import Document
from oldcad.model.shapes import Arc, Ellipse, Line, Marker, Text
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data"
OURS = DATA / "jw-cad"
FILES = sorted(path for path in OURS.rglob("*") if path.suffix.lower() in oldcad.FORMATS["jwcad"].extensions)
EXPORTS = sorted(path for path in OURS.rglob("*") if path.suffix.lower() == ".dxf")
near = pytest.approx


def sample(name):
    path = OURS / name
    return oldcad.read(path if path.suffix else path.with_suffix(".jwc"))


def shapes(name, kind):
    return [shape for item in sample(name).objects for shape in item.shapes if isinstance(shape, kind)]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_every_file(path):
    data = path.read_bytes()
    drawing = oldcad.read(path)
    assert drawing.source.to_bytes() == data
    assert not drawing.problem
    assert not drawing.source.rest
    assert jwcad.write(drawing) == (data, [])


def flat(drawing, size):
    """Where the ends of all the lines are, and the centres and radii of the round arcs, in millimetres on the paper."""
    lines, arcs, texts, points = [], [], [], []
    for item in drawing.objects:
        zoom = size(item)
        for shape in item.shapes:
            if isinstance(shape, Line):
                points_ = [tuple(value * zoom for value in point[:2]) for point in shape.points]
                lines += itertools.pairwise(points_ + points_[:1] if shape.closed else points_)
            elif isinstance(shape, Arc):
                arcs.append((*(value * zoom for value in shape.centre[:2]), shape.radius * zoom))
            elif isinstance(shape, Text):
                texts.append((tuple(value * zoom for value in shape.position[:2]), shape))
            elif isinstance(shape, Marker):
                points += [tuple(value * zoom for value in point[:2]) for point in shape.points]
    return lines, arcs, texts, points


def matched(ours, theirs, reach=0.01):
    """That there's one of the others for each of ours."""
    left = [sum(item, ()) if isinstance(item[0], tuple) else item for item in theirs]
    ours = [sum(item, ()) if isinstance(item[0], tuple) else item for item in ours]
    assert len(ours) == len(left)
    for item in ours:
        best = min(left, key=lambda other: math.dist(item, other))
        assert math.dist(item, best) < reach
        left.remove(best)


@pytest.mark.parametrize("path", EXPORTS, ids=lambda path: path.stem)
def test_against_the_export(path):
    """It has sizes by the scale of the first group, whatever group something's in."""
    drawing = oldcad.read(next(p for p in FILES if p.stem == path.stem and p.suffix.lower() == ".jwc"))
    exported = oldcad.read(path)
    first = drawing.source.scales[0]
    ours = flat(drawing, lambda item: 1 / drawing.views[item.view].scale)
    theirs = flat(exported, lambda item: 1 / first)
    ellipses = sum(isinstance(shape, Ellipse) for item in drawing.objects for shape in item.shapes)
    if not ellipses:
        matched(ours[0], theirs[0])
    matched(ours[1], theirs[1])
    helpers = sum(item.word == "helper point" for item in drawing.objects)
    shown = ours[3][: len(ours[3]) - helpers]
    assert all(min(math.dist(point, other) for other in theirs[3]) < 0.01 for point in shown)
    for (x, y), text in theirs[2]:
        if "^" in text.text or not text.text.strip() or not text.text.isascii():
            continue  # as the export doesn't say that its letters are Japanese
        # A letter stands a little above the bottom of its place, and the export has the bottom.
        found = [mine for place, mine in ours[2] if math.dist(place, (x, y)) < 0.2 * mine.height * first + 1]
        assert any(mine.text.replace("\n", "") == text.text.strip() for mine in found)


def test_lines():
    lines = shapes("lines", Line)
    for style in range(1, 10):
        (line,) = (line for line in lines if line.points[0] == near((20, 20 + 20 * style), abs=1e-3))
        assert line.points[1] == near((200, 20 + 20 * style), abs=1e-3)
        assert line.pen.dots == tables.STYLES[style]
    pens = [line.pen.colour.rgb for line in lines if line.points[0][0] == near(220, abs=1e-3)]
    assert pens[:6] == [(0, 255, 255), (255, 255, 255), (0, 255, 0), (255, 255, 0), (255, 0, 255), (0, 0, 255)]


def test_arcs():
    arcs, ellipses = shapes("arcs", Arc), shapes("arcs", Ellipse)
    quarter = next(arc for arc in arcs if arc.centre == near((50, 150), abs=1e-3))
    assert (quarter.radius, quarter.start, quarter.end) == near((30, 0, math.pi / 2), abs=1e-3)
    half, wide, turned = sorted(ellipses, key=lambda shape: shape.centre)
    assert (*wide.centre, *wide.radii) == near((200, 50, 40, 20), abs=1e-2)
    assert (*turned.centre, *turned.radii, math.degrees(turned.angle)) == near((300, 50, 30, 10, 30), abs=1e-2)
    assert (half.end - half.start, *half.radii) == near((math.pi, 30, 20), abs=1e-2)


def test_a_curve_is_one_line():
    curves = [item for item in sample("curves").objects if item.word == "curve"]
    sine = next(points for curve in curves if (points := curve.shapes[0].points)[0] == near((20, 60), abs=1e-2))
    assert (*sine[0], *sine[-1]) == near((20, 60, 200, 60), abs=1e-2)
    assert max(y for _, y in sine) == near(80, abs=0.1)


def test_texts():
    drawing = sample("text")
    texts = {text.text: text for text in shapes("text", Text)}
    assert {"小屋", "平面図 A", "ﾄﾞｱ 2.0m", "小\n屋", "$f", "Shed"} <= texts.keys()
    for size, height in enumerate((2, 2.5, 3, 4, 5, 6, 7, 8, 9, 10), 1):
        text = texts[f"Size {size}"]
        assert text.position[0] == near(150, abs=0.01)
        assert text.height == near(height * tables.CAPITAL)
    assert math.degrees(texts["Slope"].angle) == near(30, abs=1e-3)
    assert math.degrees(texts["Upward"].angle) == near(90, abs=1e-3)
    raised, lowered = (item.shapes for item in drawing.objects if len(item.shapes) == 2)
    assert [shape.text for shape in raised] == ["Area 12 m", "2"]
    assert raised[1].height == near(raised[0].height / 2)
    assert lowered[1].position[1] < raised[1].position[1]


def test_groups_have_their_own_scales():
    drawing = sample("scales")
    sizes = {}
    for item in drawing.objects:
        xs = [x for x, _ in item.shapes[0].points]
        sizes[item.layer] = max(sizes.get(item.layer, 0), max(xs) - min(xs))
    assert list(sizes.values()) == near([4000, 4000, 400, 40, 100], rel=1e-5)
    assert sorted(view.scale for view in drawing.views.values()) == [1, 2.5, 10, 100]
    assert drawing.layers[3].name == "Walls"
    assert drawing.layer_lists["Details"] == list(range(16, 32))


def test_hidden_layers():
    drawing = sample("shedplan")
    hidden = {number for number, layer in drawing.layers.items() if not layer.visible}
    assert hidden == {2, 3, 4, 6, 8}
    assert drawing.front.size == (297, 210)


def test_marks():
    kinds = Counter(item.word for item in sample("marks").objects)
    assert {kind: kinds[kind] for kind in ("hatch", "figure", "dimension", "door or window")} == {
        "hatch": 3,
        "figure": 4,
        "dimension": 4,
        "door or window": 4,
    }


def test_a_figure():
    drawing = sample("part1.jwk")
    points = [
        point for item in drawing.objects for shape in item.shapes if isinstance(shape, Line) for point in shape.points
    ]
    # Its base point was the corner of a box of 50 by 30 on paper at 1:100.
    assert {(round(x), round(y)) for x, y in points} == {(0, 0), (5000, 0), (5000, 3000), (0, 3000)}
    assert not drawing.front
    assert next(iter(drawing.layers.values())).scale == 100


def patched(name, changes):
    """A file with other settings in its first line."""
    data = bytearray((OURS / name).read_bytes())
    parts = raw.settings_in(data, 0)
    for place, value in changes.items():
        parts[place] = str(value).encode()
    line = (b",".join(parts) + b"\0").ljust(raw.SETTING - 1)
    data[raw.SETTINGS : raw.SETTINGS + raw.SETTING - 1] = line
    return bytes(data)


def test_a_sheet_that_nobody_knows():
    drawing = jwcad.read(patched("lines.jwc", {11: 15}))
    assert drawing.front.name == "A3"
    assert "sheet" in drawing.notes[0].text


def test_what_our_drawings_do_not_have():
    """Pens and line types that aren't known, and more after the end, as from a later version."""
    document = Document.parse((OURS / "lines.jwc").read_bytes())
    document.lines[0].pen, document.lines[1].style = 14, 77
    document.rest = b"more"
    data = document.to_bytes()
    drawing = jwcad.read(data)
    assert len(drawing.objects) == 16
    assert drawing.objects[1].shapes[0].pen.name == "number 77"
    raster.draw(drawing, (100, 100))
    assert jwcad.write(drawing)[0] == data


def test_damage():
    chance = random.Random(1)
    for name in ("plan.jwc", "text.jwc", "scales.jwc", "part1.jwk", "marks.jwc"):
        data = (OURS / name).read_bytes()
        for turn in range(150):
            broken = bytearray(data)
            for _ in range(chance.choice((1, 4, 30))):
                broken[chance.randrange(len(data))] = chance.randrange(256)
            if turn % 3 == 0:
                del broken[chance.randrange(len(data)) :]
            broken = bytes(broken)
            for tolerant in (False, True):
                try:
                    drawing = jwcad.read(broken, tolerant)
                except oldcad.FormatError:
                    continue
                sum(1 for _ in drawing.walk())
                jwcad.write(drawing)
                if turn % 10 == 0:
                    raster.draw(drawing, (100, 100))


def test_a_file_that_is_cut_short():
    data = (OURS / "plan.jwc").read_bytes()
    with pytest.raises(oldcad.FormatError, match="cut short"):
        jwcad.read(data[:3000])
    drawing = jwcad.read(data[:3000], tolerant=True)
    assert len(drawing.objects) > 10
    assert "cut short" in drawing.problem


def test_counts_that_the_file_does_not_have():
    tracemalloc.start()
    with pytest.raises(oldcad.FormatError):
        jwcad.read(patched("lines.jwc", {0: 65000, 1: 65000}))
    assert tracemalloc.get_traced_memory()[1] < 5e6
    tracemalloc.stop()


def test_files_of_other_programs():
    for path in DATA.rglob("*"):
        if path.is_file() and path.suffix != ".png" and OURS not in path.parents:
            with path.open("rb") as file:
                assert not jwcad.accepts(file.read(1000)), path
    assert not jwcad.accepts(raw.DRAWING + bytes(2000))


def test_no_other_reader_takes_them():
    for path in FILES:
        data = path.read_bytes()
        assert [module for module in oldcad.FORMATS.values() if module.accepts(data)] == [oldcad.FORMATS["jwcad"]], path


def test_scales_that_cannot_be_right():
    data = bytearray((OURS / "scales.jwc").read_bytes())
    struct.pack_into("<f", data, raw.SCALES, 0)
    with pytest.raises(oldcad.FormatError):
        jwcad.read(bytes(data))
    assert jwcad.read(bytes(data), tolerant=True).problem
