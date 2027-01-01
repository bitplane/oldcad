"""Reading First CADD's drawings, against its own Save ASCII of them and the numbers that were typed."""

import io
import itertools
import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import firstcadd
from oldcad.formats.firstcadd import document as raw
from oldcad.formats.firstcadd import places
from oldcad.formats.firstcadd.document import Document, Record
from oldcad.model.shapes import Arc, Ellipse, Line, Marker, Reference, Text
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data" / "first-cadd-atari"
FILES = sorted(path for path in DATA.rglob("*") if path.suffix in (".DWG", ".CMP", ".FNT"))
COMMANDS = {
    "PO": raw.POINT,
    "LI": raw.LINE,
    "RE": raw.RECTANGLE,
    "RP": raw.POLYGON,
    "C2": raw.CIRCLE,
    "A3": raw.ARC,
    "EP": raw.ELLIPSE,
    "CV": raw.CURVE,
    "TD": raw.LETTER,
    "TE": raw.LETTER_END,
    "TP": raw.PLACED_LETTER,
    "CD": raw.COMPONENT,
    "CE": raw.COMPONENT_END,
    "CP": raw.PLACED_COMPONENT,
}
SETTINGS = {"SL": "layer", "T#": "detail", "LK": "colour", "LT": "style"}


def listed(path):
    """The records that the program lists in a text file."""
    now, found, setting = {}, [], None
    lines = path.read_bytes().replace(b"\0", b"").decode("ascii").splitlines()
    for line in lines:
        if setting:
            now[setting] = int(line)
            setting = None
        elif line.strip() in ("C#", "PU"):
            setting = "component" if line.strip() == "C#" else None
        elif line.strip() in SETTINGS:
            setting = SETTINGS[line.strip()]
        elif line.strip() in COMMANDS:
            found.append(Record(COMMANDS[line.strip()], **now))
        elif found and len(line) == 24:
            found[-1].points.append((float(line[:12]), float(line[12:])))
        elif found and found[-1].kind in raw.NAMED and not found[-1].name:
            found[-1].name = line.encode()
    return found


def split(records):
    """The definitions by name, and everything else."""
    definitions, loose, into = {}, [], None
    for record in records:
        if record.kind in raw.STARTS:
            into = definitions.setdefault((record.kind, record.name), [])
        (loose if into is None else into).append(record)
        if record.kind in raw.STARTS.values():
            into = None
    return definitions, loose


def assert_same(one, other, size):
    looks = [(record.kind, record.layer, record.colour, record.style, record.name) for record in (one, other)]
    assert looks[0] == looks[1]
    if one.kind in (raw.POLYGON, raw.PLACED_LETTER):
        assert one.detail == other.detail
    points = one.points[:3] if one.kind == raw.ELLIPSE else one.points  # the text doesn't have the last
    assert len(points) == len(other.points)
    for a, b in zip(points, other.points, strict=True):
        assert (a[0] * size, a[1] * size) == pytest.approx(b, abs=2e-5, rel=2e-5)


@pytest.mark.parametrize("path", sorted(DATA.rglob("*.TXT")), ids=lambda path: path.stem)
def test_the_file_has_what_the_program_lists(path):
    document = Document.parse(path.with_suffix(".DWG").read_bytes())
    size = 25.4 if path.stem == "MMLINE" else 1
    (definitions, loose), (theirs, their_loose) = split(document.records), split(listed(path))
    assert len(loose) == len(their_loose)
    for one, other in zip(loose, their_loose, strict=True):
        assert_same(one, other, size)
    # It lists the ones that nothing uses too, but doesn't save them in the drawing.
    assert set(definitions) <= set(theirs)
    for name, records in definitions.items():
        for one, other in zip(records, theirs[name], strict=True):
            assert_same(one, other, size)


def shapes(name):
    return [item.shapes[0] for item in oldcad.read(DATA / name).objects]


