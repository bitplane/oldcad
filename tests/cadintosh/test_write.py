"""Drawings that oldcad made or changed, saved for CADintosh.

The numbers that are compared are from files that the program saved. What it can hold was found by opening files in it.
"""

import math
import struct
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import cadintosh
from oldcad.formats.cadintosh import document as raw
from oldcad.formats.cadintosh import tables
from oldcad.formats.cadintosh.convert import SETTINGS
from oldcad.formats.cadintosh.document import ARC, COPY, CURVE, DIMENSION, HATCH, LINE, SYMBOL, TEXT, Document
from oldcad.formats.cadintosh.write import MOST_POINTS
from oldcad.model import drawing as model
from oldcad.model.shapes import (
    Arc,
    Area,
    Bezier,
    Colour,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Marker,
    Pen,
    Place,
    Reference,
    Text,
    named,  # fmt: skip
)
from oldcad.shared import macfile
from tests.dimension_sheet import found, sheet
from tests.hatching import hatched

OURS = Path(__file__).parents[1] / "data" / "cadintosh-classic"
FINE = OURS / "fine"
PEN = Pen(width=0.25, on_paper=True, colour=Colour(rgb=(0, 0, 0)))
SQUARE = [(0, 0), (10, 0), (10, 10), (0, 10)]
near = pytest.approx


