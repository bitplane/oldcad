"""What a dimension measures in a DXF file is the number that the program itself shows for it."""

import itertools
import math
import re
from dataclasses import replace
from fractions import Fraction
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import dxf
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Area, Colour, Dimension, DimensionStyle, Line, Pen, Place, Reference, Text, named
from oldcad.shared import curves
from oldcad.shared.dimensions import (
    ANGULAR,
    THREE_POINT,
    Reading,
    along_itself,
    extension,
    head_at,
    measure_of,
    reading,
    remade,
    wording,
)
from tests.dimension_sheet import SHEET, STRAIGHT, found, sheet

DATA = Path(__file__).parent / "data"
FOLDERS = sorted(folder.name for folder in DATA.iterdir() if folder.is_dir())
PICTURES = (".bmp", ".gif", ".jpg", ".md", ".png")

# Kinds that stay as lines and text in a DXF file, and why. A new kind only belongs here if it has a reason.
LINES = {
    "angular dimension": "Claris CAD only keeps the lines that it was drawn with, which are cut short",
    "arc length": "DXF has none",
    "length": "it's along an arc, and DXF has none",
    "datum": "it's TurboCAD's word for an ordinate",
    "oblique": "nothing here writes the slope of the lines that go up to it",
    "ordinate": "the points that these programs keep haven't been matched to DXF's",
    "coordinate": "it's a place and not a length",
    "height": "it's how high one place is",
    **dict.fromkeys(("balloon", "bubble", "centre", "label", "leader", "pointer"), "it only has a text"),
}
# Drawings where a number isn't what's between the points, and why.
HALVED = "the program shows half of a length in feet at this scale"
AT_LEAST = "the program never shows less than 0.1"
HUNDREDTHS = "the program shows hundredths of a millimetre"
HALF = "it was drawn at half its size, and the numbers were typed by hand"
RAISED = "the last figures are raised, and a text of their own"
RETYPED = "one of its numbers was typed by hand, and has another below it"
PREFIX = "one has Custom1 in front of its number"
STAYED = "it was made twice as large, and the program left the number as it was"
NO_SCALE = "the file doesn't say that the sheet has a scale, or that the numbers are in inches"
OTHERS = {
    "07-dimension.cyc": RAISED,
    "08-room.cyc": RAISED,
    "09-hatch.cyc": RAISED,
    "10-cuboid.cyc": RAISED,
    "checks/dimensions.cyc": RAISED,
    "71-dim-angle": RAISED,
    "76-dims-altered": RETYPED,
    "80-dim-styles": RAISED,
    "81-dim-figure-moved": RAISED,
    "83-dim-original": RETYPED,
    "DIMS/MC010037.XXX": "it shows the limits of a tolerance",
    "DSTY.ECW": "mm was typed to go after the number, and the drawing is in inches",
    "decimal-ft-1-1-2in.mdft": HALVED,
    "decimal-ft-10x.mdft": AT_LEAST,
    "decimal-ft-4x.mdft": AT_LEAST,
    "decimal-ft-half.mdft": HALVED,
    "dim-ang.tcw": "it goes more than half way round two lines",
    "dim-hor-limits-flx21.flx": "it shows the limits of a tolerance",
    "dim-hor-limits.flx": "it shows the limits of a tolerance",
    "dim-metric-comma.jcd": "the program's metres aren't quite 100 of its centimetres",
    "dim-metric-point.jcd": "the program's metres aren't quite 100 of its centimetres",
    "dim-rad.tcw": "it goes more than half way round two lines",
    "dim-set.tcw": "every setting was changed, and one is a factor that the length is multiplied by",
    "dim-slope-fixed-20deg.drg": "the file says 19.9 degrees, and the text is for 20",
    "dim-style-manual-75,020": "75 was typed by hand",
    "dimfix.fcw": "12.5 was typed by hand",
    "dimfixstr.fcw": "12.5 was typed by hand",
    "dimension-styles-97.dc": PREFIX,
    "dimension-styles.dc2": PREFIX,
    "dimension-styles.dc3": PREFIX,
    "dimension-styles.dcd": PREFIX,
    "edit.2d": HALF,
    "labels.2d": HUNDREDTHS,
    "meas-d.2d": HUNDREDTHS,
    "meas-h.2d": HUNDREDTHS,
    "meas-v.2d": HUNDREDTHS,
    "piesafe.2d": HALF,
    "plate.2d": HUNDREDTHS,
    "cadkey/STAND.PRT": "it shows the limits of a tolerance",
    "cadkey/TOLS.PRT": "it shows the limits of a tolerance",
    "written/everything.prt": "the drawing is at 1:20, and each dimension has a factor of 20",
    "BARROW.000": NO_SCALE,
    "DIMINCH": NO_SCALE,
    "TOLB.CAD": "100 was typed by hand",
    "DIMTOL.CAD": "100 was typed by hand",
    "DIMTOL.PLT": "100 was typed by hand",
    "DMANUAL.TDR": "77 was typed by hand",
    "SCHEIBE.TDR": "18x was typed in front of the number",
    "units_arc,de9": "one was made in millimetres, and the drawing was changed to inches later",
    "BUSHX2.PRT": STAYED,
    "SCALED2.PRT": STAYED,
    "TYPED2.PRT": "about 40 was typed by hand before it was stretched to 60",
}