def flat(points):
    return [value for point in points for value in point]


def near(*points):
    return pytest.approx(flat(points), abs=2e-5)


def test_everything():
    drawing = oldcad.read(DATA / "fine/ALLKINDS.DWG")
    kinds = "point line rectangle polygon circle arc ellipse curve component text"
    assert [item.word for item in drawing.objects] == kinds.split()
    assert (drawing.unit, drawing.program, drawing.notes) == ("in", "First CADD", [])
    point, line, rectangle, polygon, circle, arc, ellipse, curve, component, text = (
        item.shapes[0] for item in drawing.objects
    )
    assert isinstance(point, Marker) and flat(point.points) == near((2, 2))
    assert flat(line.points) == near((4, 2), (10, 2)) and not line.closed
    assert flat(rectangle.points) == near((12, 2), (18, 2), (18, 6), (12, 6)) and rectangle.closed
    assert len(polygon.points) == 5 and polygon.closed and polygon.points[0] == pytest.approx((8, 8))
    assert all(math.dist(corner, (6, 8)) == pytest.approx(2) for corner in polygon.points)
    assert isinstance(circle, Arc) and (*circle.centre, circle.radius) == pytest.approx((12, 9, 2))
    assert circle.end - circle.start == math.tau
    assert (*arc.centre, arc.radius, arc.start, arc.end) == pytest.approx((18, 9, 2, 0, math.pi), abs=1e-5)
    assert isinstance(ellipse, Ellipse) and ellipse.radii == pytest.approx((4, 2))
    assert flat([ellipse.centre]) == near((26, 4))
    for corner in ((4, 14), (8, 18), (12, 14), (16, 18)):
        assert min(math.dist(corner, point) for point in curve.points) < 1e-4
    assert isinstance(component, Reference) and component.name == "L1"
    assert component.place.origin[:2] == pytest.approx((26, 12))
    assert (text.text, text.font, text.height) == ("ALL", "MAIN", 2)
    assert text.position == pytest.approx((20, 14))
    assert text.length == pytest.approx(2 * 2 + 1.5)


@pytest.mark.parametrize(
    ("name", "texts"),
    [
        ("TEXT.DWG", ["PANEL", "PART"]),
        ("fine/TXSPACE.DWG", ["A B"]),
        ("fine/TXLINES.DWG", ["AB", "CD"]),
        ("fine/TXLONG.DWG", ["THE QUICK BROWN FOX 0123456789"]),
        ("fine/TXSYMB.DWG", ['!"#$%&()*+-./:?@']),
        ("TEXTROT.DWG", ["AB"]),
    ],
)
def test_letters_make_texts(name, texts):
    assert [shape.text for shape in shapes(name)] == texts


def test_a_turned_text():
    (text,) = shapes("TEXTROT.DWG")
    assert (text.height, math.degrees(text.angle), text.pen.colour.number) == pytest.approx((0.25, 30, 2))


def test_an_arc_goes_through_its_middle_point():
    for name, centre in (("ARC3", (10.0, 12.0)), ("fine/ARC3REV", (10.0, 12.0)), ("fine/ARC0X", (10.0, 10.0))):
        (arc,) = shapes(f"{name}.DWG")
        points = Document.parse((DATA / f"{name}.DWG").read_bytes()).records[0].points
        if name == "fine/ARC0X":
            assert (*arc.centre, arc.radius) == pytest.approx((*centre, 5), abs=1e-4)
        assert arc.start < arc.end <= arc.start + math.tau
        first, middle, last = (math.atan2(y - arc.centre[1], x - arc.centre[0]) for x, y in points)
        assert (middle - arc.start) % math.tau < arc.end - arc.start
        assert {round(math.cos(arc.start), 4), round(math.cos(arc.end), 4)} == {
            round(math.cos(first), 4),
            round(math.cos(last), 4),
        }


