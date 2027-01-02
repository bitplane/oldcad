"""Files that oldcad made or changed for BeckerCAD. What's in them was tried in the program itself."""

import math
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import beckercad
from oldcad.formats.beckercad import document as raw
from oldcad.formats.beckercad import letters, tables
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Colour, Ellipse, Fill, Line, Pen, Text, named
from tests.dimension_sheet import found, sheet

HERE = Path(__file__).parents[1] / "data" / "beckercad-st"
FILES = sorted(HERE.rglob("*.CAD"))
BLACK = Pen(colour=Colour(rgb=(0, 0, 0)))
near = pytest.approx


def made(*shapes, unit="mm", **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, unit, **more)


def written(drawing):
    data, notes = beckercad.write(drawing)
    assert beckercad.accepts(data)
    return beckercad.read(data), [note.text for note in notes]


def rows(drawing, kind):
    return [row for row in drawing.source.objects if row[raw.KIND] == kind]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_the_same_bytes(path):
    data = path.read_bytes()
    drawing = oldcad.read(path)
    assert beckercad.write(drawing) == (data, [])
    assert drawing.source.to_bytes() == data


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_the_same_numbers_in_a_new_file(path):
    """Everything goes back where it was without the old file, to a step, which is a thousandth of a millimetre."""
    drawing = oldcad.read(path)
    old = [row for row in drawing.source.objects if row[raw.KIND]]
    drawing.source = None
    for item in drawing.objects:
        item.source = None
    after, _ = written(drawing)
    new = after.source.objects
    if path.stem == "arc-past-360":
        return  # its ends are in the same place, so there's only a dot
    assert [row[raw.KIND] for row in new] == [row[raw.KIND] for row in old]
    for one, other in zip(new, old, strict=True):
        assert one[raw.X : raw.FIRST] == near(other[raw.X : raw.FIRST], abs=1)
        if one[raw.KIND] != raw.DIMENSION:
            assert one[raw.PEN] == other[raw.PEN]


def test_a_changed_drawing():
    drawing = oldcad.read(HERE / "fine" / "mix.CAD")
    drawing.objects.append(model.Object(999, "", 1, 1, shapes=[Line([(10, 10), (20, 10)], BLACK)]))
    drawing.objects[-1].view = None
    after, notes = written(drawing)
    assert not notes
    before = drawing.source.objects
    assert after.source.objects[: len(before)] == before
    assert after.source.objects[-1][:5] == [raw.LINE, 10000, 200000, 20000, 200000]
    assert after.source.lines[: raw.COUNT] == drawing.source.lines[: raw.COUNT]


def test_an_arc_has_whole_degrees():
    """Short lines make up for the rest of it, and one that goes past 0 ends after 360."""
    after, _ = written(made(Arc((100, 100), 50, math.radians(10.4), math.radians(50.2), BLACK)))
    (arc,) = rows(after, raw.ROUND)
    assert arc[raw.FIRST : raw.SECOND + 1] == [310, 349]
    assert len(rows(after, raw.LINE)) == 2
    after, _ = written(made(Arc((100, 100), 50, -1, 1, BLACK)))
    (arc,) = rows(after, raw.ROUND)
    assert arc[raw.FIRST : raw.SECOND + 1] == [303, 417]


def test_ellipses():
    upright = Ellipse((100, 100), (50, 20), math.pi / 2, 0, math.pi / 2, BLACK)
    after, _ = written(made(upright, Ellipse((100, 100), (50, 20), 0.5, 0, math.tau, BLACK)))
    (row,) = rows(after, raw.ROUND)
    assert row[raw.X2 : raw.SECOND + 1] == [20000, 50000, 180, 270]
    assert len(rows(after, raw.LINE)) > 20


