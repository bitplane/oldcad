"""Maps from EPANET 2, compared with the numbers that were typed in them and with each other. The program wrote them all."""

import math
import re
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import epanet
from oldcad.formats.epanet import network, text
from oldcad.formats.epanet.document import Document, real, real_bytes, to_net
from oldcad.model.shapes import Area, Line, Text
from oldcad.shared.beside import beside

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "epanet-2"
FINE = MINE / "fine"
NETS = sorted(path for path in MINE.rglob("*.net") if "written" not in path.parts)
DRAWN = [path for path in NETS if path.with_suffix(".dxf").exists()]
near = pytest.approx


def name_of(path):
    return path.stem


def read(name, folder=FINE):
    return oldcad.read(folder / name)


def one(drawing, name):
    (found,) = (item for item in drawing.objects if item.name == name)
    return found


def values(item):
    return {name: attribute.value for name, attribute in item.attributes.items()}


@pytest.mark.parametrize("path", NETS, ids=name_of)
def test_a_project_is_understood_to_the_last_byte(path):
    data = path.read_bytes()
    assert to_net(Document.parse(data).network) == data


@pytest.mark.parametrize("path", NETS, ids=name_of)
def test_the_texts_that_the_program_exported(path):
    """What's in a project gives the same texts as the program wrote from it, to the last byte."""
    found = Document.parse(path.read_bytes()).network
    for ending, write in ((".inp", text.to_inp), (".map", text.to_map)):
        other = path.with_suffix(ending)
        if other.exists():
            assert write(found, 2) == other.read_bytes()


@pytest.mark.parametrize("path", [path for path in NETS if path.with_suffix(".inp").exists()], ids=name_of)
def test_a_text_has_the_same_network(path):
    one, other = (epanet.read(path.with_suffix(ending).read_bytes()) for ending in (".net", ".inp"))
    assert not other.problem
    assert other.unit == one.unit
    assert [(item.word, item.name) for item in one.objects] == [(item.word, item.name) for item in other.objects]
    one, other = one.source.network, other.source.network
    for mine, its in zip(one.nodes, other.nodes, strict=True):
        assert (its.x, its.y) == near((mine.x, mine.y), abs=0.00501)
        assert [value or "0" for value in its.values] == [value or "0" for value in mine.values]
    for mine, its in zip(one.links, other.links, strict=True):
        assert (its.start, its.end, its.values) == (mine.start, mine.end, mine.values)
        assert [value for bend in its.bends for value in bend] == near(
            [v for bend in mine.bends for v in bend], abs=0.00501
        )
    assert [(label.text, label.anchor) for label in one.labels] == [
        (label.text, label.anchor) for label in other.labels
    ]
    assert other.options == one.options
    assert other.patterns == one.patterns


@pytest.mark.parametrize("path", [path for path in NETS if path.with_suffix(".map").exists()], ids=name_of)
def test_a_map_has_the_same_places(path):
    one, other = (epanet.read(path.with_suffix(ending).read_bytes()) for ending in (".net", ".map"))
    places = {node.id: (node.x, node.y) for node in one.source.network.nodes if node.placed}
    found = {node.id: (node.x, node.y) for node in other.source.network.nodes}
    assert found.keys() == places.keys()
    for name, place in found.items():
        assert place == near(places[name], abs=0.00501)
    assert {item.word for item in other.objects} <= {"node", "link", "label"}


def vertices(drawing, layer):
    """What the program's DXF has on a layer."""
    numbers = {number for number, known in drawing.layers.items() if known.name.lower() == layer}
    return [found.shape for found in drawing.walk() if found.layer in numbers]


