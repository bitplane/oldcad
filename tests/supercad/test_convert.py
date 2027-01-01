"""Test drawings from SuperCAD, against the numbers that were typed for them."""

import math
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import supercad
from oldcad.formats.supercad import document as raw
from oldcad.formats.supercad import tables
from oldcad.formats.supercad.document import Document, Layer, Library, Record, Symbol
from oldcad.model.shapes import Arc, Area, Ellipse, Line, Outline, Reference, Text
from oldcad.shared import atari

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "supercad"
FILES = sorted(path for path in MINE.rglob("*") if path.suffix in (".zng", ".bid", ".smd"))
UNIT = 25.4 / 320
near = pytest.approx


def shapes(name, layer=None):
    return [shape for item in oldcad.read(MINE / name).objects if layer in (None, item.layer) for shape in item.shapes]


def places(points, high=3624):
    """Points as the lists of test drawings have them, in units from the top left."""
    return [(round(x / UNIT, 3), round(high - y / UNIT, 3)) for x, y in points]


def zng(records, symbols=()):
    libraries = {1: Library(list(symbols), len(symbols))} if symbols else {}
    order = [(raw.LAYER, 1), *((raw.LIBRARY, 1) for _ in libraries)]
    return Document(raw.DRAWING, {1: Layer(records=records)}, libraries, order).to_bytes()


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.name)
def test_every_file_is_read_whole(path):
    data = path.read_bytes()
    found = Document.parse(data)
    assert (found.problem, found.damaged, found.rest) == ("", b"", b"")
    assert found.to_bytes() == data
    assert oldcad.identify(data) == [oldcad.FORMATS["supercad"]]
    records = [record for layer in found.layers.values() for record in layer.records]
    assert all(record.known for record in records)
    drawing = oldcad.read(path)
    assert supercad.write(drawing) == (data, [])


def test_no_other_files_are_taken_for_one():
    others = [path for path in DATA.rglob("*") if path.is_file() and MINE not in path.parents]
    assert len(others) > 1000
    assert [path for path in others if supercad.accepts(path.read_bytes())] == []
    assert not any(map(supercad.accepts, (b"", b"\0" * 40, b"\0" * 200, b"\xff" * 200, bytes(range(256)))))


def test_lines():
    lines = shapes("linien.zng")
    assert len(lines) == 22
    for number, line in enumerate(lines[:6]):
        assert places(line.points) == [(120, 128 + 80 * number), (720, 148 + 80 * number)]
        assert line.pen.dots == atari.DASHES[number + 1]
    assert [line.pen.weight for line in lines[6:10]] == [1, 3, 5, 7]
    assert [line.ends for line in lines[10:19]] == [
        (first, last) for first in ("", "arrow", "") for last in ("", "arrow", "")
    ]
    assert places([line.points[0] for line in lines[19:]]) == [(2160, 128), (2400, 248), (2240, 488)]


def test_shapes():
    found = shapes("formen.zng")
    slice_, wedge, box, circle, ellipse = found[:5]
    assert isinstance(slice_.boundaries[0], Outline)
    arc = slice_.boundaries[0].parts[1]
    assert places([arc.centre]) == [(240, 188)] and arc.radii == near((120 * UNIT,) * 2)
    assert [math.degrees(angle) for angle in (arc.start, arc.end)] == near([30, 130])
    arc = wedge.boundaries[0].parts[1]
    assert arc.radii == near((160 * UNIT, 80 * UNIT))
    assert [math.degrees(angle) for angle in (arc.start, arc.end)] == near([200, 330])
    assert places(box.boundaries[0]) == [(920, 88), (1240, 88), (1240, 288), (920, 288)]
    assert isinstance(circle.boundaries[0], Arc) and isinstance(ellipse.boundaries[0], Ellipse)
    assert all(shape.fill == tables.fill(1) for shape in found[:5])
    # Wide lines are solid whatever type they have.
    assert all(shape.pen.weight == 3 and shape.pen.dots == () for shape in found[5:10])


@pytest.mark.parametrize(
    "name, start, end", [("bogen30", 30, 120), ("bogen300", 300, 400), ("bogenneg", 30, 90), ("ebog300", 300, 400)]
)
def test_arcs_go_anticlockwise(name, start, end):
    (arc,) = shapes(f"fine/{name}.zng")
    assert [math.degrees(angle) for angle in (arc.start, arc.end)] == near([start, end])


