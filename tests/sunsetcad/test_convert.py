"""What's read from SunsetCAD files, against the numbers that were typed when they were drawn."""

import math
import random
import struct
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import sunsetcad
from oldcad.formats.sunsetcad import document as raw
from oldcad.formats.sunsetcad import tables
from oldcad.formats.sunsetcad.convert import convert
from oldcad.formats.sunsetcad.document import Document
from oldcad.model.shapes import Arc, Area, Line, Lines, Text
from oldcad.shared import raster

MINE = Path(__file__).parents[1] / "data" / "sunsetcad"
FILES = sorted(MINE.rglob("*.SSD"))
near = pytest.approx


def read(name):
    return oldcad.read(MINE / f"{name}.SSD")


def only(name, kind=None):
    """The last thing in a drawing, or the last of its kind."""
    return [item for item in read(name).objects if kind in (None, item.word)][-1]


def corners(line):
    xs, ys = zip(*line.points, strict=True)
    return near((min(xs), min(ys), max(xs), max(ys)))


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_every_file(path):
    data = path.read_bytes()
    assert Document.parse(data).to_bytes() == data
    assert oldcad.identify(data) == [oldcad.FORMATS["sunsetcad"]]
    drawing = oldcad.read(path)
    assert not drawing.problem and not drawing.notes
    assert sunsetcad.write(drawing) == (data, [])


def test_there_are_files():
    assert len([path for path in FILES if path.parent.name != "written"]) == 61


def test_lines_and_boxes():
    (line,) = read("EXLINE").objects
    assert line.shapes[0].points == [near((4, 5)), near((7, 6))] and line.layer == 0
    box = only("EXACTLB")
    assert box.shapes[0].closed and len(box.shapes[0].points) == 4 and (8, 2, 10, 3) == corners(box.shapes[0])
    assert len(read("BASE").objects) == 5 and len(read("EXPLODE").objects) == 8
    for name, box in {"MIRROR": (5, 2, 6.5, 3), "ROTATE": (6.5, 2, 7.5, 3.5), "COPY": (7.5, 4.5, 9, 5.5)}.items():
        assert box in [corners(item.shapes[0]) for item in read(name).objects if item.word == "polyline"]


def test_layers():
    drawing = read("LAYERS")
    line, layer = drawing.objects[-1], drawing.layers[2]
    assert line.shapes[0].points == [near((4, 2)), near((6, 3))] and line.shapes[0].pen.dots == tables.DASHES[1]
    assert (line.layer, layer.name, layer.colour.rgb, layer.visible) == (2, "CUT", (128, 0, 0), True)
    assert not read("HIDDEN").layers[2].visible and read("PROTECT").layers[2].visible
    found = [(layer.colour.number, layer.colour.rgb) for layer in read("fine/COLOURS").layers.values()]
    assert set(found) >= set(enumerate(tables.PALETTE[:15]))


def test_curves():
    circle, arc = only("CIRCLE").shapes[0], only("ARC").shapes[0]
    assert (circle.centre, circle.radius) == (near((5, 7)), near(0.75)) and circle.end - circle.start == math.tau
    assert (arc.centre, arc.radius) == (near((8, 6)), near(1))
    assert [math.degrees(angle) for angle in (arc.start, arc.end)] == near([25, 135], abs=1e-4)
    (point,) = only("POINT").shapes
    assert isinstance(point, Area) and (point.boundaries[0].centre, point.boundaries[0].radius) == (
        near((6, 7)),
        near(0.12),
    )
    bezier, poly = (only(name).shapes[0] for name in ("BEZIER", "POLY"))
    assert len(bezier.points) == 21 and [bezier.points[0], bezier.points[-1]] == [
        near((4.421875, 1.171875)),
        near((5.390625, 1.578125)),
    ]
    assert poly.points == [near((7.125, 4.625)), near((8.125, 4.203125)), near((9.484375, 4.921875))]
    fillet = only("FILLET", "arc").shapes[0]
    assert (fillet.centre, fillet.radius) == (near((3.5, 3.5)), near(0.5))
    assert fillet.end - fillet.start == near(math.pi / 2)


def test_paper_scale_and_origin():
    drawing = read("METRIC")
    assert (drawing.unit, drawing.front.name, drawing.front.size) == ("mm", "A4", (297, 210))
    assert drawing.objects[0].shapes[0].points == [near((25.4, 50.8)), near((101.6, 50.8))]
    wide, high = read("MOUSELN").front.size
    assert (wide, high) == near((210 / 25.4, 297 / 25.4))
    drawing = read("PGENTRY")
    view = drawing.views[1]
    assert (drawing.unit, view.scale, view.corner) == ("in", 2, (1, 0.5))
    assert drawing.objects[-1].shapes[0].points == [near((4, 4)), near((8, 4))]