def test_a_curve_bends_like_the_program_s():
    """Places on the curve through 0,0 10,10 and 20,0, measured on the screen of the program."""
    corners = places.curve([(0, 0), (10, 10), (20, 0)])
    for place in ((1.53, 1.653), (2.97, 3.87), (4.628, 6.52), (7.002, 8.98), (10, 10)):
        lines = itertools.pairwise(corners)
        assert min(math.dist(place, a) + math.dist(place, b) - math.dist(a, b) for a, b in lines) < 0.05


def test_copies():
    drawing = oldcad.read(DATA / "COMP.DWG")
    (symbol,) = drawing.symbols
    assert symbol.name == "PAD" and [child.word for child in symbol.children] == ["rectangle", "circle"]
    first, second = (item.shapes[0] for item in drawing.objects if item.word == "component")
    assert first.place.origin[:2] == pytest.approx((14, 4)) and first.place.scale == (1, 1)
    assert second.place.origin[:2] == pytest.approx((22, 4)) and second.place.scale == pytest.approx((2, 2))
    assert math.degrees(second.place.angle) == pytest.approx(45)


def test_a_mirrored_copy():
    across, up = oldcad.read(DATA / "fine/CPMIRR.DWG").walk()
    assert across.place.point(across.shape.points[1]) == pytest.approx((8, 10))
    assert up.place.point(up.shape.points[1]) == pytest.approx((10, 11))


def test_components_in_components():
    drawing = oldcad.read(DATA / "fine/NEST3.DWG")
    assert [symbol.name for symbol in drawing.symbols] == ["L1", "L2", "L3"]
    ends = {tuple(map(round, seen.place.point(point))) for seen in drawing.walk() for point in seen.shape.points}
    assert ends == {(10, 10), (12, 10), (10, 11), (12, 11), (10, 12)}


def component(name, *members):
    return [Record(raw.COMPONENT, points=[(0, 0)], name=name), *members, Record(raw.COMPONENT_END, points=[(0, 0)])]


def placed(name, scale=(1, 1), angle=0):
    return Record(raw.PLACED_COMPONENT, points=[(0, 0), scale, (angle, 0)], name=name)


def test_a_circle_stays_round_in_a_stretched_copy():
    """The program draws it through the point that its rim had, wherever that goes."""
    circle = Record(raw.CIRCLE, points=[(1, 0), (2, 0)])
    drawing = firstcadd.read(Document([*component(b"C", circle), placed(b"C", (2, 1))]).to_bytes())
    ((seen,),) = [list(drawing.walk())]
    assert (seen.shape.centre, seen.shape.radius) == ((2, 0), 2)
    assert drawing.objects[0].worked_out


def test_angles_are_added_in_a_stretched_copy():
    line = Record(raw.LINE, points=[(0, 0), (1, 0)])
    inner, outer = component(b"IN", line), component(b"OUT", placed(b"IN", angle=90))
    drawing = firstcadd.read(Document([*inner, *outer, placed(b"OUT", (3, 1))]).to_bytes())
    ((seen,),) = [list(drawing.walk())]
    assert seen.shape.lines[0][1] == pytest.approx((0, 3), abs=1e-9)


def test_a_component_in_itself():
    inside = component(b"A", placed(b"B"), placed(b"B")), component(b"B", placed(b"A"), placed(b"A", (1, 2), 30))
    drawing = firstcadd.read(Document([*inside[0], *inside[1], placed(b"A"), placed(b"NONE")]).to_bytes())
    assert len(drawing.notes) == 2
    list(drawing.walk())
    raster.draw(drawing, (50, 50))


def test_many_copies_of_copies_stop_somewhere():
    circle = Record(raw.CIRCLE, points=[(0, 0), (1, 0)])
    records = component(b"0", circle)
    for number in range(1, 30):
        records += component(b"%d" % number, *[placed(b"%d" % (number - 1), (1, 2))] * 8)
    drawing = firstcadd.read(Document([*records, placed(b"29", (1, 2))]).to_bytes())
    assert "so many" in str(drawing.notes[0])


