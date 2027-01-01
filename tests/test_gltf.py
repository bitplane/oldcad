"""Writing glTF models. Every test drawing's file was also checked with Khronos's gltf-validator, which found no faults."""

import json
import math
from pathlib import Path

import pytest

import oldcad
from oldcad.__main__ import main
from oldcad.formats import gltf
from oldcad.model import buildings
from oldcad.model.drawing import Drawing, Layer, Object, Sheet, View
from oldcad.model.shapes import BY_SYMBOL, Arc, Area, Colour, Fill, Line, Marker, Pen, Place, Reference, Text
from oldcad.model.solids import Extrusion, Mesh, Turned
from oldcad.shared import triangles
from tests.gltf_files import LINES, POINTS, TRIANGLES, cross, dot, load, parts

DATA = Path(__file__).parent / "data"
FOLDERS = sorted(folder.name for folder in DATA.iterdir() if folder.is_dir())
RED, BLUE = Colour(rgb=(255, 0, 0)), Colour(rgb=(0, 0, 255))
SQUARE = [(0, 0), (10, 0), (10, 10), (0, 10)]
HOLE = [(2, 2), (4, 2), (4, 4), (2, 4)]
# A box whose faces look every way, as some programs save them.
CORNERS = [(x, y, z) for z in (0, 30) for y in (0, 20) for x in (0, 10)]
BOX = [[0, 1, 3, 2], [4, 5, 7, 6], [0, 1, 5, 4], [2, 3, 7, 6], [0, 2, 6, 4], [1, 3, 7, 5]]


