"""TigerCad's files as general drawings, and back again. The numbers were typed into the program."""

import itertools
import math
import random
import struct
from collections import Counter
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import tigercad
from oldcad.formats.tigercad import dimensions
from oldcad.formats.tigercad.convert import convert
from oldcad.formats.tigercad.document import HEADER, START, Document
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Colour, Dimension, Fill, Line, Marker, Outline, Pen, Text
from oldcad.shared import raster
from oldcad.shared.ruling import pairs, ruled
from tests.dimension_sheet import found, sheet

DATA = Path(__file__).parents[1] / "data" / "tigercad"
FILES = sorted(DATA.glob("**/*.tgc"))
BLACK = Colour(rgb=(0, 0, 0))
near = pytest.approx


def sample(name):
    return oldcad.read(DATA / "fine" / f"{name}.tgc")


def shapes(name):
    return [shape for item in sample(name).objects for shape in item.shapes]


def only(name):
    (shape,) = shapes(name)
    return shape


def words(name):
    """What each dimension or text in a drawing says."""
    return [shape.text for item in sample(name).objects for shape in item.picture if isinstance(shape, Text)]


def dxf(path):
    """The lines, arcs and circles in the program's own export."""
    lines = path.read_text("ascii").split("\n")
    pairs = [(int(code), value.strip()) for code, value in zip(lines[::2], lines[1::2])]
    found, now = [], None
    for code, value in pairs:
        if code == 0:
            now = {0: value}
            found.append(now)
        elif now:
            now[code] = value
    for item in found:
        if item[0] == "LINE":
            yield "LINE", *(float(item[code]) for code in (10, 20, 11, 21))
        elif item[0] in ("ARC", "CIRCLE"):
            centre = tuple(float(item[code]) for code in (10, 20, 40))
            yield item[0], *centre, *(float(item[code]) % 360 for code in (50, 51) if item[0] == "ARC")


def strokes(drawing):
    for item in drawing.objects:
        for shape in item.shapes:
            if isinstance(shape, Line):
                yield "LINE", *shape.points[0], *shape.points[1]
            elif isinstance(shape, Arc):
                whole = shape.end - shape.start >= math.tau - 1e-9
                ends = () if whole else (math.degrees(angle) % 360 for angle in (shape.start, shape.end))
                yield "CIRCLE" if whole else "ARC", *shape.centre, shape.radius, *ends


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_every_file(path):
    data = path.read_bytes()
    drawing = oldcad.read(data)
    assert (drawing.program, drawing.problem) == ("TigerCad", "")
    assert Document.parse(data).to_bytes() == data
    assert tigercad.write(drawing) == (data, [])
    assert oldcad.identify(data) == [oldcad.FORMATS["tigercad"]]
    theirs, ours = list(dxf(path.with_suffix(".dxf"))), list(strokes(drawing))
    assert Counter(shape[0] for shape in ours) == Counter(shape[0] for shape in theirs)
    # They're in the same order, but for the kinds.
    ours, theirs = (sorted(found, key=lambda shape: shape[0]) for found in (ours, theirs))
    for one, other in zip(ours, theirs, strict=True):
        # An angle just under a whole turn is the same as none.
        apart = [abs(a - b) for a, b in zip(one[1:], other[1:], strict=True)]
        size = max(1, *map(abs, other[1:]))
        assert all(gap <= 1e-5 * size or abs(gap - 360) < 1e-3 for gap in apart)


def test_how_lines_look():
    assert only("line-base").pen == Pen(colour=Colour(0, (0, 0, 0)))
    both = only("line-thick-chain-arrow")
    assert (both.pen.weight, len(both.pen.dots), both.ends) == (3, 4, ("", "arrow"))
    assert (only("line-thin-chain").pen.weight, len(only("line-thick-dashed").pen.dots)) == (0.5, 2)
    assert only("line-construction-dashed").pen.colour.rgb == (176, 224, 230)
    line = only("line-bullet-to-arrow")
    assert (line.ends, line.end_sizes) == (("bullet", "arrow"), (1, 1.25))
    assert only("arc-arrow-start").ends == ("arrow", "")


def test_texts():
    text = only("text-45deg")
    assert (text.text, text.font, math.degrees(text.angle)) == ("Shelf", "Arial", near(45))
    # The height is all of the line, and the position is the bottom of that.
    assert (text.height, text.position) == (near(16, abs=0.1), near((-3.355, 3.355), abs=1e-3))
    assert only("text-accents").text == "äöüß éèç ñ ø å °±²½"
    assert only("text-euro").text == "€ 5 – “ab”"
    assert len(only("text-long").text) == 80
    assert shapes("text-empty") == []


