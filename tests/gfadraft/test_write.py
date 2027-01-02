"""Drawings that oldcad made or changed, saved for GFA-Draft. All three programs opened files like these, and saved the
same bytes again."""

import math
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import CannotWrite
from oldcad.formats import gfadraft
from oldcad.formats.gfadraft import document as raw
from oldcad.formats.gfadraft.document import Document, Group
from oldcad.model.drawing import Drawing, Layer
from oldcad.model.shapes import Arc, Area, Colour, Dimension, Ellipse, Fill, Line, Lines, Pen, Text
from oldcad.shared import dimensions, raster
from tests.dimension_sheet import found, sheet
from tests.hatching import hatched
from tests.pictures import wrong_pixels

DATA = Path(__file__).parents[1] / "data"
FOLDERS = {"3.13": "gfa-draft", "1.5": "gfa-draft-plus-15e", "2.0": "gfa-draft-20-fr"}
VERSIONS = list(FOLDERS)
DRAWINGS = [
    (version, path)
    for version, name in FOLDERS.items()
    for path in sorted((DATA / name).rglob("*"))
    if path.is_file() and path.suffix in (("",) if version == "2.0" else (".000",))
]
BLACK, WHITE = (Colour(rgb=rgb) for rgb in ((0, 0, 0), (255, 255, 255)))
PEN = Pen(colour=BLACK)


def near(value, off=0.03):
    return pytest.approx(value, abs=off)


def made(*shapes, **more):
    """A drawing that's at its real size on the sheet."""
    new = Drawing("test", [], "mm", **{"layers": {1: Layer(1, BLACK, scale=1)}, **more})
    for shape in shapes:
        new.add(shape, layer=1)
    return new


def written(drawing, version=None):
    data, notes = gfadraft.write(drawing, version)
    assert oldcad.identify(data) == [oldcad.FORMATS["gfadraft"]]
    return Document.parse(data), [note.text for note in notes]


def again(drawing, version=None):
    return oldcad.read(gfadraft.write(drawing, version)[0])


def one(drawing, version=None):
    """The one shape that there is after it's written and read."""
    ((shape,),) = (item.shapes for item in again(drawing, version).objects)
    return shape


def bare(drawing):
    """Without what it was read from."""
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    return drawing


@pytest.mark.parametrize(("version", "path"), DRAWINGS, ids=lambda value: getattr(value, "stem", value))
def test_a_new_file_looks_the_same(version, path):
    drawing = bare(oldcad.read(path.read_bytes()))
    after = again(drawing, version)
    assert after.source.kind.name == version
    if any(item.word not in ("guide line", "middle") for item in drawing.objects):
        pictures = (raster.draw(each, size=(600, 440))[0].convert("L") for each in (drawing, after))
        assert wrong_pixels(*pictures) < 0.5


def test_changes_leave_the_rest_alone():
    path = DATA / "gfa-draft/fine/MIX.000"
    drawing, before = oldcad.read(path.read_bytes()), Document.parse(path.read_bytes())
    drawing.objects.pop(0)
    drawing.add(Line([(1, 2), (3, 4)], PEN), layer=1)
    old, new = ([*raw.flat(document.members)] for document in (before, written(drawing)[0]))
    assert new[:-2] == old[-len(new) + 2 :]
    assert new[-2:] == [(0x11, 48, 96), (0x13, 144, 192)]


@pytest.mark.parametrize("version", VERSIONS)
def test_each_program_has_its_own_start(version):
    data = gfadraft.write(made(Line([(0, 0), (1, 1)], PEN)), version)[0]
    starts = {"3.13": "006000030003001100000000", "1.5": "004000030003001184408440", "2.0": "000000090009001100000000"}
    assert data.startswith(bytes.fromhex(starts[version]))
    assert len(data) == (18 if version == "3.13" else 512)
    assert again(made(Line([(0, 0), (1, 1)], PEN)), version).objects[0].shapes[0].points == [(0, 0), (1, 1)]