def test_text():
    text = only("TEXT").shapes[0]
    face = tables.letters_of("Liberation Sans")
    assert (text.text, text.font, text.align) == ("PLATE", "Liberation Sans", "left")
    assert text.height == near(0.28 * face.capital) and math.degrees(text.angle) == near(12)
    fine = {name: only(f"fine/T{name}", "text").shapes for name in ("BOLD", "ITALIC", "UNDER", "STRIKE", "RIGHT")}
    assert fine["BOLD"][0].bold and not fine["ITALIC"][0].bold and fine["ITALIC"][0].slant == tables.SLANT
    assert fine["UNDER"][0].underlined and [type(shape) for shape in fine["STRIKE"]] == [Text, Line]
    assert fine["RIGHT"][0].align == "right" and only("fine/TCENTRE").shapes[0].align == "centre"
    assert only("fine/TMONO").shapes[0].proportional is False
    lines = [item.shapes[0].text.count("\n") for item in read("fine/TTHREE").objects]
    assert sorted(lines) == [0, 0, 1]


def test_upside_down_text():
    """What the program drew for a text with this bit, at its size on the screen in the picture."""
    drawing = read("written/REVERSED")
    texts = [[shape.text for shape in item.shapes] for item in drawing.objects if item.word == "text"]
    assert texts == [["LEFT"], ["TURN"], ["CENTRE"], ["RIGHT"], ["TWO", "LINES"], ["MID", "DLE"]]
    turned = [round(math.degrees(item.shapes[0].angle)) for item in drawing.objects[:3]]
    assert turned == [180, 210, 180]


def test_grouped_lines_that_do_not_meet():
    document = Document.parse((MINE / "EXACTLB.SSD").read_bytes())
    records = document.blocks[0].items
    records[2], records[3] = records[3], records[2]
    (item,) = [item for item in convert(document).objects if item.word == "lines"]
    assert isinstance(item.shapes[0], Lines) and len(item.shapes[0].lines) == 4


def test_unknown_records_stay():
    data = (MINE / "TEXT.SSD").read_bytes()
    document = Document.parse(data)
    first = document.blocks[0].items[0]
    odd = raw.Record(struct.pack("<H", 99) + first.data[2:])
    document.blocks[0].items[0] = odd
    drawing = sunsetcad.read(document.to_bytes())
    assert [note.text for note in drawing.notes] == ["Something that oldcad doesn't know was left out"]
    assert sunsetcad.write(drawing)[0] == document.to_bytes()


def test_damaged_files():
    """They're read as far as that goes, or not at all, and what's read can be drawn and saved."""
    chance = random.Random(1)
    for name in ("TEXT", "DRAINBRD", "fine/TTHREE"):
        data = (MINE / f"{name}.SSD").read_bytes()
        broken = [data[:length] for length in range(0, len(data), 97)]
        for _ in range(60):
            changed = bytearray(data)
            for _ in range(chance.randint(1, 12)):
                changed[chance.randrange(0x602, len(data))] = chance.randrange(256)
            broken.append(bytes(changed))
        for one in broken:
            try:
                drawing = sunsetcad.read(one)
            except FormatError:
                continue
            raster.draw(drawing, (60, 60))
            sunsetcad.write(drawing)
            drawing.source = None
            sunsetcad.write(drawing)


def test_other_data_is_not_taken():
    data = (MINE / "TEXT.SSD").read_bytes()
    chance = random.Random(2)
    for other in (b"", bytes(4000), chance.randbytes(4000), b"\xff" * 4000, bytes(1) + data, data[:0x500]):
        assert oldcad.FORMATS["sunsetcad"] not in oldcad.identify(other)


def test_other_programs_files_are_not_taken():
    others = (path for folder in MINE.parent.iterdir() if folder != MINE for path in folder.rglob("*"))
    taken = []
    for path in others:
        if path.is_file():
            with path.open("rb") as file:
                taken += [path] * raw.accepts(file.read(10000))
    assert not taken


def test_whole_arcs():
    arc = only("fine/ARC270").shapes[0]
    assert isinstance(arc, Arc) and math.degrees(arc.end - arc.start) == near(270, abs=1e-3)
