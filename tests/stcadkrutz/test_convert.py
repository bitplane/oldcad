"""What's read from ST-CAD files, against the numbers that were typed when they were drawn."""

import math
import random
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import stcadkrutz
from oldcad.formats.stcadkrutz import document as raw
from oldcad.formats.stcadkrutz import tables
from oldcad.formats.stcadkrutz.document import Document, Record
from oldcad.model.shapes import Arc, Area, Dimension, Ellipse, Line, Lines, Marker, Text

MINE = Path(__file__).parents[1] / "data" / "st-cad"
FILES = sorted(path for path in MINE.rglob("*") if path.suffix.upper() in (".DVG", ".PTP", ".SYM"))


def near(value, off=0.001):
    return pytest.approx(value, abs=off)


def read(name):
    return oldcad.read(MINE / (name if "." in name else f"{name}.DVG"))


def shapes(name, kind=None):
    found = [shape for item in read(name).everything() for shape in item.shapes]
    return [shape for shape in found if kind is None or isinstance(shape, kind)]


def said(drawing):
    """What each dimension says."""
    return [
        shape.text
        for item in drawing.everything()
        if item.shapes and isinstance(item.shapes[0], Dimension)
        for shape in item.drawn
        if isinstance(shape, Text)
    ]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_every_file(path):
    data = path.read_bytes()
    assert Document.parse(data).to_bytes() == data
    assert oldcad.identify(data) == [oldcad.FORMATS["stcadkrutz"]]
    drawing = oldcad.read(path)
    assert not drawing.problem and not drawing.notes
    assert stcadkrutz.write(drawing) == (data, [])


def test_there_are_files():
    assert len([path for path in FILES if path.parent.name != "written"]) == 124


def test_lines_in_groups():
    drawing = read("02LINES")
    first, second = (item.shapes[0] for item in drawing.objects[:2])
    assert first.points == [near((10, 10)), near((60, 10))] and second.points[1] == near((120, 10))
    assert len(drawing.objects) < 36 == len(list(drawing.walk()))
    rectangle = read("fine/rectangle").objects[0]
    assert rectangle.word == "group" and len(rectangle.children) == 4
    assert len(read("fine/rectangle-ungrouped").objects) == 4


def test_round_things():
    found = shapes("03CIRCLE")
    assert {shape.radius for shape in found if isinstance(shape, Arc) and shape.centre == near((25, 30))} == {15, 10, 5}
    level, turned, part = (shape for shape in found if isinstance(shape, Ellipse))
    assert level.centre == near((40, 110)) and level.radii == near((30, 12)) and not level.angle
    assert turned.angle == near(math.radians(30))
    assert (part.start, part.end) == (near(math.radians(30)), near(math.radians(200)))
    (arc,) = shapes("fine/arc-across-0", Arc)
    assert (arc.start, arc.end) == (near(math.radians(300)), near(math.radians(420)))


def test_points_and_construction_lines():
    drawing = read("04MISC")
    words = [item.word for item in drawing.objects]
    assert words.count("construction line") == 4 and words.count("point") == 2
    points = [item for item in read("05POINT1").objects if isinstance(item.shapes[0], Marker)]
    assert [item.shapes[0].points[0] for item in points] == [near((50, 50)), near((100, 50)), near((150, 100))]
    assert any(isinstance(shape, Arc) and shape.radius == near(6) for shape in points[0].drawn)


def test_layers_and_colours():
    drawing = read("06LAYERS")
    assert [layer.name for layer in drawing.layers.values()] == ["0", "Red dashes", "Hidden"]
    assert [layer.visible for layer in drawing.layers.values()] == [True, True, False]
    assert drawing.layers[1].colour.rgb == (255, 0, 0) and drawing.layers[2].colour.rgb == (0, 0, 255)
    lines = {item.shapes[0].points[0][1]: item.shapes[0] for item in drawing.objects}
    lines = [lines[place] for place in sorted(lines)]
    assert lines[1].pen.colour.rgb == (0, 255, 255) and lines[1].pen.dashes == tables.STYLES[2]
    assert lines[2].pen.colour.by == "layer" and lines[2].pen.dashes == tables.STYLES[3]
    pens = [line for line in shapes("07PENS", Line) if max(x for x, _ in line.points) == near(60, 0.1)]
    assert [line.pen.colour.rgb for line in sorted(pens, key=lambda line: line.points[0][1])] == list(
        tables.COLOURS[:15]
    )
    assert read("fine/line-pen-width-1mm").objects[0].shapes[0].pen.width == 1


def test_texts():
    texts = {text.text: text for text in shapes("08TEXT1", Text)}
    assert [texts[f"High {size}"].height for size in ("2.5", "3.5", "5", "7", "10")] == [
        near(size, 0.01) for size in (2.5, 3.5, 5, 7, 10)
    ]
    assert [round(math.degrees(texts[name].angle)) for name in ("90", "180", "270", "45")] == [90, 180, 270, 45]
    assert [texts[name].align for name in ("left", "centre", "right")] == ["left", "centre", "right"]
    assert texts["mirror"].mirrored and texts["mirror"].position == near((200, 60))
    assert texts["wide"].width / texts["narrow"].width == near(2, 0.01)
    (slanted,) = shapes("fine/text-slant-15", Text)
    assert math.degrees(slanted.slant) == near(15)
    (accents,) = shapes("fine/text-accents", Text)
    assert "Ä" in accents.text and "ß" in accents.text
    assert shapes("fine/text-serif", Text)[0].font == "Liberation Serif"


