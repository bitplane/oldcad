"""ProtoCAD 3D files that we make or change.

The program opened files like these, showed them as they are here, and saved them again. Most came out the same, byte
for byte. In the others it only took the letters to reach a bit further.
"""

import math
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import protocad
from oldcad.formats.protocad import document as raw
from oldcad.formats.protocad.document import Document
from oldcad.model.drawing import Drawing, Layer, Object
from oldcad.model.shapes import Arc, Area, Colour, Fill, Line, Pen, Text
from oldcad.model.solids import Mesh
from oldcad.shared import raster

DATA = Path(__file__).parents[1] / "data" / "protocad-3d"
ALL = sorted(DATA.rglob("*.pcf"))
PEN = Pen()


def drawing(*shapes, **fields):
    objects = [Object(number, "thing", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    fields = {"layers": {1: Layer(1, Colour(rgb=(255, 0, 0)), "One")}, "unit": "mm"} | fields
    return Drawing("test", objects, **fields)


def again(made):
    data, notes = protocad.write(made)
    assert oldcad.identify(data) == [oldcad.FORMATS["protocad"]]
    return protocad.read(data), [note.text for note in notes]


def without_source(made):
    made.source = None
    for item in made.everything():
        item.source = None
    return made


def sides(made):
    """Every face and line, whichever object it's in."""
    found = []
    for item in made.everything():
        for shape in item.shapes:
            if isinstance(shape, Mesh):
                found += [(item.layer, frozenset(shape.points[place] for place in face)) for face in shape.faces]
            elif isinstance(shape, Text):
                found.append((item.layer, shape.text))
            else:
                found.append((item.layer, frozenset((*point, 0)[:3] for point in shape.points)))
    return sorted(found, key=str)


@pytest.mark.parametrize("path", ALL, ids=lambda path: path.stem)
def test_unchanged_files_come_back(path):
    data = path.read_bytes()
    assert protocad.write(protocad.read(data)) == (data, [])


@pytest.mark.parametrize("name", ["chess", "solids", "surfaces", "shapes", "holes", "layers", "fine/rev360"])
def test_written_from_nothing(name):
    made = without_source(oldcad.read(DATA / f"{name}.pcf"))
    back, notes = again(made)
    assert notes == [] and back.unit == made.unit

    def rounded(found):
        return sorted(
            (layer, what if isinstance(what, str) else sorted(tuple(round(v, 2) + 0.0 for v in p) for p in what))
            for layer, what in found
        )

    assert rounded(sides(back)) == rounded(sides(made))


def test_a_change_leaves_the_rest_alone():
    data = (DATA / "holes.pcf").read_bytes()
    made = protocad.read(data)
    made.objects[-1].shapes = [Line([(1, 2), (3, 4, 5)], PEN)]
    made.layers[2].name = "NEW NAME"
    source, back = Document.parse(data), Document.parse(protocad.write(made)[0])
    assert back.objects[:-1] == source.objects[:-1]
    assert back.objects[-1].points == [(1, 2, 0), (3, 4, -5)]
    changed = [old for old, new in zip(source.settings, back.settings, strict=True) if old != new]
    assert len(changed) == 1 and back.layers[2].name == "NEW NAME"


def test_shapes():
    made = drawing(
        Line([(0, 0), (100, 0), (100, 50)], PEN, True),
        Arc((50, 50), 20, 0, math.tau, PEN),
        Text((10, 20), "Hello", "Arial", 15, 10, math.radians(30)),
        Area([[(0, 0), (90, 0), (90, 90), (0, 90)], [(20, 50), (60, 50), (60, 80)]], Fill(Colour(rgb=(255, 0, 0)))),
    )
    back, notes = again(made)
    line, circle, text, area = back.objects
    assert line.shapes[0].closed and line.shapes[0].points == [(0, 0), (100, 0), (100, 50)]
    assert all(math.dist(point, (50, 50)) == pytest.approx(20, abs=0.1) for point in circle.shapes[0].points)
    (text,) = text.shapes
    assert text.position == pytest.approx((10, 20), abs=2e-3)
    assert (text.height, text.width, math.degrees(text.angle)) == pytest.approx((15, 10, 30), abs=2e-3)
    assert (area.word, len(area.children)) == ("face with holes", 2)
    assert "ProtoCAD 3D only fills an area when it shades the drawing" in notes


@pytest.mark.parametrize(
    ("unit", "becomes", "size"), [("cm", "mm", 10), ("km", "m", 1000), ("yd", "ft", 3), ("in", "in", 1)]
)
def test_units(unit, becomes, size):
    back, _ = again(drawing(Line([(0, 0), (100, 50)], PEN), unit=unit))
    assert back.unit == becomes
    assert back.objects[0].shapes[0].points[1] == pytest.approx((100 * size, 50 * size))


def test_a_tiny_drawing_and_a_vast_one():
    tiny, _ = again(drawing(Line([(0, 0), (0.002, 0.001)], PEN), unit="m"))
    assert tiny.unit == "mm" and tiny.objects[0].shapes[0].points[1] == pytest.approx((2, 1))
    vast, _ = again(drawing(Line([(0, 0), (4e6, 1e6)], PEN)))
    assert vast.unit == "m" and vast.objects[0].shapes[0].points[1] == pytest.approx((4000, 1000))


def test_letters_it_does_not_have():
    back, notes = again(drawing(Text((0, 0), "Größe {5}", "Arial", 10, 8)))
    assert back.objects[0].shapes[0].text == "Gr??e {5}"
    assert any("letters" in note for note in notes)


@pytest.mark.parametrize("paper", [(0, 0, 0), (255, 255, 255), (101, 101, 101)])
def test_lines_that_show(paper):
    """A line that can be seen on its own paper can be seen on the program's."""
    for level in (255, 0):
        if paper == (level,) * 3:
            continue
        made = drawing(Line([(0, 0), (100, 50)], PEN), paper=paper, layers={1: Layer(1, Colour(rgb=(level,) * 3), "A")})
        back, _ = again(made)
        picture = raster.draw(back, (100, 100))[0].convert("L")
        low, high = picture.getextrema()
        assert high - low > 60


def test_faces_that_hide_things_are_wires():
    """Their fill is the colour of the paper, and it's the edges that show."""
    points = [(0, 0, 0), (10, 0, 0), (10, 10, 5), (0, 10, 5)]
    white, black = Colour(rgb=(255, 255, 255)), Colour(rgb=(0, 0, 0))
    made = drawing(Mesh(points, [[0, 1, 2, 3]], Pen(colour=white), fill=Fill(black)), paper=(0, 0, 0))
    back, notes = again(made)
    assert notes == ["A layer was split, because each can only have one colour"]
    assert back.layers[back.objects[0].layer].colour.rgb == (255, 255, 255)


def test_what_is_looked_at_is_in_the_window():
    back, _ = again(drawing(Line([(1000, 2000, 0), (1500, 2300, 400)], PEN)))
    looking = back.source.looking
    turn = back.views[0].turn
    for point in back.objects[0].shapes[0].points:
        x, y, _ = turn.point(point)
        assert 0 < looking.origin[0] + looking.zoom * x < 528
        assert 0 < 427 + looking.origin[1] - looking.zoom * y < 426


def test_large_groups_are_split():
    """The program stopped when it shaded a group of 290 objects."""
    points = [(n, m, 0) for n in range(600) for m in range(3)]
    faces = [[3 * n, 3 * n + 1, 3 * n + 4] for n in range(599)]
    back, _ = again(drawing(Mesh(points, faces, PEN)))
    assert len(sides(back)) == 599
    assert all(len(one.parts) <= 250 for top in back.source.objects for one in top.everything())


def test_too_much_for_the_program():
    faces = [[3 * n, 3 * n + 1, 3 * n + 2] for n in range(11000)]
    points = [(n % 300, n // 300, n % 7) for n in range(33000)]
    _, notes = again(drawing(Mesh(points, faces, PEN)))
    assert any("only has room" in note for note in notes)


def test_settings_are_like_its_own():
    """An empty drawing has the same records as one that the program saved."""
    ours = Document.parse(protocad.write(drawing(layers={}))[0])
    theirs = Document.parse((DATA / "fine/nil.pcf").read_bytes())
    assert [(one.type, len(one.data)) for one in ours.settings] == [
        (one.type, len(one.data)) for one in theirs.settings
    ]
    assert all(ours.layers[number] == theirs.layers[number] for number in range(2, 33))
    assert raw.MAGIC == ours.data[:14]
