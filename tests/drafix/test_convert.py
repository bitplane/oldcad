"""Drafix's files as general drawings. The numbers were typed into the program, or are in its own exports."""

import math
import random
import re
import struct
import tracemalloc
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import drafix
from oldcad.formats.drafix import tables
from oldcad.formats.drafix.document import HEADER, MARK, POLY, Document
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Arc, Area, Line, Reference, Text
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data"
OURS = DATA / "drafix-atari"
FILES = sorted([*OURS.rglob("*.DWG"), *OURS.rglob("*.SYM")])
EXPORTS = sorted(OURS.rglob("*.ASC"))
near = pytest.approx


def sample(name):
    return oldcad.read(OURS / f"{name}.DWG")


def shapes(name):
    return [shape for item in sample(name).objects for shape in item.shapes]


def only(name):
    (shape,) = shapes(name)
    return shape


def exported(path):
    """The items in one of the program's own exports, as the symbols they're in, their kinds, numbers and texts."""
    lines = iter(path.read_bytes().decode("cp437").split("\r\n"))
    inside = None

    def numbers():
        return [float(number) for number in next(lines).split()]

    for kind in lines:
        text = ""
        if kind == "symdef":
            inside = next(lines)
            next(lines)
        elif kind == "enddef":
            inside = None
        elif kind in ("line", "arc", "ptmark"):
            yield inside, kind, numbers(), text
        elif kind == "symbol":
            text = re.match("[ -~]*", next(lines)).group().removesuffix(".sym")
            yield inside, kind, numbers(), text
        elif kind == "note":
            *values, count = numbers()
            yield inside, kind, values, "\n".join(next(lines) for _ in range(int(count)))
        elif kind == "poly":
            layer, pen, style, filled, closed, *_, count = numbers()
            points = [value for _ in range(int(count)) for value in numbers()]
            yield inside, kind, [layer, pen, style, filled, closed, *points], text


def read_by_us(item, inch):
    """The same from what we read. All that's known of a marker is what it looks like."""
    shape = item.shapes[0]
    pen = shape.colour if isinstance(shape, Reference) else shape.pen.colour
    look = [item.layer, pen.number]
    if item.word == "marker":
        return "ptmark", look, ""
    if isinstance(shape, Text):
        cos, sin = math.cos(shape.angle), math.sin(shape.angle)
        side = ["left", "centre", "right"].index(shape.align)
        along = shape.length * side / 2
        start = (shape.position[0] - along * cos) / inch, (shape.position[1] - along * sin) / inch
        look += [tables.FONTS.index(shape.font), side, *start, shape.height / inch, shape.angle]
        return "note", look, shape.text
    if isinstance(shape, Reference):
        place = shape.place
        return "symbol", [*look, 2, *(at / inch for at in place.origin[:2]), place.scale[0], place.angle], shape.name
    look.append(tables.DASHES.index(shape.pen.dashes))
    if isinstance(shape, Arc):
        ends = shape.start, shape.end - shape.start
        return "arc", [*look, *(at / inch for at in shape.centre), shape.radius / inch, *ends], ""
    points = shape.boundaries[0] if isinstance(shape, Area) else shape.points
    if item.word == "poly":
        closed = not shape.open if isinstance(shape, Area) else shape.closed
        look += [isinstance(shape, Area), closed]
    else:
        points = points[::-1]
    return item.word, [*look, *(value / inch for point in points for value in point)], ""


def same(ours, theirs):
    if (ours[0], ours[2]) != (theirs[0], theirs[2]):
        return False
    numbers = theirs[1][:2] if ours[0] == "ptmark" else theirs[1]
    return ours[1] == near(numbers, abs=2e-5, rel=2e-5)


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_every_file(path):
    data = path.read_bytes()
    drawing = oldcad.read(data)
    assert (drawing.program, drawing.problem) == ("Drafix 1", "")
    assert drafix.write(drawing) == (data, [])
    assert oldcad.identify(data) == [oldcad.FORMATS["drafix"]]