NUMBER = re.compile(
    r"(\d+/\d+|(?:\d+\.?\d*|\.\d+)(?:\s+\d+/\d+)?)\s*(mm\b|cm\b|dm\b|m\b|ft\b|in\b|['\"]|)", re.IGNORECASE
)
SIZES = {"mm": 1, "cm": 10, "dm": 100, "m": 1000, "in": 25.4, '"': 25.4, "ft": 304.8, "'": 304.8}


def walk(items):
    for item in items:
        yield item
        yield from walk(item.children)


def dimensions(drawing):
    """Each dimension, and the text that's drawn for it."""
    symbols = {symbol.id: symbol for symbol in drawing.symbols}
    for item in walk([*drawing.objects, *drawing.symbols]):
        for shape in item.shapes:
            if isinstance(shape, Dimension):
                drawn = list(item.drawn or ())
                for part in drawn[:]:
                    if isinstance(part, Reference) and part.target in symbols:
                        drawn += [found for child in walk(symbols[part.target].children) for found in child.picture]
                texts = [part.text for part in drawn if isinstance(part, Text)]
                chain = [other for other in item.shapes if isinstance(other, Dimension)]
                if len(chain) == len(texts):
                    # Each one of a row of them has its own.
                    texts = [text for other, text in zip(chain, texts, strict=True) if other is shape]
                yield shape, " ".join(texts) or shape.text


def number(text):
    """A number like 1, .5, 2.50, 3/4 or 1 1/2, and how much it can be off by from rounding."""
    parts = text.split()
    size = float(sum(Fraction(part.rstrip(".")) for part in parts))
    if "/" in parts[-1]:
        return size, 0.5 / int(parts[-1].split("/")[1])
    return size, 0.5 * 10.0 ** -len(parts[0].partition(".")[2])


def shown(text, unit):
    """The lengths that a text can stand for in a drawing's unit, each with its rounding, or none if it has no number."""
    text = re.sub(r"(\d)\.(\d+/\d)", r"\1 \2", text)  # VersaCAD's 6.5/16
    found = list(NUMBER.finditer(re.sub(r"(\d),(\d)", r"\1.\2", text)))
    if not found:
        return []
    size, off = number(found[0][1])
    if re.search(r"\.\d\d 5$", text):
        size, off = size + 0.005, 0.0025  # ArCon has a small 5 after the centimetres for half of one
    name = found[0][2].lower()
    one = UNITS.get(unit, 0)
    if not one:
        return [(size, off)]  # as its unit is only a word
    if not name:
        return [(size * other / one, off * other / one) for other in {one, *SIZES.values()}]
    size, off = size * SIZES[name], off * SIZES[name]
    for before, after in itertools.pairwise(found):
        # Feet and then inches, or metres and then centimetres.
        between = before.string[before.end() : after.start()]
        if before[2] == "'" and not after[2] and not between:
            more, off = (part * SIZES["in"] for part in number(after[1]))  # as in 5'3
            size += more
            break
        if between.strip(" -") or not after[2] or SIZES[after[2].lower()] >= SIZES[before[2].lower()]:
            break
        more, off = (part * SIZES[after[2].lower()] for part in number(after[1]))
        size += more
    return [(size / one, off / one)]


def degrees(text):
    """The angles that a text can stand for, which is only one."""
    found = re.search(r"(\d+\.?\d*)(?:°\s*(\d+)'\s*(\d+)\")?", text)
    if not found:
        return []
    size, off = number(found[1])
    return [(size + int(found[2] or 0) / 60 + int(found[3] or 0) / 3600, off)]


