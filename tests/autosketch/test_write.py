"""Drawings that oldcad made or changed, saved for AutoSketch 5, which opened files like these and saved them again."""

import math
import struct
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import autosketch
from oldcad.formats.autosketch import dimensions as drawing_of
from oldcad.formats.autosketch import document as raw
from oldcad.formats.autosketch import tables
from oldcad.model import drawing as model
from oldcad.model.shapes import BY_SYMBOL, Arc, Area, Colour, Ellipse, Fill, Line, Outline, Pen, Place, Reference, Text
from oldcad.shared import dimensions
from oldcad.shared.ruling import ruled
from tests.dimension_sheet import found, sheet

DATA = Path(__file__).parents[1] / "data"
FINE = DATA / "autosketch" / "fine"
PEN = Pen()
SQUARE = [(0, 0), (4, 0), (4, 4), (0, 4)]
near = pytest.approx


def made(*shapes, unit="in", symbols=(), **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, unit, symbols=list(symbols), **more)


def written(drawing):
    data, notes = autosketch.write(drawing)
    document = raw.Document.parse(data)
    (items,) = [group.items for group in document.groups]
    return document, items, [note.text for note in notes]


def geometry(item):
    """The numbers in what a line, arc or text is, or in a poly's corners."""
    data = item.geometry
    if item.kind == raw.POLY:
        count = struct.unpack_from("<I", data, 44)[0]
        return struct.unpack_from(f"<{3 * count}d", data, 64)
    count = {raw.LINE: 6, raw.CIRCLE: 4, raw.ARC: 6, raw.INSERT: 7}.get(item.kind, 6)
    return struct.unpack_from(f"<{count}d", data)


# The others have dimensions or markers, which become loose lines and texts, or say the same thing another way.
PLAIN = [
    path
    for path in sorted(FINE.glob("*.skf"))
    if all(item.word not in ("dimension", "marker") and item.shapes for item in oldcad.read(path).everything())
    and not path.stem.startswith(("field", "layer-background", "hatch-spacing05", "text-center"))
]


@pytest.mark.parametrize("path", PLAIN, ids=lambda path: path.stem)
def test_a_new_file_has_the_same_items(path):
    """What was read is written from the shapes alone, and compared with what the program saved."""
    drawing = oldcad.read(path)
    before = drawing.source
    drawing.source, drawing.saved_views = None, []  # as a new file doesn't have those
    for item in drawing.everything():
        item.source = None
    after, items, notes = written(drawing)
    assert not notes
    (group,) = before.groups
    for one, other in zip(items, group.items, strict=True):
        assert (one.kind, one.layer, one.colour, one.width) == (other.kind, other.layer, other.colour, other.width)
        assert (one.style, one.fill, one.fill_name) == (other.style, other.fill, other.fill_name)
        assert geometry(one) == near(geometry(other), abs=1e-9)
    for number in (raw.PAGE, raw.PAPER, raw.SPACING):
        assert after.settings()[number][1] == near(before.settings()[number][1], abs=1e-9)


@pytest.mark.parametrize("name", ["everything", "symbol-once", "dimh", "layer-background"])
def test_only_what_changed_is_different(name):
    path = FINE / f"{name}.skf"
    before = raw.Document.parse(path.read_bytes())
    drawing = oldcad.read(path)
    drawing.objects.append(model.Object(999, "line", 1, shapes=[Line([(1, 9), (7, 9)], Pen(colour=Colour(1)))]))
    after, items, notes = written(drawing)
    assert not notes
    assert items[:-1] == before.groups[0].items
    assert after.symbols == before.symbols and after.layers == before.layers
    assert geometry(items[-1]) == (1, 9, 0, 7, 9, 0)
    # Each thing has its own number, and the file has the last.
    numbers = [item.number for item in items]
    assert after.settings()[raw.NEXT][1] == max(numbers) == numbers[-1]


