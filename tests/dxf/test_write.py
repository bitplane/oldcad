"""Writing DXF files. What programs that aren't ours make of them was looked at by hand."""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.__main__ import main
from oldcad.formats import dxf
from oldcad.formats.dxf import Document
from oldcad.model import solids
from oldcad.model.drawing import Drawing, Layer, Object
from oldcad.model.shapes import Arc, Area, BSpline, Colour, Fill, Line, Pen, Place, Reference, Text
from oldcad.shared import triangles
from oldcad.shared.ruling import ruled
from tests.dxf.test_convert import corners

DATA = Path(__file__).parent.parent / "data"
RED = Colour(rgb=(255, 0, 0))
VERSIONS = list(dxf.VERSIONS)
SAMPLES = [
    "xcad/symbols.xdr",
    "xcad/dimensions.xdr",
    "xcad/plain/fills.xdr",
    "draftchoice/testsheet.dch",
    "allycad/BUSLOOP.DRG",
    "minicad-mac-1/sweep.bin",
    "felixcad-31b/waterwheel.flx",
    "power-cadd/HGWHEEL.DWG",
    "tigercad/plate.tgc",
]


def drawing(*shapes, unit="mm", **more):
    objects = [Object(number, "thing", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    layers = {1: Layer(1, Colour(rgb=(0, 0, 0)), "Walls")}
    return Drawing("Test", unit=unit, layers=layers, objects=objects, **more)


def pairs(data):
    lines = data.decode("latin-1").split("\r\n")
    return list(zip(map(int, lines[:-1:2]), lines[1::2], strict=True))


@pytest.mark.parametrize("version", VERSIONS)
@pytest.mark.parametrize("name", SAMPLES)
def test_every_format_is_the_same_size_afterwards(name, version):
    original = oldcad.read(DATA / name)
    data, _ = dxf.write(original, version)
    again = oldcad.read(data)
    assert not again.problem
    assert Document.parse(data).setting("$ACADVER") == dxf.VERSIONS[version]
    if name.endswith((".DRG", ".DWG", ".tgc", ".flx")):
        a, b = corners(original), corners(again)
        size = max(a[2] - a[0], a[3] - a[1])
        scale = max(b[2] - b[0], b[3] - b[1]) / size
        assert [value / scale for value in b] == pytest.approx(a, abs=size * 0.02)


@pytest.mark.parametrize("version", VERSIONS)
def test_any_text_is_safe(version):
    texts = ["a\0b\r\n0\nEOF", "^J%%c%%d 100%", "\\U+0041 {\\P}", "<b>&amp;</b>", "Ж日本𝄞", "\ud800\x85\x9f", "Ø±°é"]
    original = drawing(*(Text((0, 0), text, "TXT", height=2, width=2) for text in texts))
    original.layers[1].name = "a<b\n0|日*?"
    data, _ = dxf.write(original, version)
    kinds = [value for code, value in pairs(data) if code == 0]
    assert kinds.count("EOF") == 1
    again = oldcad.read(data)
    said = [item.shapes[0].text for item in again.objects]
    assert said[-1] == "Ø±°é"
    assert "Ж日本𝄞" in said
    assert "\\U+0041 {\\P}" in said
    assert "<b>&amp;</b>" in said
    assert "^J%%c%%d 100%" in said
    assert len(again.layers) == 2  # with 0, which every DXF has


def test_units_and_layers():
    original = drawing(Line([(0, 0), (1, 0)], Pen(colour=RED)), unit="m")
    old, new = (oldcad.read(dxf.write(original, version)[0]) for version in VERSIONS)
    assert (old.unit, old.objects[0].shapes[0].points[1][0]) == ("mm", 1000)
    assert (new.unit, new.objects[0].shapes[0].points[1][0]) == ("m", 1)
    assert [layer.name.upper() for layer in old.layers.values()] == ["0", "WALLS"]
    assert old.rgb(old.objects[0].shapes[0].pen.colour) == (255, 0, 0)


def test_symbols_are_blocks():
    symbol = Object(9, "symbol", name="Tree", children=[Object(10, "arc", shapes=[Arc((0, 0), 1, 0, math.tau, Pen())])])
    place = Place.at((5, 6), (2, 3), math.radians(30))
    original = drawing(Reference("Tree", place, 9), symbols=[symbol])
    for version in VERSIONS:
        data = dxf.write(original, version)[0]
        (insert,) = [entity for entity in Document.parse(data).entities if entity.kind == "INSERT"]
        assert insert.text(2).upper() == "TREE"
        assert [insert.number(code) for code in (10, 20, 41, 42, 50)] == pytest.approx([5, 6, 2, 3, 30])


def test_a_hole_stays_open():
    square = [(0, 0), (10, 0), (10, 10), (0, 10)]
    hole = [(3, 3), (7, 3), (7, 7), (3, 7)]
    for boundaries, size in (([square, hole], 84), ([square], 100), ([square, [(x + 5, y) for x, y in square]], 100)):
        found = triangles.pieces(boundaries)
        area = sum(
            abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(piece, [*piece[1:], piece[0]], strict=True))) / 2
            for piece in found
        )
        assert area == pytest.approx(size)


