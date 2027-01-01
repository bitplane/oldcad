"""What's read from MTcad files, against the numbers that were typed and the program's own DXF of each drawing."""

import itertools
import math
import random
import tracemalloc
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError
from oldcad.formats import mtcad
from oldcad.formats.mtcad import document as raw
from oldcad.formats.mtcad import tables
from oldcad.formats.mtcad.document import Document, Item
from oldcad.model.shapes import Arc, Area, Colour, Line, Marker, Reference, Text
from oldcad.shared import curves, raster
from oldcad.shared.beside import beside
from oldcad.shared.beside import linked as found_by

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "mtcad"
FILES = sorted(path for path in MINE.rglob("*") if path.suffix in oldcad.FORMATS["mtcad"].extensions)
near = pytest.approx


def read(name):
    return oldcad.read(MINE / (name if "." in name else f"{name}.dra"))


def shapes(name, kind=object):
    return [shape for item in read(name).everything() for shape in item.shapes if isinstance(shape, kind)]


def ends(line):
    return [round(value, 3) for point in line.points for value in point]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem + path.suffix)
def test_every_file(path):
    data = path.read_bytes()
    assert Document.parse(data).to_bytes() == data
    assert oldcad.identify(data) == [oldcad.FORMATS["mtcad"]]
    drawing = oldcad.read(path)
    assert not drawing.problem and drawing.program == "MTcad"


def test_no_other_file_is_taken_for_one():
    others = [path for path in DATA.rglob("*") if path.is_file() and path not in FILES and path.suffix != ".png"]
    for path in others:
        if "mtcad" in path.parts and path.suffix == ".dra":
            continue
        with open(path, "rb") as file:
            assert not mtcad.accepts(file.read()), path


def test_lines():
    found = shapes("lines", Line)
    assert [ends(line) for line in found[:5]] == [[2000, y, 12000, y] for y in range(2000, 7000, 1000)]
    assert [line.pen.dots for line in found[:5]] == list(tables.STYLES)
    coloured = [line for line in found if line.points[0][0] == 14000]
    assert [line.pen.colour.number for line in coloured] == list(range(1, 16))
    assert all(ends(line) == [14000, 1000 * n, 18000 + 200 * n, 1000 * n] for n, line in enumerate(coloured, 1))


def test_circles_and_a_point():
    found = shapes("circles", Arc)
    assert [(*arc.centre, arc.radius) for arc in found[:2]] == [(4000, 4000, 2000), (10000, 4000, 1500)]
    assert found[-1].pen.dots == tables.STYLES[2]
    assert [point.points for point in shapes("circles", Marker)] == [[(26000, 2000)]]


def test_arcs():
    found = [(*arc.centre, round(math.degrees(arc.start)), round(math.degrees(arc.end))) for arc in shapes("arcs", Arc)]
    assert found[0] == (4000, 4000, 0, 90)
    assert found[1][:3] == (10000, 4000, 90) and found[1][3] % 360 == 0
    assert all(arc.end > arc.start for arc in shapes("arcs", Arc))


def test_texts():
    found = {text.text: text for text in shapes("text", Text)}
    assert math.degrees(found["Slope"].angle) == near(30) and math.degrees(found["Down"].angle) == near(315)
    shed = found["Shed 12"]
    assert (shed.height, shed.length) == (near(600 * tables.CAPITAL), 7 * 400)
    assert shed.position == (3000, near(3000 + 600 * tables.UNDER))
    gap = found["Gap"]
    assert gap.length == 3 * 400 + 2 * 300 and gap.letter_spacing == near(300 / 400)
    assert found["Font 1"].font == "Gothic" and found["小屋"].font == "Mincho"
    assert {found[f"Bay {side}{'bmt'[row]}"].align for side in "l" for row in range(3)} == {"left"}
    assert [found[f"Bay {side}b"].position[0] for side in "lcr"] == [10000, 16000, 22000]
    assert found["平\n面\n図"].length == 400


def test_layers():
    layers = read("layers").layers
    assert {number: layer.name for number, layer in layers.items() if layer.name} == {
        3: "Walls",
        4: "Doors",
        5: "壁",
        6: "Fixed",
        7: "Look",
        8: "Empty one",
        40: "Forty",
    }
    assert [number for number, layer in layers.items() if not layer.visible] == [5]
    assert read("layers").layer_lists == {"House": [3, 4], "Rest": [5, 6]}
    shown = {number for number, layer in read("layergrp").layers.items() if layer.visible}
    assert {3, 4} <= shown and not {5, 6, 7} & shown