def wrong(shape, text, unit):
    """What's wrong with what a dimension measures, if anything is."""
    measure = measure_of(shape)
    if not measure:
        numbers = shown(text, unit)
        return f"{text} isn't measured" if numbers and numbers[0][0] and shape.kind not in LINES else ""
    angle = measure.type in (ANGULAR, THREE_POINT)
    value = math.degrees(measure.value) if angle else measure.value
    numbers = degrees(text) if angle else shown(text, unit)
    if not numbers or any(abs(value - size) <= off * 1.001 + 1e-5 * value for size, off in numbers):
        return ""
    return f"{text} is measured as {value}"


def read(path):
    """A drawing, or nothing if it isn't one or it's DXF, which says itself what its dimensions measure."""
    if path.suffix.lower() in PICTURES or not path.is_file():
        return None
    data = path.read_bytes()
    readers = oldcad.identify(data)
    if len(readers) != 1 or readers[0].name == "dxf":
        return None
    try:
        return oldcad.read(data)
    except oldcad.FormatError:
        return None


def named_file(name):
    folder, name = name.split("/", 1)
    [path] = (DATA / folder).glob(f"**/{name}")
    return read(path)


@pytest.mark.parametrize("folder", FOLDERS)
def test_a_dimension_measures_what_it_shows(folder):
    found = []
    for path in sorted((DATA / folder).rglob("*")):
        if not (drawing := read(path)):
            continue
        styles = {
            type(part.style) for item in drawing.everything() for part in item.shapes if isinstance(part, Dimension)
        }
        assert styles <= {DimensionStyle}, path
        problems = [
            f"{path.relative_to(DATA)}, {shape.kind}: {problem}"
            for shape, text in dimensions(drawing)
            if (problem := wrong(shape, text, drawing.unit))
        ]
        if not {path.name, f"{path.parent.name}/{path.name}"} & {*OTHERS}:
            found += problems
        elif not problems:
            found.append(f"{path.relative_to(DATA)} doesn't have to be in OTHERS")
    assert not found, "\n".join(found)


@pytest.mark.parametrize(
    "name",
    [
        "autosketch/dim-angular.skf",
        "claris-cad/dim-vert.cad.bin",
        "deltacad/DIMANGLE.DC",
        "deltacad/DIMPOLAR.DC",
        "justcad/dim-rotated30.jcd",
        "micro-cadam/DIMS/MC010041.XXX",
        "risccad-8/coach,020",
        "tigercad/dim-angle-45-other-side.tgc",
        "visual-cadd/MILLDIAL.VCD",
    ],
)
def test_the_file_says_so_too(name):
    before = named_file(name)
    after = dxf.read(dxf.write(before)[0])
    found = [(shape, text) for shape, text in dimensions(after) if measure_of(shape)]
    assert len(found) == sum(measure_of(shape) is not None for shape, _ in dimensions(before)) > 0
    assert not [problem for shape, text in found if (problem := wrong(shape, text, before.unit))]


def test_points_keep_their_names_when_it_is_moved():
    place = Place.at((100, 50), (2, 2), 0.7)
    checked = 0
    names = "deltacad/DIMANGLE.DC", "tigercad/dim-radius.tgc", "visual-cadd/DIMSLANT.VCD", "justcad/dim-rotated30.jcd"
    for name in names:
        for shape, _ in dimensions(named_file(name)):
            if shape.kind in ("horizontal", "vertical"):
                continue  # the kind of those is the way that they go
            before, after = measure_of(shape), measure_of(curves.moved(shape, place, 0.01))
            size = 1 if before.type in (ANGULAR, THREE_POINT) else 2
            assert (after.type, after.value) == (before.type, pytest.approx(size * before.value))
            checked += 1
    assert checked == 4


def test_points_in_any_order():
    points = [(5, 9), (0, 0), (8, 6)]
    made = Dimension("horizontal", named(("line", "first", "second"), points))
    assert measure_of(made).points == {13: (0, 0), 14: (8, 6), 10: (5, 9)}
    assert measure_of(made).value == 8
    assert measure_of(replace(made, kind="linear")).value == 10
    assert measure_of(Dimension("linear", named((*made.points, "way"), [*points, (0, 3)]))).value == pytest.approx(6)
    # It can't be measured without its second point.
    assert measure_of(replace(made, points=named(("line", "first"), points))) is None


