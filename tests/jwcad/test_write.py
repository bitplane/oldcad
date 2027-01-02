"""Drawings that oldcad made or changed, saved for Jw_cad. The limits were found by loading files in the program."""

import math
import tracemalloc
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import jwcad
from oldcad.formats.jwcad import tables
from oldcad.formats.jwcad.document import Document
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Colour, Ellipse, Fill, Line, Marker, Pen, Text
from oldcad.shared.ruling import ruled

DATA = Path(__file__).parents[1] / "data"
OURS = DATA / "jw-cad"
# All but the one from a bigger screen, which counts other dots, and the one where each scale gets another group.
OTHERS = "big-screen", "scales"
DRAWINGS = sorted(path for path in OURS.rglob("*") if path.suffix.lower() == ".jwc" and path.stem not in OTHERS)
PEN = Pen()
near = pytest.approx


def made(*shapes, unit="mm", **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, unit, **more)


def lettering(text, height, long, position=(0, 0), angle=0):
    return Text(position, text, "", height, long / len(text), angle, length=long)


def written(drawing):
    data, notes = jwcad.write(drawing)
    return Document.parse(data), [note.text for note in notes]


def without_source(drawing):
    return replace(drawing, source=None, objects=[replace(item, source=None) for item in drawing.objects])


@pytest.mark.parametrize("path", DRAWINGS, ids=lambda path: path.stem)
def test_a_new_file_has_the_same_items(path):
    """What was read is written from the shapes alone, and compared with what the program saved."""
    drawing = oldcad.read(path)
    before = drawing.source
    after, _ = written(without_source(drawing))
    assert after.sheet == before.sheet
    assert len(after.helpers) == len(before.helpers)
    assert [line.layer for line in after.lines] == [line.layer for line in before.lines]
    for ours, theirs in zip(after.lines, before.lines, strict=True):
        assert (*ours.start, *ours.end) == near((*theirs.start, *theirs.end), abs=1e-3)
        assert (ours.style, ours.pen) == (theirs.style, theirs.pen)
    for ours, theirs in zip(after.arcs, before.arcs, strict=True):
        assert (*ours.centre, ours.radius) == near((*theirs.centre, theirs.radius), abs=1e-3)
        assert (ours.flatness, ours.style, ours.pen) == (theirs.flatness, theirs.style, theirs.pen)
        spans = [(arc.angles[1] - arc.angles[0]) % (360 * 65536) for arc in (ours, theirs)]
        assert spans[0] == near(spans[1], abs=2)
    for ours, theirs in zip(after.points, before.points, strict=True):
        assert (*ours.place, ours.pen) == near((*theirs.place, theirs.pen), abs=1e-3)
    if any(b"^" in text.letters or text.marks[0] & 0x20 for text in before.texts):
        return
    for ours, theirs in zip(after.texts, before.texts, strict=True):
        assert ours.letters.rstrip() == theirs.letters.rstrip()
        assert (*ours.start, *ours.end) == near((*theirs.start, *theirs.end), abs=0.6)
        assert after.pens[ours.size] == before.pens[theirs.size]
        assert after.sizes[ours.size] == before.sizes[theirs.size]


def test_only_what_changed_is_different():
    drawing = oldcad.read(OURS / "plan.jwc")
    before = Document.parse((OURS / "plan.jwc").read_bytes())
    text = next(item for item in drawing.objects if item.word == "text")
    text.shapes[0] = replace(text.shapes[0], text="面積 12㎡ ﾄﾞｱ", length=0)
    drawing.objects.append(model.Object(999, "line", 0, 1, [Line([(1000, 1000), (2000, 1000)], Pen(colour=Colour(5)))]))
    after, notes = written(drawing)
    assert not notes
    assert after.lines[:-1] == before.lines
    assert after.lines[-1].pen == 5
    assert after.lines[-1].start == near((20 * 518 / 420,) * 2)
    assert after.arcs == before.arcs
    assert after.names == before.names
    assert sum(a.letters != b.letters for a, b in zip(after.texts, before.texts, strict=True)) == 1
    assert "面積 12㎡ ﾄﾞｱ" in [text.letters.decode("cp932") for text in after.texts]


def test_a_changed_figure_stays_one():
    drawing = oldcad.read(OURS / "part1.jwk")
    del drawing.objects[0]
    after, notes = written(drawing)
    assert not notes
    assert after.figure
    assert after.counts == (3, 1, 1, 0)
    assert len(jwcad.read(after.to_bytes()).objects) == len(drawing.objects)


def test_japanese_both_ways():
    names = ["小屋", "１階平面図", "ﾄﾞｱ", "面積12㎡", "φ25±0.5°"]
    texts = [lettering(name, 4, 4 * tables.places(name), (10, 20 * place)) for place, name in enumerate(names)]
    drawing = made(*texts, layers={1: model.Layer(1, Colour(2, (0, 0, 0)), "壁と柱の線")})
    after = jwcad.read(jwcad.write(drawing)[0])
    assert [item.shapes[0].text for item in after.objects] == names
    # There are 8 bytes, and no half letters.
    assert [layer.name for layer in after.layers.values() if layer.name] == ["壁と柱の"]


