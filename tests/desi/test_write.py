"""Drawings saved for DESI-III. The program opened files like these and plotted them right."""

import math
import struct
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import desi
from oldcad.formats.desi import document as raw
from oldcad.formats.desi.document import Document
from oldcad.formats.desi.letters import SLANT
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Bezier, Colour, Dimension, Ellipse, Fill, Line, Pen, Place, Reference, Text
from oldcad.shared import dimensions, raster
from oldcad.shared.ruling import ruled
from tests.dimension_sheet import found, sheet

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "desi-iii"
FILES = sorted(MINE.rglob("*.DIN"))
WHITE, BLACK, RED = (Colour(rgb=rgb) for rgb in ((255, 255, 255), (0, 0, 0), (255, 0, 0)))
near = pytest.approx


def made(*shapes, unit="mm", **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, unit, **more)


def written(drawing):
    data, notes = desi.write(drawing)
    document = Document.parse(data)
    assert document.to_bytes() == data and len(document.end) == 360
    for page in document.sheets:
        last = len(page.elements)
        if page.header.first > 1:
            continue  # as it's one that the program numbered
        assert (page.header.first, page.header.last, page.header.count) == (min(last, 1), last, last)
        links = [struct.unpack_from("<2i", element.data, 4) for element in page.elements]
        assert links == [(number - 1, (number + 1) % (last + 1)) for number in range(1, last + 1)]
    return document, [note.text for note in notes]


def elements(*shapes, **more):
    return written(made(*shapes, **more))[0].sheets[0].elements


def one_of_each():
    """Areas of every kind, and a long line."""
    pen, red = Pen(colour=WHITE), Fill(RED)

    def box(x, y):
        return [(x, y), (x + 60, y), (x + 60, y + 40), (x, y + 40)]

    def ring(x, y, count=50):
        turns = [number / count * math.tau for number in range(count)]
        return [(x + 25 * math.cos(turn), y + 25 * math.sin(turn)) for turn in turns]

    def hatch(*angles, apart=4):
        return Fill(RED, rules=ruled((math.radians(angle), apart) for angle in angles))

    def circle(x, y):
        return Arc((x, y), 25, 0, math.tau, pen)

    def ellipse(x, y):
        return Ellipse((x, y), (30, 15), 0.4, 0, math.tau, pen)

    return made(
        Area([box(20, 20)], hatch(0), pen),
        Area([box(100, 20)], hatch(90), pen),
        Area([box(180, 20)], hatch(45, 135), pen),
        Area([box(260, 20)], hatch(30, apart=6)),
        Area([circle(50, 110)], hatch(45), pen),
        Area([ellipse(120, 110)], hatch(45), pen),
        Area([ring(210, 110)], hatch(45), pen),
        Area([ring(290, 110)], red),
        Area([circle(50, 180)], red, pen),
        Area([ellipse(120, 180)], red, pen),
        Area([ring(210, 180, 12)], red, pen),
        Area([box(270, 160)], red),
        Line([(x, 230 + 20 * math.sin(x / 9)) for x in range(20, 360)], pen),
        paper=(0, 0, 0),
        sheets=[model.Sheet("A3", (420, 297), "mm")],
    )


def ink(drawing):
    found = raster.draw(drawing, (200, 150))[0].convert("L").histogram()
    return 1 - max(found) / sum(found)


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.name)
def test_unchanged(path):
    data = path.read_bytes()
    assert desi.write(desi.read(data)) == (data, [])


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.name)
def test_from_the_shapes_alone(path):
    drawing = replace(oldcad.read(path), source=None)
    document, _ = written(drawing)
    again = desi.read(document.to_bytes())
    assert (again.unit, again.front) == (drawing.unit, drawing.front)
    assert ink(again) == near(ink(drawing), abs=0.003)


