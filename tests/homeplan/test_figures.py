"""The files with the program's figures, which aren't here. These ones are made up, with the records that a file has."""

import math
import shutil
import tracemalloc
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import homeplan
from oldcad.formats.homeplan import document as raw
from oldcad.formats.homeplan import figures
from oldcad.model.shapes import BY_SYMBOL, Line, Pen, Place

OURS = Path(__file__).parents[1] / "data" / "home-plan-pro"
DRAWING = OURS / "figures.pln"
BLANK = raw.Record(bytes(raw.SIZE))
LINE = BLANK.changed((9, 640), (13, 320), (raw.WEIGHT, 1), (raw.COUNT, b"\0"))
INSIDE = BLANK.changed((0, bytes((raw.FIGURE,))), (raw.PAGE, 1))


def title(page, name, size=(0, 0)):
    sizes = zip((1, 5, 9, 13), (page, 0, *size), strict=True)
    return BLANK.changed((0, bytes((raw.HEADER,))), *sizes, (raw.CAPTION, raw.letters(name, 0)))


def page(number=1):
    """A slash of 20 by 10 inches, two empty places that count as one, and a figure that has the first one in it."""
    slash, last = title(number, b"Slash", (640, 320)), title(number, b"Last", (320, 320))
    records = title(number, b"Ours"), slash, LINE, title(number, b""), title(number, b""), last, LINE, INSIDE
    return b"".join(record.data for record in records)


def test_a_page():
    found = figures.parse(page())
    names = [(figure.section, figure.name, len(figure.records)) for figure in found.values()]
    assert list(found) == [(1, 0), (1, 1), (1, 2)]
    assert names == [("Ours", "Slash", 1), ("Ours", "", 0), ("Ours", "Last", 2)]


@pytest.mark.parametrize("name", ["Furniture.fg", "FURNITURE.FG", "Figures/Furniture.fg", "../FIGURES/furniture.fg"])
def test_a_file_that_is_with_the_drawing(tmp_path, name):
    folder = tmp_path / "Data"
    folder.mkdir()
    path = shutil.copy(DRAWING, folder)
    (folder / name).parent.mkdir(exist_ok=True)
    (folder / name).resolve().write_bytes(page())
    drawing = oldcad.read(path)
    copy = drawing.objects[0].shapes[0]
    symbol = next(symbol for symbol in drawing.symbols if symbol.id == copy.target)
    assert (symbol.name, copy.name) == ("Slash", "Slash")
    # Its place is its middle.
    assert symbol.shapes[0].points == [(-10, 5), (10, -5)]
    assert symbol.shapes[0].pen.colour == BY_SYMBOL
    assert "Furniture.fg" not in drawing.notes[0].text  # but the others still aren't there
    assert homeplan.write(drawing) == (DRAWING.read_bytes(), [])


def test_changes_with_the_file(tmp_path):
    (tmp_path / "Furniture.fg").write_bytes(page())
    drawing = oldcad.read(shutil.copy(DRAWING, tmp_path))
    first = drawing.objects[0]
    first.shapes = [replace(first.shapes[0], place=Place.at((300, -300), (0.5, 0.5), math.radians(90)))]
    data, _ = homeplan.write(drawing)
    record, *rest = homeplan.Document.parse(data).records
    assert record.numbers(raw.PAGE, 5) == (1, 0, 50, 50, 270)
    assert rest == homeplan.Document.parse(DRAWING.read_bytes()).records[1:]
    # A figure that was changed itself isn't the program's any more.
    symbol = next(symbol for symbol in drawing.symbols if symbol.id == first.shapes[0].target)
    symbol.shapes = [Line([(0, 0), (1, 1), (2, 0)], Pen())]
    after = homeplan.Document.parse(homeplan.write(drawing)[0])
    assert after.records[0].kind == raw.LINE


def test_a_damaged_file(tmp_path):
    path = shutil.copy(DRAWING, tmp_path)
    for data in (b"", b"\x10", page()[:-50], page(7), LINE.data * 3, bytes(range(256)) * 40, b"\x10" * 5000):
        (tmp_path / "Furniture.fg").write_bytes(data)
        assert homeplan.write(oldcad.read(path))[0] == DRAWING.read_bytes()


def test_a_huge_file_is_not_read(tmp_path):
    with (tmp_path / "Furniture.fg").open("wb") as file:
        file.truncate(2**31)
    path = shutil.copy(DRAWING, tmp_path)
    tracemalloc.start()
    try:
        assert not oldcad.read(path).symbols
        assert tracemalloc.get_traced_memory()[1] < 20e6
    finally:
        tracemalloc.stop()


def test_names():
    for numbers in ((1, 0), (26, 13), (25, 1), (0, 4), (-3, -1)):
        assert figures.numbers_of(figures.name_of(*numbers)) == numbers
    for name in ("", "chair", "Furniture.fg", "Furniture.fg/01", "a.bmp", "1/2", "page 1/0", "page 99999999999/0"):
        assert figures.numbers_of(name) is None


def test_a_figure_without_its_file():
    drawing = oldcad.read(DRAWING)
    first = drawing.objects[0]
    turned = replace(first.shapes[0], place=Place.at((300, -300), (0.5, 0.75), math.radians(90)))
    assert (turned.name, turned.target) == ("Furniture.fg/0", None)
    drawing.objects.append(type(first)(999, "", first.layer, shapes=[turned]))
    for source in (drawing.source, None):
        drawing.source = source
        data, _ = homeplan.write(drawing)
        records = homeplan.Document.parse(data).records
        assert {record.kind for record in records} == {raw.FIGURE}
        assert records[-1].numbers(raw.PAGE, 5) == (1, 0, 50, 75, 270)
        assert [record.numbers(raw.PAGE, 5) for record in records[:-1]] == [
            record.numbers(raw.PAGE, 5) for record in homeplan.Document.parse(DRAWING.read_bytes()).records
        ]
    # One at a slope can't be a figure of the program, and neither can a mirrored one.
    drawing.objects[-1].shapes = [replace(turned, place=Place.at((300, -300), (1, 1), 0.005))]
    data, notes = homeplan.write(drawing)
    assert len(homeplan.Document.parse(data).records) == len(records) - 1
    assert notes