def test_circles():
    towards = Dimension("diameter", named(("centre", "towards"), [(1, 1), (1, 9)]), 2)
    assert measure_of(towards).points == {10: pytest.approx((1, -1)), 15: pytest.approx((1, 3))}
    assert measure_of(replace(towards, kind="radius")).points == {10: (1, 1), 15: pytest.approx((1, 3))}


@pytest.mark.parametrize(("on", "angle"), [((3, 1), 30), ((-1, 3), 150), ((-3, -1), 30), ((1, -3), 150)])
def test_an_angle_between_lines_is_the_one_with_the_arc(on, angle):
    sides = [(1, 0), (4, 0), (math.cos(math.pi / 6), 0.5), (4 * math.cos(math.pi / 6), 2), on]
    made = Dimension("angle", named(("first", "first end", "second", "second end", "line"), sides))
    assert math.degrees(measure_of(made).value) == pytest.approx(angle)


def test_reading_finds_the_number_that_was_measured():
    measure = measure_of(SHEET["level"][1])
    assert reading("2 x 100.0 mm", measure) == Reading("2 x ", "100.0", " mm")
    assert reading("2 x 50", measure) is None


def test_a_fraction_is_a_number_too():
    shape = Dimension("linear", named(STRAIGHT, [(0, 0), (35.5, 0), (0, 5), (1, 5)]))
    assert reading('35 1/2"', measure_of(shape)) == Reading("", "35 1/2", '"')


@pytest.mark.parametrize("name", [name for name in SHEET if name != "angle"])
def test_arrows_are_found_where_they_were_drawn(name):
    item = next(item for item in sheet(name).objects if isinstance(item.shapes[0], Dimension))
    measure = measure_of(item.shapes[0])
    assert head_at(item.drawn, measure.tips[1], measure, 1)[0] == "arrow"


def test_arrows_outside_a_narrow_place_are_found():
    measure = measure_of(Dimension("linear", named(STRAIGHT, [(0, 0), (10, 0), (0, 5), (1, 5)])))
    outside = [Line([(0, 5), (-5, 4.35), (-5, 5.65)][1:2] + [(0, 5), (-5, 5.65)])]
    name, size = head_at(outside, measure.tips[0], measure, 0.4)
    assert name == "open" and size == pytest.approx(5)


def test_the_line_from_what_is_measured():
    lines = [Line([(0, 1), (0, 7)])]
    assert extension(lines, (0, 0), (0, 5), 0.5) == pytest.approx((1, 2))
    assert extension([], (0, 0), (0, 5), 0.5) is None


def test_an_object_with_two_dimensions_becomes_two():
    drawing = sheet("level", "upright")
    first, second = (item for item in drawing.objects if isinstance(item.shapes[0], Dimension))
    first.shapes += second.shapes
    first.drawn += second.drawn
    drawing.objects.remove(second)
    new = remade(drawing, set(), lambda item: item)
    made = [item for item in new.objects if isinstance(item.shapes[0], Dimension)]
    assert [len(item.shapes) for item in made] == [1, 1]
    assert [wording(item.drawn) for item in made] == ["100", "80"]
    assert len({item.id for item in new.objects}) == len(new.objects)


def test_one_that_cannot_be_made_stays():
    drawing = sheet("level")
    assert remade(drawing, set(), lambda item: None).objects == drawing.objects


def test_one_that_only_goes_along_what_it_measures():
    """What's further from the line is moved up beside the other, and the line up to there is left over."""
    item = sheet("level", drawn=False).objects[1]
    made, left = along_itself(item)
    assert made.shapes[0].kind == "aligned"
    assert made.shapes[0].places[:2] == [pytest.approx((0, 20)), pytest.approx((100, 20))]
    assert [line.points for line in left] == [[pytest.approx((0, 0)), pytest.approx((0, 20))]]
    assert measure_of(made.shapes[0]).value == pytest.approx(100)


def test_one_that_goes_along_already_stays():
    item = sheet("aligned").objects[1]
    assert along_itself(item) == (item, [])


def test_ends_that_a_line_only_names_are_arrows():
    """TigerCad says that a line has arrows, which are drawn for a program that has none."""
    drawing = sheet("level")
    item = drawing.objects[1]
    measure = measure_of(item.shapes[0])
    kept = [part for part in item.drawn if not isinstance(part, Area) and not _is_along(part, measure)]
    item.drawn = [*kept, Line(list(measure.tips), item.shapes[0].pen, ends=("arrow", "arrow"))]
    seen = []
    remade(drawing, [], lambda one: seen.append(one))
    assert sum(isinstance(part, Area) for part in seen[0].drawn) == 2


