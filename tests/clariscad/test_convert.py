"""Claris CAD files as general drawings, and drawings as Claris CAD files.

The positions are the ones that were typed or drawn, from the list beside the files. They're in
inches from the top left of the sheet, with y going down.
"""

import itertools
import math
import struct
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import clariscad
from oldcad.formats.clariscad import document as raw
from oldcad.formats.clariscad.document import Document
from oldcad.formats.clariscad.write import turned_box
from oldcad.model.buildings import Wall
from oldcad.model.drawing import Drawing, Layer, Object
from oldcad.model.shapes import Arc, Area, Bezier, Colour, Ellipse, Fill, Line, Marker, Outline, Pen, Text
from oldcad.shared import curves
from oldcad.shared.macfile import MacFile
from oldcad.shared.ruling import ruled
from tests.dimension_sheet import found as dimensions_in
from tests.dimension_sheet import sheet

DATA = Path(__file__).parents[1] / "data" / "claris-cad"
FILES = [path for folder in (DATA, DATA / "fine") for path in sorted(folder.glob("*.c[as][dt].bin"))]
HEIGHT = 10.6
BLACK = Colour(1, (0, 0, 0))
PEN = Pen(width=0.1, on_paper=True, colour=BLACK)


def sample(name):
    return oldcad.read(DATA / f"{name}.bin")


def fine(name):
    return sample(f"fine/{name}.cad")


def down(points, height=HEIGHT):
    return [(round(x, 2), round(height - y, 2)) for x, y in points]


def shapes(name):
    return [item.shapes[0] for item in fine(name).objects]


def from_line(point, a, b):
    """How far a point is from the line between two others."""
    along = [q - p for p, q in zip(a, b, strict=True)]
    share = sum(d * (z - p) for d, z, p in zip(along, point, a, strict=True)) / sum(d * d for d in along)
    share = min(1, max(0, share))
    return math.dist(point, [p + share * d for p, d in zip(a, along, strict=True)])


def black(width):
    return Pen(width=width, on_paper=True, colour=BLACK)


@pytest.mark.parametrize(
    ("name", "lines"),
    [
        ("ln-base", [[(1, 1), (4, 1)]]),
        ("ln-moved", [[(1, 2), (4, 2)]]),
        ("ln-vert", [[(1, 1), (1, 4)]]),
        ("ln-45", [[(1, 4), (4, 1)]]),
        ("ln-rev", [[(4, 1), (1, 1)]]),
        ("ln-two", [[(1, 1), (4, 1)], [(1, 2), (4, 2)]]),
        ("ln-deleted", [[(1, 1), (4, 1)]]),
        ("ln-dash", [[(1, 1), (4, 1)]]),
        ("ln-arrst", [[(1, 1), (4, 1)]]),
        ("ln-arrend", [[(1, 1), (4, 1)]]),
        ("ln-scaled50", [[(1.75, 1), (3.25, 1)]]),
        ("ln-origin", [[(1, 1), (4, 1)]]),
        ("rect", [[(1, 1), (4, 1), (4, 3), (1, 3)]]),
        ("square", [[(1, 1), (3, 1), (3, 3), (1, 3)]]),
        ("order-two", [[(1, 1), (4, 1), (4, 3), (1, 3)], [(2, 2), (5, 2), (5, 4), (2, 4)]]),
        ("order-toback", [[(2, 2), (5, 2), (5, 4), (2, 4)], [(1, 1), (4, 1), (4, 3), (1, 3)]]),
        ("freehand", [[(1, 1), (3, 2)]]),
        ("poly-3", [[(1, 1), (3, 1), (3, 3)]]),
        ("poly-4", [[(1, 1), (3, 1), (3, 3), (1, 3)]]),
        ("poly-cl", [[(1, 1), (3, 1), (3, 3)]]),
        ("layer-two", [[(1, 1), (4, 1)], [(1, 2), (4, 2)]]),
    ],
)
def test_lines_are_where_they_were_drawn(name, lines):
    assert [down(shape.points) for shape in shapes(name)] == lines


