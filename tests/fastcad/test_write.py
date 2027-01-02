"""Files that we write for FastCAD. The program opened ones like these, and what it saved from them was the same."""

import math
import struct
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import fastcad
from oldcad.formats.fastcad import document as raw
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Area, Bezier, BSpline, Colour, Fill, Line, Pen, Text
from oldcad.shared import raster
from tests.dimension_sheet import found, sheet
from tests.hatching import hatched, hatches
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data"
BLACK = Colour(0, (0, 0, 0))
PEN = Pen(colour=BLACK)
# What's only drawn by the program, or is flat in another way.
SKIPPED = {"line3", "path3", "poly3", "fhatch", "fhatch2", "hatchrot", "symhatch", "fpictile"}
WHOLE = sorted(path for path in (DATA / "fastcad-32").glob("*.fcw") if path.stem not in SKIPPED)


def new(*shapes, unit="mm"):
    objects = [drawing.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    layers = {1: drawing.Layer(1, BLACK, "Plan")}
    return drawing.Drawing("test", objects, unit, layers=layers, paper=(255, 255, 255))


def again(original):
    data, notes = fastcad.write(original)
    return oldcad.read(data), [note.text for note in notes]


def picture(one, frame):
    left, bottom, right, top = frame.box
    scale = 400 / max(right - left, top - bottom, 1e-9)
    return raster.render(one, (410, 410), (scale, scale), 1 / scale, frame).convert("L")


@pytest.mark.parametrize("own", [True, False], ids=["changed", "new"])
@pytest.mark.parametrize("path", WHOLE, ids=[path.stem for path in WHOLE])
def test_looks_the_same(path, own, monkeypatch):
    monkeypatch.setattr(raster, "SUPERSAMPLE", 1)
    original = oldcad.read(path)
    changed = replace(original, objects=[replace(item, name=item.name + "!") for item in original.objects])
    changed.source = original.source if own else None
    after, _ = again(changed)
    assert after.unit == original.unit and after.paper == original.paper
    frame = raster.frame(original)
    frame.turn = None
    assert wrong_pixels(picture(original, frame), picture(after, frame), 60) < 3


def test_unchanged():
    path = DATA / "fastcad-32" / "school-orchard.fcw"
    assert fastcad.write(oldcad.read(path)) == (path.read_bytes(), [])


def test_the_rest_stays_as_it_was():
    original = oldcad.read(DATA / "fastcad-32" / "all2.fcw")
    entities = original.source.entities
    gone = original.objects.pop(2)
    after, notes = again(original)
    left = [entity for entity in entities if entity is not gone.source]
    assert sorted(entity.number for entity in after.source.entities) == sorted(entity.number for entity in left)
    assert {(entity.kind, entity.body) for entity in after.source.entities} == {(e.kind, e.body) for e in left}
    assert not notes


def test_new_shapes():
    curve = [(0, 0), (10, 40), (30, 40), (40, 0)]
    after, notes = again(
        new(
            Line([(0, 0), (30, 10)], PEN),
            Arc((5, 5), 4, 0, math.pi, PEN),
            Bezier(curve, PEN),
            BSpline(curve, PEN),
            Area([[(0, 0), (9, 0), (9, 9)], Arc((6, 3), 1, 0, math.tau, PEN)], Fill(BLACK), PEN),
            hatched([[(0, 0), (9, 0), (9, 9)]], 2, 0.5, PEN),
            Text((3, 4), "One\nTwo", "Arial", 2.5, 1.6, 0.3, pen=PEN, line_spacing=1.7),
            Line([(0, 0), (30, 10)], replace(PEN, width=2)),
        )
    )
    assert not notes
    shapes = [item.shapes[0] for item in after.objects]
    assert shapes[0].points == [(0, 0), (30, 10)]
    assert (shapes[1].centre, shapes[1].radius) == ((5, 5), 4) and shapes[1].end == pytest.approx(math.pi)
    assert shapes[2].points == curve
    assert isinstance(shapes[4], Area) and len(shapes[4].boundaries) == 2
    (hatch,) = hatches(shapes[5:6])
    assert hatch.spacing == 2 and hatch.angle == pytest.approx(0.5)
    text = shapes[6]
    assert text.text == "One\nTwo" and text.position == pytest.approx((3, 4), abs=1e-5)
    assert text.height == pytest.approx(2.5) and text.line_spacing == pytest.approx(1.7)
    assert shapes[7].pen.width == 2 and shapes[7].pen.filled


def test_a_curve_without_its_ends():
    """A cubic spline only goes between the points inside, and FastCAD's go all the way."""
    points = [(0, 0), (10, 40), (30, 40), (40, 0), (50, 10)]
    after, _ = again(new(BSpline(points, PEN)))
    ends = [points[1], points[-2]]
    path = raw.path(after.source.entities[0].body)
    assert (path.start, path.end) == (1, 3)
    curve = after.objects[0].shapes[0].points
    wanted = [tuple((a + 4 * b + c) / 6 for a, b, c in zip(*three, strict=True)) for three in (points[:3], points[-3:])]
    assert curve[0] == pytest.approx(wanted[0]) and curve[-1] == pytest.approx(wanted[1]) and curve[0] != ends[0]


def test_layers_and_colours():
    original = new(Line([(0, 0), (1, 1)], Pen()))
    original.layers[1] = drawing.Layer(1, Colour(rgb=(224, 0, 0)), "Walls", visible=False, was_visible=False)
    after, _ = again(original)
    line = after.objects[0].shapes[0]
    assert line.pen.colour.rgb == (224, 0, 0)
    layer = after.layers[after.objects[0].layer]
    assert (layer.number, layer.name, layer.visible) == (256, "Walls", False)
    assert {layer.name for layer in after.layers.values()} == {"MERGE", "STANDARD", "Walls"}


def test_dashes():
    paper = replace(PEN, dashes=(6, 2), on_paper=True)
    real = replace(PEN, dashes=(6, 2, 1, 2))
    after, notes = again(new(Line([(0, 0), (99, 1)], paper), Line([(0, 0), (99, 1)], real)))
    pens = [item.shapes[0].pen for item in after.objects]
    assert pens[0].on_paper and pens[0].dashes == pytest.approx((6, 2))
    assert not pens[1].on_paper and pens[1].dashes == pytest.approx((6, 2, 1, 2))
    assert not notes


def test_what_is_lost_is_said():
    dimension = oldcad.read(DATA / "fastcad-32" / "dimo.fcw")
    dimension.source = None
    assert "A dimension became lines and text" in again(dimension)[1]
    font = new(Text((0, 0), "Abc", "Palatino", 3, 2, pen=PEN))
    assert "A text has another font" in again(font)[1]
    far = new(Line([(1e7, 0), (1e7 + 1, 1)], PEN))
    assert any("rounded" in note for note in again(far)[1])
    assert any("unit" in note for note in again(new(Line([(0, 0), (1, 1)], PEN), unit=""))[1])


@pytest.mark.parametrize("name", ["deltacad/SHUTTLE.DC", "felixcad/annotated.flx", "turbocad-4/tree-bench.tcw"])
def test_from_other_programs(name):
    original = oldcad.read(DATA / name)
    after, _ = again(original)
    assert len(list(after.walk())) >= len(after.objects) > 4


OWN = sorted((DATA / "fastcad-32").glob("dim*.fcw"))


@pytest.mark.parametrize("path", [path for path in OWN if path.stem != "dimo"], ids=lambda path: path.stem)
def test_dimensions_are_written_again_as_they_were(path):
    """All of their settings, apart from the numbers of the objects that they measure."""
    original = oldcad.read(path)
    after, _ = again(replace(original, source=None))
    for new, old in zip(
        *([e for e in one.source.entities if 20 <= e.kind <= 23] for one in (after, original)), strict=True
    ):
        new, old = raw.label(new.body), raw.label(old.body)
        assert (new.height, new.arrow_length, new.arrow_height) == pytest.approx(
            (old.height, old.arrow_length, old.arrow_height), rel=1e-3
        )
        assert (new.places, new.arrow, len(new.rest)) == (old.places, old.arrow, len(old.rest))
        # Linked numbers and whether it's for a slanted line aside, both measure the same.
        start = {46: 2, 42: 6}.get(len(old.rest), 12)
        count = (min(len(old.rest), 40) - start) // 4
        assert struct.unpack_from(f"<{min(count, 5)}f", new.rest, start) == pytest.approx(
            struct.unpack_from(f"<{min(count, 5)}f", old.rest, start), abs=0.01
        )


@pytest.mark.parametrize("drawn", [True, False])
def test_every_kind_of_dimension(drawn):
    after, notes = again(sheet(drawn=drawn))
    assert [text for _, text in found(after)] == ["100", "80", "100", "85.2925", "R50", "Ø100", "60.2551°", "about 100"]
    assert "A dimension became lines and text" in notes  # as there's always a number


@pytest.mark.parametrize("name, said", [("level", "99"), ("radius", "R49.5"), ("angle", "61°")])
def test_a_number_that_is_not_what_it_measures_is_typed(name, said):
    drawing = sheet(name, drawn=False)
    drawing.objects[1].shapes[0].text = said
    (dimension,) = (item for item in again(drawing)[0].objects if item.word == "dimension")
    assert dimension.shapes[0].text == said