def test_the_program_keeps_all_of_it():
    """It imported what we wrote and saved it again."""
    (ours,), (theirs,) = (
        written(one_of_each())[0].sheets,
        Document.parse((MINE / "written/ALL.DIN").read_bytes()).sheets,
    )
    assert [element.data[12:] for element in ours.elements] == [element.data[12:] for element in theirs.elements]
    assert {element.data[:4] for element in theirs.elements} == {bytes([2, 0, 0, 0])}  # the second in its database
    assert (ours.header.name, ours.header.sheet) == (theirs.header.name, theirs.header.sheet)


def test_changed():
    """Only what's changed gets new records."""
    path = MINE / "DIMS2.DIN"
    drawing, before = oldcad.read(path), Document.parse(path.read_bytes())
    drawing.objects[1].shapes = [Line([(400, 50), (470, 50)], drawing.objects[1].shapes[0].pen)]
    del drawing.objects[2]
    document, notes = written(drawing)
    old, new = before.sheets[0].elements, document.sheets[0].elements
    assert not notes and [one.data[12:] for one in new[2:]] == [one.data[12:] for one in old[3:]]
    assert (new[1].second, new[1].third, new[1].width) == ((400, 50), (470, 50), old[1].width)
    assert document.sheets[0].header.data[46:78] == before.sheets[0].header.data[46:78]


def test_a_changed_drawing_keeps_its_symbols():
    path = MINE / "PLACED.DIN"
    drawing, before = oldcad.read(path), Document.parse(path.read_bytes())
    del drawing.objects[0]
    document, _ = written(drawing)
    assert document.sheets[0].to_bytes() == before.sheets[0].to_bytes()
    assert len(document.sheets[1].elements) == 8


def test_new_shapes():
    square = [(0, 0), (4, 0), (4, 2), (0, 2)]
    found = elements(
        Line([(0, 0), (1, 1)], Pen(colour=RED)),
        Line(square, Pen(), True),
        Arc((2, 1), 1, 0, math.tau, Pen()),
        Arc((2, 1), 1, math.pi / 2, 0, Pen()),
        Ellipse((2, 1), (1, 2), 0, 0, math.tau, Pen()),
        Area([square], Fill(RED), Pen(colour=RED)),
        Area([square], Fill(RED, rules=ruled(((math.radians(30), 2),)))),
        Text((0, 1), "Hello", "", 0.5, 0.3, math.pi / 2, pen=Pen()),
    )
    kinds = [raw.LINE, raw.CURVE, raw.MORE, raw.ARC, raw.ARC, raw.ELLIPSE]
    kinds += [raw.AREA, *[raw.LINE] * 4, raw.AREA_END, raw.CURVE, raw.MORE]
    kinds += [raw.AREA, *[raw.LINE] * 4, raw.AREA_END, raw.TEXT]
    assert [element.kind for element in found] == kinds
    assert found[0].width == 2 and found[1].width == 10
    assert (found[1].count, found[1].closed, found[1].steps) == (4, 1, 0)
    assert (found[4].start, found[4].sweep) == near((0, math.pi / 2))
    assert found[5].ratio == 0.5 and found[5].turn == near(math.pi / 2)
    assert (found[6].hatch_width, found[6].distance) == (2, near(0.2))  # a solid one is 0.05 less than the width
    assert (found[14].hatch, found[14].hatch_width, found[14].distance) == (30, 2, 2)


def test_hatching_with_lines():
    """The program doesn't plot it in a closed curve, but does between an area's start and end."""
    square, lines = [(0, 0), (4, 0), (4, 2), (0, 2)], Fill(RED, rules=ruled(((0, 2),)))
    found = [element.kind for element in elements(Area([square], lines, Pen()))]
    assert found == [raw.AREA, *[raw.LINE] * 4, raw.AREA_END, raw.CURVE, raw.MORE]
    circle = Arc((0, 0), 3, 0, math.tau, Pen())
    (round_one,) = elements(Area([circle], lines, Pen()))
    assert (round_one.kind, round_one.hatch_width, round_one.distance) == (raw.ARC, 2, 2)


