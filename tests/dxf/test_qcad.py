"""The DXF files of QCad 1.4.7, which are its own drawings and have a few things that no other program writes."""

import itertools
import math
import re
from pathlib import Path

import pytest
from PIL import Image

import oldcad
from oldcad.formats.dxf import Document
from oldcad.model.shapes import Arc, Area, Line, Lines, Text
from oldcad.model.solids import Extrusion
from oldcad.shared import curves, raster
from tests.hatching import hatches

DATA = Path(__file__).parent.parent / "data"
QCAD = DATA / "qcad-1"
FINE = QCAD / "fine"


def shapes(path, kind):
    return [found.shape for found in oldcad.read(path).walk() if isinstance(found.shape, kind)]


def test_only_its_own_files_are_taken_for_its():
    found = {path for path in DATA.rglob("*.dxf") if Document(path.read_bytes()).from_qcad}
    assert found == set(QCAD.rglob("*.dxf"))


def test_letters_with_accents():
    (text,) = shapes(FINE / "text-special.dxf", Text)
    assert text.text == "äöü ß é % # \\ ° {x}"
    names = [layer.name for layer in oldcad.read(FINE / "layer-names.dxf").layers.values()]
    assert "Höhe ø" in names


def said(path):
    """The texts of the dimensions as they're drawn, and what each has in place of its number."""
    items = [item for item in oldcad.read(path).objects if item.drawn]
    return [([shape.text for shape in item.drawn if isinstance(shape, Text)], item.shapes[0].text) for item in items]


@pytest.mark.parametrize(
    ("name", "drawn", "text"),
    [
        ("dim-hor", ["60"], ""),
        ("dim-aligned", ["84.85"], ""),
        ("dim-angle", ["90°"], ""),
        ("dim-diametersign", ["Ø60"], "Ø60"),
        ("dim-label", ["L1"], "L1"),
        ("dim-tolerance", ["60", "+0.1", "-0.2"], "60 +0.1/-0.2"),
    ],
)
def test_what_a_dimension_says(name, drawn, text):
    assert said(FINE / f"{name}.dxf") == [(drawn, text)]


def test_a_dimension_with_only_one_tolerance():
    assert (["Ø100", "+0.1"], "Ø100 +0.1") in said(QCAD / "dims.dxf")


def test_a_radius_is_that_of_its_circle_and_not_how_far_away_its_text_is():
    assert said(QCAD / "dim-radius.dxf") == [(["R20"], "")]
    (shape,) = (item.shapes[0] for item in oldcad.read(QCAD / "dim-radius.dxf").objects if item.drawn)
    assert shape.radius == pytest.approx(20)
    assert (["R8.5"], "") in said(QCAD / "tongs.dxf")


def test_the_font_of_a_text_and_how_long_it_is():
    """The lengths are those of the lines that QCad made of the same texts, in its EPS and in text-objects.dxf."""
    (text,) = shapes(FINE / "text-left.dxf", Text)
    assert (text.font, text.proportional, text.along) == ("Normal", True, None)
    assert text.length == pytest.approx(42.9, rel=0.1)
    assert shapes(QCAD / "text.dxf", Text)[0].length == pytest.approx(72.2, rel=0.12)
    (fixed,) = shapes(FINE / "text-fixed-romans.dxf", Text)
    assert (fixed.font, fixed.proportional) == ("Romans", False)


def test_the_gaps_between_letters_and_words():
    lengths = {
        name: shapes(FINE / f"text-{name}.dxf", Text)[0].length for name in ("left", "letterspacing4", "wordspacing12")
    }
    assert lengths["letterspacing4"] - lengths["left"] == pytest.approx(4 * 2)
    assert lengths["wordspacing12"] - lengths["left"] == pytest.approx(6)