@pytest.mark.parametrize("path", EXPORTS, ids=lambda path: path.stem)
def test_against_the_export(path):
    """They have the same in them, though the export isn't always in the order of the file."""
    drawing = oldcad.read(path.with_suffix(".DWG"))
    theirs = {}
    for name, *item in exported(path):
        theirs.setdefault(name, []).append(item)
    ours = dict(zip(theirs.keys() - {None}, drawing.symbols, strict=True)) if len(drawing.symbols) == 1 else {}
    if len(drawing.symbols) > 1:
        ours = dict(zip([name for name in theirs if name], drawing.symbols, strict=True))
    ours = {name: symbol.children for name, symbol in ours.items()} | {None: drawing.objects}
    inch = UNITS["in"] / UNITS[drawing.unit]
    for name, items in ours.items():
        left = theirs.get(name, [])
        for item in items:
            mine = read_by_us(item, inch)
            place = next((place for place, other in enumerate(left) if same(mine, other)), None)
            assert place is not None, mine
            left.pop(place)
        assert not left


def test_lines_and_arcs():
    line = only("fine/LT0")
    # It was drawn from the left, though the file has the other end first.
    assert line.points == [near((-3, 1)), near((3, 1))]
    assert (line.pen.colour.number, line.pen.dashes) == (1, ())
    assert [shapes(f"fine/LT{number}")[0].pen.dashes for number in range(8)] == list(tables.DASHES)
    assert [only(f"fine/{name}").pen.colour.number for name in ("PEN0", "PEN5", "PEN15")] == [0, 5, 15]
    circle = only("fine/CIRC")
    assert (circle.centre, circle.radius, circle.end - circle.start) == (near((1, 0.5)), near(2), math.tau)
    assert [math.degrees(angle) for angle in (only("fine/ARC").start, only("fine/ARC").end)] == near([0, 90], abs=0.1)
    backwards = only("fine/ARCCW")
    assert [math.degrees(angle) for angle in (backwards.start, backwards.end)] == near([90, 0], abs=0.1)
    assert [math.degrees(only("fine/ARC0").start)] == near([315], abs=0.1)


def test_polys():
    box = only("fine/B1")
    assert isinstance(box, Line) and box.closed
    corners = [(-4.125, -1), (-4.125, -3), (2, -3), (2, -1)]
    assert sorted(box.points) == [near(corner) for corner in sorted(corners)]
    filled = only("fine/B1F")
    assert isinstance(filled, Area) and not filled.open and filled.fill.colour.number == 1
    assert len(only("fine/PELL").points) == 24
    assert len(only("fine/PHEX").points) == 6


def test_notes():
    note = only("fine/NTL")
    assert (note.text, note.font, note.position, note.height) == ("ABC", "Block", near((-3, 0)), near(0.5))
    assert math.degrees(only("fine/NTANG").angle) == near(30)
    assert only("fine/NTSIZE").height == near(1)
    assert only("fine/NT2").text == "ABC\nDE"
    assert only("fine/NTF").font == "Gothic Bold"
    # These were clicked at the same place, at the middle and the right of the letters.
    assert (only("fine/NTC").align, only("fine/NTC").position[0]) == ("centre", near(-3, abs=1e-3))
    assert (only("fine/NTR").align, only("fine/NTR").position[0]) == ("right", near(-3, abs=1e-3))
    assert only("fine/NTPUNC").text == '!"#$%&()*+,./:;=?@[]^?{}~'
    assert "37.147°" in [shape.text for shape in shapes("DIMS") if isinstance(shape, Text)]


def test_layers():
    drawing = sample("fine/LN3")
    assert (drawing.layers[3].name, drawing.layers[17].name) == ("WALLS", "DOORS")
    assert drawing.layer_lists == {"UPPER": list(range(16, 32))}
    assert [item.layer for item in sample("fine/LAY30").objects] == [3, 0]
    hidden = sample("fine/LAYHID")
    assert (hidden.layers[3].visible, hidden.layers[0].visible) == (False, True)
    assert sum(1 for _ in hidden.walk()) == 1
    assert not list(sample("fine/FMASK").walk())


def test_the_group():
    drawing = sample("fine/FCOPY")
    (group,) = drawing.groups
    (inside,) = (item for item in drawing.objects if item.id in group.members)
    assert inside.shapes[0].points[0][1] == near(-0.125)
    assert not sample("fine/FCLEAR").groups


def test_markers():
    items = sample("fine/MKALL").objects
    assert [item.word for item in items] == ["marker"] * 23
    assert sum(isinstance(shape, Text) for item in items for shape in item.shapes) == 0
    (cross,) = sample("fine/MKSIZE").objects
    points = [point for shape in cross.shapes for point in shape.points]
    assert sum(x for x, _ in points) / len(points) == near(2)
    assert sum(y for _, y in points) / len(points) == near(1)


