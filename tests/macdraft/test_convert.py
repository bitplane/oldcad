"""Drawings from MacDraft, against what was typed or drawn in the program. The READMEs next to them say what that was."""

import itertools
import math
import random
import struct
import tracemalloc
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import macdraft
from oldcad.formats.macdraft import tables
from oldcad.formats.macdraft.document import DEEPEST, GROUP, START, Document
from oldcad.model.shapes import Arc, Area, Bezier, Dimension, Ellipse, Outline, Text
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data"
OURS = DATA / "macdraft-1"
FINE = OURS / "fine"
HIGH = 6016 / 576  # inches, for a sheet of one page
near = pytest.approx


def sample(name):
    return oldcad.read(FINE / f"{name}.mdft")


def only(name):
    [item] = sample(name).objects
    return item


def edge(item):
    [shape] = item.shapes
    [boundary] = shape.boundaries
    return boundary


def box(points, high=HIGH):
    """The left, top, right and bottom, from the top left of the sheet."""
    xs, ys = zip(*points, strict=True)
    return near((min(xs), high - max(ys), max(xs), high - min(ys)), abs=0.002)


@pytest.mark.parametrize("path", sorted(OURS.rglob("*.mdft")), ids=lambda path: path.stem)
def test_every_file(path):
    drawing = oldcad.read(path)
    assert not drawing.notes and not drawing.problem
    assert macdraft.write(drawing) == (path.read_bytes(), [])


def test_a_file_with_both_parts():
    data = (OURS / "plate.bin").read_bytes()
    drawing = oldcad.read(data)
    assert drawing.objects[0].shapes == oldcad.read(OURS / "plate.mdft").objects[0].shapes
    assert macdraft.write(drawing) == (data, [])


def test_boxes():
    assert box(edge(only("rect"))) == (1, 1, 3, 2)
    assert box(edge(only("size-2x2-far")), 2 * HIGH) == (10, 3, 12, 4)
    turned = edge(only("turn-30"))
    assert box([[sum(axis) / 4 for axis in zip(*turned, strict=True)]]) == (4, 2.5, 4, 2.5)
    assert [math.dist(*turned[:2]), math.dist(*turned[1:3])] == near([2, 1])
    assert math.degrees(math.atan2(turned[1][1] - turned[0][1], turned[1][0] - turned[0][0])) == near(-30)
    rounded = edge(only("rrect-c"))
    assert isinstance(rounded, Outline)
    assert rounded.parts[0].radii == (0.3125, 0.3125)


def test_round_things():
    for name in ("circle-d", "circle-r", "circle-r-down"):
        circle = edge(only(name))
        assert (circle.centre, circle.radius) == ((2, near(HIGH - 2)), 1)
    assert edge(only("circle-d-slant")).radius == near(0.7071, abs=0.002)
    oval = edge(only("oval"))
    assert isinstance(oval, Ellipse) and oval.radii == (1, 0.5)
    [area, arc] = only("arc-half").shapes
    assert isinstance(area, Area) and isinstance(arc, Arc)
    assert (arc.centre, arc.radius) == ((2.5, near(HIGH - 2.5)), 1)
    assert abs(arc.end - arc.start) == near(math.pi)


def test_smoothed_lines_touch_the_middles_of_the_sides():
    curve = edge(only("smooth-closed"))
    assert isinstance(curve, Bezier)
    [corners] = [item.source.points for item in sample("smooth-closed").objects]
    middles = {((a[1] + b[1]) / 1024 + 1, HIGH - (a[0] + b[0]) / 1024 - 1) for a, b in itertools.pairwise(corners)}
    assert sorted(curve.points[1:][2::3]) == [near(point) for point in sorted(middles)]