def test_closed_and_open_polygons():
    assert [shapes(name)[0].closed for name in ("poly-3", "poly-4", "poly-cl", "rect")] == [False, False, True, True]


def test_arrows_are_at_the_right_end():
    assert shapes("ln-arrst")[0].ends == ("arrow", "")
    assert shapes("ln-arrend")[0].ends == ("", "arrow")


def test_pens_have_the_widths_from_the_menu():
    widths = {name: shapes(name)[0].pen.width for name in ("ln-base", "ln-w035", "ln-w070", "ln-w064in", "rect-w070")}
    expected = {"ln-base": 0.1, "ln-w035": 0.35, "ln-w070": 0.7, "ln-w064in": 0.064 * 25.4, "rect-w070": 0.7}
    assert widths == pytest.approx(expected, abs=0.001)


@pytest.mark.parametrize(("name", "radius"), [("circ-r1", 1), ("circ-r2", 2)])
def test_circles(name, radius):
    (circle,) = shapes(name)
    assert isinstance(circle, Arc)
    assert down([circle.centre]) == [(3, 3)]
    assert circle.radius == pytest.approx(radius, abs=1e-4)


@pytest.mark.parametrize(
    ("name", "centre", "radii", "start", "sweep"),
    [
        ("arc-90", (3, 3), (1, 1), 90, -90),
        ("arc-180", (3, 3), (1, 1), 180, -180),
        ("ellarc", (1, 3), (3, 2), 90, -90),
        ("ellipse", (2.5, 2), (1.5, 1), 0, 360),
    ],
)
def test_arcs_and_ellipses(name, centre, radii, start, sweep):
    (shape,) = shapes(name)
    assert down([shape.centre]) == [centre]
    found = (shape.radius, shape.radius) if isinstance(shape, Arc) else shape.radii
    assert found == pytest.approx(radii, abs=1e-3)
    assert math.degrees(shape.start) == pytest.approx(start, abs=0.01)
    assert math.degrees(shape.end - shape.start) == pytest.approx(sweep, abs=0.01)


@pytest.mark.parametrize(
    ("name", "points"),
    [
        ("spline", [(1, 3), (2, 1), (3, 3), (4, 1)]),
        ("spline-6", [(1, 4), (2, 1), (3, 3), (4, 1), (5.5, 2), (6.5, 4)]),
    ],
)
def test_a_spline_is_the_curve_that_the_program_drew(name, points):
    (item,) = fine(name).objects
    (curve,) = item.shapes
    assert isinstance(curve, Bezier)
    assert down(curve.points[::3]) == points
    flat = curves.flatten(curve, 1e-4)
    for point in item.drawn[0].points:
        assert min(from_line(point, a, b) for a, b in itertools.pairwise(flat)) < 1e-3


def test_a_hexagon():
    (shape,) = shapes("regpoly")
    centre = 3, HEIGHT - 3
    assert len(shape.points) == 6
    assert [math.dist(centre, point) for point in shape.points] == pytest.approx([2 / math.sqrt(3)] * 6, abs=1e-3)


def test_a_turned_rectangle():
    (shape,) = shapes("rect-rotated")
    a, b, c, d = shape.points
    assert [math.dist(a, b), math.dist(b, c)] == pytest.approx([3, 2], abs=1e-3)
    assert math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) == pytest.approx(19, abs=1)
    assert down([d]) == [(1, 3)]