def drawing(*shapes, **more):
    objects = [Object(number, "thing", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return Drawing("Test", **{"unit": "mm", "layers": {1: Layer(1, BLUE, "Walls")}, "objects": objects} | more)


def made(original):
    """What's in the file for a drawing, apart from its paper."""
    return [part for part in parts(gltf.write(original)[0]) if part.path[-1] != "Paper"]


def notes(original):
    return " ".join(map(str, gltf.write(original)[1]))


def area_of(shown):
    return sum(math.hypot(*cross(*group)) / 2 for part in shown if part.mode == TRIANGLES for group in part.groups)


def volume_of(shown):
    """What's inside some triangles, which is less than nothing if they're inside out."""
    groups = [group for part in shown if part.mode == TRIANGLES for group in part.groups]
    return sum(dot(a, cross((0, 0, 0), b, c)) for a, b, c in groups) / 6


def box_of(shown):
    points = [point for part in shown for group in part.groups for point in group]
    return [pick(values) for pick in (min, max) for values in zip(*points, strict=True)]


def near(*values):
    return pytest.approx(values, abs=1e-6)


@pytest.mark.parametrize("folder", FOLDERS)
def test_every_drawing(folder):
    """Each file is valid, has something in it if there's anything to see, and its normals suit its triangles."""
    for path in sorted((DATA / folder).rglob("*")):
        if not path.is_file():
            continue
        try:
            original = oldcad.read(path, tolerant=True)
            seen = [found.shape for found in original.walk()]
        except oldcad.FormatError:
            continue
        shown = made(original)
        if any(isinstance(shape, (Arc, Mesh, Extrusion, Turned)) for shape in seen):
            assert shown, path
        for part in shown:
            for group, normals in zip(part.groups, part.normals, strict=False):
                way = cross(*group)
                size = math.dist(group[0], group[1]) * math.dist(group[0], group[2])
                # The numbers of a very thin one aren't exact enough to say.
                if math.hypot(*way) > 1e-3 * size:
                    assert all(dot(way, normal) > 0 for normal in normals), path


def test_metres_and_up():
    line = Line([(0, 0, 0), (1, 2, 3)], Pen())
    assert box_of(made(drawing(line, unit="m"))) == near(0, 0, -2, 1, 3, 0)
    assert box_of(made(drawing(line, unit="in"))) == near(0, 0, -0.0508, 0.0254, 0.0762, 0)
    assert box_of(made(drawing(line, unit="m", up="y"))) == near(0, 0, 0, 1, 2, 3)
    assert "millimetres" in notes(drawing(line, unit=""))
    assert "millimetres" not in notes(drawing(line))


def test_a_flat_drawing_stands_up_on_its_paper():
    original = drawing(Line([(0, 0), (100, 50)], Pen()), sheets=[Sheet("A4", (297, 210), "mm")], paper=(0, 0, 0))
    paper, line = parts(gltf.write(original)[0])
    assert box_of([line])[:2] == near(0, 0)
    assert box_of([line])[3:5] == near(0.1, 0.05)
    assert paper.path == ("A4", "Paper")
    assert paper.colour == (0, 0, 0)
    assert box_of([paper])[3:5] == near(0.297, 0.21)
    assert box_of([paper])[5] < box_of([line])[2]
    assert all(normal == near(0, 0, 1) for some in paper.normals for normal in some)


def test_what_covers_something_still_does():
    original = drawing(
        Area([SQUARE], Fill(RED)), Area([HOLE], Fill(BLUE)), Line([(0, 3), (10, 3)], Pen()), Area([HOLE], Fill(RED))
    )
    heights = sorted({round(point[2], 9) for part in made(original) for group in part.groups for point in group})
    assert len(heights) == 4


def test_holes_and_corners_that_go_in():
    arrow = [(0, 0), (10, 0), (10, 10), (5, 1), (0, 10)]
    for boundaries, size in (([SQUARE, HOLE], 96), ([SQUARE[::-1], HOLE], 96), ([arrow], 55), ([arrow[::-1]], 55)):
        shown = made(drawing(Area(boundaries, Fill(RED))))
        assert area_of(shown) * 1e6 == pytest.approx(size)
        assert all(cross(*group)[2] > 0 for part in shown for group in part.groups)
        middles = [tuple(sum(v) / 3 * 1000 for v in zip(*g, strict=True)) for part in shown for g in part.groups]
        if len(boundaries) == 2:
            assert not any(2 < x < 4 and 2 < y < 4 for x, y, _ in middles)
        tilt = Place((1, 2, 3), (0, 1, 0), (0, 0, 1), (1, 0, 0))
        original = drawing(Area(boundaries, Fill(RED)))
        original.objects[0].place = tilt
        assert area_of(made(original)) * 1e6 == pytest.approx(size)


def test_faces_that_are_not_convex():
    arrow = [(0, 0, 0), (10, 0, 0), (1, 1, 0), (0, 10, 0)]
    for turn in range(4):
        corners = arrow[turn:] + arrow[:turn]
        for way in (corners, corners[::-1]):
            normal = triangles.normal(way)
            found = triangles.face(way, normal)
            assert sum(dot(cross(*one), normal) / 2 for one in found) == pytest.approx(10)
            assert all(dot(cross(*one), normal) > 0 for one in found)


def test_solids_look_outwards():
    for shape in (
        Mesh(CORNERS, BOX, Pen(), Fill(RED)),
        Mesh(CORNERS, [face[::-1] for face in BOX], Pen(), Fill(RED)),
        Extrusion(Line([(0, 0), (10, 0), (10, 20), (0, 20)], Pen(), True), (0, 0, 30), fill=Fill(RED)),
        Extrusion(Line([(0, 0), (10, 0), (10, 20), (0, 20)], Pen(), True), (0, 0, -30), fill=Fill(RED)),
    ):
        shown = made(drawing(shape))
        assert volume_of(shown) * 1e9 == pytest.approx(6000)
        solid, edges = shown
        assert (solid.mode, solid.colour, edges.mode, len(edges.groups)) == (TRIANGLES, (1, 0, 0), LINES, 12)


def test_curves_are_smooth():
    shape = Extrusion(Arc((0, 0), 10, 0, math.tau, Pen()), (0, 0, 5), None, Fill(RED))
    (part,) = made(drawing(shape))
    assert volume_of([part]) * 1e9 == pytest.approx(math.pi * 500, rel=0.01)
    for group, normals in zip(part.groups, part.normals, strict=True):
        for (x, _, z), normal in zip(group, normals, strict=True):
            assert normal[1] == pytest.approx(0, abs=1e-5) or abs(normal[1]) == pytest.approx(1)
            if abs(normal[1]) < 0.5:
                assert normal == pytest.approx((x * 100, 0, z * 100), abs=0.01)


def test_solids_without_a_fill():
    bare, filled = Mesh(CORNERS, BOX, Pen()), Mesh(CORNERS, BOX, Pen(), Fill(RED))
    assert [part.mode for part in made(drawing(bare))] == [TRIANGLES, LINES]
    # Among others that have one, it's see-through on purpose.
    assert sorted(part.mode for part in made(drawing(bare, filled))) == [LINES, LINES, TRIANGLES]


def test_symbols_share_their_mesh():
    symbol = Object(50, "symbol", name="Tree", shapes=[Mesh(CORNERS, BOX, None, Fill(BY_SYMBOL))])
    places = [Place(), Place.at((100, 0), angle=1), Place.at((200, 0), mirrored=True), Place.at((300, 0), (3, 3))]
    copies = [Reference("Tree", place, 50, RED) for place in places]
    original = drawing(*copies, Reference("Tree", Place(), 50, BLUE), symbols=[symbol])
    found, _ = load(gltf.write(original)[0])
    assert len([node for node in found["nodes"] if node["name"] == "Tree"]) == 5
    assert len(found["meshes"]) == 3  # as one is another size, and one another colour
    shown = made(original)
    assert [part.path[1:] for part in shown] == [("Walls", "Tree")] * 5
    for part, size in zip(shown, (1, 1, 1, 9, 1), strict=True):
        assert volume_of([part]) * 1e9 == pytest.approx(6000 * size, rel=1e-5)
        assert all(dot(cross(*g), n) > 0 for g, some in zip(part.groups, part.normals, strict=True) for n in some)
    assert box_of([shown[2]]) == near(0.2, 0, 0, 0.21, 0.03, 0.02)


def test_a_symbol_that_is_squashed_sideways():
    """A node can't lean, so the symbol's own numbers do."""
    symbol = Object(50, "symbol", name="Tree", shapes=[Line([(0, 0), (10, 10)], Pen())])
    original = drawing(Reference("Tree", Place(x=(1, 0, 0), y=(1, 1, 0)), 50), symbols=[symbol])
    assert box_of(made(original))[3:5] == near(0.02, 0.01)


def test_names_and_what_is_hidden():
    line = Line([(0, 0), (5, 5)], Pen())
    original = drawing(line)
    original.layers[2] = Layer(2, RED, "Off", visible=False)
    original.objects += [
        Object(2, "thing", 1, shapes=[line], name="Door"),
        Object(3, "thing", 2, shapes=[line]),
        buildings.wall(4, buildings.Wall((0, 0), (1000, 0), 100, 2400), layer=1),
    ]
    paths = {part.path for part in made(original)}
    assert paths == {("Test drawing", "Walls", *more) for more in ((), ("Door",), ("wall",))}
    assert "hidden" in notes(original)


def test_views_at_their_scale():
    """The main one is as big as it really is, and a detail as much bigger as on the sheet."""
    line = Line([(0, 0), (1000, 0)], Pen())
    original = drawing(line, line, line, sheets=[Sheet("A3", (420, 297), "mm")])
    original.views = {1: View(scale=100, corner=(10, 20)), 2: View(scale=10, corner=(200, 20), size=(500, 100))}
    for item, view in zip(original.objects, (1, 1, 2), strict=True):
        item.view = view
    ends = sorted((group[0][0], group[1][0]) for part in made(original) for group in part.groups)
    assert ends[0] == near(1, 2)
    assert ends[-1] == near(20, 25)  # cut off at the edge of the view
    assert "1:100" in notes(original)


def test_lines():
    wide = Line([(0, 0), (100, 0), (100, 50)], Pen(width=10))
    assert area_of(made(drawing(wide))) * 1e6 == pytest.approx(1500)
    dashed = Line([(0, 0), (100, 0)], Pen(dashes=(10, 10)))
    (part,) = made(drawing(dashed))
    assert len(part.groups) == 5
    assert made(drawing(Line([(1, 1), (1, 1)], Pen()), dashed))[0].mode in (LINES, POINTS)
    assert "heavier" in notes(drawing(Line([(0, 0), (100, 0)], Pen(3))))


def test_texts_are_lines():
    text = Text((0, 0), "Hé", "Nobody's", 10, 8)
    original = drawing(text, Line([(0, 0), (1, 0, 50)], Pen()))
    original.objects[0].place = Place((0, 0, 0), (1, 0, 0), (0, 0, 1), (0, -1, 0))
    text_part = made(original)[0]
    box = box_of([text_part])
    assert box[1] == pytest.approx(0, abs=1e-3)
    assert box[4] >= 0.0099  # it's still upright
    assert "plain letters" in notes(original)
    assert "left out: 図" in notes(drawing(Text((0, 0), "図A", "", 10, 8)))


def test_a_building_has_its_walls_and_not_their_plan():
    """What's drawn for a wall is flat, so a model has the solid."""
    wall = buildings.Wall((0, 0), (5, 0), 0.3, 2.5, [buildings.Opening("door", 1, 1, 2)])
    item = buildings.wall(1, wall, Pen(colour=RED), Fill(RED), layer=1)
    item.drawn = [Line([(0, -0.15), (5, -0.15), (5, 0.15), (0, 0.15)], item.shapes[0].pen, True)]
    original = Drawing("House", [item], "m")
    found = made(original)
    left, low, back, right, high, front = box_of(found)
    assert (right - left, high - low, front - back) == pytest.approx((5, 2.5, 0.3))
    assert volume_of(found) == pytest.approx((5 * 2.5 - 2) * 0.3)
    # Something flat is still drawn as it's seen.
    flat = Object(1, "sign", shapes=[Line([(0, 0), (9, 0)])], drawn=[Line([(0, 0), (4, 0)])])
    left, _, _, right, _, _ = box_of(made(Drawing("Flat", [flat], "m")))
    assert right - left == pytest.approx(4)


def test_something_far_from_the_middle_is_still_exact():
    box = [(x + 5e8, y, z) for x, y, z in CORNERS]
    shown = made(drawing(Mesh(box, BOX, None, Fill(RED))))
    assert volume_of_near(shown) * 1e9 == pytest.approx(6000, rel=1e-3)


def volume_of_near(shown):
    start = shown[0].groups[0][0]
    groups = [[tuple(a - b for a, b in zip(p, start, strict=True)) for p in g] for g in shown[0].groups]
    return sum(dot(a, cross((0, 0, 0), b, c)) for a, b, c in groups) / 6


def test_nothing_and_nonsense():
    for original in (drawing(), drawing(Marker("point", [(0, 0)])), drawing(Line([(0, 0), (math.nan, 1)], Pen()))):
        assert not made(original)
    shown = made(drawing(Line([(0, 0), (1, 1)], Pen()), Line([(0, 0), (1e200, 1)], Pen())))
    assert box_of(shown)[3] < 1


def test_too_much(monkeypatch):
    monkeypatch.setattr(gltf, "MOST_CORNERS", 10)
    original = drawing(*[Line([(0, n), (9, n)], Pen()) for n in range(20)])
    assert len(made(original)[0].groups) == 5
    assert "too much" in notes(original)


def test_both_kinds_of_file(tmp_path):
    original = oldcad.read(DATA / "minicad-mac-1/millwheel.mcd")
    oldcad.write(original, tmp_path / "wheel.glb")
    oldcad.write(original, tmp_path / "wheel.gltf")
    oldcad.write(original, tmp_path / "wheel.model", format="gltf")
    binary, text = (tmp_path / "wheel.glb").read_bytes(), (tmp_path / "wheel.gltf").read_bytes()
    assert binary[:4] == b"glTF"
    assert (tmp_path / "wheel.model").read_bytes() == binary
    assert json.loads(text)["asset"]["version"] == "2.0"
    assert parts(binary) == parts(text)


def test_the_command(tmp_path):
    assert main([str(DATA / "northcad-3d/shed.n3d"), str(tmp_path / "shed.glb")]) == 0
    assert parts((tmp_path / "shed.glb").read_bytes())


def test_a_lighthouse_stands_up():
    """Its README says that y is up in the program."""
    left, low, back, right, high, front = box_of(made(oldcad.read(DATA / "designcad/light-tower.dcd")))
    assert high - low > max(right - left, front - back)
