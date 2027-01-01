"""Drawings that oldcad made or changed, saved for MegaCAD. The program opened files like these."""

import math
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import megacad
from oldcad.formats.megacad import document as raw
from oldcad.formats.megacad.document import Document
from oldcad.formats.megacad.write import MOST_LETTERS, MOST_LINES, MOST_POINTS
from oldcad.model.drawing import Attribute, Drawing, Group, Layer, Object
from oldcad.model.shapes import Arc, Area, Colour, Dimension, Ellipse, Fill, Hatch, Line, Lines, Pen, Text
from oldcad.shared import raster
from tests.dimension_sheet import SHEET, found, sheet

MINE = Path(__file__).parents[1] / "data" / "megacad"
DRAWINGS = sorted(path for path in MINE.rglob("*.PRT") if path.parent.name != "written")
BLACK, BLUE = Pen(colour=Colour(rgb=(0, 0, 0))), Pen(colour=Colour(rgb=(0, 0, 255)))
SQUARE = [(0, 0), (100, 0), (100, 100), (0, 100)]
HOLE = [(40, 40), (60, 40), (60, 60), (40, 60)]
# How far the edge of a drawing moves. Raised tolerances go beside the number, or a line under a text is left out.
MOVED = {"BUSH30": 6, "BUSH40": 6, "DIMS2": 2.5}
near = pytest.approx