@pytest.mark.parametrize("version", VERSIONS)
def test_lines_and_curves(version):
    square = one(made(Line([(5, 5), (9, 5), (9, 9), (5, 9)], PEN, closed=True)), version)
    assert square.closed and len(square.points) == 4
    circle = one(made(Arc((50, 50), 20, 0, math.tau, PEN)), version)
    assert (circle.centre, circle.radius, circle.end - circle.start) == ((50, 50), near(20), near(math.tau))
    arc = one(made(Arc((50, 50), 20, 1, 3, PEN)), version)
    assert (arc.centre, arc.radius, arc.start, arc.end) == ((50, 50), near(20), near(1), near(3))
    oval = one(made(Ellipse((50, 50), (20, 10), 0, 0, math.tau, PEN)), version)
    assert (oval.centre, oval.radii) == ((50, 50), (near(20), near(10)))


@pytest.mark.parametrize("version", VERSIONS)
def test_types_and_widths_of_line(version):
    for dots in ((), (7, 9), (10, 6), (8, 3, 2, 3)):
        assert one(made(Line([(0, 0), (90, 0)], Pen(colour=BLACK, dots=dots))), version).pen.dots == dots
    for width, wide in ((0, 0), (0.9, 0.9), (1.9, 1.8), (9, 4.5)):
        assert (
            one(made(Line([(0, 9), (90, 9)], Pen(colour=BLACK, width=width, on_paper=True))), version).pen.width == wide
        )


@pytest.mark.parametrize("version", VERSIONS)
def test_texts(version):
    for turn in range(4):
        text = one(made(Text((50, 50), "Hi 12.5 Ä±", "", 3, 2, turn * math.pi / 2, pen=PEN, bold=turn > 1)), version)
        assert (text.text, text.angle, text.bold) == ("Hi 12.5 Ä±", near(turn * math.pi / 2), turn > 1)
        assert math.dist(text.position, (50, 50)) < 0.05
    mirrored = one(made(Text((50, 50), "Wall", "", 3, 2, 0, pen=PEN, mirrored=True)), version)
    assert (mirrored.text, mirrored.mirrored) == ("Wall", True)


def test_texts_are_as_long_as_they_were():
    wide = one(made(Text((50, 50), "Wallpaper", "", 5, 3, 0, length=50, pen=PEN)))
    assert (wide.text, wide.height, wide.length) == ("Wallpaper", 5, near(50, 0.2))
    tight = one(made(Text((50, 50), "Wallpaper", "", 5, 3, 0, length=27, pen=PEN)))
    assert (tight.text, tight.height, tight.length) == ("Wallpaper", 3.5, near(27, 0.2))


def test_texts_that_are_turned_or_big_become_lines():
    for text in (Text((50, 50), "Hi", "", 5, 3, 0.4, pen=PEN), Text((50, 50), "Hi", "", 40, 30, 0, pen=PEN)):
        document, notes = written(made(text))
        assert document.members[0].kind == raw.FIGURE and "A text became the lines of its letters" in notes


def test_a_text_at_the_edge_of_the_sheet_is_on_it():
    drawing = made(Text((0, 0), "Gate", "", 5, 4, 0, pen=PEN))
    assert one(drawing).text == "Gate" and not any("beside" in note for note in written(drawing)[1])


def test_letters_that_it_does_not_have():
    drawing = made(Text((50, 50), "Ж“a” – b", "", 5, 4, 0, pen=PEN))
    assert one(drawing).text == '?"a" - b'
    assert any(note.startswith("Some of the letters became") for note in written(drawing)[1])


@pytest.mark.parametrize("version", VERSIONS)
def test_areas(version):
    square = [(10, 10), (40, 10), (40, 40), (10, 40)]
    full = again(made(Area([square], Fill(BLACK))), version).objects[0].shapes[0]
    assert isinstance(full, Lines) and len(full.lines) > 70
    ruled = again(made(hatched([square], 3, math.pi / 4, PEN)), version).objects[0]
    assert ruled.word == "hatching" and 12 < len(ruled.shapes[0].lines) < 16


@pytest.mark.parametrize("version", VERSIONS)
def test_every_kind_of_dimension(version):
    drawing = sheet()
    drawing.layers[0].scale = 2  # so that the letters of them have a size that the program has
    said = {said for _, said in found(again(drawing, version))}
    # In the first program only a number can be seen to belong to a dimension.
    assert said == {"100", "80"} | ({"about 100", "see note"} if version != "2.0" else set())
    assert {said for _, said in found(again(sheet("level", drawn=False), version))} == {"100"}