def test_everything_turned_together():
    flat, turned = fine("mix").objects, fine("mix-turned").objects
    assert [item.word for item in turned] == [item.word for item in flat]
    (a, b), (c, d) = flat[0].shapes[0].points, turned[0].shapes[0].points
    angle = math.atan2(d[1] - c[1], d[0] - c[0]) - math.atan2(b[1] - a[1], b[0] - a[0])
    assert math.degrees(angle) == pytest.approx(-14, abs=0.1)

    def ways(points):
        return [(x - points[0][0], y - points[0][1]) for x, y in points]

    def turned_way(x, y):
        return x * math.cos(angle) - y * math.sin(angle), x * math.sin(angle) + y * math.cos(angle)

    # The program turns each of them about a place of its own.
    for old, new in zip(flat, turned, strict=True):
        for one, other in zip(old.shapes, new.shapes, strict=True):
            if isinstance(one, Line):
                expected = [turned_way(*way) for way in ways(one.points)]
                assert ways(other.points) == [pytest.approx(way, abs=0.001) for way in expected]
            if isinstance(one, Text):
                assert other.angle == pytest.approx(angle, abs=1e-3)
                assert other.length == pytest.approx(one.length, abs=0.5)
            if isinstance(one, Arc):
                assert other.radius == pytest.approx(one.radius, abs=1e-3)
                assert other.end - other.start == pytest.approx(one.end - one.start, abs=1e-3)


@pytest.mark.parametrize("name", ["mix-turned", "text-para-turned", "ellipse-turned", "rect-rotated"])
def test_turned_things_are_written_as_the_program_does(name):
    """The box around it and the place of its corners, which it gets lost in if they're wrong."""
    for item in fine(name).objects:
        record = item.source
        if isinstance(record, list) or not record.turn or record.kind not in (raw.TEXT, raw.RECTANGLE, raw.OVAL):
            continue
        angle, (top, left, bottom, right) = record.turn
        half = item.shapes[0].pen.width * 72 / 25.4 / 2 if record.pen else 0
        x, y = record.box[1] + half, record.box[0] + half
        flat = x + left, y + top, x + right, y + bottom
        middle = (flat[0] + flat[2]) / 2, (flat[1] + flat[3]) / 2
        _, chunk = turned_box(flat, middle, angle)
        ours, theirs = (struct.unpack_from(">7i", data, 4) for data in (chunk, record.chunk))
        assert ours == pytest.approx(theirs, abs=16)


def test_a_wall():
    (item,) = fine("wall-1").objects
    assert isinstance(item.trade, Wall)
    assert item.trade.thickness == pytest.approx(0.125)
    assert item.trade.length == pytest.approx(3, abs=1e-4)


def test_text():
    found = {name: fine(name).objects[0].shapes[0] for name in ("text-abc", "text-abd", "txt-24pt", "txt-times")}
    assert [text.text for text in found.values()] == ["ABC", "ABD", "ABC", "ABC"]
    assert [text.font for text in found.values()] == ["Geneva 12", "Geneva 12", "Geneva 24", "Times 12"]
    assert [fine(name).objects[0].shapes[0].bold for name in ("txt-bold", "txt-ital")] == [True, False]
    assert fine("txt-ital").objects[0].shapes[0].slant
    assert fine("text-2line").objects[0].shapes[0].text == "ABC\nDEF"
    words = fine("text-para").objects[0].shapes[0].text.split()
    assert " ".join(words) == "Words that wrap inside a paragraph box two inches wide."


def test_dimensions_say_what_the_program_does():
    dimension = fine("dim-lin").objects[1]
    assert dimension.word == "linear dimension"
    assert dimension.shapes[0].text == "3.000"
    assert math.dist(*dimension.shapes[0].places[:2]) == pytest.approx(3, abs=1e-3)
    assert fine("dim-radius").objects[1].word == "radius"
    assert fine("dim-diam").objects[1].word == "diameter"


def test_colours_and_patterns():
    (area,) = shapes("col-redblue")
    assert area.fill.colour.rgb == (0xDD, 8, 6)
    assert area.pen.colour.rgb == (0, 0, 0xD4)
    assert shapes("rect-fill2")[0].fill == Fill(BLACK)
    assert 0.5 < shapes("rect-fill1")[0].fill.cover < 1