def test_letters_that_it_does_not_have():
    after, notes = written(made(lettering("12 m² Ø5 ☃", 4, 40)))
    assert after.texts[0].letters.decode("cp932").startswith("12 m^u2 φ5 ")
    assert notes


def test_shapes():
    after, _ = written(
        made(
            Line([(0, 0), (10, 0), (10, 10)], PEN, closed=True),
            Arc((50, 50), 10, 0, math.pi / 2, PEN),
            Ellipse((80, 50), (5, 10), 0, 0, math.tau, PEN),
            Marker("point", [(5, 5)]),
            lettering("Hello", 4, 15, (10, 20), 0.5),
        )
    )
    assert (len(after.lines), len(after.arcs), len(after.texts), len(after.points)) == (3, 2, 1, 1)
    arc, ellipse = after.arcs
    assert [angle / 65536 for angle in arc.angles[:2]] == near([0, 90], abs=1e-3)
    assert (ellipse.flatness, ellipse.angles[2] / 65536) == near((5000, 90), abs=1e-3)
    assert after.texts[0].size > 0  # as size 0 can't be seen


def test_a_curve_stays_together():
    points = [(place, 20 * math.sin(place / 20)) for place in range(100)]
    after = jwcad.read(jwcad.write(made(Line(points, PEN)))[0])
    (item,) = after.objects
    assert item.word == "curve"
    assert len(item.shapes[0].points) == 100


def test_more_sizes_of_letters_than_it_has():
    texts = [lettering("Text", size, 4 * size, (0, 20 * size)) for size in range(2, 16)]
    after, notes = written(made(*texts))
    assert any("10 sizes" in note for note in notes)
    assert len({text.size for text in after.texts}) == 10


def test_scales():
    """It has whole ones from 5 up, and halves below that."""
    sheet = model.Sheet("", (420, 297), "mm")
    line = Line([(0, 0), (100, 0)], PEN)
    for scale, kept in ((100, 100), (12.5, 13), (2.5, 2.5), (1.234, 1), (0.5, 0.5), (90000, 30000)):
        drawing = made(line, sheets=[sheet], views={1: model.View(scale=scale, ratio=scale)})
        drawing.objects[0].view = 1
        after, notes = written(drawing)
        assert after.scales[0] == near(kept)
        assert after.fractions == (kept < 5)
        assert bool(notes) == (scale != kept)
        (item,) = jwcad.read(after.to_bytes()).objects
        assert item.shapes[0].points[1] == near((100, 0), rel=1e-4)


def test_several_scales():
    sheet = model.Sheet("", (420, 297), "mm")
    drawing = made(Line([(0, 0), (1000, 0)], PEN), Line([(0, 0), (100, 0)], PEN), sheets=[sheet])
    drawing.views = {1: model.View(scale=10, ratio=10), 2: model.View(scale=1, ratio=1)}
    for view, item in enumerate(drawing.objects, 1):
        item.view = view
    after = jwcad.read(jwcad.write(drawing)[0])
    assert sorted(view.scale for view in after.views.values()) == [1, 10]
    assert sorted(item.shapes[0].points[1][0] for item in after.objects) == near([100, 1000], rel=1e-5)


def test_hidden_layers():
    layers = {number: model.Layer(number, Colour(1, (0, 255, 255)), f"L{number}", number != 3) for number in (1, 2, 3)}
    drawing = made(Line([(0, 0), (100, 0)], PEN), layers=layers)
    drawing.objects[0].layer = 3
    after = jwcad.read(jwcad.write(drawing)[0])
    assert {number: layer.visible for number, layer in after.layers.items() if layer.name} == {
        1: True,
        2: True,
        3: False,
    }
    # What was hidden can be shown again in the file that it came from.
    old = oldcad.read(OURS / "shedplan.jwc")
    old.layers[2] = replace(old.layers[2], visible=True)
    after = jwcad.read(jwcad.write(old)[0])
    assert {number for number, layer in after.layers.items() if not layer.visible} == {3, 4, 6, 8}


def test_more_than_it_can_count():
    lines = [Line([(0, place), (1, place)], PEN) for place in range(66000)]
    with pytest.raises(oldcad.FormatError, match="count"):
        jwcad.write(made(*lines))


def test_far_away_and_big():
    with pytest.raises(oldcad.FormatError):
        jwcad.write(made(Line([(0, 0), (1e35, 0)], PEN)))
    tracemalloc.start()
    hatch = Area([[(0, 0), (1, 0), (1, 1), (0, 1)]], Fill(rules=ruled(((0.5, 1e-9),))), PEN)
    try:
        jwcad.write(made(hatch))
    except oldcad.FormatError:
        pass
    assert tracemalloc.get_traced_memory()[1] < 3e8
    tracemalloc.stop()


@pytest.mark.parametrize(
    "name", ["draftchoice/shed.dch", "varkon/pantry4.DXF", "cadkey/BEARING.DXF", "xcad/curves.xdr"]
)
def test_drawings_of_other_programs(name):
    drawing = oldcad.read(DATA / name)
    data, _ = jwcad.write(drawing)
    after = jwcad.read(data)
    assert after.objects
    assert after.front
    width, height = after.front.size
    dot = width / after.source.dots
    for line in after.source.lines:
        assert -1 < line.start[0] * dot < width + 1
        assert -1 < line.start[1] * dot < height + 1
