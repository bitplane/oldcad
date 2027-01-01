"""bCAD drawings and macros that we drew, and ones that oldcad made or changed."""

import math
import re
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.errors import FormatError, UnknownFormat
from oldcad.formats import bcad
from oldcad.formats.bcad import letters
from oldcad.formats.bcad.document import FILLED, GROUP, TEXT, Document
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Area, Colour, Ellipse, Fill, Line, Pen, Spline, Text
from oldcad.shared import raster

OURS = Path(__file__).parents[1] / "data" / "bcad"
FILES = sorted(path for path in OURS.rglob("*") if path.suffix in (".BDF", ".MCR"))
RED, GREEN = Colour(rgb=(170, 0, 0)), Colour(rgb=(0, 170, 0))
near = pytest.approx


def read(name):
    return oldcad.read(OURS / name)


def shapes(new, kind=object):
    return [shape for item in new.everything() for shape in item.shapes if isinstance(shape, kind)]


def made(*found, **settings):
    return drawing.Drawing("test", [drawing.Object(1, "thing", shapes=list(found))], unit="mm", **settings)


def again(original):
    data, notes = bcad.write(original)
    return bcad.read(data), [note.text for note in notes]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.name)
def test_the_same_drawing_has_the_same_bytes(path):
    new = oldcad.read(path)
    raster.draw(new, (120, 90))
    data, notes = bcad.write(new)
    assert data == path.read_bytes() == Document.parse(data).to_bytes() and not notes


def exported(name):
    """The circles and the lines in a DXF, which has some numbers wrong by nearly 1 that end in .10000."""
    text = re.sub(r"(\d+)\.10000\b", lambda found: str(int(found[1]) + 1), (OURS / name).read_text("latin-1"))
    lines = [line.strip() for line in text.split("\n")]
    found, entity = [], {}
    for code, value in zip(lines[::2], lines[1::2], strict=False):
        if code == "0":
            entity = {"kind": value}
            found.append(entity)
        else:
            entity.setdefault(code, value)
    return found


@pytest.mark.parametrize("name", ["CIRCLE1", "CROSSMID", "LTYPES", "PART", "MOVED", "TURNED", "DIMDIA", "LAYERS"])
def test_circles_are_where_the_dxf_has_them(name):
    circles = [one for one in exported(f"{name}.DXF") if one["kind"] == "CIRCLE"]
    ours = [arc for arc in shapes(read(f"{name}.BDF"), Arc) if abs(arc.end - arc.start) > 6.28]
    assert circles and len(ours) == len(circles)
    for arc, other in zip(ours, circles, strict=True):
        assert (*arc.centre[:2], arc.radius) == near(tuple(float(other[code]) for code in ("10", "20", "40")), abs=1e-3)


@pytest.mark.parametrize("name", ["ARC1", "ARC2", "ARC3"])
def test_arcs(name):
    (arc,) = shapes(read(f"{name}.BDF"), Arc)
    assert arc.centre == near((200, 150), abs=1e-3) and arc.radius == near(50, abs=1e-3)
    assert sorted((arc.start, arc.end)) == near([0, math.radians(75 if name == "ARC3" else 180)], abs=1e-4)


def test_what_only_changed_the_drawn_lines():
    assert shapes(read("LARGER.BDF"), Arc)[0].radius == near(22.5, abs=1e-3)
    (wide,) = shapes(read("WIDER.BDF"), Ellipse)
    assert sorted(wide.radii) == near([11.25, 22.5], abs=0.01)
    assert read("ARCWIDE.BDF").objects[0].drawn
    (turned,) = shapes(read("TEXTTURN.BDF"), Text)
    assert turned.angle == near(math.radians(30), abs=0.01) and turned.height == near(10 * 17 / 24, rel=0.02)
    assert shapes(read("TEXTMIRR.BDF"), Text)[0].mirrored
    (text,) = shapes(read("TEXTWIDE.BDF"), Text)
    assert (text.height, text.width) == near((5 * 17 / 24, 15), rel=0.02)
    assert not any(item.drawn for name in ("TEXTTURN", "TEXTMIRR", "TEXTWIDE") for item in read(f"{name}.BDF").objects)


def test_texts():
    (text,) = shapes(read("TEXT.BDF"), Text)
    assert (text.text, text.font) == ("Gate 12", "bCAD") and (text.angle, text.slant) == near((0, 0), abs=1e-5)
    assert text.position == near((120, 120 + 10 * 5 / 24))
    assert shapes(read("TEXTANG.BDF"), Text)[0].angle == near(math.radians(30))
    assert shapes(read("TEXTSLAN.BDF"), Text)[0].slant == near(math.radians(-15))
    assert [text.text for text in shapes(read("DIMANG.BDF"), Text)] == ["42°35'59\""]
    assert [text.text for text in shapes(read("DIMDIA.BDF"), Text)] == ["Ø100"]


def test_letters_that_were_turned_around_are_put_right():
    assert [text.text for text in shapes(read("TWICE.BDF"), Text)] == ["Gate 12", "shut at 7 pm"]


def test_the_letters_are_drawn_as_bcad_draws_them():
    checked = ""
    for record in Document.parse((OURS / "LETTERS.BDF").read_bytes()).layers[0].records:
        x, y, _ = record.points[0]
        real = [((px - x) / 10, (py - y) / 10) for piece in record.pieces[::-1] for px, py, _ in piece]
        ours = [point for line in letters.lines(record.text.decode()) for point in line]
        assert ours == [near(point, abs=1e-4) for point in real]
        checked += record.text.decode()
    assert set(map(chr, range(32, 127))) <= set(checked)