@pytest.mark.parametrize(
    ("name", "said"),
    [
        ("dim-horizontal", "200"),
        ("dim-fraction", "123.457"),
        ("dim-sloped", "250"),
        ("dim-sloped-measured-flat", "200"),
        ("dim-extra-text", "200 TYP"),
        ("dim-radius-extra-text", "R 100 MAX"),
        ("dim-diameter", "200 DIA."),
        ("dim-diameter-extra-text", "200 DIA. 4 OFF"),
        ("dim-angle-120", "120"),
        ("dim-large-angle", "53.13"),
    ],
)
def test_dimensions(name, said):
    assert words(name) == [said]


def test_regions():
    drawing = sample("hatch-dome")
    (area, line), (arc,) = (item.shapes for item in drawing.objects)
    assert isinstance(area.boundaries[0], Outline)
    assert [type(part) for part in area.boundaries[0].parts] == [Line, Arc]
    assert math.degrees(pairs(area.fill)[0][0]) == near(135)
    assert (line.points, arc.radius) == ([(0, 0), (200, 0)], 100)
    assert math.degrees(pairs(shapes("hatch-on-line-right")[3].fill)[0][0]) == near(45)
    # One without hatching isn't drawn.
    assert [type(shape) for shape in sample("region-none").objects[-1].shapes] == [Marker, Line]


def test_a_region_can_be_in_any_order_and_direction():
    drawing = sample("hatch-six-corners")
    owner = drawing.source.elements[-1]
    chance = random.Random(4)
    for _ in range(5):
        chance.shuffle(owner.boundary)
        part = chance.choice(owner.boundary)
        part.body = part.body[16:] + part.body[:16]
        (area,) = (s for item in convert(drawing.source).objects for s in item.shapes if isinstance(s, Area))
        points = oldcad.shared.curves.flatten(area.boundaries[0], 1)
        assert len(points) == 7
        assert abs(sum(a[0] * b[1] - a[1] * b[0] for a, b in itertools.pairwise(points))) / 2 == near(22400)


def from_nothing(drawing):
    """The same drawing without anything that came straight from the file."""
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    return drawing


def plain(start):
    """The start of an element. Without a region, it has some leftover memory where the hatching goes."""
    return start if start[27] else start[:28] + bytes(4) + start[32:]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_a_new_file_is_like_the_one_the_program_made(path):
    old = Document.parse(path.read_bytes())
    data, notes = tigercad.write(from_nothing(oldcad.read(path)))
    new = Document.parse(data)
    assert new.trial == 0
    assert "free trial" in str(notes[0 if len(notes) == 1 else 1])
    hidden = any(element.boundary and not element.hatch for element in old.elements)
    assert len(notes) == 1 + hidden
    if hidden or path.stem == "text-empty":
        return
    for ours, theirs in zip(new.elements, old.elements, strict=True):
        assert plain(ours.start) == plain(theirs.start)
        if ours.kind == 2:
            assert (ours.numbers(0, 4), ours.text) == (near(theirs.numbers(0, 4), abs=1e-9), theirs.text)
        elif ours.kind == 3:
            assert ours.body[:20] == theirs.body[:20]
            assert (ours.measures, ours.text) == (theirs.measures, theirs.text)
            for mine, other in zip(ours.measured, theirs.measured, strict=True):
                assert mine == near(other, abs=1e-9)
        else:
            assert ours.numbers() == near(theirs.numbers(), abs=1e-9)
        assert len(ours.boundary) == len(theirs.boundary)
        assert ours.boundary[:1] == [] or ours.boundary[0].numbers() == near(ours.numbers(), abs=1e-9)
    for size in ("arrow", "bullet"):
        assert getattr(new, size) in (-1, near(getattr(old, size)))


def test_a_changed_drawing_keeps_the_rest_as_it_was():
    drawing = sample("everything")
    drawing.objects.append(model.Object(99, "line", shapes=[Line([(0, 170), (80, 170)], Pen(3, colour=BLACK))]))
    data, notes = tigercad.write(drawing)
    old, new = drawing.source, Document.parse(data)
    assert (notes, new.trial, new.arrow) == ([], 10962, old.arrow)
    # It goes after the other lines.
    added = next(element for element in new.elements if element not in old.elements)
    assert [element for element in new.elements if element is not added] == old.elements
    assert (added.kind, added.look[3], added.numbers()) == (0, 2, (0, 170, 80, 170))
    assert [element.kind for element in new.elements] == sorted(element.kind for element in new.elements)


def made(*things, **more):
    return model.Drawing("test", [model.Object(1, "thing", shapes=list(things))], "mm", **more)