@pytest.mark.parametrize(("name", "way"), [("up", -1), ("down", 1), ("down-fixed", 1)])
def test_text_on_an_arc(name, way):
    (text,) = shapes(FINE / f"text-arc-{name}.dxf", Text)
    assert (text.font, text.along.centre, text.along.radius) == ("Normal", (100, 100), 40)
    assert text.position == pytest.approx((140, 100))
    assert math.copysign(1, text.along.end - text.along.start) == way


def test_a_style_that_is_cut_short():
    data = (FINE / "text-arc-up.dxf").read_bytes()
    for style in (b"Normal_ri", b"Normal_ri#x#", b"#", b"Normal_ri#0#0#0", b"Normal_ri#1e-300#2#6"):
        drawing = oldcad.read(data.replace(b"Normal_ri#40.000000#2.000000#6.000000", style))
        raster.draw(drawing)


def printed(name):
    """The lines in one of QCad's EPS files, in millimetres, without any that have no length."""
    found = re.findall(r"(\d+) (\d+) moveto\s+(\d+) (\d+) lineto", (FINE / f"{name}.eps").read_text())
    lines = [tuple(int(value) * 0.035 for value in line) for line in found]
    return [((a, b), (c, d)) for a, b, c, d in lines if (a, b) != (c, d)]


def levels(lines):
    """How far the level lines go to the left and right at each height."""
    found = {}
    for a, b in lines:
        if abs(a[1] - b[1]) < 0.01:
            found.setdefault(round(a[1], 1), []).extend((a[0], b[0]))
    return {level: (min(xs), max(xs)) for level, xs in found.items()}


@pytest.mark.parametrize("name", ["hatch-base", "hatch-ring", "hatch-halfdisc"])
def test_the_lines_of_a_hatch_are_where_qcad_prints_them(name):
    (hatch,) = hatches(shapes(FINE / f"{name}.dxf", Area))
    ours, theirs = levels(curves.strokes(hatch, 1e-3)), levels(printed(name))
    assert len(ours) >= 9
    for level, ends in ours.items():
        assert theirs[level] == pytest.approx(ends, abs=0.1)
    # There's a line along the lowest edge too, and the edges themselves.
    assert len(theirs.keys() - ours.keys()) <= 2


def test_the_pattern_and_size_of_a_hatch():
    found = {}
    for name in ("base", "45", "factor2"):
        (hatch,) = hatches(shapes(FINE / f"hatch-{name}.dxf", Area))
        found[name] = math.degrees(hatch.angle), hatch.spacing
    assert found["base"] == pytest.approx((0, 2))
    assert found["45"] == pytest.approx((45, math.sqrt(2)))
    assert found["factor2"] == pytest.approx((0, 4))


def test_a_honeycomb():
    """Its picture has upright lines that are 39.3 pixels apart, at 4.7 for each millimetre."""
    (comb,) = shapes(FINE / "hatch-honeycomb.dxf", Lines)
    upright = sorted({round(a[0], 3) for a, b in comb.lines if abs(a[0] - b[0]) < 1e-6 and max(a[1], b[1]) < 28})
    assert upright[1] - upright[0] == pytest.approx(39.3 / 4.7, rel=0.01)
    assert all(20 - 1e-6 <= value <= 60 + 1e-6 for line in comb.lines for point in line for value in point)


def test_a_pattern_that_is_not_known_has_a_note():
    drawing = oldcad.read((FINE / "hatch-honeycomb.dxf").read_bytes().replace(b"honeycomb", b"sand"))
    assert any("without its pattern" in str(note) for note in drawing.notes)


def on_screen(name):
    """The screen of a drawing of level lines, without what's round the paper, and the rows that its lines are on."""
    picture = Image.open(QCAD / f"{name}.png").convert("RGB").crop((217, 280, 388, 595))
    empty = picture.getpixel((1, 1))
    counts = [sum(picture.getpixel((x, y)) != empty for x in range(picture.width)) for y in range(picture.height)]
    return picture, [y for y, count in enumerate(counts) if count > picture.width * 0.4][::-1]


