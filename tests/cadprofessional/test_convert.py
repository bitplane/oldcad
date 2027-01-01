"""What's read from CAD project files, against the numbers that were typed when they were drawn."""

import math
import random
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import cadprofessional
from oldcad.formats.cadprofessional import document as raw
from oldcad.formats.cadprofessional import patterns
from oldcad.formats.cadprofessional.convert import convert
from oldcad.formats.cadprofessional.document import Document
from oldcad.model.shapes import Arc, Area, Line, Text
from oldcad.shared import parts

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "cad-professional-atari"
FILES = sorted(MINE.rglob("*.CAD"))
near = pytest.approx


def read(name):
    return oldcad.read(MINE / f"{name}.CAD")


def shapes(name):
    return [shape for item in read(name).everything() for shape in item.shapes]


def corners(shape):
    """The left, top, right and bottom from the top left of an A4 sheet, as the notes have them."""
    points = shape.points if isinstance(shape, Line) else shape.boundaries[0]
    xs, ys = zip(*points, strict=True)
    return near((min(xs), 210 - max(ys), max(xs), 210 - min(ys)), abs=1e-4)


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_every_file(path):
    data = path.read_bytes()
    document = Document.parse(data)
    assert document.to_bytes() == data
    assert raw.checksum(document.records) == document.header.checksum or not document.records
    assert oldcad.identify(data) == [oldcad.FORMATS["cadprofessional"]]
    drawing = oldcad.read(path)
    assert not drawing.problem and not drawing.notes


def test_no_other_file_is_taken():
    for path in DATA.rglob("*"):
        if path.is_file() and path.suffix.lower() in (".cad", ".dwg", ".zei", ".mdf") and MINE not in path.parents:
            assert not cadprofessional.accepts(path.read_bytes()), path


@pytest.mark.parametrize(
    ("name", "end"), [("LINE1", (80, 180)), ("LINE2", (80, 150)), ("fine/BLINE", (140, 170)), ("fine/PEN2", (140, 170))]
)
def test_lines(name, end):
    (line,) = shapes(name)
    assert line.points[1] == near(end)
    assert line.pen.weight == (3 if name == "fine/PEN2" else 1)


def test_arrows_and_dashes():
    assert [shapes(f"fine/ARROW{end}")[0].ends for end in "12S"] == [("arrow", ""), ("", "arrow"), ("arrow", "arrow")]
    assert len({shapes(name)[0].pen.dots for name in ("LINEB", "LINEDOT", "LINEDASH", "fine/LSTYLE4")}) == 4
    assert shapes("fine/LCOLOR")[0].pen.colour.rgb == (255, 255, 255)


def test_boxes():
    assert corners(shapes("RECT1")[0]) == (20, 30, 80, 60)
    assert corners(shapes("fine/BRECT")[0]) == (60, 60, 120, 100)
    assert corners(shapes("fine/MOVED")[0]) == (97.5, 75, 157.5, 115)
    assert parts.box_of(shapes("fine/RRECT")[0])[:4] == near((60, 110, 120, 150))
    assert shapes("RECTNOL")[0].pen is None
    line, box = shapes("fine/OVWHITE")
    assert isinstance(line, Line) and box.fill.colour.rgb == (255, 255, 255)
    assert isinstance(shapes("fine/OVNOFILL")[1], Line)


def test_circles():
    (circle,) = shapes("CIRCLE1")
    around = circle.boundaries[0] if isinstance(circle, Area) else circle
    assert (around.centre, around.radius) == (near((50, 160)), near(20))
    arc = shapes("fine/ARC")[-1]
    assert isinstance(arc, Arc) and (arc.centre, arc.radius) == (near((60, 150)), near(20))
    assert [round(math.degrees(angle)) for angle in (arc.start, arc.end)] == [30, 120]
    arc = shapes("fine/ARCX0")[-1]
    assert [round(math.degrees(angle)) for angle in (arc.start, arc.end)] == [330, 390]


def test_groups():
    (group,) = read("fine/NEST").objects
    assert [len(item.children) for item in group.children] in ([2, 0], [0, 2])
    assert len(read("fine/UNGRP").objects) == 2