def written(*things, **more):
    data, notes = tigercad.write(made(*things, **more))
    return Document.parse(data), " ".join(map(str, notes))


def test_arrows_have_one_size():
    ends = {"ends": ("arrow", "bullet"), "end_sizes": (4, 3)}
    thick = Line([(0, 0), (9, 0)], Pen(3), ends=("", "arrow"), end_sizes=(0, 8))
    document, notes = written(Line([(0, 0), (9, 0)], Pen(), **ends), thick)
    assert (document.arrow, document.bullet) == (4, 3)  # as one on a thick line is twice as long
    assert "same size" not in notes
    # A clockwise arc is stored the other way round.
    document, notes = written(Arc((0, 0), 5, 2, 1, Pen(), **ends), Line([(0, 0), (9, 0)], Pen(), **ends))
    assert document.elements[1].look[1:3] == (1, 2)
    assert document.elements[1].numbers() == near((0, 0, 5, 1, 1))
    _, notes = written(thick, Line([(0, 0), (9, 0)], Pen(), **ends))
    assert "same size" not in notes
    _, notes = written(Line([(0, 0), (9, 0)], Pen(), ends=("arrow", ""), end_sizes=(5, 0)), thick)
    assert "Every arrow in a drawing has the same size" in notes
    document, _ = written(Line([(0, 0), (160, 0)], Pen(), ends=("arrow", "")))
    assert document.arrow == 2


def test_areas():
    square = [(0, 0), (4, 0), (4, 4), (0, 4)]
    hatched = Fill(BLACK, rules=ruled(((math.pi / 4, 3),)))
    document, notes = written(Area([square], hatched, Pen()))
    assert [len(element.boundary) for element in document.elements] == [0, 0, 0, 4]
    assert document.elements[-1].hatch == 2
    assert "shows" not in notes
    document, notes = written(Area([square], hatched))
    assert ([len(element.boundary) for element in document.elements], "shows" in notes) == ([4], True)
    circle = Arc((0, 0), 2, 0, math.tau, Pen())
    document, _ = written(Area([circle], hatched, Pen()))
    assert [element.numbers()[3:] for element in document.elements] == [(0, math.pi), (math.pi, math.pi)]
    document, notes = written(Area([square], Fill(BLACK)))
    assert len(document.elements) > 10
    assert "became lines" in notes


def test_colours_and_layers():
    red, white = Colour(rgb=(255, 0, 0)), Colour(rgb=(255, 255, 255))
    lines = [Line([(0, y), (9, y)], Pen(), layer=y) for y in (1, 2)]
    layers = {1: model.Layer(1, red), 2: model.Layer(2, white)}
    document, notes = written(*lines, layers=layers, paper=(0, 0, 0))
    assert [element.colour for element in document.elements] == [255, 0]
    assert "doesn't have layers" in notes
    assert "the paper does" in notes
    assert only("line-changed-to-construction").pen.colour.number == 1
    back = Line([(0, 0), (1, 0)], Pen(colour=Colour(rgb=(176, 224, 230))))
    assert written(back)[0].elements[0].colour == 0x02E6E0B0


def test_a_text_that_is_too_narrow_or_long():
    document, notes = written(Text((1, 2), "W" * 90, "Roman", 10, 4, align="right", length=300))
    assert [len(element.text) for element in document.elements] == [80, 10]
    assert "smaller" in notes
    back = [shape for item in oldcad.read(document.to_bytes()).objects for shape in item.shapes]
    assert back[1].position[0] + back[1].length == near(1, abs=1e-6)
    assert back[1].position[1] == near(2)


def test_dimensions_of_other_programs_become_lines():
    points = [(0, 0), (9, 0)]
    document, _ = written(Dimension("length", points, pen=Pen()))
    kinds = [element.kind for element in document.elements]
    (usual,) = written(Dimension("angle", [(0, 0), (6, 8), (5, 0), (0, 5)], 5, style=dimensions.Style(2, "TYP")))[
        0
    ].elements
    assert kinds[0] == 0 and usual.kind not in kinds
    style = dimensions.Style(2, "TYP")
    ours = Dimension("angle", [(0, 0), (6, 8), (5, 0), (0, 5)], 5, style=style)
    (element,) = written(ours)[0].elements
    # The arc goes through the label, wherever its ends were.
    assert (element.text, element.measured[2]) == ("TYP", near((0, 0, 10, 0, math.pi / 2)))


def test_other_formats_get_arrows_and_dimensions_as_lines():
    data, notes = oldcad.formats.cadvantage.write(sample("dim-large-angle"))
    assert "A dimension became lines and text" in [note.text for note in notes]
    assert len(oldcad.read(data).objects) >= 5