def test_the_end_of_an_arc_is_the_bigger_angle():
    """The program draws the rest of the circle if it isn't, or doesn't open the file at all."""
    _, items, _ = written(
        made(Arc((1, 1), 2, math.radians(-60), math.radians(60), PEN), Arc((1, 1), 2, 0, math.tau, PEN))
    )
    assert [item.kind for item in items] == [raw.ARC, raw.CIRCLE]
    assert geometry(items[0])[4:] == near((math.radians(300), math.radians(420)))


def test_wide_lines_and_outlines():
    ring = Outline([Line([(0, 0), (4, 0)], PEN), Arc((4, 1), 1, -math.pi / 2, math.pi / 2, PEN)], PEN, True)
    drawing = made(Line([(0, 0), (4, 0), (4, 3)], Pen(width=0.5)), Arc((9, 9), 2, 0, math.tau, Pen(width=0.25)), ring)
    _, items, notes = written(drawing)
    assert not notes
    assert [item.kind for item in items] == [raw.POLY] * 3
    data = items[1].geometry
    # Two halves of a circle, which each bulge as much as they are across.
    assert [struct.unpack_from("<4d", data, 64 + 48 + 32 * place) for place in (0, 1)] == [near((0.25, 0.25, 1, 0))] * 2


def test_an_ellipse():
    _, _, notes = written(made(Ellipse((0, 0), (4, 2), 0, 0, math.tau, PEN)))
    assert notes == ["A curve became short lines"]


def test_fills():
    black = Pen(colour=Colour(rgb=(0, 0, 0)))
    slanted = Fill(Colour(rgb=(255, 0, 0)), rules=ruled(((0.5, 5),)))
    crossed = Fill(black.colour, rules=ruled(((0, 3), (math.pi / 2, 3))))
    solid = Fill(Colour(rgb=(1, 2, 3)))
    after, items, _ = written(made(*(Area([SQUARE], fill, black) for fill in (slanted, crossed, solid))))
    # A line round it in another colour is a poly of its own.
    assert [item.fill_name for item in items] == [b"Iron", b"", b"Insulation", b"RGB(1,2,3)"]
    assert items[0].pattern[:2] == near((5 / 25.4 / after.settings()[raw.SPACING][1], 0.5 - math.pi / 4))
    assert items[2].pattern[0] * after.settings()[raw.SPACING][1] == near(3 / 25.4)
    assert items[3].fill_rgb[:3] == bytes((1, 2, 3))


@pytest.mark.parametrize("name", tables.HATCHES)
def test_every_kind_of_hatching(name):
    """It's found from the lines alone, at any size and angle."""
    rules = tables.hatching(name, 0.4, 0.3, (0, 0), 1 / 25.4)
    drawing = made(Area([SQUARE], Fill(Colour(0, (0, 0, 0)), rules=rules), Pen(colour=Colour(0, (0, 0, 0)))))
    after, (item,), notes = written(drawing)
    assert not notes
    spacing, angle, *_ = item.pattern
    # Lines both ways are the same after a quarter of a turn, and with another name.
    again = autosketch.read(after.to_bytes()).objects[0].shapes[0].fill.rules
    assert len(again) == len(rules)
    assert item.fill_name.decode() == name or name == "Square Grid"
    assert spacing * after.settings()[raw.SPACING][1] == near(0.4) and (name == "Square Grid" or angle == near(0.3))


def test_symbols():
    inner = model.Object(
        50, "symbol", name="Same", children=[model.Object(51, "", shapes=[Line([(0, 0), (2, 1)], PEN)])]
    )
    inner.children.append(model.Object(52, "", shapes=[Arc((0, 0), 1, 0, math.tau, Pen(colour=BY_SYMBOL))]))
    outer = model.Object(
        60, "symbol", name="SAME", children=[model.Object(61, "", shapes=[Reference("", Place.at((1, 1)), 50)])]
    )
    after, items, notes = written(
        made(
            Reference("", Place.at((3, 3), (2, 1), 1), 60),
            Reference("", Place.at((5, 5), (1, -1)), 50),
            symbols=[outer, inner],
        )
    )
    assert not notes
    # What's in another symbol comes first, and big and small letters are the same in a name.
    assert [symbol.name for symbol in after.symbols] == [b"Same-2", b"SAME"]
    assert [item.colour for item in after.symbols[0].items] == [raw.BY_LAYER, raw.BY_SYMBOL]
    assert geometry(items[0]) == near((3, 3, 0, 2, 1, 1, 1))
    # One that's upside down is mirrored the other way and turned round.
    assert geometry(items[1]) == near((5, 5, 0, -1, 1, 1, math.pi))