def made(*shapes, unit="mm", **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    layers = {1: model.Layer(1, Colour(rgb=(0, 0, 0)), scale=1.0)}
    return model.Drawing("test", objects, unit, **{"layers": layers, **more})


def written(drawing):
    data, notes = cadintosh.write(drawing)
    assert oldcad.identify(data) == [oldcad.FORMATS["cadintosh"]]
    return Document.parse(data), [note.text for note in notes]


def forgotten(path):
    """A drawing without anything of the file that it's from but its shapes."""
    drawing = oldcad.read(path)
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    return drawing


# What's in a new record as the program has it. The rest is what it worked out, or was left there.
SAME = {
    LINE: ("points", "width"),
    ARC: ("centre", "radius", "angles", "width"),
    CURVE: ("count", "kind", "width"),
    COPY: ("position", "across", "up", "angle"),
    HATCH: ("count", "kind", "angle", "spacing"),
    DIMENSION: ("first", "second", "box", "kind", "height", "places"),
    TEXT: ("position", "height", "angle", "slant", "font"),
}
ALIKE = [
    "arc-20-130", "arc-300-60", "bezier", "circle-offset", "dim-angle", "dim-horizontal", "dim-parallel", "dim-vertical",
    "ellipse", "ellipse-arc", "hatch-30-d2", "hatch-gray50", "hatch-hole", "hatch-material", "hatch-pattern", "hexagon",
    "line-dashed", "line-fraction", "line-layer5", "line-pen2", "line-width-1", "lines-two", "markers", "polyline-closed",
    "polyline-open", "roundrect", "spline", "sym-rot90", "sym-scaled", "sym-twice", "text", "text-45",
    "text-long", "text-slant15",
]  # fmt: skip


@pytest.mark.parametrize("name", ALIKE)
def test_a_new_file_has_the_same_objects(name):
    """What was read is written from the shapes alone, and compared with what the program saved."""
    path = FINE / f"{name}.cad"
    before = Document.parse(path.read_bytes())
    after, _ = written(forgotten(path))
    assert len(after.settings) == len(before.settings) and after.middle == before.middle
    for kind, names in SAME.items():
        ours, theirs = after.of(kind), before.of(kind)
        assert len(ours) == len(theirs)
        for one, other in zip(ours, theirs, strict=True):
            for field in ("layer", *names):
                assert one.get(field) == near(other.get(field), abs=1e-6), (kind, field)
            if kind in (CURVE, HATCH):
                assert len(one.data) == len(other.data)
            if kind in (TEXT, DIMENSION):
                assert one.text == other.text
    assert [record.text for record in after.of(SYMBOL)] == [record.text for record in before.of(SYMBOL)]


def test_only_what_changed_is_different():
    path = FINE / "everything.cad"
    drawing, before = oldcad.read(path), Document.parse(path.read_bytes())
    drawing.objects.append(model.Object(999, "line", 7, shapes=[Line([(1, 2), (3, 4)], PEN)]))
    drawing.layers[7] = model.Layer(7, Colour(rgb=(0, 0, 0)), "added", scale=1.0)
    after, notes = written(drawing)
    assert not notes
    # The new line has its own colour, and there's a setting for whether the program goes by those or by the pens.
    colours = bytearray(before.settings)
    colours[tables.BY_PEN] = 0
    assert (after.settings, after.middle) == (bytes(colours), before.middle)
    assert [name for name in after.names if name not in before.names] == [b"added"]
    (line,) = (record for record in after.records if record not in before.records)
    assert (line.kind, line.get("layer"), line.get("points")) == (LINE, 7, near((1, 2, 3, 4)))
    assert sum(record in after.records for record in before.records) == len(before.records)


def test_what_is_deleted():
    drawing = oldcad.read(FINE / "lines-two.cad")
    gone = drawing.objects.pop()
    after, _ = written(drawing)
    assert len(after.records) == 1 and near(after.records[0].get("points")[2:]) != gone.shapes[0].points[1]


def test_what_is_in_symbols_is_last():
    """The program doesn't look for more of a kind once it finds one that's in a symbol."""
    symbol = model.Object(50, "symbol", name="s", children=[model.Object(51, "", 1, shapes=[Line(SQUARE[:2], PEN)])])
    drawing = made(
        Line(SQUARE[1:3], PEN), Reference("s", Place.at((5, 5)), 50), Line(SQUARE[2:], PEN), symbols=[symbol]
    )
    after, _ = written(drawing)
    assert [record.get("group") >= raw.LOWEST_SYMBOL for record in after.of(LINE)] == [False, False, True]


def test_what_a_new_file_needs():
    """CADintosh says that a drawing is corrupted unless these are as they are in its own."""
    for path in sorted(FINE.glob("*.cad"))[::5]:
        theirs = Document.parse(path.read_bytes())
        ours, _ = written(made(Line(SQUARE, PEN)))
        assert ours.settings[0x10:0x18] == theirs.settings[0x10:0x18] == bytes.fromhex("00000002000005d0")
        assert ours.middle == theirs.middle


def test_a_file_for_a_macintosh():
    data, _ = cadintosh.write(made(Line(SQUARE, PEN)))
    file = macfile.MacFile.parse(data, (b"FZEI",))
    assert len(data) % 128 == 0 and file.data.startswith(raw.STARTS)


def test_shapes():
    after, notes = written(
        made(
            Line(SQUARE, PEN, True),
            Arc((1, 2), 3, 0, math.pi / 2, PEN),
            Ellipse((0, 0), (2, 1), 0, 0, math.tau, PEN),
            Marker("point", [(5, 6)]),
            hatched([SQUARE], 2, math.radians(30), PEN),
        )
    )
    assert not notes
    assert [record.kind for record in after.records].count(CURVE) == 3
    (arc,), (hatch,) = after.of(ARC), after.of(HATCH)
    assert (arc.get("centre"), arc.get("radius")) == (near((1, 2)), near(3))
    assert (hatch.get("angle"), hatch.get("spacing")) == (near(30), near(2))


def test_the_nearest_thing_there_is():
    curve = Bezier([(0, 0), (1, 5), (9, 5), (10, 0)], PEN)
    after, notes = written(made(curve, Area([SQUARE], Fill(Colour(rgb=(255, 0, 0)), dots=(1, 2, 3, 4, 5, 6, 7, 8)))))
    assert {record.kind for record in after.records} == {CURVE, HATCH}
    assert any(note.startswith("A curve became short lines") for note in notes)
    assert "An area has the nearest fill there is" in notes


def test_every_fill():
    fills = [tables.fill(kind, number) for kind, number in tables.fills().values()]
    after, notes = written(made(*(Area([SQUARE], fill) for fill in fills)))
    assert len(after.of(HATCH)) == len(fills)
    assert not [note for note in notes if "nearest fill" in note]


def test_dashes():
    dots = [(), *(tables.DASHES[number] for number in sorted(tables.DASHES) if number not in (1, tables.BREAK))]
    lines = [Line([(0, 0), (99, 0)], replace(PEN, dots=style)) for style in dots]
    after, notes = written(made(*lines))
    assert not notes
    back = cadintosh.convert(after)
    assert [item.shapes[0].pen.dots for item in back.objects] == dots


def test_texts():
    looks = {"height": 4, "width": 2.5, "pen": PEN}
    after, notes = written(
        made(
            Text((10, 10), "One\nTwo", "Helvetica", **looks),
            Text((10, 10), "Äé 日", "Times", align="right", **looks),
            Text((10, 10), "Up", "ROMANS", angle=math.pi / 2, **looks),
            Text((10, 10), "x" * 600, "Geneva", **looks),
        )
    )
    texts = [record.text for record in after.of(TEXT)]
    assert texts[:4] == [b"One", b"Two", b"\x80\x8e ?", b"Up"]
    assert b"".join(texts[4:]) == b"x" * 600 and max(map(len, texts)) <= 255
    assert after.of(TEXT)[3].get("angle") == near(90)
    assert "A text with several lines became several texts" in notes


def test_layers():
    lines = [Line([(0, 0), (1, 1)], PEN, layer=number) for number in (3, 5000)]
    drawing = made(*lines)
    black = Colour(rgb=(0, 0, 0))
    drawing.layers = {
        3: model.Layer(3, black, "Walls", scale=1.0),
        5000: model.Layer(5000, black, "A name with more than 31 letters", visible=False, scale=1.0),
    }
    after, notes = written(drawing)
    layers = [record.get("layer") for record in after.of(LINE)]
    assert layers[0] == 3 and layers[1] < raw.LAYERS
    assert (3 in after.shown, layers[1] in after.shown) == (True, False)
    assert b"Walls" in after.names
    assert "A layer's name was cut to 31 letters" in notes


def test_units_and_scales():
    after, _ = written(made(Line([(0, 0), (1, 0)], PEN), unit="in"))
    assert after.of(LINE)[0].get("points") == near((0, 0, 25.4, 0))
    after, _ = written(forgotten(FINE / "scale-1-10.cad"))
    (line,) = after.of(LINE)
    assert (line.get("points"), line.get("scale")) == (near((0, 0, 80, 0)), near(0.1))


def test_symbols():
    inside = [model.Object(51, "", 1, shapes=[Line([(0, 0), (10, 0)], PEN)])]
    symbol = model.Object(50, "symbol", name="A very long name for a bolt", children=inside)
    place = Place.at((20, 30), (2, 3), math.radians(30), mirrored=True)
    after, _ = written(made(Reference(symbol.name, place, 50), symbols=[symbol]))
    (copy,), (name,) = after.of(COPY), after.of(SYMBOL)
    assert len(name.text) <= raw.LONGEST_NAME
    back = cadintosh.convert(after).objects[0].shapes[0].place
    for corner in ((0, 0), (10, 0), (0, 10)):
        assert back.point(corner)[:2] == near(place.point(corner)[:2])
    assert copy.get("position") == near((20, 30))


def test_a_changed_dimension():
    drawing = oldcad.read(FINE / "dim-horizontal.cad")
    drawing.objects[-1].shapes[0].text = "ABOUT 60"
    after, notes = written(drawing)
    (dimension,), (before,) = (
        after.of(DIMENSION),
        Document.parse((FINE / "dim-horizontal.cad").read_bytes()).of(DIMENSION),
    )
    assert (dimension.text, notes) == (b"ABOUT 60", [])
    assert [dimension.get(name) for name in SAME[DIMENSION]] == [before.get(name) for name in SAME[DIMENSION]]


@pytest.mark.parametrize("drawn", [True, False])
def test_every_kind_of_dimension(drawn):
    data, notes = cadintosh.write(sheet(drawn=drawn))
    texts = [text for _, text in found(cadintosh.read(data))]
    assert texts == ["100", "80", "100", "R50", "Ø100", "60.2551°", "about 100", "see note"]
    assert "A dimension became lines and text" in [note.text for note in notes]  # the one at an angle of its own


def test_sizes_of_dimensions():
    """The arrows and gaps are for the whole drawing, and as they are on paper."""
    data, _ = cadintosh.write(sheet("level", "upright", size=6))
    after = Document.parse(data)
    main = after.of(DIMENSION)[0].get("scale")
    sizes = [struct.unpack_from(">d", after.settings, SETTINGS[name])[0] / main for name in ("arrow", "over", "gap")]
    assert sizes == near((6, 3, 0), abs=0.01)
    (x, y), (_, top) = [after.of(DIMENSION)[0].get("box")[place : place + 2] for place in (0, 4)]
    under = struct.unpack_from(">d", after.settings, SETTINGS["under"])[0]
    assert y / main == near(50 + under / main) and top > y and 0 < x / main < 50


def test_a_diameter_is_read_from_its_first_point():
    """The program writes its text towards the second, so it's upside down if they're the other way round."""
    for start, end in (((-40, -30), (40, 30)), ((40, 30), (-40, -30)), ((0, 50), (0, -50))):
        after, _ = written(made(Dimension("diameter", named(("far", "edge"), [start, end]), 50)))
        first, second = (after.of(DIMENSION)[0].get(name) for name in ("first", "second"))
        assert (second[0], second[1]) > (first[0], first[1])


def test_the_arc_of_an_angle():
    (item,) = (item for item in oldcad.read(FINE / "dim-angle.cad").objects if item.word == DIMENSION)
    (arc,) = (shape for shape in item.drawn if isinstance(shape, Arc))
    assert item.shapes[0].radius == near(arc.radius)


@pytest.mark.parametrize("name", ["angle", "chain", "diameter", "horizontal", "parallel", "radius", "vertical"])
def test_dimensions_are_made_again_as_they_were(name):
    original, before = (oldcad.read(FINE / f"dim-{name}.cad") for _ in range(2))
    original.source = None
    for item in original.objects:
        if item.word == DIMENSION:
            item.shapes[0].style = None
    data, _ = cadintosh.write(original)
    were, now = (
        [shape for item in drawing.objects if item.word == DIMENSION for shape in item.drawn if isinstance(shape, Text)]
        for drawing in (before, cadintosh.read(data))
    )
    assert len(now) == len(were) > 0
    for new, old in zip(now, were, strict=True):
        assert (new.text, new.height, new.angle) == (old.text, near(old.height, rel=0.05), near(old.angle))
        assert new.position == near(old.position, abs=0.5)


def test_big_areas_are_cut_up():
    """The program fills the wrong places when an edge has 2500 corners."""
    turns = [step / 3000 * math.tau for step in range(3000)]
    ring = [((50 + step % 2) * math.cos(turn), (50 + step % 2) * math.sin(turn)) for step, turn in enumerate(turns)]
    after, notes = written(made(Area([ring], Fill(Colour(rgb=(0, 0, 0))))))
    assert "An area with too many corners was cut up" in notes
    assert len(after.of(HATCH)) > 1
    size = raw.SIZES[HATCH] + 16 * (MOST_POINTS + 2)
    assert max(len(record.data) for record in after.of(HATCH)) <= size


def test_the_window_shows_all_of_it():
    after, _ = written(made(Line([(1000, 2000), (5000, 3000)], PEN)))
    left, bottom, dot = struct.unpack_from(">3d", after.settings, tables.VIEW)
    wide, high = tables.WINDOW
    assert left < 1000 and left + wide * dot > 5000 and bottom < 2000 and bottom + high * dot > 3000


def test_a_library():
    path = OURS / "pin-profile.bib"
    drawing, before = oldcad.read(path), Document.parse(path.read_bytes())
    children = [model.Object(901, "", 1, shapes=[Line([(0, 0), (10, 0)], PEN)])]
    drawing.symbols.append(model.Object(900, "symbol", name="new", children=children))
    after, notes = written(drawing)
    assert not notes
    assert [symbol.record.text for symbol in after.symbols] == [b"pin-profile", b"new"]
    assert after.symbols[0].records == before.symbols[0].records


def test_limits():
    with pytest.raises(FormatError):
        cadintosh.write(made(Line([(0, 0), (1e12, 0)], PEN)))


def test_the_original_is_left_alone():
    drawing = oldcad.read(FINE / "everything.cad")
    written(replace(drawing, objects=drawing.objects[1:]))
    assert drawing == oldcad.read(FINE / "everything.cad")


def test_white_lines_on_grey_still_show():
    line = Line([(0, 0), (100, 50)], Pen(colour=Colour(rgb=(255, 255, 255))))
    drawing = model.Drawing("test", [model.Object(1, "line", 0, shapes=[line])], "mm", paper=(220, 220, 220))
    drawing.layers[0] = model.Layer(0, Colour(rgb=(0, 0, 0)))
    data, notes = oldcad.FORMATS["cadintosh"].write(drawing)
    found = oldcad.read(data)
    (seen,) = found.walk()
    assert found.paper == (255, 255, 255)
    assert found.rgb(seen.shape.pen.colour, seen.layer) == (0, 0, 0)
    assert notes