@pytest.mark.parametrize("name", ["TEXT", "COMP", "ELLIPS"])
def test_the_pc_s_kind_of_file_has_the_same_in_it(name):
    here = oldcad.read(DATA / {"ELLIPS": "ELLIPSE.DWG"}.get(name, f"{name}.DWG"))
    there = oldcad.read(DATA / f"{name}PC.DWG")
    assert there.source.for_pc and not here.source.for_pc
    assert [(item.word, item.shapes) for item in there.objects] == [(item.word, item.shapes) for item in here.objects]
    assert [symbol.children for symbol in there.symbols] == [symbol.children for symbol in here.symbols]


def test_a_file_that_was_converted_back():
    """The converter doesn't write the last row, and its 0 isn't quite that. The program opens those files."""
    data = (DATA / "COMP.DWG").read_bytes()
    zero = raw.pack_float(raw.NOTHING)
    document = Document.parse(data)
    for record in document.records:
        points = (tuple(value or raw.NOTHING for value in point) for point in record.points)
        rows = b"".join(raw._row(number, point, False) for number, point in enumerate(points, 1))
        record.rows = rows + record.rows[len(rows) :]
    document.end = b""
    assert zero == b"\x80\0\0\0" and zero in document.to_bytes()
    assert oldcad.read(document.to_bytes()).objects == oldcad.read(data).objects


def test_a_component_or_font_shows_what_it_has():
    for name, kinds in (("PAD.CMP", [Line, Arc]), ("PADPC.CMP", [Line, Arc]), ("fine/L1.CMP", [Line, Line])):
        assert [type(seen.shape) for seen in oldcad.read(DATA / name).walk()] == kinds
    (letter,) = oldcad.read(DATA / "fine/OURSFONT.FNT").objects
    assert isinstance(letter.shapes[0], Text) and letter.shapes[0].text == "A"
    drawn = [value for line in letter.drawn[0].lines for point in line for value in point]
    assert drawn == pytest.approx([0, 0, 0.5, 1, 0.5, 1, 0.75, 0], abs=1e-6)


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.name)
def test_damage(path):
    data = path.read_bytes()
    if len(data) > 20000:
        data = data[:20000]
    for end in range(0, len(data), max(1, len(data) // 25)):
        cut = data[:end]
        if firstcadd.accepts(cut):
            drawing = firstcadd.read(cut, tolerant=True)
            assert drawing.problem or cut == data or firstcadd.read(cut)
    for place in range(0, len(data), max(1, len(data) // 60)):
        changed = bytearray(data)
        changed[place] ^= 0xFF
        try:
            drawing = firstcadd.read(bytes(changed), tolerant=True)
        except oldcad.FormatError:
            continue
        for seen in drawing.walk():
            assert seen


def test_only_its_own_files():
    """Its files are taken for nothing else, and nothing else for one of them."""
    for path in FILES:
        assert oldcad.identify(path) == [oldcad.FORMATS["firstcadd"]], path
    others = [path for path in DATA.parent.rglob("*") if DATA not in path.parents and path.is_file()]
    for path in others:
        with path.open("rb") as file:
            start = file.read(12)
            # The first row says what comes next, so only a few get further than that.
            if len(start) > 2 and start[:2] == b"\0\0" or start[:2] == b"\xff\xff":
                assert not firstcadd.accepts(start + file.read()), path


def test_a_file_that_ends_early():
    data = (DATA / "LINE.DWG").read_bytes()
    with pytest.raises(oldcad.FormatError):
        firstcadd.read(data[:-10])
    drawing = oldcad.read(io.BytesIO(data[:-10]), tolerant=True)
    assert drawing.problem and len(drawing.objects) == 1
    assert replace(drawing, problem="").objects == oldcad.read(data).objects