def test_scales_and_units():
    for name, scale in (("s100", 100), ("s50", 50), ("s1", 1), ("s2to1", 0.5)):
        assert read(name).layers[1].scale == scale
    assert read("s2to1").source.scale == 0.5
    for name in ("s100", "p01", "p0001", "cm", "metre"):
        drawing = read(name)
        [line] = [shape for item in drawing.everything() for shape in item.shapes if isinstance(shape, Line)]
        expected = [1, 0.5, 3, 1.5] if name == "metre" else [1000, 500, 3000, 1500]
        assert (ends(line), drawing.unit) == (expected, {"cm": "cm", "metre": "m"}.get(name, "mm"))


# The program's own DXF


def flat(drawing):
    """What's drawn: lines and arcs as numbers, and the letters of the texts."""
    lines, arcs, words = [], [], []
    for found in drawing.walk():
        shape = curves.moved(found.shape, found.place, 1e-6) if found.place else found.shape
        if isinstance(shape, Line):
            points = [*shape.points, *shape.points[: 1 if shape.closed else 0]]
            pairs = itertools.pairwise(points)
            lines += [tuple(value for point in sorted((a[:2], b[:2])) for value in point) for a, b in pairs]
        elif isinstance(shape, Arc):
            whole = abs(shape.end - shape.start) > 6.28
            angles = (0, 0) if whole else (math.degrees(shape.start) % 360, math.degrees(shape.end) % 360)
            arcs.append((*shape.centre[:2], shape.radius, *angles))
        elif isinstance(shape, Text):
            words += shape.text.replace("\n", "")
    return lines, arcs, sorted(words)


def unmatched(ours, theirs, by):
    left = list(theirs)
    missed = []
    for one in ours:
        for other in left:
            if all(abs(a - b) <= by or abs(abs(a - b) - 360) <= 0.01 for a, b in zip(one, other, strict=True)):
                left.remove(other)
                break
        else:
            missed.append(one)
    return missed, left


# Turned links are wrong in the program's DXF, and it leaves out linked texts and pictures.
NOT_SO = {"links", "links-base", "extras", "lkrtfit"}
PAIRS = [path for path in sorted(MINE.rglob("*.dxf")) if path.stem not in NOT_SO]


@pytest.mark.parametrize("path", PAIRS, ids=lambda path: path.stem)
def test_the_same_as_the_programs_dxf(path):
    ours, theirs = oldcad.read(path.with_suffix(".dra")), oldcad.read(path)
    (lines, arcs, words), (their_lines, their_arcs, their_words) = flat(ours), flat(theirs)
    by = 1.01 * ours.source.unit[1]  # as it rounds what's turned
    assert unmatched(lines, their_lines, by) == ([], [])
    assert unmatched(arcs, their_arcs, by) == ([], [])
    assert words == their_words
    assert lines or arcs or words


def test_places_of_texts():
    """The DXF has the left bottom of the first letter's place."""
    theirs = {shape.text: shape for shape in shapes("text.dxf", Text)}
    for text in shapes("text", Text):
        if "\n" in text.text or text.text not in theirs:
            continue
        left = text.length * {"left": 0, "centre": 0.5, "right": 1}[text.align]
        under = tables.UNDER * text.height / tables.CAPITAL
        cos, sin = math.cos(text.angle), math.sin(text.angle)
        x, y = text.position
        corner = x - left * cos + under * sin, y - left * sin - under * cos
        assert corner == near(theirs[text.text].position[:2], abs=1.5), text.text


# What's in groups, and what comes from other places


def test_groups_and_copies():
    drawing = read("copies")
    assert [item.word for item in drawing.objects][:2] == ["group", "group"]
    triangle = drawing.objects[1]
    copies = [shape for item in drawing.everything() for shape in item.shapes if isinstance(shape, Reference)]
    assert len(copies) == 8 and {copy.target for copy in copies} == {triangle.id}


def test_copies_show_what_follows_on():
    """A copy only has the records of its group that come after each other."""
    count = [len(list(read(name).walk())) for name in ("copies", "copies-changed", "copies-updated", "copies-orphan")]
    assert count[0] == count[2] > count[1] > count[3] == 4


def test_a_copy_of_itself():
    source = read("copies").source
    record = next(item for item in source.items if item.kind == raw.TEXT and item.about[4] == raw.COPY)
    source.items.append(Item(record.kind, record.values, record.colour, 0, 1, record.copied[0], 0, record.more))
    drawing = mtcad.read(source.to_bytes())
    assert len(list(drawing.walk())) < 1000


def test_links():
    found = {line for line, *_ in [(tuple(ends(shape)),) for shape in linked("links")]}
    assert (2000, 2000, 4000, 3000) in found
    assert (10000, 2000, 14000, 4000) in found  # as it's from a drawing at 1:50


def linked(name):
    return [
        curves.moved(found.shape, found.place, 1e-6)
        for found in read(name).walk()
        if isinstance(found.shape, Line) and found.place
    ]