def test_the_colours_are_those_on_its_screen():
    drawing = oldcad.read(QCAD / "colours.dxf")
    found = [drawing.rgb(line.pen.colour) for line in shapes(QCAD / "colours.dxf", Line)]
    picture, rows = on_screen("colours")
    assert len(found) == len(rows) == 16
    assert found == [picture.getpixel((80, row)) for row in rows]


def test_black_lines_are_on_white_paper():
    drawing = oldcad.read(FINE / "line.dxf")
    picture = raster.draw(drawing)[0]
    assert drawing.paper == (255, 255, 255)
    assert {colour for _, colour in picture.getcolors()} >= {(0, 0, 0), (255, 255, 255)}


def test_the_dashes_are_those_on_its_screen():
    picture, rows = on_screen("attributes")
    lines = shapes(QCAD / "attributes.dxf", Line)
    assert lines[0].pen.dots == ()
    for line, row in zip(lines[1:5], rows[1:5], strict=True):
        ink = [sum(picture.getpixel((x, row))) < 150 for x in range(picture.width)]
        runs = [len(list(run)) for _, run in itertools.groupby(ink)]
        assert line.pen.dots == tuple(runs[: len(line.pen.dots)])
        assert runs[len(line.pen.dots)] == runs[0]


def test_the_dashes_of_a_wide_line_go_by_its_width():
    found = {tuple(line.pen.dots) for line in shapes(QCAD / "layers.dxf", Line)}
    assert found == {(6, 2, 2, 2), (6, 2, 2, 2, 2, 2)}  # as they are in layers.png


def test_a_width_is_in_dots_and_nothing_stands_up():
    lines = shapes(QCAD / "attributes.dxf", Line)
    assert [line.pen.weight for line in lines] == [1, 1, 1, 1, 1, 1, 4, 8, 1, 1, 1, 1]
    for path in QCAD.rglob("*.dxf"):
        assert not shapes(path, Extrusion), path.name
    assert {round_.pen.weight for round_ in shapes(QCAD / "tongs.dxf", Arc)} >= {1, 2}


def test_the_colour_of_a_layer():
    drawing = oldcad.read(FINE / "layer-styled.dxf")
    colours = {layer.name: drawing.rgb(layer.colour) for layer in drawing.layers.values()}
    assert colours["walls"] == (255, 0, 0)


def test_odd_colours_widths_and_styles():
    data = (FINE / "layer-styled.dxf").read_bytes()
    for code, values in ((39, (-1, 99999999, "x")), (62, (-5, 15, 99999, "x")), (6, ("", "WAVY"))):
        for value in values:
            changed = re.sub(rf"(?m)^( *{code}\n).*$".encode(), rf"\g<1>{value}".encode(), data)
            assert changed != data
            raster.draw(oldcad.read(changed))


@pytest.mark.parametrize("name", ["dim-textheight10", "dim-label"])
def test_the_lines_and_arrows_of_a_dimension_are_where_qcad_prints_them(name):
    (item,) = (item for item in oldcad.read(FINE / f"{name}.dxf").objects if item.drawn)
    lines = [shape.points for shape in item.drawn if isinstance(shape, Line)]
    ours = [pair for points in lines for pair in itertools.pairwise(points)]
    theirs = [sorted(line) for line in printed(name)]
    assert len(ours) == 7
    for line in ours:
        assert any(
            max(map(math.dist, sorted(line), other)) < 0.15 for other in theirs
        ), line  # fmt: skip


def test_the_line_of_a_radius_goes_on_to_its_text():
    (item,) = (item for item in oldcad.read(QCAD / "dim-radius.dxf").objects if item.drawn)
    assert item.drawn[0].points == [(60, 100), pytest.approx((49.938053, 130.364602))]
    text = item.drawn[-1]
    assert 20 < math.dist(text.position, (60, 100)) < math.dist(*item.drawn[0].points)


def test_the_size_of_an_arrow():
    (arrow,) = shapes(FINE / "arrow.dxf", Line)
    assert (arrow.ends, arrow.end_sizes) == (("", "arrow"), (0, 3))