def test_patterns():
    boxes = shapes("muster.zng")[:36]
    assert [box.fill for box in boxes] == [tables.fill(number) for number in range(36)]
    assert places([box.boundaries[0][0] for box in boxes[:10]]) == [
        *((120, 48 + 152 * number) for number in range(9)),
        (400, 48),
    ]


def test_texts():
    found = {shape.text: shape for shape in shapes("text.zng")}
    heights = {"Rohr 1": 5, "Glas 3": 7, "Tor 4": 12, "Dach 5": 10, "Holz 6": 14, "Blech 9": 24}
    assert {text: round(found[text].height / UNIT / 4) for text in heights} == heights
    assert places([found["Tor 4"].position]) == [(120, 108)]
    assert found["Schief"].slant and found["Strich"].underlined and not found["Tor 4"].underlined
    turns = {text: round(math.degrees(found[text].angle)) for text in ("W90", "W180", "W270")}
    assert turns == {"W90": 90, "W180": 180, "W270": 270}
    assert [shape.text for shape in shapes("fine/umlaut.zng")] == ["öäü", "ÖÄÜ", "'#~§"]


@pytest.mark.parametrize("name, size", [("eckea4", (2560, 3624)), ("eckeq", (3616, 2560)), ("eckea3", (3616, 5120))])
def test_the_line_ends_in_the_corner_of_the_sheet(name, size):
    drawing = oldcad.read(MINE / f"fine/{name}.zng")
    assert drawing.sheet.size == near([length * UNIT for length in size])
    assert drawing.objects[0].shapes[0].points[1] == near((size[0] * UNIT, 0))


def test_layers():
    drawing = oldcad.read(MINE / "ebenen.zng")
    assert sorted(drawing.layers) == [1, 2, 3, 4, 5, 6]
    for number in drawing.layers:
        first, *_, text = shapes("ebenen.zng", number)
        across, down = 360 * (number - 1), 80 * (number - 1)
        assert places(first.points) == [(160 + across, 168 + down), (400 + across, 168 + down)]
        assert first.pen.dots == atari.DASHES[number] and text.text == f"E{number}"
    assert sorted(oldcad.read(MINE / "bidtest.zng").layers) == [1, 5]


def area_of(edge):
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(edge, [*edge[1:], edge[0]], strict=True))) / 2


def test_a_flood_fill_goes_to_the_lines_around_it():
    fill = next(item for item in oldcad.read(MINE / "fuell.zng").objects if item.word == "flood fill")
    (area,) = fill.shapes
    ((edge),) = area.boundaries
    outline = [(1040, 928), (1440, 888), (1600, 1128), (1160, 1248)]
    assert area_of(edge) / UNIT**2 == near(area_of(outline), rel=0.02)
    assert area.fill == tables.fill(10, back=False)


def test_a_flood_fill_gets_out_through_a_gap():
    drawing = oldcad.read(MINE / "fuellauf.zng")
    (area,) = drawing.objects[-1].shapes
    assert sum(map(area_of, area.boundaries)) > 0.95 * math.prod(drawing.sheet.size)
    assert any("flood fill" in note.text for note in drawing.notes)
    # A dashed line doesn't hold it, and a gap has to have a whole dot in it.
    fills = [item.shapes[0] for item in oldcad.read(MINE / "strich.zng").objects if item.word == "flood fill"]
    held, *others = (area_of(fill.boundaries[0]) / UNIT**2 for fill in fills)
    assert held == near(200 * 152, rel=0.05) and all(size > 90000 for size in others)
    fills = [item.shapes[0] for item in oldcad.read(MINE / "spalt.zng").objects if item.word == "flood fill"]
    sizes = [area_of(fill.boundaries[0]) / UNIT**2 for fill in fills]
    assert max(sizes[:5]) < 0.7 * sizes[5]