def test_texts():
    [text] = only("text-lines-double").shapes
    assert (text.text, text.align, text.line_spacing * text.height * 72) == ("one\ntwo\nthree", "left", near(32))
    assert [only(name).shapes[0].align for name in ("text-lines-center", "text-lines-right")] == ["centre", "right"]
    shown = [only(f"text-{name}").shapes[0].text for name in ("upper", "lower", "title")]
    assert shown == ["SAMPLE TEXT", "sample text", "Sample Text"]
    assert only("text-accents").shapes[0].text.startswith("éüñ")
    assert only("text-bold-italic").shapes[0].font == "Geneva 12 italic"
    assert only("text-bold-italic").shapes[0].bold and not only("text-underline").shapes[0].bold
    assert only("text-bold-italic").shapes[0].slant and only("text-underline").shapes[0].underlined
    # One stays its size on paper.
    assert only("text-unscaled").shapes[0].on_paper and not only("text-scaled").shapes[0].on_paper


def test_lines():
    line = only("line-arrow-end").shapes[0]
    assert (line.points, line.ends) == ([(1, near(HIGH - 1)), (3, near(HIGH - 2))], ("", "arrow"))
    assert only("line-dash").shapes[0].pen.dashes == near((4 * 25.4 / 72,) * 2)
    widths = [only(f"rect-w{number}").shapes[0].pen.width * 72 / 25.4 for number in range(2, 9)]
    assert widths == near([2, 3, 4, 6, 8, 12, 16])


def test_where_a_wide_line_is():
    """Inside the box, in the middle of its edge, or outside."""
    for name, more in (("rect-w6-inside", 0), ("rect-w6", 4 / 72), ("rect-w6-outside", 8 / 72)):
        ring = only(name).drawn[-1]
        assert box(ring.boundaries[0]) == (1 - more, 1 - more, 3 + more, 2 + more)
        assert box(ring.boundaries[1]) == (1 + 8 / 72 - more, 1 + 8 / 72 - more, 3 - 8 / 72 + more, 2 - 8 / 72 + more)


def test_fills():
    drawing = sample("fills-all")
    dots = [item.shapes[0].fill.dots if item.shapes[0].fill else None for item in drawing.objects if item.shapes]
    assert len(dots) == 64 and len(set(dots)) == 62  # none, two whites, and black
    assert only("rect-fill-gray").shapes[0].fill.dots == tuple(bytes.fromhex("8822882288228822"))
    # One that the user changed.
    assert only("pattern-edited").shapes[0].fill.dots == tuple(bytes.fromhex("e170381c0e078341"))
    assert only("rect-fill-none").shapes[0].pen and not isinstance(only("rect-fill-none").shapes[0], Area)


@pytest.mark.parametrize(
    ("name", "text"),
    [
        ("dim-level", '2"'),
        ("dim-slant", '3  155/256"'),
        ("dim-odd", '2  5/16"'),
        ("units-decimal-inches", '112"'),
        ("units-decimal-feet", "9.500'"),
        ("units-fraction-inches", '112"'),
        ("units-decimal-feet-inches", "9' 4\""),
        ("units-cm", "120cm"),
        ("units-m", "1.2m"),
    ],
)
def test_dimensions(name, text):
    shape = only(name).shapes[0]
    assert isinstance(shape, Dimension)
    assert shape.text == text


def test_scales():
    """The same box on paper, which is 2 inches across."""
    for name, unit, ratio, wide in (
        ("scale-1-4in", "in", 48, 96),
        ("scale-1in", "in", 12, 24),
        ("scale-2x", "in", 0.5, 1),
        ("scale-20ft", "in", 240, 480),
        ("decimal-ft-10ft", "ft", 120, 20),
        ("metric-1to50", "mm", 50, None),
    ):
        drawing = sample(name)
        assert (drawing.unit, drawing.layers[1].scale) == (unit, ratio)
        xs = [x for x, _ in edge(drawing.objects[0])]
        assert max(xs) - min(xs) == near(wide or 50 * 2 * 25.4, rel=0.03 if not wide else 1e-6)