def test_layers():
    drawing = made(*(Line([(0, 0), (1, 1)], PEN) for _ in range(3)))
    colours = (255, 0, 0), (9, 8, 7), (0, 0, 0)
    drawing.layers = {
        number: model.Layer(number, Colour(rgb=rgb), name, number != 1)
        for number, (rgb, name) in enumerate(zip(colours, ("Walls", "Été", ""), strict=True), 1)
    }
    for number, item in enumerate(drawing.objects, 1):
        item.layer = number
    after, items, _ = written(drawing)
    assert (
        [item.layer for item in items] == [layer.name for layer in after.layers] == [b"Walls", b"\xc9t\xe9", b"Layer 3"]
    )
    # The first one that can be seen is the one that's drawn on.
    assert [layer.state for layer in after.layers][1:] == [0, 1] and after.layers[0].state not in (0, 1)
    assert [layer.colour for layer in after.layers] == [1, 16, 0]


def test_a_layers_own_colour_stays():
    """It can be one that isn't in the palette."""
    drawing = oldcad.read(FINE / "layer2.skf")
    drawing.layers[2].colour = Colour(rgb=(68, 251, 184))
    after, _, notes = written(drawing)
    assert not notes
    assert after.layers[1].colour == 68 + 251 * 256 + 184 * 65536
    assert autosketch.read(after.to_bytes()).layers[2].colour.rgb == (68, 251, 184)


@pytest.mark.parametrize(("unit", "size"), [("mm", 25.4), ("m", 0.0254), ("ft", 1 / 12), ("cm", 2.54)])
def test_a_sheet_that_everything_is_on(unit, size):
    """A new drawing gets a sheet at a round scale, and is in the middle of it."""
    after, items, _ = written(made(Line([(1000 * size, 0), (1090 * size, 50 * size)], PEN), unit=unit))
    settings = after.settings()
    assert geometry(items[0]) == near((1000, 0, 0, 1090, 50, 0))
    assert (settings[raw.PAPER][1], settings[raw.SCALE][1]) == ((17, 11), (near(10), near(10)))
    assert settings[raw.PAGE][1] == near((1045 - 85, 25 - 55, 0, 1045 + 85, 25 + 55, 0))
    assert autosketch.read(after.to_bytes()).unit == unit


def test_texts():
    lines = Text((1, 9), "One\nTwo", "Helvetica", 1, 0.5, line_spacing=1.5)
    after, items, notes = written(made(lines, Text((1, 1), "Ø5 ±1° Ω", "Times", 1, 0.5, math.pi / 2, align="right")))
    assert notes == ["AutoSketch 5 doesn't have some of the letters"]
    # It's put somewhere by the bottom of its last line.
    assert geometry(items[0])[:3] == near((1, 7.5, 0))
    assert b"One\r\nTwo" in items[0].geometry and "Ø5 ±1° ?".encode("cp1252") in items[1].geometry
    first, second = (item.shapes[0] for item in autosketch.read(after.to_bytes()).objects)
    assert (first.text, first.position) == ("One\nTwo", near((1, 9)))
    assert (second.align, second.angle, second.position) == ("right", near(math.pi / 2), near((1, 1)))


def test_dashes():
    drawing = made(*(Line([(0, 0), (90, 0)], pen) for pen in (Pen(dots=(16, 8)), Pen(dashes=(6, 3)))))
    _, items, notes = written(drawing)
    assert items[0].style_number == 2 and items[1].style_number > 8
    ours = [length * items[1].style_scale for length in tables.LIBRARY[items[1].style.decode()]]
    assert ours == near((6, 3)) or notes


def test_far_away():
    with pytest.raises(oldcad.FormatError):
        autosketch.write(made(Line([(0, 0), (1e35, 0)], PEN)))