def test_what_dimensions_say():
    assert said(read("10DIMS")) == ["80", "40,0 mm", "(89,44)", "free text"]
    assert sorted(said(read("11DIMS2"))) == sorted(["R20"] * 4 + ["40", "ø40", "45°", "90°", "90°"])
    assert said(read("16SCALE")) == ["20"]
    assert said(read("LANTERN")) == ["60", "70", "50", "30"]


def test_where_a_dimension_is():
    drawing = read("10DIMS")
    level = next(item for item in drawing.objects if item.shapes and isinstance(item.shapes[0], Dimension))
    assert level.shapes[0].points == [near((40, 40)), near((120, 40)), near((40, 25)), near((120, 25))]
    typed = next(shape for shape in shapes("10DIMS", Dimension) if shape.text)
    assert typed.text == "free text"


def test_numbers_in_other_units():
    """The program wrote these for the same dimension when only the unit in the file was another."""
    document = Document.parse((MINE / "fine" / "dim-with-unit.DVG").read_bytes())
    wanted = {0: "100 mm", 1: "10 cm", 2: "1 dm", 3: "0 m", 5: "4in."}
    for unit, text in wanted.items():
        values = list(document.values)
        values[12] = unit
        new = replace(document, head=raw.HEAD.pack(*values))
        assert said(oldcad.read(new.to_bytes())) == [text]


def test_filled_areas():
    areas = shapes("13FILLS", Area)
    assert len(areas) == 14 and areas[0].pen and not areas[2].pen
    assert [area.fill.cover for area in areas[2:10]] == [
        near(v, 0.01) for v in (0, 1 / 8, 1 / 4, 1 / 2, 5 / 8, 3 / 4, 7 / 8, 1)
    ]
    assert areas[3].fill.back.rgb == (255, 255, 255)
    assert min(len(area.boundaries[0]) for area in areas) == 3


def test_a_hatching_is_one_thing():
    drawing = read("fine/hatch-45deg-5mm")
    (hatching,) = (item for item in drawing.objects if item.word == "hatching")
    assert isinstance(hatching.shapes[0], Lines) and len(hatching.shapes[0].lines) == 14


def test_sheets_scales_units_and_the_origin():
    drawing = read("16SCALE")
    assert drawing.unit == "cm" and drawing.front.size == (297, 420) and drawing.views[1].scale == 2
    x, y = drawing.views[1].origin
    assert (x, y) == near((9.266904, 21.523132))
    # Places are from the origin, so the corner of the sheet is at less than nothing.
    assert drawing.objects[0].children[0].shapes[0].points[0] == near((-x, -y))
    (circle,) = shapes("17INFO")
    assert circle.centre == near((3, 2)) and circle.radius == near(1)
    assert read("fine/sheet-a5").front.size == (210, 148)


def test_symbols():
    library = read("PARTS.SYM")
    assert [symbol.name for symbol in library.symbols] == ["Plate", "Arrow"]
    assert len(list(library.symbols[0].children)) and len(library.objects) == 2
    assert len(read("fine/clipboard-line").objects) == 1


def older(name, version):
    """The same drawing as an older version would have it, going by what those look like."""
    document = Document.parse((MINE / f"{name}.DVG").read_bytes())
    layers = [raw.LAYER.unpack(layer)[0].split(b"\0")[0] for layer in document.layers]
    settings = document.settings[: raw.SETTINGS.size].ljust(raw.OLD_SETTINGS, b"\1") + b"\x08" * raw.OLD_LAYERS
    records = []
    for record in document.records:
        pen = record.pen | record.flags & 0xF0 if record.kind in (raw.LENGTH, raw.RADIUS, raw.ANGLE) else record.pen
        data = record.data[:4] + bytes((pen,)) + record.data[6:]
        records.append(Record(data, version))
    start = b"STCAD" + str(version).zfill(4).encode()
    layers += [b""] * (raw.OLD_LAYERS - len(layers))
    return Document(start, document.texts, document.head, layers, settings, records).to_bytes()


@pytest.mark.parametrize("version", [95, 98, 101])
def test_older_versions(version):
    data = older("11DIMS2", version)
    drawing = oldcad.read(data)
    assert said(drawing) == said(read("11DIMS2")) and stcadkrutz.write(drawing) == (data, [])
    drawing.objects.pop()
    after = Document.parse(stcadkrutz.write(drawing)[0])
    assert after.version == raw.LATEST and len(after.records) == len(read("11DIMS2").objects) - 1


def test_other_files_arent_taken():
    assert not stcadkrutz.accepts(b"") and not stcadkrutz.accepts(b"STCAD") and not stcadkrutz.accepts(b"STCAD0999")
    assert not stcadkrutz.accepts(b"STCADabcd") and stcadkrutz.accepts(b"STCAD0110")


@pytest.mark.parametrize("name", ["11DIMS2.DVG", "PARTS.SYM", "08TEXT1.DVG"])
def test_damaged_files(name):
    data = (MINE / name).read_bytes()
    for size in (*range(0, len(data), 13), len(data) - 1):
        try:
            stcadkrutz.read(data[:size], tolerant=True)
        except FormatError:
            pass
    chance = random.Random(1)
    for _ in range(300):
        bad = bytearray(data)
        for _ in range(chance.choice((1, 3, 30))):
            bad[chance.randrange(len(bad))] = chance.randrange(256)
        for tolerant in (False, True):
            try:
                list(stcadkrutz.read(bytes(bad), tolerant=tolerant).walk())
            except FormatError:
                pass