@pytest.mark.parametrize("version", VERSIONS)
def test_dimensions_in_a_view_with_a_scale_say_what_it_really_is(version):
    drawing = oldcad.read(DATA / "x-cad-designer/written/everything.xdr")
    said = {said for _, said in found(again(drawing, version))}
    # 721.11 is for a sloping line, and the program has no sloping letters.
    assert {"1000.00", "500.00"} <= said and "721.11" not in said


@pytest.mark.parametrize("version", VERSIONS)
def test_the_ends_of_dimensions(version):
    folder, name = {
        "3.13": ("gfa-draft", "DIM{}.000"),
        "1.5": ("gfa-draft-plus-15e", "D{}.000"),
        "2.0": ("gfa-draft-20-fr", "DIM{}"),
    }[version]
    for end in {"3.13": ("H", "CROSS", "NONE"), "1.5": ("BASE", "CROSS", "NONE"), "2.0": ("ARR", "TIR")}[version]:
        path = DATA / folder / "fine" / name.format(end)
        drawing = bare(oldcad.read(path.read_bytes()))
        both = drawing, again(drawing, version)
        (before,), (after,) = (
            [item for item in each.objects if isinstance(item.shapes[0], Dimension)] for each in both
        )
        looks = [dimensions.look_of(item, 3) for item in (before, after)]
        assert looks[0].heads == [(kind, near(size)) for kind, size in looks[1].heads]
        assert before.shapes[0].places == [tuple(map(near, point)) for point in after.shapes[0].places]


def test_groups_have_names():
    drawing = made()
    parts = [oldcad.model.drawing.Object(n, "", 1, None, [Line([(n, 0), (n, 9)], PEN)]) for n in (1, 2)]
    drawing.objects.append(oldcad.model.drawing.Object(9, "symbol", 1, None, name="Kitchen sink", children=parts))
    (group,) = written(drawing)[0].members
    assert isinstance(group, Group) and group.first + group.last == b"KITC.SYM"
    assert again(drawing).objects[0].name == "KITC.SYM"


def test_a_symbol_stays_one():
    drawing = oldcad.read(DATA / "gfa-draft/fine/FLAG.SYM")
    drawing.objects[0].name = "POLE"
    document, _ = written(drawing)
    assert document.is_symbol and document.members[0].first == b"POLE"


def test_big_drawings_get_a_scale():
    drawing = Drawing("test", [], "mm", layers={1: Layer(1, BLACK)})
    drawing.add(Line([(-50000, -50000), (50000, 50000)], PEN), layer=1)
    assert any(note.startswith("It's at 1:") for note in written(drawing)[1])
    assert all(0 <= value <= raw.PLUS_3.widest for point in one(drawing).points for value in point)


def test_what_is_beside_the_sheet_is_cut_off():
    lines = [Line([(x, 50), (x + 100, 50)], PEN) for x in (-50, 1250)]
    document, notes = written(made(*lines))
    assert all(0 <= x <= 1310 * raw.STEPS for _, x, _ in raw.flat(document.members))
    assert any("scale" in note or "It's at" in note or "cut off" in note for note in notes)


def test_levels():
    path = DATA / "gfa-draft/STACK.000"
    drawing = oldcad.read(path)
    files, notes = gfadraft.write_files(drawing)
    assert files == {".000": path.read_bytes(), ".001": path.with_suffix(".001").read_bytes()} and not notes
    drawing.add(Line([(1, 2), (3, 4)], PEN), layer=2)
    files, _ = gfadraft.write_files(drawing)
    assert files[".000"] == path.read_bytes() and len(files[".001"]) == path.with_suffix(".001").stat().st_size + 12
    data, notes = gfadraft.write(drawing)
    assert len(oldcad.read(data).objects) == len(drawing.objects)
    assert any("one level" in note.text for note in notes)


def test_white_on_black_paper_shows():
    drawing = made(Line([(0, 0), (90, 0)], Pen(colour=WHITE)), paper=(0, 0, 0))
    assert len(written(drawing)[0].members) == 2


def test_too_much_for_it():
    lines = [Line([(x / 4, y), (x / 4, y + 0.5)], PEN) for x in range(200) for y in range(60)]
    assert len(written(made(*lines), "1.5")[0].members) == 24000
    with pytest.raises(CannotWrite):
        oldcad.FORMATS["gfadraft"].write(made(*lines), "2.0")