def test_other_programs_drawings():
    for name in ("draftchoice/wagon.dch", "risccad-8/coach,020", "drafix/SCRAPER.DXF"):
        drawing = oldcad.read(DATA / name)
        after = autosketch.read(autosketch.write(drawing)[0])
        assert len(after.objects) >= len(drawing.objects) / 2


def test_a_drawing_without_a_unit_is_in_the_same_place_on_the_sheet():
    """Its 0 is inside the sheet, and the numbers are taken to be millimetres."""
    (path,) = (Path(__file__).parents[1] / "data" / "minidraft-atari").rglob("block-pasted.dbd")
    old = oldcad.read(path)
    new = oldcad.read(oldcad.dumps(old, "autosketch"))
    (was,), (now,) = old.views.values(), new.views.values()
    assert now.origin == pytest.approx([start / 25.4 for start in was.origin], rel=1e-4)


def again(drawing):
    data, notes = autosketch.write(drawing)
    return autosketch.read(data), [note.text for note in notes]


@pytest.mark.parametrize("drawn", [True, False])
def test_every_kind_of_dimension(drawn):
    after, notes = again(sheet(drawn=drawn))
    texts = ["100", "80", "100", "85.2925", "R50", "Ø100", "60.2551°", "about 100", "see note"]
    assert [text for _, text in found(after)] == texts
    assert "A dimension became lines and text" not in notes
    # The number is the program's own, so that it changes with what's measured.
    styles = [
        shape.style.source.style.text for item in after.objects for shape in item.shapes if item.word == "dimension"
    ]
    assert styles == ["<>", "<>", "<>", "<>", "R<>", "Ø<>", "<>", "about <>", "see note"]


NAMES = "aligned", "angular", "diameter", "radius", "rotated", "vertical"


@pytest.mark.parametrize("name", NAMES)
def test_dimensions_are_made_again_as_they_were(name):
    original = oldcad.read(DATA / "autosketch" / "fine" / f"dim-{name}.skf")
    original.source = None
    (new,), (old,) = (
        [item for item in one.objects if item.word == "dimension"] for one in (again(original)[0], original)
    )
    assert (new.shapes[0].kind, len(new.drawn)) == (old.shapes[0].kind, len(old.drawn))
    (after,), (before,) = ([shape for shape in item.drawn if isinstance(shape, Text)] for item in (new, old))
    assert (after.text, after.height) == (before.text, pytest.approx(before.height))
    assert dimensions.middle_of(after) == pytest.approx(dimensions.middle_of(before), abs=0.05)


@pytest.mark.parametrize(
    "unit, value, text", [("in", 30.5, "2' 6.50\""), ("in", 2.375, '2-3/8"'), ("mm", 254, '10.0"')]
)
def test_a_dimension_in_another_unit_than_the_drawing(unit, value, text):
    drawing = sheet("level", drawn=False)
    drawing.unit = unit
    drawing.objects[1].shapes[0].points |= {"second": (value, 0)}
    drawing.objects[1].shapes[0].text = text
    (dimension,) = (item for item in again(drawing)[0].objects if item.word == "dimension")
    assert (dimension.shapes[0].style.source.style.text, dimensions.wording(dimension.drawn)) == ("<>", text)


def test_an_angle_over_half_a_turn_becomes_lines():
    drawing = sheet("angle", drawn=False)
    drawing.objects[1].shapes[0].points["line"] = (-50, -35)
    drawing.objects[1].shapes[0].text = "300°"
    after, notes = again(drawing)
    assert not found(after) and "A dimension became lines and text" in notes


def test_an_angle_in_gons():
    drawing = again(sheet("angle"))[0]
    (item,) = (item for item in drawing.objects if item.word == "dimension")
    shape = item.shapes[0]
    parts = drawing_of.drawn(drawing_of.ANGULAR, shape.places, [], replace(shape.style.source.style, unit=5), shape.pen)
    assert dimensions.wording(parts) == "66.9501 g"


def test_a_wide_arc_that_goes_nowhere():
    autosketch.write(oldcad.read(DATA / "cycas" / "73-dims-round"))
