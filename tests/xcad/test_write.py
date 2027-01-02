"""Drawings that oldcad made or changed, saved for X-CAD. X-CAD Designer opened files like these, and drew them."""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import xcad
from oldcad.formats.xcad import document as raw
from oldcad.formats.xcad import tables
from oldcad.formats.xcad.document import Document, Symbol
from oldcad.model import drawing as model
from oldcad.model.shapes import (
    Arc,
    Area,
    Colour,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Pen,
    Reference,
    Spline,
    Text,
    named,
)
from oldcad.shared import raster
from tests.hatching import hatched, hatches
from tests.pictures import wrong_pixels
from tests.xcad import build

DATA = Path(__file__).parents[1] / "data"
DRAWINGS = sorted(path for name in ("xcad", "x-cad-designer") for path in (DATA / name).rglob("*.xdr"))
SYMBOLS = sorted((DATA / "x-cad-designer").rglob("*.sym"))
near = pytest.approx


def made(*shapes, **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, more.pop("unit", "mm"), (255, 255, 255), **more)


def written(drawing):
    data, notes = xcad.write(drawing)
    assert oldcad.identify(data) == [oldcad.FORMATS["xcad"]]
    return Document.parse(data), [note.text for note in notes]


def again(drawing):
    """The shapes of a drawing after it's written and read."""
    return [item.shapes[0] for item in xcad.read(written(drawing)[0].to_bytes()).objects]


def forgotten(path):
    """A drawing without anything of the file that it's from but its shapes."""
    drawing = oldcad.read(path)
    drawing.source = None
    for item in drawing.everything():
        item.source = None
    return drawing


def blocks(entity):
    """What an object is, without the last digits of its numbers."""

    def rounded(value):
        if isinstance(value, float):
            return round(value, 6)
        if isinstance(value, (list, tuple)):
            return [rounded(part) for part in value]
        return [rounded(part) for part in vars(value).values()] if hasattr(value, "__dict__") else value

    return entity.layer, entity.viewport, sorted((b.kind, b.sub, str(rounded(b.value))) for b in entity.blocks)


def drawn(document):
    return [entity for entity in document.entities if entity.index >= 34]


@pytest.mark.parametrize("path", [*DRAWINGS, *SYMBOLS], ids=lambda path: path.name)
def test_an_unchanged_file(path):
    data = path.read_bytes()
    kind = Symbol if path.suffix == ".sym" else Document
    assert kind.parse(data).to_bytes() == data
    assert xcad.write(oldcad.read(path)) == (data, [])


def test_its_own_drawings_from_their_shapes():
    """They have the same objects as the ones that X-CAD saved."""
    for path in (DATA / "x-cad-designer" / f"{name}.xdr" for name in ("construct", "dims", "styles", "symbols")):
        document, notes = written(forgotten(path))
        assert notes == []
        assert list(map(blocks, drawn(document))) == list(map(blocks, drawn(Document.parse(path.read_bytes()))))


def test_its_views():
    path = DATA / "x-cad-designer" / "fine" / "vport2.xdr"
    before, after = oldcad.read(path), written(forgotten(path))[0]
    was, now = Document.parse(path.read_bytes()).viewports, after.viewports
    for number, (_, viewport) in was.items():
        assert replace(now[number][1], scale=0) == replace(viewport, scale=0)
        assert now[number][1].scale == near(viewport.scale)
    assert xcad.read(after.to_bytes()).views[2].scale == near(before.views[2].scale)


def test_a_change_keeps_the_rest():
    path = DATA / "x-cad-designer" / "dims.xdr"
    drawing = oldcad.read(path)
    gone = drawing.objects.pop(0)
    drawing.objects.append(model.Object(1, "", 0, 0, shapes=[Line([(10, 10), (50, 20)])]))
    document, notes = written(drawing)
    assert document.entities[0].data == Document.parse(path.read_bytes()).entities[0].data
    were = {entity.index: entity for entity in drawn(Document.parse(path.read_bytes()))}
    *kept, new = drawn(document)
    assert notes == []
    assert gone.id not in {entity.index for entity in kept}
    assert all(blocks(entity) == blocks(were[entity.index]) for entity in kept)
    assert (new.index, new.one(3)) == (max(were) + 1, [(10, 10), (50, 20)])
    # X-CAD draws all of it when none of it has lines.
    assert not document.has_strokes
    assert not any(entity.strokes for entity in document.entities)


