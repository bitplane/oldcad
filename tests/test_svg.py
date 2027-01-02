"""Writing SVG pictures. They were also looked at in Inkscape and librsvg."""

import math
import subprocess
import sys
from pathlib import Path
from xml.etree import ElementTree

import pytest

import oldcad
from oldcad.__main__ import main
from oldcad.formats import svg
from oldcad.model import solids
from oldcad.model.drawing import Drawing, Layer, Object, Sheet
from oldcad.model.shapes import BY_SYMBOL, Arc, Area, Colour, Fill, Line, Pen, Place, Reference, Text
from oldcad.shared.ruling import ruled as rules_for

DATA = Path(__file__).parent / "data"
SVG = "{http://www.w3.org/2000/svg}"
LABEL = "{http://www.inkscape.org/namespaces/inkscape}label"
RED, BLUE = Colour(rgb=(255, 0, 0)), Colour(rgb=(0, 0, 255))
SQUARE = [(0, 0), (10, 0), (10, 10), (0, 10)]


def drawing(*shapes, **more):
    objects = [Object(number, "thing", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    layers = {1: Layer(1, BLUE, "Walls"), 2: Layer(2, RED, 'A "b" <c> & \0d', visible=False)}
    return Drawing("Test", **{"unit": "mm", "layers": layers, "objects": objects} | more)


def tree(original):
    return ElementTree.fromstring(svg.write(original)[0])


@pytest.mark.parametrize(
    "name",
    [
        "xcad/symbols.xdr",
        "xcad/viewports.xdr",
        "draftchoice/testsheet.dch",
        "allycad/BUSLOOP.DRG",
        "minicad-mac-1/sweep.bin",
        "minicad-mac-1/sheet.mcd",
        "felixcad-31b/waterwheel.flx",
        "power-cadd/HGWHEEL.DWG",
        "tigercad/plate.tgc",
        "felixcad-31b/fine/all.dxf",
    ],
)
def test_every_format(name):
    root = tree(oldcad.read(DATA / name))
    assert len(list(root.iter())) > 5
    names = [element.get("id") for element in root.iter() if element.get("id")]
    assert len(names) == len(set(names))
    for use in root.iter(f"{SVG}use"):
        assert use.get("{http://www.w3.org/1999/xlink}href")[1:] in names


def test_its_size_is_real():
    root = tree(drawing(Line([(0, 0), (2, 0)], Pen()), unit="m", sheets=[]))
    left, _, wide, _ = map(float, root.get("viewBox").split())
    assert root.get("width") == f"{wide:g}mm"
    assert left < 0
    assert left + wide > 2000
    root = tree(drawing(Line([(0, 0), (2, 0)], Pen()), sheets=[Sheet("A4", (297, 210), "mm")]))
    assert (root.get("width"), root.get("height"), root.get("viewBox")) == ("297mm", "210mm", "0 -210 297 210")


def test_layers_are_groups():
    line = Line([(0, 0), (5, 5)], Pen())
    original = drawing(line, line)
    original.objects.append(Object(3, "thing", 2, shapes=[line]))
    first, second = tree(original).findall(f"{SVG}g")
    assert first.get(LABEL) == "Walls"
    assert [path.get("stroke") for path in first] == ["#0000ff"] * 2
    assert second.get(LABEL) == 'A "b" <c> &  d'
    assert second.get("style") == "display:none"


def test_what_covers_something_still_does():
    """A layer gets another group when its own is under something that has to stay below."""
    area, line = Area([SQUARE], Fill(RED)), Line([(0, 5), (10, 5)], Pen())
    away = Line([(50, 50), (60, 60)], Pen())
    objects = [
        Object(number, "thing", layer, shapes=[shape])
        for number, (layer, shape) in enumerate([(1, line), (2, area), (1, line), (1, away)], 1)
    ]
    groups = tree(drawing(objects=objects)).findall(f"{SVG}g")
    assert [(group.get(LABEL)[0], len(group)) for group in groups] == [("W", 1), ("A", 1), ("W", 2)]
    objects.pop(2)
    groups = tree(drawing(objects=objects)).findall(f"{SVG}g")
    assert [(group.get(LABEL)[0], len(group)) for group in groups] == [("W", 2), ("A", 1)]


def test_symbols_are_used():
    parts = [Arc((0, 0), 1, 0, math.tau, Pen(colour=BY_SYMBOL)), Line([(0, 0), (1, 0)], Pen())]
    symbol = Object(9, "symbol", name="Tree & <co>", children=[Object(10, "part", shapes=[part]) for part in parts])
    places = [Place.at((5, 6), (2, 3), math.radians(90)), Place.at((1, 1))]
    root = tree(drawing(*(Reference("Tree", place, 9, RED) for place in places), symbols=[symbol]))
    (made,) = root.iter(f"{SVG}symbol")
    assert made.find(f"{SVG}title").text == "Tree & <co>"
    assert [made.find(f"{SVG}{name}").get("stroke") for name in ("circle", "path")] == ["currentColor", "#0000ff"]
    uses = list(root.iter(f"{SVG}use"))
    assert [use.get("color") for use in uses] == ["#ff0000"] * 2
    matrix = [float(value) for value in uses[0].get("transform")[7:-1].split()]
    # Up is down in an SVG.
    assert matrix == pytest.approx([0, -2, 3, 0, 5, -6], abs=1e-9)


def test_a_symbol_in_itself():
    symbol = Object(9, "symbol", children=[Object(10, "part", shapes=[Reference("A", Place(), 9)])])
    assert svg.write(drawing(Reference("A", Place(), 9), symbols=[symbol]))[0]


def test_any_text_is_safe():
    said = "a\0b\x1b <b>&amp;</b> \"q\" 'r' ]]> Ж日本𝄞\ud800\ufffe\x85"
    root = tree(drawing(Text((3, 4), said, "A'\"<&", height=7, width=5)))
    text = next(root.iter(f"{SVG}text"))
    assert "<b>&amp;</b> \"q\" 'r' ]]> Ж日本𝄞" in text.text
    assert float(text.get("font-size")) == pytest.approx(7 / 0.716)
    assert text.get("transform").endswith(" 3 -4)")


def test_arcs_go_the_right_way():
    path = next(tree(drawing(Arc((0, 0), 10, 0, math.pi / 2, Pen()))).iter(f"{SVG}path")).get("d")
    # Anticlockwise from the right to the top, which is a sweep of 0.
    assert path.startswith("M10 0A10 10 0 0 0 ")
    assert [float(value) for value in path.split()[-2:]] == pytest.approx([0, -10], abs=1e-6)


def test_fills():
    hole = [(3, 3), (7, 3), (7, 7), (3, 7)]
    fills = [
        Fill(RED),
        Fill(RED, cover=0.25),
        Fill(RED, rules=rules_for(((0.5, 1),))),
        Fill(RED, dots=(0xAA, 0x55) * 4),
    ]
    solid, faint, ruled, dotted = tree(drawing(*(Area([SQUARE, hole], fill) for fill in fills))).find(f"{SVG}g")
    assert (solid.get("d").count("Z"), solid.get("fill-rule")) == (2, "evenodd")
    assert (solid.get("fill-opacity"), faint.get("fill-opacity")) == (None, "0.25")
    assert ruled.get("stroke") == "#ff0000"
    assert dotted.get("fill") == "url(#dots1)"


def test_nearer_faces_hide_others():
    faces = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    corners = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
    paths = list(tree(drawing(solids.Mesh(corners, faces, pen=None, fill=Fill(RED)))).iter(f"{SVG}path"))
    assert len(paths) == 6
    colours = {path.get("fill") for path in paths[3:]}
    assert len(colours) == 3  # as each side is lit in its own way


def test_the_command_without_pillow(tmp_path):
    out = tmp_path / "out.svg"
    for name in ("xcad/symbols.xdr", "minicad-mac-1/sweep.bin"):
        code = "import sys; sys.modules['PIL'] = None; from oldcad.__main__ import main; sys.exit(main())"
        subprocess.run([sys.executable, "-c", code, str(DATA / name), str(out)], check=True, capture_output=True)
        assert ElementTree.parse(out).getroot().tag == f"{SVG}svg"
    assert main([str(DATA / "xcad" / "symbols.xdr"), str(out), "--format", "svg"]) == 0


def test_patterns_of_sixteen_dots():
    picture = tree(drawing(Area([SQUARE], Fill(RED, dots=(0x80,) + (0,) * 31))))
    pattern = next(picture.iter(f"{SVG}pattern"))
    assert float(pattern.get("width")) == 2 * float(small_pattern().get("width"))


def small_pattern():
    picture = tree(drawing(Area([SQUARE], Fill(RED, dots=(0x80,) + (0,) * 7))))
    return next(picture.iter(f"{SVG}pattern"))


def test_spaced_letters():
    text = Text((0, 0), "AB", "Swiss", 10, 6, pen=Pen(), length=100)
    ways = []
    for spacing in (0, 5):
        text.letter_spacing = spacing
        ways += [found.get("lengthAdjust") for found in tree(drawing(text)).iter() if found.get("lengthAdjust")]
    assert ways == ["spacingAndGlyphs", "spacing"]
