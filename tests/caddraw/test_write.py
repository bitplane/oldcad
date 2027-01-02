"""Drawings that oldcad made or changed, saved for CAD/DRAW. The program opened files like these and saved them again."""

import math
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import caddraw
from oldcad.formats.caddraw import document as raw
from oldcad.formats.caddraw import tables
from oldcad.formats.caddraw.document import Document
from oldcad.formats.malzkassner.convert import spline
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
    Lines,
    Marker,
    Outline,
    Pen,
    Place,
    Reference,
    Text,
)
from oldcad.model.solids import Mesh
from oldcad.shared import raster
from oldcad.shared.ruling import ruled
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data"
OURS = DATA / "cad-draw"
DRAWINGS = sorted(OURS.rglob("*.mpg"))
PEN = Pen(width=0.5, on_paper=True)
RED, WHITE, BLACK = (Colour(rgb=rgb) for rgb in ((255, 0, 0), (255, 255, 255), (0, 0, 0)))
A4 = {"sheets": [model.Sheet("", (210, 297), "mm")], "views": {1: model.View(origin=(0, 297))}}
near = pytest.approx


def made(*shapes, unit="mm", **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    if "views" in more:
        for item in objects:
            item.view = 1
    return model.Drawing("test", objects, unit, **more)


def written(drawing):
    data, notes = caddraw.write(drawing)
    assert oldcad.identify(data) == [oldcad.FORMATS["caddraw"]]
    document = Document.parse(data)
    boxes = [record.box for record in document.records]
    said = raw.PAPER.unpack_from(document.head, raw.PAPER_AT)
    if boxes:
        lefts, bottoms, rights, tops = zip(*boxes, strict=True)
        assert said[4:] == (min(lefts), min(bottoms), max(rights), max(tops))
    assert said[3] == len({record.group for record in document.records} - {0})
    return document, [note.text for note in notes]


def forgotten(path):
    """A drawing without anything of the file that it's from but its shapes."""
    drawing = oldcad.read(path)
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    return drawing


def picture(drawing, size=(400, 400)):
    return raster.draw(drawing, size)[0].convert("L")


# What came from the program.


@pytest.mark.parametrize("path", [*DRAWINGS, OURS / "fine" / "shapes.tvl"], ids=lambda path: path.stem)
def test_an_unchanged_drawing_is_the_same_file(path):
    assert caddraw.write(oldcad.read(path)) == (path.read_bytes(), [])


@pytest.mark.parametrize("path", DRAWINGS, ids=lambda path: path.stem)
def test_a_new_file_looks_the_same(path):
    drawing = forgotten(path)
    drawing.sheets, drawing.views = [], {}
    for item in drawing.objects:
        item.view = None
    after = oldcad.read(caddraw.write(drawing)[0])
    # Where the program puts the text of a dimension is up to it.
    allowed = 2 if any(isinstance(shape, Dimension) for item in drawing.objects for shape in item.shapes) else 0
    before, after = picture(drawing), picture(after)
    if not allowed or before.size == after.size:
        assert before.size == near(after.size, abs=1)
        assert wrong_pixels(before, after.resize(before.size)) <= allowed


@pytest.mark.parametrize(
    "name",
    [
        "corners",
        "circles",
        "ellipses",
        "hole",
        "nested",
        "mixout",
        "widths",
        "styles",
        "fills",
        "modes",
        "hatch",
        "spline",
    ],
)
def test_a_new_file_has_the_same_records(name):
    """What was read is written from the shapes alone, and compared with what the program saved."""
    path = OURS / f"{name}.mpg"
    drawing = forgotten(path)
    for item in drawing.objects:
        item.view = 1
    drawing.sheets, drawing.views = A4["sheets"], A4["views"]
    after, notes = written(drawing)
    before = Document.parse(path.read_bytes())
    assert not notes
    assert (after.scale, after.origin) == (before.scale, before.origin)
    old = {(raw.CIRCLE_ON_THREE): raw.CIRCLE}
    for one, other in zip(after.records, before.records, strict=name != "circles"):
        if other.kind in (raw.RING, raw.CIRCLE_ON_THREE) or name == "ellipses":
            continue
        assert one.kind == old.get(other.kind, other.kind)
        assert one.points == [near(point, abs=1e-6) for point in other.points] or one.kind == raw.CIRCLE
        assert (one.numbers, one.fill, one.line, one.layer) == (other.numbers, other.fill, other.line, other.layer)
        # That of a spline goes round the curve in one and round its points in the other. The program doesn't mind.
        assert one.box == near(other.box, abs=1e-6) or name == "spline"
        if other.fill == tables.FILLED:
            assert one.fill == other.fill  # and there's no line to compare
        elif other.style and name != "styles":
            assert (one.style, one.width) == (2, other.width)
        elif other.style > 2:
            assert (one.style, one.width) == (other.style, other.width)
        if other.fill:
            assert (one.back, one.pattern, one.clear) == (other.back, other.pattern, other.clear) or one.clear
        if other.fill and other.pattern:
            assert one.fore == other.fore


@pytest.mark.parametrize("name", ["dimfont", "dimrad", "dimdia", "dimang"])
def test_a_dimension_is_like_the_program_has_it(name):
    path = OURS / f"{name}.mpg"
    drawing = forgotten(path)
    drawing.sheets, drawing.views = A4["sheets"], A4["views"]
    for item in drawing.objects:
        item.view = 1
    (one,), (other,) = written(drawing)[0].records, Document.parse(path.read_bytes()).records
    assert one.kind == other.kind
    assert "".join(one.texts) == "".join(other.texts)
    assert one.pairs[0] == near(other.pairs[0], abs=1e-6) or name in ("dimrad", "dimdia", "dimfont")
    count = {"dimang": 6, "dimrad": 3, "dimdia": 2}.get(name, 4)
    for place, (mine, theirs) in enumerate(zip(one.points[:count], other.points, strict=False)):
        # An angle also has a point that can be anywhere on its circle, and its sides can have any length.
        if name != "dimang" or place in (0, 4, 5):
            assert mine == near(theirs, abs=1e-6)


def test_only_what_changed_is_different():
    drawing, before = oldcad.read(OURS / "group.mpg"), Document.parse((OURS / "group.mpg").read_bytes())
    drawing.layers[5] = model.Layer(5, BLACK)
    drawing.objects.append(model.Object(999, "line", 5, shapes=[Line([(10, -10), (20, -30)], PEN)]))
    after, notes = written(drawing)
    assert not notes
    assert after.records[:-1] == before.records
    assert after.details == before.details
    new = after.records[-1]
    assert (new.kind, new.layer, new.group, new.width) == (raw.LINE, 4, 0, 0.5)
    assert new.points == [near((-95, 138.5)), near((-85, 118.5))]


def test_changes_at_a_scale():
    drawing = oldcad.read(OURS / "scale50.mpg")
    drawing.objects.append(model.Object(999, "line", 1, shapes=[Line([(0, 0), (500, -50)], PEN)]))
    after, _ = written(drawing)
    assert (after.scale, after.records[-1].points) == (0.02, [near((-105, 148.5)), near((-95, 147.5))])


def test_changes_in_inches():
    drawing = oldcad.read(OURS / "fine" / "minch.mpg")
    drawing.objects.append(model.Object(999, "line", 1, shapes=[Line([(0, 0), (1, -1)], PEN)], view=1))
    after, notes = written(drawing)
    assert not notes
    assert after.records[-1].points == [near((-105, 148.5)), near((-79.6, 123.1))]


def test_changed_groups():
    drawing = oldcad.read(OURS / "fine" / "grp2.mpg")
    drawing.groups.pop(0)
    drawing.objects[2].name = "changed"
    after, _ = written(drawing)
    assert [record.group for record in after.records] == [0, 0, 2, 2]


def test_something_unknown_stays_in_a_changed_drawing():
    data = bytearray((OURS / "group.mpg").read_bytes())
    data[raw.HEAD + 60] = 77
    drawing = oldcad.read(bytes(data))
    drawing.objects.pop()
    after, _ = written(drawing)
    assert [record.kind for record in after.records] == [77, raw.LINE]


def test_a_changed_library():
    drawing = oldcad.read(OURS / "fine" / "shapes.tvl")
    before = drawing.source.symbols[0]
    square = Area([[(0, 0), (4, 0), (4, 4), (0, 4)]], Fill(RED), PEN)
    drawing.symbols.append(
        model.Object(900, "symbol", name="Box", children=[model.Object(901, "", 1, shapes=[square])])
    )
    data, notes = caddraw.write(drawing)
    document = Document.parse(data)
    assert not notes
    assert document.library
    assert document.symbols[0] == before
    new = document.symbols[1]
    # The program doesn't list one that doesn't start with this byte.
    assert (new.name, new.head[0]) == ("Box", 13)
    assert raw.SYMBOL.unpack_from(new.head)[2:9] == (0, 0, 4, 4, 4, 4, 2)
    assert new.records[0].points == [(0, 0), (4, 0), (4, 4), (0, 4)]
    drawing.objects.append(model.Object(902, "", 1, shapes=[square]))
    assert "A library only has symbols, so other things were left out" in [n.text for n in caddraw.write(drawing)[1]]


# New drawings.


def test_shapes():
    square = [(0, 0), (4, 0), (4, 4), (0, 4)]
    bezier = [(0, 0), (1, 2), (3, 2), (4, 0)]
    after, notes = written(
        made(
            Line([(0, 0), (1, 1)], PEN),
            Line([(0, 0), (1, 1), (2, 0)], PEN),
            Line(square[:3], PEN, True),
            Line(square, PEN, True),
            Line([*square, (-1, 2)], PEN, True),
            Lines([square[:2], square[2:]], PEN),
            Arc((1, 2), 3, 0, math.tau, PEN),
            Arc((1, 2), 3, math.pi / 2, 0, PEN),
            Ellipse((0, 0), (1, 2), 0.5, 0, math.tau, PEN),
            Ellipse((0, 0), (1, 2), 0.5, 0, 1, PEN),
            Bezier(bezier, PEN),
            Outline([Bezier(bezier, PEN), Line([(4, 0), (6, 0)], PEN)], PEN),
            Area([square], Fill(RED)),
            Marker("point", [(5, 6)]),
        )
    )
    assert notes == ["Something has another colour, because the paper does"] or not notes
    assert [record.kind for record in after.records] == [
        raw.LINE, raw.POLYLINE, raw.TRIANGLE, raw.QUADRANGLE, raw.OUTLINE, raw.HATCH, raw.CIRCLE, raw.ARC, raw.ELLIPSE,
        raw.ELLIPSE_ARC, raw.BEZIER, raw.BEZIER, raw.QUADRANGLE, raw.MARK,
    ]  # fmt: skip
    assert after.records[7].pairs == [near((0, math.pi / 2))]
    assert (after.records[12].fill, after.records[12].back) == (tables.FILLED, (255, 0, 0))
    assert (len(after.records[10].points), len(after.records[11].points)) == (4, 7)


def test_an_area_with_a_hole_and_curves():
    ring = Area([Arc((0, 0), 20, 0, math.tau, PEN), Arc((0, 0), 10, 0, math.tau, PEN)], Fill(RED), PEN)
    after, _ = written(made(ring))
    (record,) = after.records
    assert record.numbers.count(raw.FIRST) == 2
    assert record.numbers.count(raw.CURVE_END) == 8
    middle = tuple(sum(values) / 2 for values in ((record.box[0], record.box[2]), (record.box[1], record.box[3])))
    ends = [math.dist(p, middle) for n, p in zip(record.numbers, record.points, strict=True) if n == raw.CURVE_END]
    assert ends == near([20] * 4 + [10] * 4, abs=1e-6)


def test_an_area_with_a_spline_round_it():
    curve = spline([(0, 0), (20, 30), (50, 0)])
    after, _ = written(made(Area([Bezier(curve, PEN, degree=4)], Fill(RED), PEN)))
    (record,) = after.records
    assert (record.kind, record.fill) == (raw.OUTLINE, 2)
    assert len(record.points) > 10


def test_the_program_cannot_draw_many_points_at_once():
    wave = [(place / 50, math.sin(place / 100)) for place in range(9000)]
    long = [(place, 0) for place in range(9000)]
    after, notes = written(made(Line(wave, PEN), Area([[*wave, (180, 90), (0, 90)]], Fill(RED), PEN), Line(long, PEN)))
    assert "An area with too many corners was cut up" in notes
    assert max(len(record.points) for record in after.records if record.kind != raw.HATCH) <= 2000
    assert max(len(record.data) for record in after.records) < 65536
    curve = [(0, 0)]
    for place in range(500):
        curve += [(place + 0.3, 1), (place + 0.6, -1), (place + 1, 0)]
    after, _ = written(made(Bezier(curve, PEN)))
    assert max(len(record.points) for record in after.records) <= 301
    assert sum(len(record.points) - 1 for record in after.records) == 1500


def test_dimensions():
    after, notes = written(
        made(
            Dimension("aligned", [(10, 10), (60, 30), (4, 25)], 0, "", PEN),
            Dimension("linear", [(0, 0), (50, 0), (20, 10)], 0, "ca. <> mm", PEN),
            Dimension("radius", [(40, 0), (60, 0)], 0, "R20", PEN),
            Dimension("angle", [(0, 0), (40, 0), (30, 30), (36, 14)], 0, "", PEN),
            **A4,
        )
    )
    assert not notes
    assert [(record.kind, *record.texts[:3]) for record in after.records] == [
        (raw.LENGTH, "", "53.85", ""),
        (raw.LENGTH, "ca. ", "50", " mm"),
        (raw.LENGTH, "R", "20", ""),
        (raw.ANGLE, "", "45", "°"),
    ]
    first = after.records[0].points
    (ax, ay), (bx, by) = ((b - a for a, b in zip(first[place], first[place + 1], strict=True)) for place in (0, 2))
    assert (ax, ay) == near((bx, by))


@pytest.mark.parametrize(
    ("shape", "more"),
    [
        (Dimension("aligned", [(0, 0), (50, 0), (20, 10)], 0, "48", PEN), {}),
        (Dimension("aligned", [(0, 0), (50, 0), (20, 10)], 0, "150", PEN), {}),
        (Dimension("aligned", [(0, 0), (50, 0), (20, 10)], 0, "50", PEN), {"unit": "cm"}),
        (Dimension("aligned", [(0, 0), (50, 0), (20, 10)], 0, "5" * 16 + " 50", PEN), {}),
    ],
)
def test_a_dimension_that_the_program_would_change_becomes_lines(shape, more):
    """It works the number out again when it opens a file, always in millimetres on the paper."""
    after, notes = written(made(shape, **more, layers={1: model.Layer(1, Colour(rgb=(0, 0, 0)), scale=1)}))
    assert "A dimension became lines and text" in notes
    assert not {record.kind for record in after.records} & set(raw.DIMENSIONS)
    assert len(after.records) > 4


def test_a_level_dimension_between_points_that_are_not_level():
    """The program measures from one point to the other, so the further one gets a line of its own."""
    dimension = Dimension("horizontal", [(0, 0), (50, 20), (20, 30)], 0, "50.0 mm", PEN)
    after, notes = written(made(dimension, **A4))
    found, line = after.records
    assert not notes
    assert (found.kind, *found.texts[:3], line.kind) == (raw.LENGTH, "", "50", " mm", raw.LINE)
    (ax, ay), (bx, by) = found.points[:2]
    assert (bx - ax, by - ay) == near((50, 0))
    assert math.dist(*line.points) == near(20)


def test_texts_become_lines_that_belong_together():
    after, notes = written(made(Text((0, 0), "Aé\nB\u4e00", "Some font", 5, 4), Line([(0, 0), (9, 9)], PEN)))
    assert set(notes) == {"A text became lines", "CAD/DRAW doesn't have some of the letters"}
    *letters, line = after.records
    assert {record.group for record in letters} == {1}
    assert {record.style for record in letters} == {tables.HAIRLINE}
    assert line.group == 0
    # A capital A is as high as the text.
    assert max(record.box[3] - record.box[1] for record in letters[:2]) == near(5)


def test_dashes():
    def styles(*pens):
        after, notes = written(made(*(Line([(0, number), (90, number)], pen) for number, pen in enumerate(pens)), **A4))
        return [(record.kind, record.style, record.width) for record in after.records], notes

    # The program's own, whose dashes are longer if the line is wider.
    found, notes = styles(
        Pen(width=0.5, on_paper=True, dashes=(5, 1.25)),
        Pen(dashes=(2.5, 0.625)),
        Pen(width=0.5, on_paper=True, dashes=(10, 1.25, 1.25, 1.25)),
    )
    assert (found, notes) == ([(raw.LINE, 3, 0.5), (raw.LINE, 3, 0.25), (raw.LINE, 5, 0.5)], [])
    # Others.
    found, notes = styles(Pen(width=0.5, on_paper=True, dashes=(3, 3)))
    assert found == [(raw.HATCH, tables.FULL, 0.5)]
    assert notes == ["A line became short ones, as there's no style with its dashes"]
    after, _ = written(made(Line([(0, 0), (90, 0)], Pen(dashes=(3, 3))), **A4))
    pairs = zip(after.records[0].points[::2], after.records[0].points[1::2], strict=True)
    assert [b[0] - a[0] for a, b in pairs] == near([3] * 15)


def test_where_things_go():
    # On its sheet, from the middle of that.
    after, _ = written(made(Line([(20, -30), (120, -70)], PEN), **A4))
    assert after.records[0].points == [near((-85, 118.5)), near((15, 78.5))]
    # At a scale, in inches.
    sheet, views = model.Sheet("", (11, 8.5), "in"), {1: model.View(scale=48, origin=(24, 48), corner=(0, 0))}
    after, _ = written(made(Line([(0, 0), (48, 96)], PEN), unit="in", sheets=[sheet], views=views))
    assert after.scale == near(1 / 48)
    corner = -5.5 * 25.4, -4.25 * 25.4
    assert after.records[0].points == [
        near((corner[0] + 12.7, corner[1] + 25.4)),
        near((corner[0] + 38.1, corner[1] + 76.2)),
    ]
    # Without either it's put in the middle of the program's own sheet, and made smaller if it's too big for that.
    after, _ = written(made(Line([(1000, 1000), (3000, 1000), (3000, 5000)], PEN)))
    assert after.scale == near(1 / 20)
    assert after.records[0].box == near((-50, -100, 50, 100))


def test_layers():
    layers = {number: model.Layer(number, RED, visible=number != 3) for number in (1, 3, 200)}
    drawing = made(*(Line([(0, 0), (1, number)], PEN) for number in (1, 3, 200)), layers=layers)
    for item, number in zip(drawing.objects, layers, strict=True):
        item.layer = number
        item.shapes[0].pen = Pen(colour=Colour(by="layer"))
    after, notes = written(drawing)
    assert [(record.layer, record.line) for record in after.records] == [(0, (255, 0, 0)), (199, (255, 0, 0))]
    assert "Something hidden was left out" in notes


def test_too_far_away():
    with pytest.raises(FormatError):
        caddraw.write(made(Line([(0, 0), (1e9, 0)], PEN), **A4))


# Nothing that shows may be lost.


def seen(drawing):
    low, high = picture(drawing, (200, 200)).getextrema()
    return low != high


CUBE = Mesh([(0, 0, 0), (9, 0, 0), (9, 9, 0), (0, 9, 5)], [(0, 1, 2, 3)], Pen(colour=WHITE), None)


@pytest.mark.parametrize(
    "shape",
    [
        Line([(0, 0), (50, 40)], Pen(colour=WHITE)),
        Line([(0, 0), (50, 40)], Pen(colour=Colour(by="layer"))),
        Text((0, 0), "White", "", 5, 4, pen=Pen(colour=WHITE)),
        Area([[(0, 0), (50, 0), (50, 50)]], Fill(WHITE)),
        Area([[(0, 0), (50, 0), (50, 50)]], Fill(WHITE, cover=0.5, back=BLACK)),
        Area([[(0, 0), (50, 0), (50, 50)]], Fill(WHITE, rules=ruled(((0.3, 2),)))),
        CUBE,
    ],
    ids=lambda shape: type(shape).__name__,
)
def test_white_on_black_paper_still_shows(shape):
    drawing = made(shape, paper=(0, 0, 0), layers={1: model.Layer(1, WHITE)})
    assert seen(drawing)
    data, notes = caddraw.write(drawing)
    assert seen(oldcad.read(data))
    assert "Something has another colour, because the paper does" in [note.text for note in notes]


def test_a_copy_of_a_symbol_still_shows():
    symbol = model.Object(
        50, "symbol", name="S", children=[model.Object(51, "", 1, shapes=[Line([(0, 0), (5, 5)], PEN)])]
    )
    drawing = made(Reference("S", Place.at((10, 10), (2, 2)), 50), symbols=[symbol])
    after, notes = written(drawing)
    assert "A copy of a symbol became loose shapes" in notes
    (record,) = after.records
    assert math.dist(*record.points) == near(math.hypot(10, 10))


@pytest.mark.parametrize(
    "name",
    [
        "power-cadd/HGWHEEL.DWG",
        "autosketch/harness-sign/harness-sign.skf",
        "designcad/lines-2000.dc",
        "felixcad/layoutprobe.flx",
        "macdraft-1/fine/metric-2to1.mdft",
        "claris-cad/fine/dim-diam.cad.bin",
        "minicad-mac-1/fine/sheet-f-sqrt.bin",
        "visual-cadd/fine/TEXTACC.VCD",
    ],
)
def test_drawings_from_other_programs(name):
    drawing = oldcad.read(DATA / name)
    after, _ = written(drawing)
    assert after.records
    assert seen(oldcad.read(after.to_bytes()))
