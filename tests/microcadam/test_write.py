"""Micro CADAM files that we make or change.

The program itself opened files like these, showed them and filed them again.
"""

import itertools
import math
import tracemalloc
from dataclasses import replace

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import microcadam
from oldcad.formats.microcadam import document as raw
from oldcad.formats.microcadam.document import Document
from oldcad.model.drawing import Drawing, Layer, Object
from oldcad.model.shapes import (
    BY_SYMBOL,
    Arc,
    Area,
    Bezier,
    BSpline,
    Colour,
    Conic,
    Ellipse,
    Fill,
    Line,
    Marker,
    Pen,
    Place,
    Reference,
    Text,
)
from oldcad.shared import raster
from oldcad.shared.curves import flatten
from oldcad.shared.ruling import pairs
from tests.dimension_sheet import found as dimensions_in
from tests.dimension_sheet import sheet
from tests.microcadam.files import DATA, FILES, drop_sources, fine, label

PEN = Pen(colour=Colour(0))
RED = Pen(colour=Colour(3))


def drawing(*shapes, unit="in", **fields):
    objects = [Object(number, "thing", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    layers = {1: Layer(1, Colour(0))}
    return Drawing("Test", objects, unit, (0, 0, 0), layers=layers, palette=microcadam.LIMITS.palette, **fields)


def again(original):
    data, notes = microcadam.write(original)
    return microcadam.read(data), [str(note) for note in notes]


def only(original):
    """The one shape that a drawing has when it's been written, with nothing lost."""
    written, notes = again(original)
    assert notes == []
    (item,) = written.objects
    (shape,) = item.shapes
    return shape


def close(found, wanted, most=1e-5):
    assert len(found) == len(wanted)
    for one, other in zip(found, wanted, strict=True):
        assert math.dist(one[:2], other[:2]) < most


@pytest.mark.parametrize("path", FILES, ids=label)
def test_unchanged_file_is_the_same(path):
    data = path.read_bytes()
    assert microcadam.write(oldcad.read(data)) == (data, [])


def test_lines():
    close(only(drawing(Line([(1, 2), (-3, 0.5)], RED))).points, [(1, 2), (-3, 0.5)])
    assert only(drawing(Line([(1, 2), (-3, 0.5)], RED))).pen.colour.number == 3
    corners = [(n, n % 2) for n in range(9)]
    close(only(drawing(Line(corners, PEN))).points, corners)
    written, notes = again(drawing(Line([(0, 0), (1, 0), (1, 1)], PEN, True)))
    assert notes == []
    assert len(written.objects) == 3


def test_line_styles():
    for style in microcadam.LIMITS.styles:
        for weight in microcadam.LIMITS.weights:
            pen = replace(PEN, dashes=style, on_paper=bool(style), weight=weight)
            found = only(drawing(Line([(0, 0), (3, 1)], pen))).pen
            assert bool(found.dashes) == bool(style)
            assert found.weight == weight or len(style) > 2


def test_arcs():
    for start, end in ((0, 1), (-1, 2), (5, 7), (3, 1), (0, math.tau), (1, 1 + math.tau)):
        arc = only(drawing(Arc((1, 2), 0.5, start, end, PEN)))
        assert (*arc.centre, arc.radius) == pytest.approx((1, 2, 0.5))
        turn = abs(end - start)
        assert arc.end - arc.start == pytest.approx(turn, abs=1e-5)
        if turn < 6:
            assert abs(math.remainder(arc.start - min(start, end), math.tau)) < 1e-6


def test_whole_circles_do_not_go_too_far_for_the_program():
    """It shows nothing at all of one that turns a little more than a whole turn."""
    data, _ = microcadam.write(drawing(Arc((1, 2), 0.5, 1, 1 + math.tau, PEN)))
    (circle,) = Document.parse(data).kind(raw.CIRCLE)
    start, end = circle.reals(3, 2)
    assert end - start <= 6.2831853


CURVES = [
    Bezier([(0, 0), (1, 2), (2, -1), (3, 0)], PEN, 3),
    Bezier([(0, 0), (1, 2), (2, 0)], PEN, 2),
    Bezier([(0, 0), (1, 2), (2, -1), (3, 0), (4, 1), (4, 2), (3, 2)], PEN, 3),
    Conic((0, 0), (1, 2), (2, 0), 0.5, PEN),
    Conic((0, 0), (1, 2), (2, 0), 2, PEN),
    Ellipse((1, 1), (2, 1), 0.3, 0, math.tau, PEN),
    Ellipse((1, 1), (2, 1), 0.3, 0.5, 4, PEN),
    BSpline([(0, 0), (1, 2), (2, -1), (3, 0), (4, 2), (5, 1)], PEN, 3, knots=[0, 0, 0, 0, 1, 2, 3, 3, 3, 3]),
    BSpline([(0, 0), (1, 2), (2, -1), (3, 0), (4, 2)], PEN, 3, knots=list(range(9))),
    BSpline([(0, 0), (1, 2), (2, -1), (3, 0)], PEN, 2, knots=[0, 0, 0, 1, 2, 2, 2], weights=[1, 2, 0.5, 1]),
]


@pytest.mark.parametrize("curve", CURVES, ids=lambda curve: type(curve).__name__)
def test_curves_stay_curves(curve):
    found = only(drawing(curve))
    assert not isinstance(found, Line)
    ours, theirs = flatten(curve, 1e-4), flatten(found, 1e-4)
    for line, other in ((ours, theirs), (theirs, ours)):
        for point in line:
            assert min(_apart(point, a, b) for a, b in itertools.pairwise(other)) < 5e-4


def _apart(point, start, end):
    x, y = end[0] - start[0], end[1] - start[1]
    long = x * x + y * y
    along = max(0, min(1, ((point[0] - start[0]) * x + (point[1] - start[1]) * y) / long)) if long else 0
    return math.dist(point[:2], (start[0] + along * x, start[1] + along * y))


@pytest.mark.parametrize("align", ["left", "centre", "right"])
@pytest.mark.parametrize("angle", [0, 0.5, -2])
def test_text_stays_where_it_is(align, angle):
    text = Text((1, 2), "Ø12.5 ±0.1 45° Hello", "", 0.2, 0.12, angle, align=align, pen=RED)
    found = only(drawing(text))
    assert found.text == text.text
    assert (found.height, found.width, found.angle) == pytest.approx((0.2, 0.12, angle), abs=1e-3)
    cos, sin = math.cos(angle), math.sin(angle)
    share = {"left": 0, "centre": 0.5, "right": 1}
    along = found.length * (share[align] - share[found.align])
    place = found.position[0] + along * cos, found.position[1] + along * sin
    assert math.dist(place, text.position) < 4e-3  # as angles are in tenths of a degree


def test_letters_that_mean_something_else():
    written, notes = again(drawing(Text((0, 0), "Cost $5 [new]!", "", 0.2, 0.12, pen=PEN)))
    assert [shape.text for item in written.objects for shape in item.shapes] == ["Cost S5 (new)."]
    assert notes == ["Micro CADAM doesn't have some of the letters"]


def test_areas():
    square = [(0, 0), (2, 0), (2, 1), (0, 1)]
    hole = [(0.5, 0.2), (1, 0.2), (1, 0.8)]
    disc = Arc((5, 0), 1, 0, math.tau, PEN)
    for edges in ([square], [disc], [square, hole], [square, disc]):
        for fill in microcadam.LIMITS.fills:
            written, notes = again(drawing(Area(edges, replace(fill, colour=Colour(3)))))
            assert notes == []
            (area,) = [found.shape for found in written.walk() if isinstance(found.shape, Area)]
            assert written.rgb(area.fill.colour) == written.palette[3]
            assert bool(pairs(area.fill)) == bool(pairs(fill))
            assert len(area.boundaries) == len(edges)


def test_says_when_an_area_hides_something():
    """The program shows all the areas after everything else, even after lines in a detail that was put there later."""
    square = Area([[(0, 0), (2, 0), (2, 2), (0, 2)]], Fill(Colour(1)))
    line, apart = Line([(-1, 1), (3, 1)], RED), Line([(5, 0), (6, 0)], RED)
    assert again(drawing(line, square, apart))[1] == []
    _, notes = again(drawing(square, line, apart, Text((0.5, 1.5), "ABC", "", 0.2, 0.1, pen=RED)))
    assert notes == ["Micro CADAM shows areas over all lines and texts, so some of them are hidden (2 times)"]


def test_symbols():
    part = Object(50, "symbol", name="PART")
    part.children = [
        Object(51, "line", shapes=[Line([(0, 0), (1, 0)], Pen(colour=BY_SYMBOL))]),
        Object(52, "text", shapes=[Text((0, 0), "AB", "", 0.2, 0.1, pen=Pen(colour=BY_SYMBOL))]),
    ]
    places = [Place.at((1, 2), (2, 2), 0.5), Place.at((-1, 0), (1, -1), 0), Place.at((0, 0), (1, 3), 0)]
    original = drawing(*(Reference("PART", place, 50, Colour(3)) for place in places))
    original.symbols = [part]
    written, notes = again(original)
    assert len(written.symbols) == 1
    copies = [shape for item in written.objects for shape in item.shapes if isinstance(shape, Reference)]
    # It can't stretch one more one way than the other.
    assert len(copies) == 2
    assert notes
    for copy, place in zip(copies, places, strict=False):
        for point in ((0, 0), (1, 0), (0, 1)):
            assert math.dist(copy.place.point(point)[:2], place.point(point)[:2]) < 1e-5
        assert copy.colour.number == 3
    ends = [
        found.place.point(found.shape.points[1]) if found.place else found.shape.points[1]
        for found in written.walk()
        if isinstance(found.shape, Line)
    ]
    close(sorted(ends), sorted(place.point((1, 0)) for place in places))


def test_units():
    for unit in ("in", "mm", "cm", "m", "ft"):
        written, notes = again(drawing(Line([(0, 0), (3, 0)], PEN), unit=unit))
        assert (written.unit, notes) == (unit, [])
        close(written.objects[0].shapes[0].points, [(0, 0), (3, 0)])
    written, notes = again(drawing(Line([(0, 0), (3, 0)], PEN), unit="km"))
    assert written.unit == "mm"
    close(written.objects[0].shapes[0].points, [(0, 0), (3e6, 0)], 1)


def test_points_and_empty_drawings():
    mark = only(drawing(Marker("point", [(1, 2)])))
    assert (mark.kind, mark.points) == ("point", [(1, 2)])
    written, notes = again(drawing())
    assert (written.objects, notes) == ([], [])


def test_too_far_away_is_refused():
    with pytest.raises(FormatError, match="far away"):
        microcadam.write(drawing(Line([(0, 0), (1e30, 0)], PEN)))


# Changes to a file that the program made.


def line(number=60000):
    return Object(number, "line", shapes=[Line([(-1, -1), (-2, -1.5)], RED)])


def test_nothing_else_changes():
    for path in FILES[::7]:
        before = oldcad.read(path)
        new = replace(before, objects=[*before.objects, line()])
        written, notes = again(new)
        assert notes == []
        old = {item.id for item in before.objects}
        (added,) = [item for item in written.objects if item.id not in old]
        assert drop_sources([item for item in written.objects if item.id in old]) == drop_sources(before.objects)
        assert drop_sources(written.symbols) == drop_sources(before.symbols)
        assert written.groups == before.groups
        close(added.shapes[0].points, [(-1, -1), (-2, -1.5)])


def test_dimension_goes_with_its_parts():
    before = fine("dim-hz")
    rest = [item for item in before.objects if item.word != "dimension"]
    data, notes = microcadam.write(replace(before, objects=rest))
    assert notes == []
    after = Document.parse(data)
    assert not after.kind(raw.TEXT)
    assert not after.kind(raw.DIMENSION)
    assert len(after.kind(raw.LINE)) == 2
    assert drop_sources(microcadam.read(data).objects) == drop_sources(rest)


@pytest.mark.parametrize("drawn", [True, False])
def test_every_kind_of_dimension(drawn):
    data, notes = microcadam.write(sheet(drawn=drawn))
    texts = [text for _, text in dimensions_in(microcadam.read(data))]
    assert texts == ["100", "80", "100", "85.2925", "R50", "Ø100", "60.2551°", "about 100", "see note"]
    assert "A dimension became lines and text" not in [note.text for note in notes]


def test_a_dimension_is_like_the_programs():
    """It has the same list of parts, which are marked in the same way."""

    def parts(data, sort):
        document = Document.parse(data)
        whole = next(item for item in document.kind(raw.DIMENSION) if item.sort == sort)
        found = [document.elements[number] for number in whole.listed()]
        assert all(part.group_note == (1, whole.number) for part in found)
        return [(part.kind, part.sort, part.style, bool(part.start), bool(part.end)) for part in found]

    names = {"level": 1, "upright": 2, "aligned": 3, "radius": 5, "diameter": 6, "angle": 7}
    made = microcadam.write(sheet(*names))[0]
    theirs = {sort: (DATA / f"MC0100{'24' if sort == 5 else '41'}.XXX").read_bytes() for sort in names.values()}
    for sort, data in theirs.items():
        ours, same = parts(made, sort), parts(data, sort)
        # Ours have no gap beside what's measured.
        assert [part[:3] for part in ours] == [part[:3] for part in same]
        assert ours[1:3] == same[1:3]


def test_an_angle_with_its_text_beside_it():
    drawing = oldcad.read(DATA.parent / "technobox-cad4-win" / "DIMS2.TCD")
    before, after = (dimensions_in(item) for item in (drawing, microcadam.read(microcadam.write(drawing)[0])))
    assert sorted(size for size, _ in after) == sorted(size for size, _ in before)


def test_set_loses_what_is_gone():
    before = fine("group-set")
    gone = before.groups[0].members[0]
    written, _ = again(replace(before, objects=[item for item in before.objects if item.id != gone]))
    assert written.groups[0].name == "PARTS"
    assert written.groups[0].members == before.groups[0].members[1:]


def test_symbol_can_change_and_go():
    before = fine("ditto")
    (part,) = before.symbols
    changed = replace(part, children=[*part.children[1:], line()])
    written, notes = again(replace(before, symbols=[changed]))
    assert notes == []
    assert written.symbols[0].id == part.id
    assert len(written.symbols[0].children) == len(part.children)
    rest = [item for item in before.objects if item.word != "ditto"]
    written, notes = again(replace(before, symbols=[], objects=rest))
    assert (written.symbols, notes) == ([], [])


def test_other_unit_makes_a_new_file():
    before = fine("unit-inch")
    written, _ = again(replace(before, unit="mm"))
    assert written.unit == "mm"


def test_other_formats_look_the_same():
    raster_size = 300, 300
    for name in ("tigercad/funnel-shelf/funnel-shelf.tgc", "xcad/windpump.xdr", "minicad-mac-1/plate.mcd"):
        original = oldcad.read(DATA.parent / name)
        written, _ = again(original)
        assert len(list(written.walk())) >= len(original.objects) / 2
        assert raster.draw(written, raster_size)[0].getbbox()


def test_does_not_need_much_memory():
    original = oldcad.read(DATA.parent / "draftchoice" / "testsheet.dch")
    tracemalloc.start()
    data, _ = microcadam.write(original)
    microcadam.read(data)
    most = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    assert most < 60e6


def test_too_much_for_the_program_is_refused():
    lines = [Line([(0, n), (1, n + 0.5)], PEN) for n in range(12000)]
    with pytest.raises(FormatError):
        microcadam.write(drawing(*lines))