def made(*shapes, **more):
    objects = [Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return Drawing("test", objects, "mm", **{"paper": (255, 255, 255), "layers": {1: Layer(1, BLACK.colour)}, **more})


def written(drawing):
    data, notes = megacad.write(drawing)
    assert oldcad.identify(data) == [oldcad.FORMATS["megacad"]]
    return Document.parse(data), [note.text for note in notes]


def again(drawing):
    """The shapes that there are after it's written and read."""
    return [shape for item in oldcad.read(written(drawing)[0].to_bytes()).objects for shape in item.shapes]


@pytest.mark.parametrize("path", DRAWINGS, ids=lambda path: path.stem)
def test_a_new_file_has_the_same_things(path):
    """What was read is written from the shapes alone, and read again."""
    drawing = oldcad.read(path)
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    after = oldcad.read(written(drawing)[0].to_bytes())
    assert after.unit == (drawing.unit or "mm")
    close = {"rel": 1e-3, "abs": MOVED.get(path.stem, 0.2)}
    assert raster.frame(after).box == near(raster.frame(drawing).box, **close) or not drawing.unit
    assert [item.layer for item in after.objects if item.children] == [
        item.layer for item in drawing.objects if item.children
    ]
    for kind in (Text, Dimension, Arc, Ellipse):
        before, now = (
            sum(isinstance(shape, kind) for item in one.everything() for shape in item.shapes)
            for one in (drawing, after)
        )
        assert before == now, kind


def test_changes_leave_the_rest_alone():
    drawing = oldcad.read(MINE / "SAMPLE.PRT")
    before = Document.parse((MINE / "SAMPLE.PRT").read_bytes())
    drawing.objects.append(Object(999, "line", 0, shapes=[Line([(0, 0), (100, 50)], BLUE)]))
    after, notes = written(drawing)
    assert not notes and [item.data for item in after.items[:-1]] == [item.data for item in before.items]
    assert after.items[-1].kind == raw.LINE and after.head[raw.NAMES :] == before.head[raw.NAMES :]


def test_everything_that_is_drawn():
    line, wide, arc, ellipse, text = again(
        made(
            Line([(10, 10), (60, 10)], BLUE),
            Line([(10, 20), (60, 20)], Pen(5, colour=BLACK.colour)),
            Arc((150, 50), 20, 1, 3, BLACK),
            Ellipse((50, 50), (40, 20), 0.3, pen=BLACK),
            Text((10, 100), "Größe Ø25 ±½", height=5, width=4, pen=BLUE),
        )
    )
    assert line.points == [(10, 10), (60, 10)] and line.pen.colour.rgb == (0, 0, 255)
    # Its paper is black, and so what was black on white is white.
    assert wide.pen.weight == 5 and wide.pen.colour.rgb == (255, 255, 255)
    assert (arc.radius, arc.start, arc.end) == near((20, 1, 3))
    assert ellipse.radii == near((40, 20)) and ellipse.angle == near(0.3)
    assert (text.text, text.height, text.width) == ("Größe Ø25 ±½", near(5), near(4))


def test_dimensions():
    """All of them are its own."""
    drawing = sheet()
    data, _ = megacad.write(drawing)
    after = found(oldcad.read(data))
    assert len(after) == len(SHEET)
    assert sorted(after) == sorted([
        ("100", "100"), ("100", "100"), ("100", "about 100"), ("100", "see note"), ("100", "Ø100"),
        ("R50", "R50"), ("60.26°", "60.2551°"), ("80", "80"), ("85.29", "85.2925"),
    ])  # fmt: skip


def test_a_dimension_with_wide_lines():
    drawing = sheet("level")
    for item in drawing.objects:
        for shape in item.shapes:
            shape.pen = Pen(width=2, colour=BLUE.colour)
    document, notes = written(drawing)
    assert raw.ACROSS in [item.kind for item in document.items]
    assert "The lines of a dimension became thin" in notes


def test_filled_areas_and_holes():
    drawing = made(Area([SQUARE, HOLE], Fill(Colour(rgb=(255, 0, 0)))))
    document, notes = written(drawing)
    assert "A filled area has lines that are close together" in notes
    picture = raster.draw(oldcad.read(document.to_bytes()), size=(400, 400))[0]
    assert picture.getpixel((200, 200)) == (0, 0, 0) and picture.getpixel((80, 200)) == (255, 0, 0)


def test_hatching():
    (hatch,) = (shape for shape in again(made(Hatch([SQUARE, HOLE], 3, 0.5, BLUE))) if isinstance(shape, Hatch))
    assert len(hatch.boundaries) == 2 and hatch.spacing == near(3) and hatch.angle == near(0.5)


def test_symbols_and_groups():
    inner = [Object(91, "", 1, shapes=[Line(SQUARE, BLUE, closed=True)]), Object(92, "", 1, shapes=[Arc((50, 50), 9)])]
    drawing = made(Line([(0, 0), (9, 9)], BLUE), Line([(0, 9), (9, 0)], BLUE), groups=[Group("cross", [1, 2])])
    drawing.objects.append(Object(90, "", 1, name="BOX", children=inner, attributes={"PART": Attribute("12-A")}))
    after = oldcad.read(written(drawing)[0].to_bytes())
    *cross, box = after.objects
    assert [(group.name, list(group.members)) for group in after.groups] == [("cross", [item.id for item in cross])]
    assert box.name == "BOX" and len(box.children) == 2 and box.attributes["PART"].value == "12-A"


def test_no_record_is_too_big_for_it():
    """More than about 2000 points or lines spoil its letters, and then it crashes."""
    wave = [(step / 10, math.sin(step / 30)) for step in range(3500)]
    many = [[(step / 10, 10), (step / 10, 20)] for step in range(2500)]
    area = Area([[*wave, (350, 50), (0, 50)]], Fill(Colour(rgb=(0, 0, 255))))
    document, _ = written(made(Line(wave, BLACK), Lines(many, BLACK), area))
    counts = [int.from_bytes(item.data[6:8], "little") for item in document.items if item.kind == raw.LINES]
    assert counts and max(counts) <= MOST_LINES
    document, _ = written(made(Line(wave, BLACK)))
    points = [int.from_bytes(item.data[6:8], "little") for item in document.items if item.kind == raw.OUTLINE]
    assert max(points) <= MOST_POINTS and sum(points) == len(wave) + len(points) - 1
    assert max(len(item.data) for item in document.items) < 20000


def test_long_texts_are_cut_up():
    texts = [shape.text for shape in again(made(Text((0, 0), "ab " * 50, height=3, width=1, pen=BLACK)))]
    assert " ".join(" ".join(texts).split()) == " ".join(["ab"] * 50) and max(map(len, texts)) <= MOST_LETTERS


def test_white_on_black_and_black_on_black():
    line = made(Line([(0, 0), (50, 50)], Pen(colour=Colour(rgb=(255, 255, 255)))), paper=(0, 0, 0))
    assert again(line)[0].pen.colour.rgb == (255, 255, 255)
    assert again(made(Line([(0, 0), (50, 50)], BLACK)))[0].pen.colour.rgb == (255, 255, 255)


def test_something_far_too_big():
    with pytest.raises(FormatError):
        megacad.write(made(Line([(0, 0), (1e39, 0)])))
