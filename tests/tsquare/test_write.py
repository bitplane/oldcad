"""Drawings that oldcad made or changed, saved for T-Square. The program opened files like these."""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import tsquare
from oldcad.formats.tsquare import document as raw
from oldcad.formats.tsquare import tables
from oldcad.formats.tsquare.document import Document
from oldcad.model.drawing import Drawing, Layer, Object, Sheet, View
from oldcad.model.shapes import Arc, Area, Colour, Dimension, Ellipse, Fill, Line, Pen, Place, Reference, Text
from oldcad.shared import raster
from oldcad.shared.ruling import ruled
from tests.dimension_sheet import found, sheet
from tests.hatching import hatched, hatches

MINE = Path(__file__).parents[1] / "data" / "t-square"
DRAWINGS = sorted(MINE.rglob("*.drw"))
BLACK = Colour(rgb=(0, 0, 0))
near = pytest.approx


def made(*shapes, **more):
    objects = [Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return Drawing("test", objects, "mm", **{"paper": (255, 255, 255), "layers": {1: Layer(1, BLACK)}, **more})


def written(drawing):
    data, notes = tsquare.write(drawing)
    assert oldcad.identify(data) == [oldcad.FORMATS["tsquare"]]
    document = Document.parse(data)
    kinds = [item.kind for item in document.items]
    assert kinds == sorted(kinds) and document.head[raw.NEXT] * raw.RECORD == len(data) + raw.RECORD
    return document, [note.text for note in notes]


def again(drawing):
    """The shapes that there are after it's written and read."""
    return [shape for item in oldcad.read(written(drawing)[0].to_bytes()).objects for shape in item.shapes]


def about(shape):
    """What a shape is like, without the last figures of its numbers."""
    if isinstance(shape, (list, tuple)):
        return [about(part) for part in shape]
    if isinstance(shape, float):
        return round(shape, 2) + 0.0
    if isinstance(shape, dict):
        return about(list(shape.items()))
    if isinstance(shape, Reference):
        return shape.name, about([shape.place.origin, shape.place.x, shape.place.y])
    if not hasattr(shape, "__dict__"):
        return shape
    # How a dimension looks is from its picture, whose text can be a little wider.
    return {name: about(value) for name, value in vars(shape).items() if name != "style"}


# One has letters that no T-Square has, and the other has more than it shows.
SAME = [path for path in DRAWINGS if path.stem not in ("text-accents", "text-long")]


@pytest.mark.parametrize("path", SAME, ids=lambda path: path.stem)
def test_a_new_file_has_the_same_things(path):
    """What was read is written from the shapes alone, and read again."""
    drawing = oldcad.read(path)
    drawing.source = None
    # Its own arrows become lines.
    drawing.objects = [item for item in drawing.objects if item.word != "arrow"]
    for item in drawing.objects:
        item.source = item.source if item.word == "dimension" else None
    shapes = [shape for item in drawing.objects for shape in item.shapes]
    new = again(drawing)
    assert sorted(map(str, map(about, new))) == sorted(map(str, map(about, shapes)))


def test_changes_leave_the_rest_alone():
    drawing = oldcad.read(MINE / "saw-drive.drw")
    before = Document.parse((MINE / "saw-drive.drw").read_bytes())
    gone = drawing.objects.pop(0)
    drawing.objects.append(Object(999, "line", 3, 1, shapes=[Line([(0, 0), (100, 50)])]))
    after, notes = written(drawing)
    assert not notes and len(after.items) == len(before.items)
    kept = {item.data for item in after.items}
    assert {item.data for item in before.items} - kept == {gone.source.data}
    (new,) = kept - {item.data for item in before.items}
    assert raw.numbers(new) == (0, 0, 50, 25) and raw.Item(new).level == 3
    settled = set(range(raw.NUMBERS)) - {raw.NEXT, raw.AGAIN, *raw.STARTS}
    assert all(after.head[place] == near(before.head[place]) for place in settled)


def test_a_symbol_stays_in_its_file():
    drawing = oldcad.read(MINE / "symbols.drw")
    drawing.objects[0].shapes[0] = replace(
        drawing.objects[0].shapes[0], place=Place.at((200, 100), (1, 2), math.pi / 2)
    )
    document, notes = written(drawing)
    first = document.items[0]
    assert not notes and first.numbers() == (200, 100, 1, 2) and (first.data[1], first.data[2]) == (9, 0)
    assert first.data[20:24] == b"GATE"
    left, bottom, right, top = first.numbers(1)
    assert (left, bottom, right, top) == near((150, 100, 200, 130), abs=0.01)


def test_changes_to_a_symbol():
    drawing = oldcad.read(MINE / "gate.seg")
    drawing.objects.append(Object(99, "line", 1, shapes=[Line([(0, 0), (60, 30)])]))
    data, notes = tsquare.write(drawing)
    document = Document.parse(data)
    assert document.symbol and not notes and len(document.items) == 5
    assert [document.head[place] for place in raw.BOX] == [20, 20, 80, 50]
    assert document.items[-1].numbers() == (20, 20, 80, 50)
    assert {document.head[place] for place in raw.LAST} == {len(data) / raw.RECORD}


def test_everything_that_is_drawn():
    blue = Pen(colour=Colour(rgb=(0, 0, 255)))
    shapes = (
        Line([(10, 10), (60, 10)], blue),
        Line([(10, 20), (60, 20)], Pen(width=2, colour=BLACK)),
        Arc((100, 50), 20, 0, math.tau),
        Arc((150, 50), 20, 1, 3),
        hatched([[(10, 40), (50, 40), (50, 80)]], 3, 0.5, blue),
        Text((10, 100), "Plan", height=5, width=4, pen=blue),
    )
    new = again(made(*shapes, sheets=[Sheet("", (420, 297), "mm")], views={1: View()}))
    # They're in the order of their kinds.
    line, circle, arc, hatch, text, wide = new
    assert line.points == [(10, 10), (60, 10)]
    assert line.pen.colour.rgb == tables.PENS[1] and wide.pen.width == 2 and wide.pen.colour.rgb == tables.PENS[0]
    assert circle.radius == 20 and (arc.start, arc.end) == (near(1, abs=1e-5), near(3, abs=1e-5))
    (hatch,) = hatches([hatch])
    assert hatch.spacing == 3 and hatch.angle == near(0.5) and len(hatch.boundaries[0]) == 3
    assert (text.text, text.height, text.width) == ("Plan", near(5), near(4))


def test_dimensions():
    """The ones that it has become its own, and the others stay lines and texts."""
    drawing = sheet()
    data, notes = tsquare.write(drawing)
    assert "A dimension became lines and text" in [note.text for note in notes]
    after = oldcad.read(data)
    assert sorted(found(after)) == [
        ("100", "100"), ("100", "100"), ("100", "about 100"), ("100", "see note"), ("80", "80"), ("85.29", "85.2925")
    ]  # fmt: skip
    measured = [item for item in after.objects if item.word == "dimension"]
    assert all(item.source.item.extra == 7 for item in measured)  # the filled arrows
    (one,) = again(sheet("level"))[1:]
    assert isinstance(one, Dimension)
    assert math.dist(one.places[0], one.places[1]) == near(math.hypot(100, 20), rel=1e-5)


def test_filled_areas_and_holes():
    square = [(0, 0), (100, 0), (100, 100), (0, 100)]
    hole = [(40, 40), (60, 40), (60, 60), (40, 60)]
    drawing = made(Area([square, hole], Fill(Colour(rgb=(255, 0, 0)))))
    document, notes = written(drawing)
    assert "A filled area has lines that are close together" in notes
    (hatch,) = hatches(again(drawing))
    assert len(hatch.boundaries) == 2 and hatch.spacing == 0.5
    picture = raster.draw(oldcad.read(document.to_bytes()), size=(420, 297))[0]
    assert picture.getpixel((210, 148)) == (0, 0, 0) and max(picture.getpixel((180, 148))) > 60


def test_an_area_with_many_corners_is_cut_up():
    star = [((30 if turn % 2 else 60) * math.cos(turn / 200 * math.pi), (30 if turn % 2 else 60) * math.sin(turn / 200 * math.pi))
            for turn in range(400)]  # fmt: skip
    document, notes = written(made(Area([star], Fill(BLACK, rules=ruled(((0, 2),))))))
    assert "The lines in an area with many corners don't meet everywhere" in notes
    assert len(document.items) > 2 and all(len(item.records) <= 182 for item in document.items)


def test_curves_and_long_texts():
    document, notes = written(made(Ellipse((50, 50), (40, 20), 0.3)))
    assert {item.kind for item in document.items} == {raw.LINE} and "A curve became short lines" in notes
    texts = [shape.text for shape in again(made(Text((0, 0), "ab " * 50, height=3, width=1)))]
    assert len(texts) == 2 and "".join(texts) == "ab " * 50 and max(map(len, texts)) == 88


def test_white_on_black_and_black_on_black():
    line = made(Line([(0, 0), (50, 50)], Pen(colour=Colour(rgb=(255, 255, 255)))), paper=(0, 0, 0))
    assert again(line)[0].pen.colour.rgb == (255, 255, 255)
    line = made(Line([(0, 0), (50, 50)], Pen(colour=BLACK)))
    assert again(line)[0].pen.colour.rgb == (255, 255, 255)


def test_it_says_when_there_is_too_much():
    lines = [Line([(0, number / 20), (200, number / 20)]) for number in range(4000)]
    assert "It has 4009 records, and the version to try out only opens 3445" in written(made(*lines))[1]


def test_something_far_too_big():
    with pytest.raises(FormatError):
        raw.packed(1e39)
    with pytest.raises(FormatError):
        tsquare.write(made(Line([(0, 0), (1e12, 0)])))


def test_a_line_that_goes_nowhere_is_a_dot():
    """T-Square throws one away when it saves."""
    (line,) = again(made(Line([(50, 50), (50, 50)])))
    assert 0 < math.dist(*line.points) < 0.11


def test_another_program_has_things_called_a_dimension_line():
    drawing = Drawing("test", [Object(1, "dimension line", 1, shapes=[Line([(0, 0), (30, 40)])])], "mm")
    assert oldcad.read(oldcad.dumps(drawing, "tsquare")).objects