def test_the_name_of_the_format(tmp_path):
    drawing = sample("line-base")
    assert oldcad.write(drawing, tmp_path / "out.tgc") == []
    assert (tmp_path / "out.tgc").read_bytes() == (DATA / "fine" / "line-base.tgc").read_bytes()


def test_other_files_are_not_accepted():
    head = HEADER.pack(1, -1, -1, 7)
    assert tigercad.accepts(head)
    assert not tigercad.accepts(head[:-1])
    assert not tigercad.accepts(head + b"more")
    assert not tigercad.accepts(HEADER.pack(1, math.nan, -1, 7))
    # Four whole numbers and a name, as some other programs' files start.
    assert not tigercad.accepts(struct.pack("<4I48s", 1, 100, 1, 0, b"default"))
    assert not tigercad.accepts(struct.pack("<3I12s40x", 1, 100, 1, b"default"))
    assert not tigercad.accepts(HEADER.pack(2, -1, -1, 7))
    assert not tigercad.accepts(head + bytes([9]) + bytes(80))


def test_damage():
    data = (DATA / "fine" / "everything.tgc").read_bytes()
    with pytest.raises(oldcad.FormatError, match="cut short"):
        oldcad.read(data[:-9])
    drawing = oldcad.read(data[:-9], tolerant=True)
    assert "cut short" in drawing.problem
    assert len(drawing.objects) == 10
    line = START.pack(0, 0, 0, 0, 0, 1, 0, 0, 0)
    for value, said in ((math.nan, "isn't one"), (1e200, "too far away")):
        bad = HEADER.pack(1, -1, -1, 7) + 2 * (line + struct.pack("<4d", 0, 0, 1, value))
        with pytest.raises(oldcad.FormatError, match=said):
            oldcad.read(bad)
        assert said in oldcad.read(bad, tolerant=True).problem
    # Regions inside regions inside regions.
    deep = HEADER.pack(1, -1, -1, 7) + line[:27] + b"\1" + struct.pack("<2I", 1, 1)
    deep += (START.pack(1, 0, 0, 0, 0, 1, 1, 1, 1)) * 5000
    with pytest.raises(oldcad.FormatError, match="inside each other"):
        oldcad.read(deep)


@pytest.mark.parametrize("name", ["everything", "dim-large-angle", "hatch-dome-on-arc", "line-arrows-both"])
def test_damaged_files_do_not_crash(name):
    whole = (DATA / "fine" / f"{name}.tgc").read_bytes()
    chance = random.Random(name)
    for _ in range(100):
        copy = bytearray(whole[: chance.choice((len(whole), chance.randrange(1, len(whole))))])
        for _ in range(chance.choice((1, 5, 30))):
            copy[chance.randrange(4, max(5, len(copy))) % len(copy)] = chance.choice((0, 255, chance.randrange(256)))
        try:
            drawing = oldcad.read(bytes(copy), tolerant=True)
            raster.draw(drawing, size=(64, 64))
            tigercad.write(from_nothing(drawing))
        except oldcad.FormatError:
            pass


@pytest.mark.parametrize("drawn", [True, False])
def test_every_kind_of_dimension(drawn):
    data, notes = oldcad.formats.tigercad.write(sheet(drawn=drawn))
    texts = [text for _, text in found(oldcad.read(data))]
    assert texts == ["100", "80", "100", "85.293", "R 50", "100 DIA.", "60.255"]
    assert "A dimension became lines and text" in [note.text for note in notes]  # as words can't come before a number


DIMENSIONS = sorted(path for path in DATA.glob("**/dim-*.tgc"))


@pytest.mark.parametrize("path", DIMENSIONS, ids=lambda path: path.stem)
def test_dimensions_are_made_again_as_they_were(path):
    original, before = oldcad.read(path), oldcad.read(path)
    original.source = None
    for item in original.objects:
        for shape in item.shapes:
            if isinstance(shape, Dimension):
                shape.style = None
    after = oldcad.read(oldcad.formats.tigercad.write(original)[0])
    were, now = (
        [replace(s, style=s.style.source.style) for i in d.objects for s in i.shapes if isinstance(s, Dimension)]
        for d in (before, after)
    )
    assert len(now) == len(were) > 0
    for new, old in zip(now, were, strict=True):
        assert (new.kind, dimensions.text_of(new)) == (old.kind, dimensions.text_of(old))
        assert new.style.arrow == near(old.style.arrow, rel=1e-3)
        for place, point in zip(new.places[:3], old.places, strict=False):
            assert place == near(point, abs=0.3 * old.style.arrow)