def test_dashes():
    assert shapes(read("LINEDASH.BDF"), Line)[0].pen.dashes == (5, 3)
    assert shapes(read("DASH12.BDF"), Line)[0].pen.dashes == (12, 2)
    lines = [line.pen for line in shapes(read("LTYPES.BDF"), Line)]
    assert [pen.dashes for pen in lines] == [(), (5, 3), (5, 3, 1, 3), (5, 3, 1, 3, 1, 3), ()]
    assert [pen.weight for pen in lines] == [1, 1, 1, 1, 3]


def test_curves_fills_and_groups():
    new = read("SPLINE.BDF")
    assert isinstance(new.objects[0].shapes[0], Spline) and new.objects[0].drawn
    assert len(shapes(read("UNSPLINE.BDF"), Line)) == 1
    assert sum(isinstance(shape, Area) for shape in shapes(read("HATCHES2.BDF"))) == 1
    assert [item.word for item in read("DIMHOR.BDF").objects] == ["dimension"]
    assert [item.word for item in read("GRPGRP.BDF").objects] == ["group", "group"]


def test_a_macro_stays_one():
    new = read("HOOK2.MCR")
    new.add(Line([(0, 0), (5, 5)]))
    data, _ = bcad.write(new)
    after = Document.parse(data)
    assert after.base == (120, 110, 0) and len(after.layers[0].records) == 4


@pytest.mark.parametrize("name", ["KINDS", "SIGN", "ADDED"])
def test_the_program_keeps_what_was_written(name):
    def seen(path):
        found = []
        for shape in shapes(oldcad.read(OURS / "written" / path)):
            if isinstance(shape, Area):
                points = shape.boundaries[0]
            elif isinstance(shape, Text):
                points = [shape.position, (shape.height, shape.width)]
                found.append(shape.text)
            elif isinstance(shape, Arc):
                points = [shape.centre, (shape.radius, 0)]
            else:
                points = [point for line in getattr(shape, "lines", None) or [shape.points] for point in line]
            found += sorted(f"{x:.2f} {y:.2f}".replace("-0.00", "0.00") for x, y in (point[:2] for point in points))
        return sorted(found)

    assert seen(f"{name}.BDF") == seen(f"{name}-kept.BDF")


def test_changing_one_thing_leaves_the_rest_alone():
    new = read("PLATE.BDF")
    before = Document.parse(new.source.data).layers[0].records
    texts = [item for item in new.objects if item.word == "text"]
    texts[0].shapes[0] = replace(texts[0].shapes[0], text="Front Ø8")
    data, notes = bcad.write(new)
    after = Document.parse(data).layers[0].records
    assert not notes and len(after) == len(before)
    assert sum(record not in before for record in after) == 1
    assert b"Front \x048" in [record.text for record in after if record.kind == TEXT]


def test_shapes_come_back():
    dashed = Pen(colour=GREEN, dashes=(6, 2))
    text = Text((10, 20), "Ab 1", "", 5, 4, 0.3, 0.1)
    new, notes = again(
        made(
            Arc((5, 6), 7, pen=Pen(3, colour=RED)), Arc((0, 0), 9, 2, 1, dashed), Line([(0, 0), (40, 0)], dashed), text
        )
    )
    circle, arc = shapes(new, Arc)
    assert (
        circle.centre == (5, 6) and circle.radius == 7 and circle.pen.colour.rgb == RED.rgb and circle.pen.weight == 3
    )
    assert (arc.start - arc.end, arc.end % math.tau) == near((1, 1), abs=1e-5) and arc.pen.dashes == (6, 2)
    (found,) = shapes(new, Text)
    assert (*found.position, found.height, found.angle, found.slant) == near((10, 20, 5, 0.3, 0.1), abs=1e-5)
    assert found.width == near(4, rel=1e-5) and not notes


def test_areas_that_bcad_would_fill_wrongly_are_in_parts():
    notch = [(0, 0), (60, 0), (60, 30), (30, 5), (0, 30)]
    data, _ = bcad.write(made(Area([notch], Fill(RED))))
    (group,) = Document.parse(data).layers[0].records
    assert group.kind == GROUP and len(group.parts) > 1 and all(part.shape == FILLED for part in group.parts)


def test_round_areas_and_ones_that_are_as_dark_as_the_paper():
    (area,) = shapes(again(made(Area([Arc((0, 0), 10)], Fill(RED))))[0], Area)
    assert len(area.boundaries[0]) > 50 and all(math.hypot(*point) == near(10) for point in area.boundaries[0])
    new, notes = again(made(Area([[(0, 0), (9, 0), (9, 9)]], Fill(Colour(rgb=(0, 0, 0)))), paper=(0, 0, 0)))
    assert not new.objects and any("dark" in note for note in notes)


def test_layers():
    new = made(Line([(0, 0), (1, 0)]))
    new.layers = {7: drawing.Layer(7, RED, "a name that is long")}
    new.objects[0].layer = 7
    found, notes = again(new)
    assert [layer.name for layer in found.layers.values()] == ["a name that is "] and len(notes) == 1


def test_letters_that_it_does_not_have():
    new, notes = again(made(Text((0, 0), "Café", "", 5)))
    assert shapes(new, Text)[0].text == "Cafe" and any("letters" in note for note in notes)


def test_an_empty_drawing():
    data, _ = bcad.write(drawing.Drawing("test", []))
    assert data == (OURS / "EMPTY.BDF").read_bytes()


def test_other_versions_and_damaged_files():
    data = (OURS / "PLATE.BDF").read_bytes()
    with pytest.raises(UnknownFormat):
        bcad.read(data[:4] + b"\x70" + data[5:])
    with pytest.raises(FormatError):
        bcad.read(data[:-9])
    assert bcad.read(data[:-9], tolerant=True).objects