def test_patterns():
    found = shapes("fine/PATTERNS")
    assert len(found) == 40
    for number, shape in enumerate(found):
        across, down = number % 5, number // 5
        assert corners(shape) == (40 + 45 * across, 20 + 22 * down, 70 + 45 * across, 35 + 22 * down)
    assert len({shape.fill.dots for shape in found}) > 35


@pytest.mark.parametrize(
    ("name", "texts"),
    [
        ("fine/TLONG", ["ABCDEFGHIJKLMNOPQRSTUVWXYZ"]),
        ("fine/TLINES", ["FIRST LINE", "second line", "3rd"]),
        ("fine/TROT90", ["ABC"]),
        ("TEXTMIX", ["ABC"] * 3),
        ("FERRY", ["46 IN.", "FERRY LANDING", "1 IN. = 1 FT."]),
    ],
)
def test_texts(name, texts):
    found = [shape for shape in shapes(name) if isinstance(shape, Text)]
    assert [shape.text for shape in found] == texts
    assert {shape.angle for shape in found} == {math.pi / 2 if name == "fine/TROT90" else 0}


def test_styles_of_texts():
    plain, slanted, lined, small = (shapes(f"fine/{name}")[0] for name in ("TBASE", "TKURS", "TUNDER", "TSIZE6"))
    assert slanted.slant and lined.underlined and not (plain.slant or plain.underlined)
    assert small.height < plain.height


@pytest.mark.parametrize(
    ("name", "scale"), [("fine/SCALE5", 5), ("fine/SCALE25", 25), ("fine/SCALE10", 10), ("FERRY", 12)]
)
def test_scales(name, scale):
    drawing = read(name)
    assert [view.scale for view in drawing.views.values()] == [near(scale)]
    assert drawing.front.size == (297, 210)


def test_a_film_at_its_real_size():
    """The piers of the ferry landing are 16 by 40 inches."""
    boxes = [item.shapes[0] for item in read("FERRY").objects if item.word == "rectangle"]
    xs, ys = zip(*boxes[0].boundaries[0], strict=True)
    assert (max(xs) - min(xs), max(ys) - min(ys)) == (near(16 * 25.4, rel=1e-3), near(40 * 25.4, rel=1e-3))


def test_sheets():
    sizes = {name: read(name).front.size for name in ("PORTRAIT", "fine/SHA0", "fine/SHA3", "fine/SHA5")}
    assert sizes == {
        "PORTRAIT": (210, 297),
        "fine/SHA0": (1189, 841),
        "fine/SHA3": (420, 297),
        "fine/SHA5": (210, 148),
    }


def test_what_nobody_knows_has_a_note():
    document = read("LINE1").source
    line = document.records[0]
    records = [line, *document.records[1:], replace(line, type=77), replace(line, look=line.look & ~1023 | 8 | 50 << 4)]
    notes = [note.text for note in convert(Document(document.header, records)).notes]
    assert "There's a record of the unknown type 77" in notes


def test_white_hides_what_is_behind_it():
    """A white area does in the program even if it should be see-through, but a pattern doesn't."""
    assert patterns.fill(patterns.WHITE, 1, True).colour.rgb == (255, 255, 255)
    assert patterns.fill(patterns.PATTERN, 28, True).back is None
    assert patterns.fill(patterns.PATTERN, 28).back.rgb == (255, 255, 255)


@pytest.mark.parametrize("name", ["FERRY", "fine/ALL", "fine/NEST", "fine/TLONG"])
def test_damaged_files(name):
    data = (MINE / f"{name}.CAD").read_bytes()
    for length in range(0, len(data), 23):
        try:
            cadprofessional.read(data[:length])
        except FormatError:
            continue
    chance = random.Random(1)
    for _ in range(60):
        broken = bytearray(data)
        for _ in range(chance.randrange(1, 9)):
            broken[chance.randrange(len(broken))] = chance.randrange(256)
        try:
            drawing = cadprofessional.read(bytes(broken))
        except FormatError:
            continue
        assert cadprofessional.write(drawing)