def test_symbols():
    drawing = sample("fine/SYMNEST")
    small, both = drawing.symbols
    assert [len(small.children), len(both.children)] == [2, 7]
    places = [shape.place for shape in shapes("fine/SYMSC") if isinstance(shape, Reference)]
    typed = {(0, 0): (1, 0), (2, 1): (1, 0), (-3, -2): (1, 0), (3, -2): (1, 90), (-3, 2): (2, 0)}
    found = {tuple(map(round, place.origin[:2])): (place.scale[0], math.degrees(place.angle)) for place in places}
    assert found == {at: near(how) for at, how in typed.items()}
    loose = oldcad.read(OURS / "fine" / "ELLF.SYM")
    assert (loose.front, loose.symbols, len(loose.objects)) == (None, [], 2)


def test_units_and_scale():
    drawing = sample("fine/SMM")
    assert (drawing.unit, only("fine/SMM").points[0]) == ("mm", near((-3 * 25.4, 2 * 25.4)))
    assert (drawing.front.size, drawing.front.unit, drawing.views[1].scale) == ((17, 11), "in", 1)
    small = sample("fine/SSCALE")
    assert (small.unit, small.views[1].scale) == ("mm", 4)
    # The sheet is still around the middle of the drawing.
    assert small.views[1].origin == near((17 / 2 * 4 * 25.4, 11 / 2 * 4 * 25.4))


def test_the_title_block():
    project = sample("fine/PJ1").source.project
    assert (project["title"], project["project"], project["number"]) == ("TITLE ONE", "PROJECT TWO", "NUMBER 5")
    assert (project["draftsman"], project["revision"]) == ("DRAFTER FOUR", "REV 6")


def test_damage():
    chance = random.Random(1)
    for name in ("GUARD", "fine/SYMNEST", "fine/MIXED", "fine/ELLF"):
        path = OURS / f"{name}.DWG"
        data = (path if path.exists() else path.with_suffix(".SYM")).read_bytes()
        for turn in range(150):
            broken = bytearray(data)
            for _ in range(chance.choice((1, 4, 30))):
                broken[chance.randrange(len(data))] = chance.randrange(256)
            if turn % 3 == 0:
                del broken[chance.randrange(len(data)) :]
            broken = bytes(broken)
            for tolerant in (False, True):
                try:
                    drawing = drafix.read(broken, tolerant)
                except oldcad.FormatError:
                    continue
                sum(1 for _ in drawing.walk())
                drafix.write(drawing)
                if turn % 10 == 0:
                    raster.draw(drawing, (100, 100))


def test_a_file_that_is_cut_short():
    data = (OURS / "GUARD.DWG").read_bytes()
    with pytest.raises(oldcad.FormatError, match="cut short"):
        drafix.read(data[:3000])
    drawing = drafix.read(data[:3000], tolerant=True)
    assert len(drawing.objects) > 50 and "cut short" in drawing.problem


def test_a_poly_that_says_it_is_long():
    """A count of points that the file doesn't have, which mustn't take any memory."""
    data = Document.parse((OURS / "fine" / "EMPTY.DWG").read_bytes()).header + bytes(4) + MARK + bytes(2)
    data += struct.pack(">H4B4H4x", POLY, 0, 1, 0, 6, 22, 171, 10, 65535) + bytes(4000)
    tracemalloc.start()
    with pytest.raises(oldcad.FormatError):
        drafix.read(data)
    assert tracemalloc.get_traced_memory()[1] < 5e6
    tracemalloc.stop()


def test_symbols_in_themselves():
    data = (OURS / "fine" / "SYMNEST.DWG").read_bytes()
    document = Document.parse(data)
    first, second = document.symbols
    copy = next(item for item in second.items if item.text == first.name)
    for item in (copy, *document.items):
        if item.text:
            item.text = second.name
    first.items.append(copy)
    second.items.append(copy)
    drawing = drafix.read(document.to_bytes())
    with pytest.raises(oldcad.FormatError, match="too many copies"):
        sum(1 for _ in drawing.walk())


def test_files_of_other_programs():
    """AutoCAD and others also call their drawings DWG, and a symbol file hardly says what it is."""
    for path in DATA.rglob("*"):
        if path.is_file() and path.suffix != ".png" and OURS not in path.parents:
            with path.open("rb") as file:
                assert not drafix.accepts(file.read()), path
    start = struct.pack(">HHI4f12x", 0, 0x40, 0, 0, 0, 1, 1)
    assert not drafix.accepts(start + b"name.sym\0" + bytes(4))
    assert not drafix.accepts(bytes(HEADER))