def test_a_change_to_a_drawing_with_symbols():
    """X-CAD may not have the files of those, so their lines stay, and what's new needs some too."""
    drawing = oldcad.read(DATA / "x-cad-designer" / "symbols.xdr")
    shapes = [
        Line([(10, 10), (50, 20)]),
        Text((20, 30), "New", height=5),
        Area([[(200, 20), (240, 20), (220, 50)]]),
        Arc((100, 100), 10, 0, math.pi),
    ]
    count = len(drawing.objects)
    drawing.objects += [model.Object(number, "", 0, 0, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    document, _ = written(drawing)
    found = xcad.read(document.to_bytes())
    assert document.has_strokes
    assert all(item.drawn for item in found.objects[count:])
    plain = replace(found, objects=[replace(item, drawn=None) for item in found.objects[count:]])
    only = replace(found, objects=found.objects[count:])
    pictures = [raster.draw(each, (600, 450))[0].convert("L") for each in (plain, only)]
    assert wrong_pixels(*pictures) < 1


def test_shapes():
    red = Colour(rgb=(255, 0, 0))
    shapes = [
        Line([(10, 10), (50, 20), (60, 70)]),
        Line([(10, 10), (50, 20), (60, 70)], closed=True),
        Arc((50, 50), 20, 1, 3),
        Ellipse((50, 50), (30, 10), 0.5, 0, math.tau),
        Spline([(10, 10), (30, 40), (50, 10), (70, 40)]),
        hatched([[(10, 10), (50, 10), (50, 60)]], 5, 0.7),
        Text((20, 20), "Some\nletters", height=5, width=3, angle=0.5, slant=0.2, align="centre", line_spacing=2),
    ]
    found = again(made(*shapes))
    assert found[0].points == shapes[0].points
    assert found[1].points[:3] == shapes[1].points
    assert (found[2].centre, found[2].radius, found[2].start, found[2].end) == ((50, 50), 20, 1, 3)
    assert (found[3].radii, found[3].angle) == ((30, 10), 0.5)
    assert found[4].points == shapes[4].points
    (hatch,) = hatches(found[5:6])
    assert (hatch.spacing, hatch.angle) == (5, 0.7)
    text = found[6]
    assert (text.text, text.align, text.line_spacing, text.height) == ("Some\nletters", "centre", 2, 5)
    assert (text.angle, text.slant, text.width) == (near(0.5), near(0.2), 3)
    drawing = xcad.read(xcad.write(made(Area([[(10, 10), (50, 10), (50, 60)]], Fill(red), None)))[0])
    (item,) = drawing.objects
    assert drawing.rgb(item.shapes[0].fill.colour, item.layer) == (255, 0, 0)


def test_lines():
    shapes = [
        Line([(0, 0), (50, 0)], Pen(3)),
        Line([(0, 0), (50, 0)], Pen(width=4)),
        Line([(0, 0), (50, 0)], Pen(width=4, filled=False)),
        Line([(0, 0), (50, 0)], Pen(dashes=(5, 2))),
    ]
    pens = [shape.pen for shape in again(made(*shapes))]
    assert [(pen.weight, pen.width, pen.filled, pen.dashes) for pen in pens] == [
        (3, 0, True, ()),
        (1, 4, True, ()),
        (1, 4, False, ()),
        (1, 0, False, (5, 2)),
    ]


def test_an_ellipse_that_is_taller_than_it_is_wide():
    """X-CAD has the longer radius first, and the ends as directions."""
    shape = Ellipse((50, 50), (10, 30), 0, 0.3, 2)
    (found,) = again(made(shape))
    assert found.radii[0] > found.radii[1]
    pictures = [raster.draw(made(each), (400, 400))[0].convert("L") for each in (shape, found)]
    assert wrong_pixels(*pictures) < 1


def test_angles_are_never_below_zero():
    document, _ = written(made(Arc((50, 50), 10, -1, 2), Ellipse((50, 50), (30, 10), 0, -7, -5)))
    for size, ends in zip((entity.blocks[1].value for entity in drawn(document)), ((-1, 2), (-7, -5)), strict=True):
        assert min(size.start, size.end) >= 0
        assert math.copysign(1, size.end - size.start) == math.copysign(1, ends[1] - ends[0])


def test_dimensions():
    line = Dimension("linear", named(("first", "second", "line"), [(0, 0), (30, 40), (-10, 20)]))
    level = Dimension("horizontal", [(0, 0), (30, 40), (15, 60)], text="30")
    radius = Dimension("radius", [(50, 50), (60, 50)])
    diameter = Dimension("diameter", [(40, 50), (60, 50)])
    angle = Dimension("angle", [(0, 0), (10, 0), (0, 10), (7, 7)])
    document, notes = written(made(line, level, radius, diameter, angle))
    found = [entity.one(19) for entity in drawn(document)]
    assert notes == []
    assert [details.type for details in found] == [raw.LINEAR, raw.HORIZONTAL, raw.RADIAL, raw.DIAMETRIC, raw.ANGULAR]
    assert [(details.centre, details.radius) for details in found[2:4]] == [((50, 50), 10)] * 2
    assert found[2].points == [(60, 50)]
    values = [oldcad.shared.dimensions.measure_of(shape).value for shape in again(made(line, level, radius, diameter))]
    assert values == [near(50), near(30), near(10), near(20)]
    assert not any(entity.one(12) for entity in drawn(document))
    # X-CAD only writes what it measures.
    document, notes = written(made(replace(level, text="30 or so")))
    assert notes == ["A dimension became lines and text"]
    assert "30 or so" in [entity.one(12) for entity in drawn(document)]


def test_letters():
    assert tables.length_of("AB") == near(2.3)
    assert tables.length_of("i") == 0
    document, notes = written(made(Text((0, 0), "café <5>", height=5)))
    assert drawn(document)[0].one(12) == "cafe (5)"
    assert any("nearest ones" in note for note in notes)


@pytest.mark.parametrize(("unit", "size"), [("mm", 100), ("m", 30), ("in", 400), ("km", 2)])
def test_a_sheet_that_everything_fits_on(unit, size):
    drawing = made(Line([(-size, -size), (size, size)]), unit=unit)
    found = xcad.read(written(drawing)[0].to_bytes())
    view = found.views[1]
    assert (view.unit, found.objects[0].shapes[0].points) == (unit, [(-size, -size), (size, size)])
    for point in found.objects[0].shapes[0].points:
        assert all(
            0 <= value + origin <= most for value, origin, most in zip(point, view.origin, view.size, strict=True)
        )
    wide = view.size[0] * model.UNITS[unit] / view.scale
    assert wide == near(found.front.size[0], rel=1e-3)


def test_what_fits_on_paper_has_no_view():
    found = xcad.read(written(made(Line([(10, 10), (280, 200)])))[0].to_bytes())
    assert (list(found.views), found.front.size) == ([0], (297, 210))


def symbol(*entities, handle=(10, 20)):
    header = b"ACSY" + build.pack("H", 1) + bytes(42) + build.pack("2d", *handle) + bytes(64)
    return Symbol(header, list(entities)).to_bytes()


def test_a_symbol_from_its_file():
    """A drawing only says where its symbols go, and what's in them is in other files."""
    data = (DATA / "x-cad-designer" / "fine" / "symang45.xdr").read_bytes()
    lines = (DATA / "x-cad-designer" / "fine" / "mark.sym").read_bytes()
    asked = []

    def beside(name):
        asked.append(name)
        return lines if name.lower().endswith("mark.sym") else None

    found = xcad.read(data, beside=beside)
    (mark,) = found.symbols
    shape = next(shape for item in found.objects for shape in item.shapes if isinstance(shape, Reference))
    assert (shape.target, mark.name) == (mark.id, "mark")
    assert asked
    # What X-CAD drew of it is the same.
    fresh = replace(found, objects=[replace(item, drawn=None) for item in found.objects])
    pictures = [raster.draw(each, (600, 450))[0].convert("L") for each in (fresh, found)]
    assert wrong_pixels(*pictures) < 1
    assert xcad.write(found) == (data, [])


def test_a_change_to_a_symbol():
    path = DATA / "x-cad-designer" / "fine" / "mark.sym"
    drawing = oldcad.read(path)
    assert (drawing.unit, drawing.front) == ("", None)
    count = len(drawing.objects)
    drawing.objects.append(model.Object(1, "", 0, shapes=[Line([(0, 0), (5, 5)])]))
    data, _ = xcad.write(drawing)
    x, y = Symbol.parse(data).handle
    assert Symbol.parse(data).entities[-1].one(3) == [(x, y), (x + 5, y + 5)]
    assert len(oldcad.read(data).objects) == count + 1


def test_nothing_goes_over_the_edge():
    """X-CAD won't open a file with anything outside its view, so a sheet that's too small isn't used."""
    path = DATA / "x-cad-designer" / "first.xdr"
    drawing = oldcad.read(path)
    drawing.objects.append(model.Object(1, "", 0, 0, shapes=[Text((280, 100), "Over the edge", height=8)]))
    document, _ = written(drawing)
    found = xcad.read(document.to_bytes())
    assert len(found.objects) == len(drawing.objects)
    for entity in drawn(document):
        port = document.viewports[entity.viewport][1]
        for point in entity.one(3) or ():
            x, y = point[0] + port.x_origin, point[1] + port.y_origin
            assert 0 <= x * port.scale <= port.x_max and 0 <= y * port.scale <= port.y_max
    assert found.front.size != drawing.front.size


def test_dimensions_without_strokes():
    """A file can come without the lines that X-CAD drew, so they're made from what it measures."""
    found = oldcad.read(DATA / "xcad" / "plain" / "dimensions.xdr")
    texts = [part.text for item in found.objects for part in item.drawn or () if isinstance(part, Text)]
    assert {"Ø30.000", "R15.000", "50.000", "47.43416"} <= set(texts)
    assert all(item.worked_out for item in found.objects if item.drawn)