@pytest.mark.parametrize("path", DRAWN, ids=name_of)
def test_the_programs_dxf(path):
    """Pipes, tanks and texts are where it put them in that, and as big. It has no pumps or valves in those."""
    mine, its = epanet.read(path.read_bytes()), oldcad.read(path.with_suffix(".dxf"))
    size = max(map(abs, mine.source.network.size))
    close = {"rel": 1e-6, "abs": size * 1e-6}
    lines = [item.shapes[0] for item in mine.objects if item.word in network.LINKS and item.shapes]
    theirs = vertices(its, "links")
    assert len(lines) == len(theirs)
    for line, other in zip(lines, theirs, strict=True):
        points = other.points if isinstance(other, Line) else other.lines[0]
        for point, place in zip(line.points, points, strict=True):
            assert place[:2] == near(point, **close)
    nodes = [item.shapes[0].boundaries[0] for item in mine.objects if item.word == "junction" and item.shapes]
    circles = vertices(its, "junctions")
    assert len(nodes) == len(circles)
    for edge, circle in zip(nodes, circles, strict=True):
        circle = circle.boundaries[0] if isinstance(circle, Area) else circle
        assert (*circle.centre[:2], circle.radius) == near((*edge.centre, edge.radius), **close)
    labels = [item.shapes[0] for item in mine.objects if item.word == "label"]
    for label, other in zip(labels, vertices(its, "labels"), strict=True):
        assert other.text[:20].encode("cp1252", "replace")[:5] == label.text[:20].encode("cp1252", "replace")[:5]
        assert other.position[:2] == near(label.position, abs=label.height / 8)


def test_the_signs_of_a_tank_and_a_reservoir():
    """Their corners are the ones in the program's DXF."""
    mine, its = read("demo.net", MINE), read("demo-junctions-open.dxf", MINE)
    found = [point[:2] for shape in vertices(its, "tanks") for point in corners(shape)]
    for kind in ("reservoir", "tank"):
        (item,) = (item for item in mine.objects if item.word == kind)
        for point in (point for shape in item.shapes for point in corners(shape)):
            assert min(math.dist(point, other) for other in found) < 0.01


def corners(shape):
    return shape.boundaries[0] if isinstance(shape, Area) else shape.points


def test_demo():
    drawing = read("demo.net", MINE)
    kinds = [item.word for item in drawing.objects]
    assert kinds == ["pipe"] * 5 + ["pump", "valve"] + ["junction"] * 5 + ["reservoir", "tank", "label"]
    (valve,) = (item for item in drawing.objects if item.word == "valve")
    assert values(valve) == {
        "diameter": 12,
        "type": "PRV",
        "setting": 0,
        "loss coefficient": 0,
        "fixed status": "None",
        "from": "3",
        "to": "5",
    }
    (tank,) = (item for item in drawing.objects if item.word == "tank")
    assert values(tank) | {"elevation": 830, "initial level": 10, "maximum level": 20, "diameter": 50} == values(tank)
    (label,) = drawing.objects[-1].shapes
    assert (label.text, label.position[0]) == ("Demo network", near(272.59, abs=0.01))
    assert not drawing.notes