def test_a_solid_has_faces():
    cube = solids.Mesh(
        [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)],
        [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)],
        pen=Pen(),
        fill=Fill(RED),
    )
    for version in VERSIONS:
        data = dxf.write(drawing(cube), version)[0]
        assert [entity.kind for entity in Document.parse(data).entities] == ["3DFACE"] * 6
        (item,) = oldcad.read(data).objects
        assert isinstance(item.shapes[0], solids.Mesh)
        assert len(item.shapes[0].points) == 8


def test_a_dimension_is_still_one():
    data, _ = dxf.write(oldcad.read(DATA / "allycad" / "T26_RDIM.DRG"))
    document = Document.parse(data)
    (found,) = [entity for entity in document.entities if entity.kind == "DIMENSION"]
    block = next(block for block in document.blocks if block.text(2) == found.text(2))
    (text,) = [part for part in block.parts if part.kind == "TEXT"]
    # The letters are 2.4 mm on a sheet that's at 1:1000.
    assert text.number(40) == pytest.approx(2427, abs=1)
    assert text.text(1) == "%%c 40 m"


def test_curves_stay_in_the_newer_version():
    curve = BSpline([(0, 0), (1, 2), (3, 2), (4, 0)], Pen())
    area = Area([[(0, 0), (4, 0), (4, 4)]], Fill(RED, rules=ruled(((0.5, 0.25),))))
    kinds = [
        {entity.kind for entity in Document.parse(dxf.write(drawing(curve, area), version)[0]).entities}
        for version in VERSIONS
    ]
    assert kinds[1] == {"SPLINE", "HATCH"}
    assert not kinds[0] & kinds[1]


def test_an_unchanged_drawing_is_written_as_it_was():
    data = (DATA / "felixcad-31b" / "fine" / "all.dxf").read_bytes()
    original = oldcad.read(data)
    assert dxf.write(original) == (data, [])
    changed = replace(original, objects=original.objects[1:])
    assert dxf.write(changed)[0] != data
    assert dxf.write(original, "2007")[0] != data


def test_the_command(tmp_path, capsys):
    out = tmp_path / "out.dxf"
    source = str(DATA / "xcad" / "symbols.xdr")
    for version, code in dxf.VERSIONS.items():
        assert main([source, str(out), "--file-version", version]) == 0
        assert Document.parse(out.read_bytes()).setting("$ACADVER") == code
    assert main([source, str(out)]) == 0
    assert Document.parse(out.read_bytes()).setting("$ACADVER") == dxf.VERSIONS[dxf.DEFAULT]
    for wrong in ([source, str(out), "--file-version", "1066"], [source, "out.dch", "--file-version", "r12"]):
        with pytest.raises(SystemExit):
            main(wrong)
    assert "There's r12, 2007" in capsys.readouterr().err
    with pytest.raises(oldcad.FormatError, match="There's 2007 or r12"):
        oldcad.write(oldcad.read(source), out, version="1066")


@pytest.mark.parametrize("name", ["autosketch/harness-sign/harness-sign.skt", "sunsetcad/PGSCALE.SSD"])
@pytest.mark.parametrize("version", ["r12", "2007"])
def test_what_is_on_a_sheet_with_a_scale_has_its_real_size(name, version):
    drawing = oldcad.read(DATA / name)
    assert next(iter(drawing.views.values())).scale > 1
    wanted = drawing.extent()
    found = oldcad.read(oldcad.dumps(drawing, "dxf", version)).extent()
    for one, other in zip(found, wanted, strict=True):
        assert one == pytest.approx(other, abs=0.02)