def test_many_points():
    """There can't be more than 17 in one object."""
    points = [(x, x % 2) for x in range(40)]
    found = elements(Line(points, Pen()))
    assert [element.count for element in found[::2]] == [17, 17, 8]
    for one, other in zip(found[:4:2], found[1:4:2], strict=True):
        ninth = struct.unpack_from("<2f", one.data, 106)  # which the program has in both records
        assert ninth == struct.unpack_from("<2f", other.data, 106)
        assert ninth != (0, 0)
    (item,) = desi.read(desi.write(made(Line(points[:17], Pen())))[0]).objects
    assert item.shapes[0].points == [near(point, abs=1e-5) for point in points[:17]]
    ring = [(math.cos(turn / 50 * math.tau), math.sin(turn / 50 * math.tau)) for turn in range(50)]
    (area,) = desi.read(desi.write(made(Area([ring], Fill(RED))))[0]).objects
    assert area.word == "area" and ink(desi.read(desi.write(made(Area([ring], Fill(RED))))[0])) > 0.2


def test_symbols():
    """A file only has one drawing, as the program doesn't import more, so what's in a symbol goes in there."""
    drawing = replace(oldcad.read(MINE / "PLACED.DIN"), source=None)
    (sheet,) = written(drawing)[0].sheets
    assert sheet.header.name == "mpt=Placed"
    lines, circles = ([one for one in sheet.elements if one.kind == kind] for kind in (raw.LINE, raw.ARC))
    assert (len(lines), len(circles)) == (36, 9)
    found = {(round(one.third[0], 1), round(one.third[1], 1)): one.radius for one in circles}
    assert found[55, 55] == near(3) and found[110, 60] == near(6) and found[195, 55] == near(3)


def test_a_new_symbol_in_a_file_that_has_some():
    drawing = oldcad.read(MINE / "PLACED.DIN")
    line = model.Object(500, "", 1, shapes=[Line([(0, 0), (10, 5)], Pen())])
    drawing.symbols.append(model.Object(501, "symbol", name="A very long name for one", children=[line]))
    place = Place.at((30, 20), (2, 2), math.pi / 6, mirrored=True)
    drawing.objects.append(model.Object(502, "", 1, shapes=[Reference("", place, 501)], view=1))
    document, _ = written(drawing)
    assert [sheet.header.name for sheet in document.sheets] == ["mpt=Part", "mpt=Placed", "mpt=A very long name"]
    found = desi.read(document.to_bytes()).objects[-1].shapes[0].place
    assert found.point((10, 5)) == near(place.point((10, 5)), abs=1e-4)


@pytest.mark.parametrize("align", ["left", "centre", "right"])
@pytest.mark.parametrize("slant", [0, SLANT])
def test_texts_stay_where_they_are(align, slant):
    drawing = oldcad.read(MINE / "TEXTS.DIN")
    (text,) = drawing.objects[3].shapes
    text = replace(text, align=align, angle=0.3, slant=slant)
    drawing = replace(
        drawing, source=None, objects=[replace(drawing.objects[3], shapes=[text], drawn=None, source=None)]
    )
    found = desi.read(desi.write(drawing)[0])
    frame = raster.frame(drawing)
    size = 900, 640
    ours, theirs = (raster.render(one, size, (1.5, 1.5), 0.5, frame).convert("L") for one in (drawing, found))
    assert ours.getbbox() and ours.getbbox() == near(theirs.getbbox(), abs=1)


def test_letters():
    found = elements(Text((0, 0), "ą (5)\\^ _☃", "", 5, 3, pen=Pen()))
    assert found[0].text == "ą (5)/' -?"
    _, notes = written(made(Text((0, 0), "(5)☃", "", 5, 3, pen=Pen())))
    assert "Brackets become a frame around what's in them" in notes
    assert "DESI-III doesn't have some of the letters" in notes