@pytest.mark.parametrize("ending", [".net", ".inp"])
@pytest.mark.parametrize(
    ("file", "name", "about", "value"),
    [
        ("junction-elevation-123.45", "J1", "elevation", 123.45),
        ("junction-demand-250", "J1", "demand", 250.5),
        ("junction-demand-pattern", "J1", "demand pattern", "PAT1"),
        ("junction-two-demands", "J1", "demand", 10),
        ("junction-description-tag", "J1", "tag", "zone-A"),
        ("junction-accents", "J1", "description", "Éàüçñß øå 25°C µ ½"),
        ("junction-emitter", "J1", "emitter coefficient", 0.75),
        ("junction-quality-source", "J1", "initial quality", 1.25),
        ("junction-quality-source", "J1", "source quality", 2.5),
        ("junction-quality-source", "J1", "source type", "SETPOINT"),
        ("elevation-negative", "J1", "demand", -40),
        ("reservoir", "R1", "head", 150),
        ("reservoir-head-pattern", "R1", "head pattern", "PAT1"),
        ("tank-sizes", "T1", "maximum level", 15.75),
        ("tank-sizes", "T1", "minimum volume", 500),
        ("tank-volume-curve", "T1", "volume curve", "VC"),
        ("tank-mixing", "T1", "mixing model", "2COMP"),
        ("tank-mixing", "T1", "mixing fraction", 0.25),
        ("tank-mixing", "T1", "reaction coefficient", -0.4),
        ("pipe-length-2500", "P1", "length", 2500.5),
        ("pipe-diameter-6", "P1", "diameter", 6),
        ("pipe-roughness-130", "P1", "roughness", 130),
        ("pipe-loss-2.5", "P1", "loss coefficient", 2.5),
        ("pipe-closed", "P1", "status", "Closed"),
        ("pipe-checkvalve", "P1", "status", "CV"),
        ("pipe-reversed", "P1", "from", "J2"),
        ("pipe-reactions", "P1", "wall coefficient", -1.5),
        ("pipe-description-tag", "P1", "description", "High Street main"),
        ("pump", "PU1", "curve", "C1"),
        ("pump-power-10", "PU1", "power", 10),
        ("pump-speed-pattern", "PU1", "speed", 0.8),
        ("pump-closed", "PU1", "status", "Closed"),
        ("pump-energy", "PU1", "efficiency curve", "EC"),
        ("pump-energy", "PU1", "energy price", 0.12),
        ("valve-psv", "V1", "type", "PSV"),
        ("valve-fcv", "V1", "setting", 300),
        ("valve-gpv", "V1", "setting", "HL"),
        ("valve-fixed-open", "V1", "fixed status", "Open"),
    ],
)
def test_what_was_typed(ending, file, name, about, value):
    assert values(one(read(file + ending), name))[about] == value


def test_places_that_were_typed():
    assert one(read("coords-large.net"), "J1").source.x == 123456789.25
    small = one(read("coords-small.net"), "J1").source
    assert (small.x, small.y) == near((0.001234, 0.005678))
    assert one(read("pipe-3-vertices.net"), "P1").shapes[0].points == [
        (2000, 5000),
        (3500, 7000),
        (5000, 3000),
        (6500, 7000),
        (8000, 5000),
    ]


def test_units():
    assert [read(f"map-units-{name}.net").unit for name in ("feet", "meters", "degrees")] == ["ft", "m", ""]
    assert one(read("units-lps.net"), "P1").attributes["diameter"].unit == "mm"
    assert one(read("pipe.net"), "P1").attributes["diameter"].unit == "in"


def test_what_is_not_on_the_map():
    drawing = read("coords-none.net")
    assert [bool(item.shapes) for item in drawing.objects if item.word == "junction"] == [True, False]
    assert len(drawing.notes) == 2


def test_fonts_and_names():
    (label,) = read("label-font.net").objects[-1].shapes
    assert (label.font, label.bold, label.slant > 0) == ("Tahoma", True, True)
    drawing = read("map-options.net")
    assert drawing.paper == (192, 192, 192)
    words = [found.shape.text for found in drawing.walk() if isinstance(found.shape, Text)]
    assert words == ["P1", "J1", "J2"]


@pytest.mark.parametrize("name", ["backdrop.net", "backdrop.inp", "backdrop.map"])
def test_the_backdrop(name):
    """It's 200 by 100, so it's as wide as the map and in the top half of it, which is what the program shows."""
    drawing = read(name)
    (picture,) = drawing.objects[0].shapes
    assert picture.corners == [(0, 5000), (10000, 5000), (10000, 10000), (0, 10000)]
    assert picture.data == (FINE / "backdrop.bmp").read_bytes()
    assert not drawing.notes
    alone = oldcad.read((FINE / name).read_bytes())
    assert [note.code for note in alone.notes] == ["picture-lost"]
    assert len(alone.objects) == len(drawing.objects) - 1


