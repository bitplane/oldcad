"""Drawings from BeckerCAD, whose numbers are known."""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import beckercad
from oldcad.formats.beckercad import figures, tables
from oldcad.model.shapes import Dimension, Lines, Text

HERE = Path(__file__).parents[1] / "data" / "beckercad-st"
near = pytest.approx
DIMENSIONS = {
    "dim-angle": ("angle", "90°"),
    "dim-auto": ("aligned", "110"),
    "dim-diameter": ("diameter", "ø 60"),
    "dim-end-point": ("aligned", "110"),
    "dim-manual": ("aligned", "111"),
    "dim-radius": ("radius", "R 30"),
}


def read(name):
    return oldcad.read(HERE / "fine" / f"{name}.CAD")


def only(name):
    (item,) = read(name).objects
    return item.shapes[0]


def changed(name, **lines):
    """A drawing with other settings, which are lines at its start."""
    document = read(name).source
    for line, value in lines.items():
        document.lines[getattr(beckercad.document, line)] = value
    return beckercad.read(document.to_bytes())


def test_it_says_what_it_is():
    for path in HERE.rglob("*.CAD"):
        assert [each.name for each in oldcad.identify(path.read_bytes())] == ["beckercad"]


def test_a_line_is_measured_from_the_top():
    made = read("line-diagonal")
    assert (made.unit, made.front.size) == ("mm", (297, 210))
    assert sorted(made.objects[0].shapes[0].points) == [near((80, 150)), near((130, 120))]


def test_widths_and_dashes():
    names = "hairline", "025", "050", "070"
    assert [only(f"line-pen-{name}").pen.width for name in names] == [0, 0.25, 0.5, 0.7]
    assert [only(f"line-dash-{number}").pen.dots for number in (0, *range(2, 9))] == list(tables.DASHES)


def test_an_arc_goes_from_the_smaller_angle():
    """It was asked for the part to the right, and the program draws the rest."""
    arc = only("arc-across-0")
    assert (arc.start, arc.end) == near((-math.radians(315), -math.radians(45)))


def test_letters_make_a_text():
    text = only("text")
    assert (text.text, text.height, text.font) == ("ABC", near(10), "BeckerCAD Standard")
    assert text.position == near((20 + 10 / 14, 210 - 60 - 150 / 14))
    assert only("text-angle-45").angle == near(math.radians(45))
    assert only("text-accents").text == "üøäöÜÄÖ"
    assert [item.shapes[0].text for item in read("text-typed-two-lines").objects] == ["ABC", "DEF"]


def test_looks_of_letters():
    plain, wide, narrow = (only(f"text-{name}") for name in ("attr-base", "width-2half", "width-condensed"))
    assert (wide.width, narrow.width) == near((plain.width * 2.5, plain.width / 2))
    assert only("text-underline").underlined and only("text-italic").slant and only("text-mirrored").mirrored
    assert only("text-bold").pen.width > plain.pen.width
    assert only("text-font-antiqua").font == "BeckerCAD Antiqua"


@pytest.mark.parametrize("name", DIMENSIONS)
def test_dimensions(name):
    (item,) = [item for item in read(name).objects if item.word == "dimension"]
    shape = item.shapes[0]
    assert (shape.kind, shape.text) == DIMENSIONS[name]
    assert [part.text for part in item.drawn if isinstance(part, Text)] == [shape.text]


@pytest.mark.parametrize(
    "unit, metre, off, said",
    [
        (" inches", "39.37", "1", '4 169/512"'),
        (" inches", "39.3701", "0", "4.331 inches"),
        (" feet", "3.2786", "0", "185/512'"),
        (" yard", "1.094", "0", "61/512 yard"),
        (" yard", "1.094", "1", "61/512"),
        (" m", "1", "0", "0.11 m"),
    ],
)
def test_units(unit, metre, off, said):
    """The program shows fractions if a unit is as long as it thinks, with a sign after inches and feet."""
    made = changed("dim-auto", UNIT=f'"{unit}"', PER_METRE=metre, NO_UNIT=off, PRECISION="1000")
    (shape,) = [shape for item in made.objects for shape in item.shapes if isinstance(shape, Dimension)]
    assert shape.text == said
    assert math.dist(*shape.points[:2]) == near(0.11 * float(metre))


def test_how_fine_fractions_are():
    """A number has as many decimals as it's set to before it becomes a fraction."""
    setting = figures.Setting(precision=1000, fractions=True)
    assert [figures.number(value, setting, True) for value in (0.9993, 1.8, 3)] == ["511/512", "1 205/256", "3"]
    setting = figures.Setting(precision=100, fractions=True)
    assert figures.number(0.828, setting, True) == "53/64"


def test_a_scale():
    """At 1:2 everything's twice as big as it is on the paper."""
    made = changed("line", STEP="2.0E-06")
    assert made.front.size == (297, 210)
    assert made.views[1].scale == near(2)
    assert math.dist(*made.objects[0].shapes[0].points) == near(100)


def test_an_upright_sheet():
    assert changed("line", PORTRAIT="1").front.size == (210, 297)
    assert changed("line", PAGE="99").sheets == []


def test_hatches_and_groups():
    made = read("hatch-grid-diagonal")
    (hatch,) = [shape for item in made.objects for shape in item.shapes if isinstance(shape, Lines)]
    assert len(hatch.lines) == 74
    assert [len(group.members) for group in made.groups] == [5]


def test_a_symbol():
    (path,) = (HERE / "fine").glob("*.SYM")
    made = oldcad.read(path)
    assert [item.word for item in made.objects] == ["line"] * 3
    assert made.objects[0].shapes[0].points == [near((70, -40)), near((40, -60))]
    assert [each.name for each in oldcad.identify(path.read_bytes())] == ["beckercad"]


def test_a_damaged_file():
    data = (HERE / "fine" / "mix.CAD").read_bytes()
    with pytest.raises(FormatError):
        beckercad.read(data[:-100])
    assert beckercad.read(data[:-100], tolerant=True).problem
    assert not beckercad.accepts(b"1\r\n2\r\n")


def test_what_it_measures_is_what_it_says():
    made = read("dim-unit-precision")
    (shape,) = [shape for item in made.objects for shape in item.shapes if isinstance(shape, Dimension)]
    assert shape.text.endswith(" mm")
    assert float(shape.text[:-3]) == near(math.dist(*shape.points[:2]), abs=0.001)
    assert replace(shape, text="") != shape