def _is_along(part, measure):
    return isinstance(part, Line) and all(abs(y - measure.tips[0][1]) < 1e-6 for _, y in (p[:2] for p in part.points))


@pytest.mark.parametrize("name", ["dxf", "felixcad"])
def test_each_dimension_of_a_chain_gets_its_own_picture(name):
    drawing = oldcad.read(DATA / "cycas" / "80-dim-styles")
    chains = [item for item in drawing.objects if len(item.shapes) > 1 and isinstance(item.shapes[0], Dimension)]
    again = oldcad.FORMATS[name].read(oldcad.FORMATS[name].write(drawing)[0])
    made = [item for item in again.everything() if item.shapes and isinstance(item.shapes[0], Dimension)]
    assert chains and len(made) >= sum(len(item.shapes) for item in chains)
    assert all(len(item.shapes) == 1 and item.drawn for item in made)


SCALED = "x-cad-designer/written/everything.xdr"  # its sheet has a view at 1:20


@pytest.mark.parametrize(
    "name",
    [
        "allycad",
        "autosketch",
        "cadintosh",
        "cadkey",
        "campus",
        "clariscad",
        "deltacad",
        "fastcad",
        "jil2d",
        "justcad",
        "malzkassner",
        "maxoncad",
        "microcadam",
        "risccad",
        "stcadkrutz",
        "technobox",
        "turbocad",
        "visualcadd",
    ],
)
def test_one_in_a_view_with_a_scale_says_what_it_really_is(name):
    drawing = oldcad.read(DATA / SCALED)
    after = oldcad.FORMATS[name].read(oldcad.FORMATS[name].write(drawing)[0])
    said = {
        wording(item.drawn) for item in after.everything() if any(isinstance(shape, Dimension) for shape in item.shapes)
    }
    assert {"1000.00", "500.00", "721.11"} <= said


@pytest.mark.parametrize(
    "name", ["cadstd", "designcad", "draftchoice", "easycad", "keycad", "macdraft", "microcad", "megacad", "tsquare"]
)
def test_one_in_a_view_with_a_scale_becomes_lines_if_its_number_would_be_wrong(name):
    data, notes = oldcad.FORMATS[name].write(oldcad.read(DATA / SCALED))
    assert "A dimension became lines and text" in [note.text for note in notes]
    assert not any(
        isinstance(shape, Dimension) for item in oldcad.FORMATS[name].read(data).everything() for shape in item.shapes
    )


@pytest.mark.parametrize("name", ["cadintosh", "designcad", "desi", "jil2d", "risccad"])
def test_one_in_a_turned_symbol_stays_lines_if_the_program_cant_turn_it(name):
    drawing = sheet("level")
    inner = drawing.symbol("inner")
    inner.children, drawing.objects = drawing.objects, []
    outer = drawing.symbol("outer")
    drawing.copy(inner, (0, 0), inside=outer)
    drawing.copy(outer, (0, 0), 1, math.radians(40))
    data, notes = oldcad.FORMATS[name].write(drawing)
    assert not found(oldcad.FORMATS[name].read(data))
    assert "A dimension became lines and text" in [note.text for note in notes]


@pytest.mark.parametrize("name", [name for name, format in oldcad.FORMATS.items() if format.writes])
def test_a_dimension_with_a_wide_line(name):
    drawing = sheet()
    for item in drawing.objects:
        pen = Pen(width=2, colour=Colour(rgb=(0, 0, 0)))
        item.shapes = [replace(shape, pen=pen) if isinstance(shape, Dimension) else shape for shape in item.shapes]
    try:
        data, _ = oldcad.FORMATS[name].write(drawing)
        assert data
    except FormatError as error:
        assert re.search("room|height|nothing|too ", str(error)), error


def test_a_small_arrow_beside_big_letters_is_no_slash():
    measure = measure_of(Dimension("aligned", named(STRAIGHT[:3], [(0, 0), (100, 0), (0, 20)])))
    arrow = Line([(2.6, 20.4), (0, 20), (2.6, 19.6)])
    assert head_at([arrow], (0, 20), measure, near=2) == ("open", pytest.approx(2.6))
    assert head_at([Line([(-1, 19), (1, 21)])], (0, 20), measure, near=2)[0] == "slash"