def test_layers():
    names = [[(layer.name, layer.visible) for layer in fine(name).layers.values()] for name in ("layer-renamed",)]
    assert names == [[("Layer#1", True), ("DETAIL", True)]]
    assert [layer.visible for layer in fine("layer-hidden").layers.values()] == [True, False]
    assert [item.layer for item in fine("layer-two").objects] == [1, 2]


def test_rulers():
    four_feet = fine("ln-ruler-4ft")
    assert (four_feet.unit, four_feet.layers[1].scale) == ("ft", 48)
    (line,) = four_feet.objects[0].shapes
    assert math.dist(*line.points) == pytest.approx(12, abs=1e-3)
    screen = sample("seed-drying-screen.cad")
    assert screen.layers[1].scale == 3
    sizes = [
        (max(x for x, _ in points) - min(x for x, _ in points), max(y for _, y in points) - min(y for _, y in points))
        for points in (item.shapes[0].points for item in screen.objects[:2])
    ]
    assert sizes == [pytest.approx((16, 12), abs=0.01), pytest.approx((13, 9), abs=0.01)]


def test_many_circles():
    circles = shapes("many-200")
    assert len(circles) == 200
    centres = {
        (round((x - 0.5) / 0.375, 2), round((HEIGHT - y - 0.5) / 0.375, 2)) for x, y in (c.centre for c in circles)
    }
    assert centres == {(x, y) for x in range(20) for y in range(10)}


def test_an_id_and_a_library():
    assert sample("line-id.cad").objects[0].attributes["ID"].value == 7
    library = sample("library.cad")
    assert [(group.name, group.members) for group in library.groups] == [("Panel", [library.objects[0].id])]


def test_a_group_and_a_hatch():
    (group,) = fine("ln-two-grp").objects
    assert [down(child.shapes[0].points) for child in group.children] == [[(1, 1), (4, 1)], [(1, 2), (4, 2)]]
    assert len(sample("hatch.cad").objects[1].children) == 40


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.name)
def test_nothing_changes(path):
    data = path.read_bytes()
    assert Document.parse(data).to_bytes() == data
    drawing = clariscad.read(data)
    assert not drawing.problem
    assert clariscad.write(drawing) == (data, [])


def test_a_bare_data_fork():
    path = DATA / "fine" / "mix.cad.bin"
    bare = MacFile.parse(path.read_bytes(), (b"CAD2",)).data
    assert clariscad.accepts(bare)
    drawing = clariscad.read(bare)
    whole = clariscad.read(path.read_bytes())
    assert [item.shapes for item in drawing.objects] == [item.shapes for item in whole.objects]


@pytest.mark.parametrize("name", ["line-picture.pict.bin", "fine/mix-pict.pict.bin", "fine/mix-macdraw.md2.bin"])
def test_other_files_from_the_program_are_not_drawings(name):
    data = (DATA / name).read_bytes()
    assert not clariscad.accepts(data)
    assert not clariscad.accepts(data[128:])


@pytest.mark.parametrize("name", ["mix", "text-para", "layer-two", "spline"])
def test_damaged_files(name):
    data = (DATA / "fine" / f"{name}.cad.bin").read_bytes()
    size = 128 + int.from_bytes(data[83:87], "big")
    for end in range(0, size, 97):
        for tolerant in (False, True):
            try:
                clariscad.read(data[128:end], tolerant)
            except oldcad.FormatError:
                pass
    for place in range(128, size, 13):
        for value in (0, 255):
            broken = bytearray(data)
            broken[place] = value
            try:
                clariscad.read(bytes(broken), tolerant=True)
            except oldcad.FormatError:
                pass