def test_groups():
    [group] = sample("group-nested").objects
    assert [child.word for child in group.children] == ["group", "rectangle"]
    assert [box(edge(child)) for child in group.children[0].children] == [(1, 1, 2, 2), (3, 1, 4, 2)]
    # A group that was moved keeps the places in it, and has its own.
    [group] = sample("group-moved").objects
    assert [box(edge(child)) for child in group.children] == [(2, 3, 3, 4), (4, 3, 5, 4)]


def test_text_only_turns_by_quarters():
    """The rest of a group can be at any angle."""
    [group] = sample("text-turned-group").objects
    text = next(shape for child in group.children for shape in child.shapes if isinstance(shape, Text))
    assert math.degrees(text.angle) == near(-90)


# Damage


def test_damage():
    chance = random.Random(1)
    paths = [FINE / f"{name}.mdft" for name in ("everything", "group-nested", "dim-slant", "pattern-edited")]
    for path in [*paths, OURS / "parade-wagon.bin"]:
        data = path.read_bytes()
        for turn in range(120):
            broken = bytearray(data)
            for _ in range(chance.choice((1, 4, 30))):
                broken[chance.randrange(14, len(data))] = chance.randrange(256)
            if turn % 3 == 0:
                del broken[chance.randrange(len(data)) :]
            broken = bytes(broken)
            for tolerant in (False, True):
                try:
                    drawing = macdraft.read(broken, tolerant)
                except oldcad.FormatError:
                    continue
                if turn % 6 == 0:
                    raster.draw(drawing, (60, 60))
                try:
                    macdraft.write(replace(drawing, source=None))
                except oldcad.FormatError:
                    pass


def test_a_file_that_is_cut_short():
    data = (OURS / "parade-wagon.mdft").read_bytes()
    with pytest.raises(oldcad.FormatError, match="cut short"):
        macdraft.read(data[:1500])
    drawing = macdraft.read(data[:1500], tolerant=True)
    assert len(drawing.objects) > 5 and "cut short" in drawing.problem


def test_a_line_that_says_it_is_long():
    """A count of points that the file doesn't have, which mustn't take any memory."""
    data = bytearray((FINE / "line.mdft").read_bytes())
    struct.pack_into(">H", data, START + 2 + 40, 65535)
    tracemalloc.start()
    with pytest.raises(oldcad.FormatError):
        macdraft.read(bytes(data))
    assert tracemalloc.get_traced_memory()[1] < 5e6
    tracemalloc.stop()


def test_endless_groups():
    group = Document.parse((FINE / "group-2.mdft").read_bytes()).records[0].data
    assert group[8] & 0x7C == GROUP
    data = (FINE / "group-2.mdft").read_bytes()[:START] + (struct.pack(">H", len(group)) + group) * (DEEPEST + 5)
    with pytest.raises(oldcad.FormatError, match="too many groups"):
        macdraft.read(data)
    assert macdraft.read(data, tolerant=True).problem


def test_files_of_other_programs():
    for path in DATA.rglob("*"):
        if path.is_file() and path.suffix != ".png" and OURS not in path.parents:
            with path.open("rb") as file:
                assert not macdraft.accepts(file.read()), path
    for path in OURS.glob("*.pict"):
        assert not macdraft.accepts(path.read_bytes())
    assert not macdraft.accepts(bytes(START))
    assert not macdraft.accepts(bytes.fromhex("0002f3a00ca0000006400000") + bytes(2))  # a whole file, of 14 bytes


def test_every_scale():
    """The program keeps how many steps there are to some length on paper, for its rulers."""
    found = set()
    for path in FINE.glob("*.mdft"):
        settings = Document.parse(path.read_bytes()).settings
        code, length, steps = (struct.unpack_from(">H", settings, place)[0] for place in (0x108, 0x1D2, 0x1D4))
        scale = tables.SCALES[code]
        assert steps == near(length / 576 * scale.ratio / scale.step("in")), path
        found.add(code)
    assert len(found) == 68 == len(tables.SCALES)