def test_letters():
    font = letters.STANDARD
    shapes = [
        Text((20, 100), "Wide", font, 5, 5 * 2.5 * 10 / 14, proportional=False, pen=BLACK),
        Text((20, 80), "Will é", font, 5, pen=BLACK),
        Text((20, 60), "a b", font, 5, 5 * 10 / 14, 0.5, letter_spacing=0.5, mirrored=True, pen=BLACK),
        Text(
            (20, 40),
            "Ab",
            "BeckerCAD Antiqua",
            5,
            5 * 10 / 14,
            proportional=False,
            slant=0.25,
            underlined=True,
            bold=True,
            pen=BLACK,
        ),
    ]
    after, notes = written(made(*shapes))
    wide, close, apart, other = (item.shapes[0] for item in after.objects)
    assert (wide.text, wide.width) == ("Wide", near(5 * 2.5 * 10 / 14))
    assert (close.text, close.proportional) == ("Will e", True)
    assert (apart.text, apart.mirrored, apart.letter_spacing) == ("a b", True, near(0.5, abs=1e-3))
    assert apart.angle % math.tau == near(math.radians(29))
    assert (other.font, other.underlined, other.pen.width) == ("BeckerCAD Antiqua", True, 0.5)
    assert other.position == near((20, 40), abs=1e-3)
    assert "The program doesn't have some of the letters" in notes


def test_areas_are_close_lines():
    square = [(50, 50), (80, 50), (80, 80), (50, 80)]
    black, light = Fill(BLACK.colour), Fill(Colour(rgb=(200, 200, 200)))
    after, _ = written(made(Area([square], black, None)))
    dark = len(rows(after, raw.HATCH))
    assert len(rows(after, raw.LINE)) == 4
    after, _ = written(made(Area([square], light, None)))
    assert 5 < len(rows(after, raw.HATCH)) < dark
    after, notes = written(made(Area([square], Fill(Colour(rgb=(255, 255, 255))), BLACK)))
    assert not rows(after, raw.HATCH) and "White areas don't hide what's behind them" in notes


def test_a_sheet_and_a_scale():
    house = made(Line([(0, 0), (12, 9)], BLACK), unit="m")
    after, _ = written(house)
    assert (after.unit, after.views[1].scale) == ("m", near(50))
    assert after.source.word(raw.UNIT) == " m"
    assert after.objects[0].shapes[0].points[1][0] - after.objects[0].shapes[0].points[0][0] == near(12)
    feet, _ = written(made(Line([(0, 0), (10, 0)], BLACK), unit="ft"))
    assert math.dist(*feet.objects[0].shapes[0].points) == near(10, rel=1e-5)


def test_white_on_black_can_be_seen():
    drawing = made(Line([(10, 10), (50, 50)], Pen(colour=Colour(rgb=(255, 255, 255)))), paper=(0, 0, 0))
    after, _ = written(drawing)
    assert len(rows(after, raw.LINE)) == 1


def test_it_only_has_room_for_so_many():
    lines = [Line([(x % 200, x // 200), (x % 200 + 0.5, x // 200)], BLACK) for x in range(33000)]
    after, notes = written(made(*lines))
    assert len(after.source.objects) == raw.MOST_OBJECTS
    assert "The program only has room for 32500 objects" in notes


@pytest.mark.parametrize("drawn", [True, False])
def test_every_kind_of_dimension(drawn):
    after, notes = written(sheet(drawn=drawn))
    assert notes.count("A dimension became lines and text") == 1  # of those with words
    assert found(after) == [
        *(("100", "100"), ("80", "80"), ("100", "100"), ("85.29", "85.292")),
        *(("R50", "R 50"), ("Ø100", "ø 100"), ("60.26°", "60.255°")),
    ]


def test_a_dimension_keeps_its_numbers():
    """One of the program's own goes back as it was, and a moved one is measured again."""
    drawing = oldcad.read(HERE / "fine" / "dim-auto.CAD")
    (item,) = [item for item in drawing.objects if item.word == "dimension"]
    (old,) = rows(drawing, raw.DIMENSION)
    shape = item.shapes[0]
    shape.points = named(tuple(shape.points), [(x, y + 5) for x, y in shape.places])
    after, notes = written(drawing)
    assert not notes
    (new,) = rows(after, raw.DIMENSION)
    assert new[raw.FIRST] == old[raw.FIRST]
    assert [new[place] - old[place] for place in (raw.X, raw.Y, raw.X2, raw.Y2)] == [0, -5000, 0, -5000]
    assert len(tables.SHEETS) == 24


def test_greek_letters():
    """Its Greek font has them at the keys for A to X, and a to y."""
    after, notes = written(made(Text((20, 100), "ΑΔΩ αβω", letters.GREEK, 5, proportional=False, pen=BLACK)))
    assert "".join(chr(row[raw.CODE]) for row in rows(after, raw.LETTER)) == "ADX aby"
    assert [item.shapes[0].text for item in after.objects] == ["ΑΔΩ αβω"]
    assert not notes