def test_a_link_to_nothing():
    drawing = mtcad.read((MINE / "links.dra").read_bytes())
    assert any(
        "isn't there" in note.text or "can't be" in note.text or "missing" in note.text for note in drawing.notes
    )
    assert any(isinstance(shape, Reference) and shape.target is None for i in drawing.objects for shape in i.shapes)
    assert drawing.objects[-1].drawn


def test_a_link_to_itself(tmp_path):
    data = (MINE / "links.dra").read_bytes()
    for name in ("s100", "s50", "links"):
        (tmp_path / f"{name}.dra").write_bytes(data)
    drawing = oldcad.read(tmp_path / "links.dra")
    assert len(list(drawing.walk())) < 1000


def test_only_files_beside_it_are_read(tmp_path):
    (tmp_path / "in").mkdir()
    (tmp_path / "out.dra").write_bytes(b"secret")
    (tmp_path / "in" / "near.dra").write_bytes(b"near")
    near = beside(tmp_path / "in" / "drawing.dra")
    assert found_by(near, "NEAR.DRA") == b"near"
    assert found_by(near, "../out.dra") is None
    assert found_by(near, str(tmp_path / "out.dra")) is None


def test_drawings_shown_over_it():
    for name, count in (("fine/ovsame", 1), ("fine/ovtwo", 2), ("fine/ovoff", 1)):
        assert [item.word for item in read(name).objects].count("overlay") == count


# Damaged files


def test_what_it_refuses():
    good = (MINE / "s100.dra").read_bytes()
    for bad in (b"", good[:500], b"\x04" + good[1:], bytes(5000), b"\x05" + bytes(2000)):
        assert not mtcad.accepts(bad)
        with pytest.raises(FormatError):
            mtcad.read(bad)


def test_half_a_file():
    data = (MINE / "text.dra").read_bytes()
    with pytest.raises(FormatError):
        mtcad.read(data[:-1000])
    drawing = mtcad.read(data[:-1000], tolerant=True)
    assert drawing.problem and drawing.objects


def test_a_very_long_text():
    source = Document.parse((MINE / "s100.dra").read_bytes())
    item = Item.writing((0, 0, 200, 300, 0), "A" * 65535, (0, 0, 0, raw.LETTERS, (0, 0), 1), colour=3, layer=1)
    data = replace(source, items=[item]).to_bytes() + item.more[1] * 200000
    drawing = mtcad.read(data)
    assert len(drawing.objects[0].shapes[0].text) == 65535
    assert mtcad.write(drawing)[0] == data


def test_damaged_files():
    """They give a drawing or a FormatError, in little time and memory."""
    dice = random.Random(3)
    for path in (MINE / "text.dra", MINE / "copies.dra", MINE / "links.dra", MINE / "extras.dra", MINE / "layers.dra"):
        good = path.read_bytes()
        for _ in range(60):
            data = bytearray(good)
            for _ in range(dice.randrange(1, 12)):
                place = dice.choice(
                    (dice.randrange(1024), dice.randrange(len(data)), len(data) - dice.randrange(1, 200))
                )
                data[place] = dice.choice((0, 0x7F, 0x80, 0xFF, dice.randrange(256)))
            tolerant = bool(dice.randrange(2))
            try:
                drawing = mtcad.read(bytes(data), tolerant, beside(MINE / "it.dra"))
                raster.draw(drawing, (60, 60))
                mtcad.write(drawing)
            except FormatError:
                pass


def test_many_links_to_a_large_drawing(tmp_path):
    """Each size of a linked drawing is a symbol of its own, so there's a limit to them."""
    small = Document.parse((MINE / "s100.dra").read_bytes())
    small.items = small.items[:1] * 20000
    (tmp_path / "s100.dra").write_bytes(small.to_bytes())
    source = Document.parse((MINE / "s100.dra").read_bytes())
    writing = 0, 0, 0, raw.DRAWING, (3000, 3000), 1
    source.items = [
        Item.writing((1000, 1000, 0, 0, 0), f"s100,{1 + number / 1000}", writing, colour=3, layer=1)
        for number in range(2000)
    ]
    (tmp_path / "many.dra").write_bytes(source.to_bytes())
    tracemalloc.start()
    try:
        drawing = oldcad.read(tmp_path / "many.dra")
        assert tracemalloc.get_traced_memory()[1] < 400e6
    finally:
        tracemalloc.stop()
    assert any("too much" in note.text or "too many" in note.text for note in drawing.notes)


def test_points_are_drawn():
    [item] = [item for item in read("circles").objects if isinstance(item.shapes[0], Marker)]
    assert isinstance(item.drawn[0], Area) and item.drawn[0].fill.colour == Colour(3, tables.CYAN)