def test_symbols():
    drawing = oldcad.read(MINE / "symbole.zng")
    (symbol,) = drawing.symbols
    assert symbol.name == "WINKEL" and len(symbol.children) == 7
    assert places(symbol.children[0].shapes[0].points, 0) == [(-120, -120), (120, -120)]
    copies = [item.shapes[0] for item in drawing.objects if isinstance(item.shapes[0], Reference)]
    assert places([copies[0].place.origin[:2]]) == [(800, 248)]
    assert all(copy.target == symbol.id for copy in copies)

    def corner(copy):
        """Where the filled corner of a copy goes, in units from its middle."""
        (x, y), middle = copy.place.point((-96 * UNIT, 104 * UNIT)), copy.place.origin
        return round((x - middle[0]) / UNIT), round((middle[1] - y) / UNIT)

    # As it is, turned by 90 and 270 degrees, mirrored left to right and upside down, and bigger.
    assert [corner(copy) for copy in copies[:6]] == [
        (-96, -104),
        (-104, 96),
        (104, -96),
        (96, -104),
        (-96, 104),
        (-115, -125),
    ]


def test_links_that_lead_nowhere():
    drawing = oldcad.read(MINE / "hive.zng")
    lost = [item for item in drawing.objects if item.word == "symbol" and item.shapes[0].target is None]
    assert len(lost) == 9 and all(item.drawn == [] for item in lost)
    assert [note.count for note in drawing.notes if "isn't in the file" in note.text] == [9]


def test_symbols_can_be_in_other_slots():
    for slot in (2, 3):
        drawing = oldcad.read(MINE / f"fine/slot{slot}.zng")
        assert list(drawing.source.libraries) == [slot]
        assert drawing.objects[0].shapes[0].target == drawing.symbols[0].id


def test_a_file_of_symbols_is_shown_as_its_pages():
    drawing = oldcad.read(MINE / "fine/grkl.smd")
    assert [symbol.name for symbol in drawing.symbols] == ["GROSS", "KLEIN"]
    big, small = (item.shapes[0].place.origin for item in drawing.objects)
    # The second one is on the next page, and nearer the top of that.
    assert big[1] - small[1] == near((1480 - 4 * (44 + 152 - 52 - 4)) * UNIT)


def test_an_unknown_record_is_kept():
    odd = Record(30, (1, 2, 3, 4))
    data = zng([Record(raw.LINE, (0, 0, 40, 40, 0, 0, 1, 1)), odd, Record(raw.LINE, (0, 0, 80, 40, 0, 0, 1, 1))])
    drawing = supercad.read(data)
    assert [len(item.shapes) for item in drawing.objects] == [1, 0, 1]
    assert any("doesn't know" in note.text for note in drawing.notes)
    drawing.objects.pop()
    again = Document.parse(supercad.write(drawing)[0])
    assert again.layers[1].records[1] == odd


def test_damaged_files():
    data = (MINE / "symbole.zng").read_bytes()
    whole = len(supercad.read(data).objects)
    for end in range(0, len(data), 37):
        cut = data[:end]
        try:
            drawing = supercad.read(cut, tolerant=True)
        except FormatError:
            continue
        assert drawing.problem and len(drawing.objects) <= whole
        assert supercad.write(drawing)[0] == cut
        with pytest.raises(FormatError):
            supercad.read(cut)
    assert len(supercad.read(data[:-20], tolerant=True).objects) == whole


def test_symbols_in_themselves():
    """The program never makes one of these, and hangs if there is one."""
    inside = Record(raw.PLACED, (1, 1, 10, 10, 0, 0, 0, 0, 10))
    many = Symbol(1, b"A".ljust(16, b"\0"), [inside] * 10 + [Record(raw.TEXT, (0, 0, 0, 10, 0), b"A\0")])
    with pytest.raises(FormatError, match="too many"):
        supercad.read(zng([inside], [many]))
    one = Symbol(1, b"A".ljust(16, b"\0"), [inside, Record(raw.LINE, (0, 0, 40, 40, 0, 0, 1, 1))])
    assert supercad.read(zng([inside], [one])).objects


def test_there_can_be_too_much_to_fill():
    lines = [Record(raw.LINE, (0, y % 3600, 2560, (y * 7) % 3600, 0, 0, 1, 1)) for y in range(6000)]
    drawing = supercad.read(zng([*lines, Record(raw.SEED, (2, 2, 10))]))
    assert any("too much" in note.text for note in drawing.notes)


def test_kinds():
    kinds = {type(shape) for name in ("formen", "text", "linien", "symbole") for shape in shapes(f"{name}.zng")}
    assert kinds == {Arc, Area, Ellipse, Line, Reference, Text}