def test_a_white_line_on_black_paper():
    document, _ = written(made(Line([(0, 0), (100, 50)], Pen(colour=WHITE)), paper=(0, 0, 0)))
    assert document.sheets[0].elements[0].width == 10
    assert ink(desi.read(document.to_bytes())) > 0


def test_a_black_line_on_white_paper():
    assert ink(desi.read(desi.write(made(Line([(0, 0), (100, 50)], Pen(colour=BLACK))))[0])) > 0


def test_layers():
    layers = {number: model.Layer(number, WHITE, f"Layer {number}", number != 3) for number in range(1, 41)}
    objects = [model.Object(number, "", number, shapes=[Line([(0, 0), (number, 9)], Pen())]) for number in layers]
    document, notes = written(model.Drawing("test", objects, "mm", (0, 0, 0), layers=layers))
    header = document.sheets[0].header
    assert any("only has 32 layers" in note for note in notes)
    assert header.layer_names[:2] == ["Layer 1", "Layer 2"]
    active, picked, seen, used = header.masks
    assert (active, seen, used) == (1, 0, 2**32 - 1) and picked == 2**32 - 1 - 4


def test_a_curve_keeps_its_way():
    points = [(0, 0), (30, 60), (70, -60), (100, 0)]
    drawing = made(Bezier(points, Pen()))
    found = desi.read(desi.write(drawing)[0])
    assert ink(found) == near(ink(drawing), abs=0.02) and ink(found) > 0


@pytest.mark.parametrize(
    "path",
    [
        "gammacad/steam-engine.dxf",
        "jw-cad",
        "macdraft-1/circd.bin",
        "student-cad2/formen.zei",
        "technobox-cad4-win/SCALE.TCD",
        "turbocad-4/tree-bench-moved.tcw",
    ],
)
def test_other_programs(path):
    path = DATA / path
    if path.is_dir():
        path = next(one for one in sorted(path.iterdir()) if one.suffix in (".jww", ".jwc"))
    drawing = oldcad.read(path)
    document, _ = written(drawing)
    assert ink(drawing) > 0 and ink(desi.read(document.to_bytes())) > 0


@pytest.mark.parametrize("drawn", [True, False])
def test_every_kind_of_dimension(drawn):
    data, notes = desi.write(sheet(drawn=drawn))
    texts = [text for _, text in found(desi.read(data))]
    assert texts == ["100", "80", "100", "R50", "φ100", "60.2551°", "about 100", "see note"]
    assert "A dimension became lines and text" in [note.text for note in notes]  # the one at an angle of its own


@pytest.mark.parametrize("name", ["DIMS2", "written/ANGLES", "written/WAYS"])
def test_dimensions_are_made_again_as_they_were(name):
    original, before = (oldcad.read(MINE / f"{name}.DIN") for _ in range(2))
    original.source = None
    for item in original.everything():
        for shape in item.shapes:
            if isinstance(shape, Dimension):
                shape.style = None
    data, _ = desi.write(original)
    were, now = (
        [item for item in drawing.everything() if any(isinstance(shape, Dimension) for shape in item.shapes)]
        for drawing in (before, desi.read(data))
    )
    assert len(were) > 4
    were = [item for item in were if item.shapes[0].text != "φ60"]  # whose line is away from its circle, so it stays
    for new, old in zip(now, were, strict=True):
        assert new.shapes[0].text == old.shapes[0].text
        one, other = (next(shape for shape in item.drawn if isinstance(shape, Text)) for item in (new, old))
        assert math.dist(dimensions.middle_of(one), dimensions.middle_of(other)) < other.height
        assert sum(isinstance(shape, Area) for shape in new.drawn) == sum(
            isinstance(shape, Area) for shape in old.drawn
        )


def test_a_dimension_in_a_scaled_view_says_its_real_size():
    data, _ = desi.write(oldcad.read(DATA / "turbocad-4" / "workshop.tcw"))
    assert [text for _, text in found(desi.read(data))] == ["3700.00", "2900.00", "1600.00"] * 2