def test_half_a_file_gives_its_first_objects():
    data = MacFile.parse((DATA / "fine" / "many-200.cad.bin").read_bytes(), (b"CAD2",)).data
    source = Document.parse(data)
    start = len(data) - len(source.end) - 32 * 200
    drawing = clariscad.read(data[: start + 32 * 50], tolerant=True)
    assert len(drawing.objects) == 50
    assert drawing.problem
    with pytest.raises(oldcad.FormatError):
        clariscad.read(data[: start + 32 * 50])


def test_changing_one_thing_keeps_the_rest():
    drawing = fine("mix")
    before = [(item.word, item.shapes, item.drawn) for item in drawing.objects]
    records = [item.source for item in drawing.objects]
    drawing.objects[0].shapes[0].points[1] = (4, 10)
    drawing.objects.append(Object(900, "line", 1, shapes=[Line([(1, 1), (2, 1)], PEN)]))
    data, notes = clariscad.write(drawing)
    assert not notes
    found = clariscad.read(data)
    assert [(item.word, item.shapes, item.drawn) for item in found.objects[1:-1]] == before[1:]
    kept = [item.source for item in found.objects[1:-1]]
    for old, new in zip(records[1:], kept, strict=True):
        pairs = zip(old, new, strict=True) if isinstance(old, list) else [(old, new)]
        assert all(a.data[:24] == b.data[:24] and a.text == b.text for a, b in pairs)
    assert found.objects[0].shapes[0].points[1] == pytest.approx((4, 10), abs=1e-4)
    # What it's drawn with is still in there, too.
    assert found.source.file.resources == drawing.source.file.resources


def test_the_library_follows_its_objects():
    drawing = sample("library.cad")
    drawing.objects.insert(0, Object(900, "line", 1, shapes=[Line([(1, 1), (2, 1)], PEN)]))
    found = clariscad.read(clariscad.write(drawing)[0])
    assert [(group.name, group.members) for group in found.groups] == [("Panel", [found.objects[1].id])]
    del drawing.objects[1]
    data, notes = clariscad.write(drawing)
    assert not clariscad.read(data).groups
    assert notes