def test_a_backdrop_that_was_moved():
    document = epanet.Document.parse((FINE / "backdrop.net").read_bytes())
    document.beside = beside(FINE / "backdrop.net")
    document.network.offset, document.network.size = (100, 300), (0, 0, 9000, 2000)
    (picture,) = epanet.convert(document).objects[0].shapes
    assert picture.corners == [(100, -2800), (9100, -2800), (9100, 1700), (100, 1700)]


def test_ten_byte_numbers():
    for value in (0.0, 1.0, -2.5, 0.1, 1e300, 5e-324, -1e10):
        assert real(real_bytes(value)) == value
        assert real_bytes(float(real(real_bytes(value)))) == real_bytes(value)
    assert real(b"\xff" * 10) == -math.inf
    assert real(b"\0" * 7 + b"\x80\xfe\x7f") == math.inf


# Other files, and damaged ones.

NETWORK = b"[TITLE]\n\n[JUNCTIONS]\n J1 10\n J2 20\n[PIPES]\n P1 J1 J2 100 12 100 0 Open\n"


@pytest.mark.parametrize(
    "data",
    [
        b"",
        b"[COORDINATES]\n",
        b"[TITLE]\nhello\n",
        b"[Junctions of a railway]\n[pipes]\n",
        b"some words\n" + NETWORK,
        NETWORK + b"[SUBCATCHMENTS]\n",  # which is a program for drains, whose files are much like these
        NETWORK + b"[CONDUITS]\n C1 J1 J2 400 0.01 0 0\n",
        NETWORK + b"\0",
        b"[DEMANDS]\n[DIAMETERS]\n[ROUGHNESS]\n",
    ],
)
def test_other_texts(data):
    assert not epanet.accepts(data)


def test_by_hand():
    """Names of sections can be short, in any case, and in any order. Lines can have remarks."""
    data = b"""; by hand
[coord]
 a 0 0
 b 30 40 ; the far one
[JUNC]
 a 5
[RESE]
 b 60
[Pipes]
 main a b 50 8 120
 back b a 50 8 120 CLOSED
[COORDINATES]
 a 0 0
 b 30 40
 c 1 1
 a x y
"""
    with pytest.raises(oldcad.FormatError, match="couldn't be read"):
        epanet.read(data)
    drawing = epanet.read(data, tolerant=True)
    assert [item.name for item in drawing.objects] == ["main", "back", "a", "b"]
    assert one(drawing, "main").shapes[0].points == [(0, 0), (30, 40)]
    assert values(one(drawing, "back"))["status"] == "Closed"
    assert drawing.source.network.size == (0, 0, 30, 40)
    assert "couldn't be read" in drawing.problem


@pytest.mark.parametrize("name", ["demo", "farm-water/water"])
def test_every_way_of_cutting_it_short(name):
    data = (MINE / f"{name}.net").read_bytes()
    most = 0
    for size in range(len(epanet.document.MAGIC), len(data) - 1, 7):
        drawing = epanet.read(data[:size], tolerant=True)
        assert len(drawing.objects) >= most
        most = len(drawing.objects)
    with pytest.raises(oldcad.FormatError):
        epanet.read(data[:200])
    data = (MINE / f"{name}.inp").read_bytes()
    for size in range(0, len(data), 97):
        if epanet.accepts(data[:size]):
            epanet.read(data[:size], tolerant=True)


@pytest.mark.parametrize("value", [0, 1, 5, 6, 20, 127, 255])
def test_wrong_bytes(value):
    data = (MINE / "demo.net").read_bytes()
    for place in range(len(epanet.document.MAGIC), len(data), 11):
        broken = bytearray(data)
        broken[place] = value
        drawing = epanet.read(bytes(broken), tolerant=True)
        list(drawing.walk())


def test_the_readme_counts():
    """Every drawing in the table is one that was read here."""
    table = re.findall(r"^\| `([^`]+)` \|", (FINE / "README.md").read_text(), re.MULTILINE)
    assert set(table) <= {path.stem for path in NETS}
