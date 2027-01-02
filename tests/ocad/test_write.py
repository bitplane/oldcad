"""Maps that oldcad made or changed. OCAD opened files like these, and saved them with the same records."""

import itertools
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import ocad
from oldcad.formats.ocad import document as raw
from oldcad.formats.ocad.document import Document
from oldcad.model.drawing import Drawing, Layer, Object
from oldcad.model.shapes import Arc, Area, Bezier, Colour, Fill, Line, Pen, Place, Reference, Text
from oldcad.shared import raster
from tests.hatching import hatched
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data" / "ocad"
MAPS = sorted(path for path in DATA.glob("*.ocd") if path.stem not in ("symbols", "imported-dxf"))
RED, BLUE, BLACK, WHITE = (Colour(rgb=rgb) for rgb in ((255, 0, 0), (0, 0, 255), (0, 0, 0), (255, 255, 255)))
near = pytest.approx


def made(*shapes, **more):
    objects = [Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return Drawing("test", objects, "mm", **{"paper": (255, 255, 255), "layers": {1: Layer(1, BLACK, "Yard")}, **more})


def square(x, size, colour):
    return Area([[(x, 0), (x + size, 0), (x + size, size), (x, size)]], Fill(colour))


def written(drawing):
    data, notes = ocad.write(drawing)
    assert oldcad.identify(data) == [oldcad.FORMATS["ocad"]]
    return Document.parse(data), [note.text for note in notes]


def picture(drawing):
    return raster.draw(drawing, size=(700, 700))[0].convert("RGB")


@pytest.mark.parametrize("path", MAPS, ids=lambda path: path.stem)
def test_a_new_map_looks_the_same(path):
    """It's made from the shapes alone, with symbols and colours of its own."""
    drawing = oldcad.read(path)
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    after = oldcad.read(written(drawing)[0].to_bytes())
    ours, theirs = picture(after).convert("L"), picture(drawing).convert("L")
    assert ours.size == near(theirs.size, abs=1)
    assert wrong_pixels(ours.resize(theirs.size), theirs, 90) < 1


def test_changes_leave_the_rest_alone():
    before = Document.parse((DATA / "camp-site.ocd").read_bytes())
    drawing = oldcad.read(DATA / "camp-site.ocd")
    drawing.objects.pop(3)
    number = max(drawing.layers) + 1
    drawing.layers[number] = Layer(number, RED, "Notes", scale=10000)
    drawing.objects.append(Object(900, "", number, shapes=[Line([(0, 0), (100, 50)], Pen(width=1, colour=RED))]))
    document, _ = written(drawing)
    after = oldcad.read(document.to_bytes())
    kept = [item.data for number, item in enumerate(before.items) if number != 3]
    assert [item.data for item in document.items][: len(kept)] == kept
    assert [symbol.data for symbol in document.symbols][: len(before.symbols)] == [s.data for s in before.symbols]
    assert after.objects[-1].shapes[0].points == [near((0, 0)), near((100, 50))]
    assert after.layers[after.objects[-1].layer].name.endswith("Notes")


def test_everything_that_is_drawn():
    after = oldcad.read(
        written(
            made(
                Line([(0, 0), (90, 0)], Pen(width=0.5, on_paper=True, colour=RED)),
                Line([(0, 9), (90, 9)], Pen(dashes=(4, 2), on_paper=True, width=0.3, colour=RED)),
                Bezier([(0, 20), (10, 40), (30, 40), (40, 20)], pen=Pen(colour=BLUE)),
                Arc((70, 50), 10, pen=Pen(colour=BLUE)),
                Text((0, 60), "Größe Ø25 ±½", "Arial", 5, 4, bold=True, pen=Pen(colour=BLUE)),
                hatched([[(0, 70), (20, 70), (20, 90), (0, 90)]], 3, 0.5, Pen(colour=BLUE)),
            )
        )[0].to_bytes()
    )
    line, dashed, curve, circle, text, hatch = (item.shapes[0] for item in after.objects)
    size = 0.001  # as maps are in metres
    assert line.points == [near((0, 0)), near((90 * size, 0))] and line.pen.width == near(0.5)
    assert line.pen.colour.rgb == (255, 0, 0) and dashed.pen.dashes == near((4, 2), rel=0.1)
    assert [near(point) for point in curve.points] == [(0, 0.02), (0.01, 0.04), (0.03, 0.04), (0.04, 0.02)]
    assert circle.closed or circle.points[0] == near(circle.points[-1])
    assert (text.text, text.bold, text.height) == ("Größe Ø25 ±½", True, near(5 * size, rel=0.02))
    assert hatch


def test_what_lies_on_top_stays_there():
    """OCAD draws by colour, so a colour that's both above and below another is in its table twice."""
    drawing = made(square(0, 30, RED), square(10, 20, BLUE), square(20, 10, RED))
    document, _ = written(drawing)
    assert len(document.colours) == 3
    after = picture(oldcad.read(document.to_bytes()))
    wide, high = after.size
    seen = [after.getpixel((int(wide * part), int(high * 0.9))) for part in (0.15, 0.5, 0.85)]
    assert seen == [(255, 0, 0), (0, 0, 255), (255, 0, 0)]


def test_a_white_line_from_black_paper():
    drawing = made(Line([(0, 0), (50, 50)], Pen(colour=WHITE)), paper=(0, 0, 0))
    document, _ = written(drawing)
    dark = sum(picture(oldcad.read(document.to_bytes())).convert("L").histogram()[:90])
    assert dark > 100


def test_copies_are_point_symbols():
    part = Object(50, "", name="POST", shapes=[square(-1, 2, RED)])
    places = [Place.at((x * 10, 0), (1, 1), x / 4) for x in range(4)]
    document, _ = written(made(*(Reference("POST", place, 50) for place in places), symbols=[part]))
    assert [symbol.name for symbol in document.symbols if symbol.kind == raw.POINT] == ["POST"]
    assert [item.kind for item in document.items] == [raw.POINT] * 4


def test_an_empty_drawing():
    document, _ = written(made())
    assert document.items == [] and oldcad.read(document.to_bytes()).objects == []


def test_a_long_line_and_many_colours():
    wave = [(step / 10, step % 7) for step in range(5000)]
    colours = [Colour(rgb=(number % 20 * 12, number // 20 * 12, 99)) for number in range(330)]
    many = [Line([(number, 20), (number, 30)], Pen(colour=colour)) for number, colour in enumerate(colours)]
    document, notes = written(made(Line(wave, Pen(colour=RED)), *many))
    assert max(len(item.points) for item in document.items) <= 2000
    assert len(document.colours) <= 256 and notes
    assert len(document.items) >= 333


@pytest.mark.parametrize(("size", "scale"), [(3, 1), (390, 1), (3000, 10), (4_000_000, 10000)])
def test_the_scale(size, scale):
    """It's never below 1, as OCAD takes those for 1:10000."""
    document, _ = written(made(Line([(0, 0), (size, 0)], Pen(colour=RED))))
    assert document.scale == scale
    assert oldcad.read(document.to_bytes()).objects[0].shapes[0].points[1][0] == near(size / 1000)


def test_short_dashes_are_in_the_gaps():
    drawing = Drawing("", unit="m")
    layer = drawing.layer("Edge", (0, 0, 0), scale=100)
    drawing.add(Line([(0, 0), (10, 0)], Pen(dashes=(10, 2, 1, 2), on_paper=True)), layer=layer)
    strokes = sorted(shape.points for shape in oldcad.read(oldcad.dumps(drawing, "ocad")).objects[0].picture)
    assert len({round(end[0] - start[0], 1) for start, end in strokes}) == 2
    assert all(one[1][0] < two[0][0] for one, two in itertools.pairwise(strokes))