def new(*shapes, unit="in", **settings):
    objects = [Object(number, "thing", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return Drawing("Test", objects, unit, layers={1: Layer(1, BLACK, "Things", **settings)})


def written(drawing):
    data, notes = clariscad.write(drawing)
    return clariscad.read(data), [note.text for note in notes]


def test_a_new_file_has_every_kind_of_shape():
    red = Colour(2, (0xDD, 8, 6))
    turned = Ellipse((2, 8), (1.5, 0.7), 0.4, 0, math.tau, black(0.35))
    arc = Ellipse((6, 6), (1, 0.5), 0, 3, -1, PEN)
    text = Text((3, 2), "Turned", "Times 24", 0.25, 0.15, angle=0.5, bold=True, pen=Pen(colour=red))
    area = Area([[(5, 4), (7, 4), (6, 5)]], Fill(red), PEN)
    line = Line([(5, 3.8), (1, 3)], PEN, ends=("arrow", "arrow"))
    found, notes = written(new(turned, arc, text, area, line, Marker("point", [(1, 1)])))
    assert not notes
    ellipse, part, words, filled, arrows, mark = (item.shapes[0] for item in found.objects)
    assert ellipse.centre == pytest.approx((2, 8), abs=1e-3)
    assert ellipse.radii == pytest.approx((1.5, 0.7), abs=1e-3)
    assert ellipse.angle == pytest.approx(0.4, abs=1e-4)
    assert ellipse.pen.width == pytest.approx(0.35, abs=1e-3)
    assert part.centre == pytest.approx((6, 6), abs=1e-3)
    assert (part.start, part.end) == pytest.approx((3, -1), abs=1e-3)
    assert (words.text, words.font, words.bold, words.pen.colour) == ("Turned", "Times 24", True, red)
    assert words.position == pytest.approx((3, 2), abs=1e-2)
    assert words.angle == pytest.approx(0.5, abs=1e-4)
    assert filled.fill == Fill(red)
    assert filled.boundaries[0] == [pytest.approx(point, abs=1e-4) for point in area.boundaries[0]]
    assert arrows.points == [pytest.approx(point, abs=1e-4) for point in line.points]
    assert arrows.ends == ("arrow", "arrow")
    assert mark.points[0] == pytest.approx((1, 1), abs=1e-4)


@pytest.mark.parametrize("align", ["left", "centre", "right"])
@pytest.mark.parametrize("angle", [0, 0.3, -2])
def test_text_stays_where_it_was(align, angle):
    text = Text(
        (4, 5), "Turned text 12.5", "Geneva 18", 0.1875, 0.1, angle=angle, align=align, underlined=True, pen=PEN
    )
    found, notes = written(new(text))
    words = found.objects[0].shapes[0]
    assert not notes
    assert (words.text, words.align, words.underlined) == (text.text, align, True)
    assert math.remainder(words.angle - angle, math.tau) == pytest.approx(0, abs=1e-4)
    assert words.position == pytest.approx((4, 5), abs=0.03)


def test_colours_of_layers_and_hatches():
    """Its layers have no colours, and its patterns are only dots."""
    red, by_layer = Colour(2, (0xDD, 8, 6)), Colour(by="layer")
    square = [[(1, 1), (3, 1), (3, 3), (1, 3)]]
    drawing = new(
        Line([(0, 0), (1, 1)], Pen(colour=by_layer)),
        Area(square, Fill(by_layer)),
        Area(square, Fill(by_layer, rules=ruled(((0, 5),)))),
    )
    drawing.layers[1] = Layer(1, red, "Red")
    found, notes = written(drawing)
    line, area, *lines = (item.shapes[0] for item in found.objects)
    assert "A filled area became lines" in notes
    assert (line.pen.colour, area.fill) == (red, Fill(red))
    assert len(lines) > 5
    assert {(type(one), one.pen.colour) for one in lines} == {(Line, red)}


@pytest.mark.parametrize("angle", [math.pi / 2, math.pi, -math.pi, 1.5 * math.pi, 2.5 * math.pi, -math.pi / 2])
def test_upright_text(angle):
    """The program garbles text that's a quarter turn anticlockwise or upside down, unless it's a little off."""
    found, notes = written(new(Text((4, 5), "1500 MM", "Geneva 14", 0.15, 0.1, angle=angle, pen=PEN)))
    (item,) = found.objects
    size = item.source.turn[0]
    assert abs(size) <= math.pi - 0.0004
    assert abs(size + math.pi / 2) > 0.0004
    assert math.remainder(item.shapes[0].angle - angle, math.tau) == pytest.approx(0, abs=0.0006)
    assert bool(notes) == (abs(math.remainder(angle + math.pi / 2, math.tau)) > 0.1)


def test_text_has_the_colour_of_its_layer():
    drawing = new(Text((4, 5), "Red", "Geneva 14", 0.15, 0.1, pen=Pen(colour=Colour(by="layer"))))
    drawing.layers[1] = Layer(1, Colour(2, (0xDD, 8, 6)), "Red")
    assert written(drawing)[0].objects[0].shapes[0].pen.colour.rgb == (0xDD, 8, 6)


def test_dashes_can_have_any_length():
    dashes = [(0.5, 0.25), (1, 0.1, 0.3, 0.1, 0.05, 0.1)]
    found, notes = written(new(*(Line([(1, 1), (7, 1)], Pen(colour=BLACK, dashes=sizes)) for sizes in dashes)))
    assert not notes
    for item, sizes in zip(found.objects, dashes, strict=True):
        pen = item.shapes[0].pen
        unit = 1 / 25.4 if pen.on_paper else 1
        assert [size * unit for size in pen.dashes] == pytest.approx(sizes, abs=1e-3)


def test_a_house_gets_a_scale_and_a_ruler():
    found, notes = written(new(Line([(0, 0), (12, 0), (12, 9), (0, 9)], PEN, True), unit="m", scale=100))
    assert not notes
    assert (found.unit, found.layers[1].scale) == ("m", 100)
    assert found.objects[0].shapes[0].points[2] == pytest.approx((12, 9), abs=1e-3)
    found, _ = written(new(Line([(0, 0), (12000, 9000)], PEN), unit="mm"))
    assert found.layers[1].scale == 100
    size = math.dist(*found.objects[0].shapes[0].points)
    assert size * {"mm": 1, "cm": 10, "m": 1000}[found.unit] == pytest.approx(15000, abs=1)


def test_what_does_not_fit_is_moved_and_noted():
    found, notes = written(new(Line([(-3, -3), (3, 3)], PEN), scale=1))
    assert notes == ["Everything was moved to be on the paper"]
    assert math.dist(*found.objects[0].shapes[0].points) == pytest.approx(6 * math.sqrt(2), abs=1e-3)


def test_only_layers_with_something_on_them_are_written():
    drawing = new(Line([(0, 0), (1, 1)], PEN))
    drawing.layers |= {number: Layer(number, BLACK, f"Layer {number}") for number in range(2, 300)}
    drawing.objects.append(Object(50, "line", 299, shapes=[Line([(1, 0), (0, 1)], PEN)]))
    found, _ = written(drawing)
    assert [layer.name for layer in found.layers.values()] == ["Things", "Layer 299"]
    assert [item.layer for item in found.objects] == [1, 2]


def test_a_drawing_from_another_program():
    shed = oldcad.read(DATA.parent / "draftchoice" / "shed.dch")
    assert shed.program == "DraftChoice"
    found, notes = written(shed)
    assert found.unit == "m"
    assert "A dimension became lines and text" in notes
    assert len(found.objects) >= len(shed.objects)


@pytest.mark.parametrize("drawn", [True, False])
def test_every_kind_of_dimension(drawn):
    drawing, notes = written(sheet(drawn=drawn))
    texts = [text for _, text in dimensions_in(drawing)]
    assert texts == ["100", "80", "100", "85.2925", "R50", "Ø100", "60.2551°", "about 100", "see note"]
    assert "A dimension became lines and text" not in notes


def test_the_lines_of_a_dimension_are_in_the_programs_order():
    """It finds them by their place when somebody moves the text."""

    def numbers(data):
        records = [record for layer in Document.parse(data).layers for record in layer.records]
        first, last = (next(i for i, r in enumerate(records) if r.kind == kind) for kind in (raw.START, raw.END))
        return [struct.unpack_from(">f", record.data, 28)[0] for record in records[first + 1 : last]]

    for kind, name in (("level", "dim-lin"), ("radius", "dim-radius"), ("diameter", "dim-diam")):
        ours = numbers(clariscad.write(sheet(kind))[0])
        theirs = numbers((DATA / "fine" / f"{name}.cad.bin").read_bytes())
        assert ours == theirs


def test_a_dimension_too_small_to_see():
    _, notes = written(oldcad.read(DATA.parent / "draftchoice" / "angle-far.dch"))
    assert "A curve too small to see was left out" in notes


def test_rounded_corners_are_curves():
    (outline,) = shapes("rrect")
    assert isinstance(outline, Outline)
    radii = [part.radii for part in outline.parts if isinstance(part, Ellipse)]
    assert radii == [pytest.approx((13.5 / 72, 13.5 / 72), abs=1e-6)] * 4


def test_a_changed_wrapper_says_the_new_sizes():
    data = clariscad.write(new(Line([(0, 0), (1, 1)], PEN)))[0]
    file = MacFile.parse(data, (b"CAD2",))
    assert len(data) % 128 == 0
    assert file.header[65:73] == b"CAD2CCAD"
    assert (b"Dinf", 256) in file.resources
    assert replace(file).to_bytes() == data
