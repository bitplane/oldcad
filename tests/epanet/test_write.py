"""Maps that oldcad made or changed, saved for EPANET 2."""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import epanet
from oldcad.formats.epanet.document import Document
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Colour, Fill, Line, Marker, Pen, Place, Text
from oldcad.shared import curves, raster
from oldcad.shared.extent import points_of

DATA = Path(__file__).parents[1] / "data"
MINE = DATA / "epanet-2"
FILES = sorted(path for path in MINE.rglob("*") if path.suffix in oldcad.FORMATS["epanet"].extensions)
BLACK, WHITE, RED = (Colour(rgb=rgb) for rgb in ((0, 0, 0), (255, 255, 255), (255, 0, 0)))
INK = Pen(colour=BLACK)
near = pytest.approx


def made(*shapes, unit="m", **more):
    return model.Drawing(
        "test", [model.Object(n, "", shapes=[shape]) for n, shape in enumerate(shapes, 1)], unit, **more
    )


def written(drawing, version=None):
    data, notes = epanet.write(drawing, version)
    again = epanet.read(data)
    assert not again.problem
    return again, [note.text for note in notes]


def kinds(drawing):
    found = {}
    for item in drawing.objects:
        found[item.word] = found.get(item.word, 0) + 1
    return found


def named(drawing, kind, name):
    (found,) = (item for item in drawing.objects if (item.word, item.name) == (kind, name))
    return found


def moved(item, x, y):
    item.shapes = [curves.moved(shape, Place.at((x, y)), 1) for shape in item.shapes]


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.name)
def test_unchanged(path):
    data = path.read_bytes()
    assert epanet.write(epanet.read(data)) == (data, [])


@pytest.mark.parametrize("ending", [".net", ".inp"])
def test_as_the_other_kind(ending, tmp_path):
    """The name of the file says which kind it is, and the other kind has the same network."""
    drawing = oldcad.read(MINE / "demo.net")
    oldcad.write(drawing, tmp_path / f"one{ending}")
    again = oldcad.read(tmp_path / f"one{ending}")
    assert again.source.kind == ending[1:]
    assert kinds(again) == kinds(drawing)
    for one, other in zip(drawing.objects, again.objects, strict=True):
        assert one.name == other.name
        for shape, same in zip(one.shapes, other.shapes, strict=True):
            assert type(shape) is type(same)


def test_lines_and_texts():
    line, slope = Line([(0, 0), (40, 0)], INK), Line([(40, 0), (50, 10), (40, 30)], INK)
    words = Text((3, 28), "Barn", "Arial", 2, 1.5, pen=INK)
    drawing, notes = written(made(line, slope, words))
    assert kinds(drawing) == {"pipe": 2, "junction": 3, "label": 1}
    assert [item.shapes[0].points for item in drawing.objects[:2]] == [line.points, slope.points]
    (label,) = drawing.objects[-1].shapes
    assert label.text == "Barn"
    assert label.position == near(words.position, abs=0.05)
    assert label.height == near(2, rel=0.1)
    assert notes == ["Each end of a line has a junction now, as pipes only go between those"]
    assert drawing.unit == "m"
    length = drawing.objects[1].attributes["length"]
    assert (length.value, length.unit) == (near(36.5, abs=0.01), "m")


@pytest.mark.parametrize("version", ["net", "inp"])
@pytest.mark.parametrize("unit", ["mm", "in", ""])
def test_sizes_are_real(unit, version):
    drawing, _ = written(made(Line([(0, 0), (1234.5, 0)], INK), Line([(0, 0), (0, 0.25)], INK), unit=unit), version)
    (_, size), *_ = [item.shapes[0].points for item in drawing.objects if item.word == "pipe"]
    assert size[0] * model.UNITS.get(drawing.unit, 1) == near(1234.5 * model.UNITS.get(unit, 1), rel=1e-4)
    assert drawing.unit == {"mm": "m", "in": "ft", "": ""}[unit]


def test_lines_that_meet_share_a_junction():
    """Also where one ends at a bend of another, or a hair away from it."""
    bent = Line([(0, 0), (10, 0), (10, 10)], INK)
    drawing, _ = written(made(bent, Line([(10 + 1e-9, 0), (20, 0)], INK)))
    assert kinds(drawing) == {"pipe": 3, "junction": 4}


def test_a_closed_line_is_two_pipes():
    drawing, _ = written(made(Line([(0, 0), (10, 0), (10, 10), (0, 10)], INK, True)))
    assert kinds(drawing) == {"pipe": 2, "junction": 2}
    for item in drawing.objects[:2]:
        assert item.source.start != item.source.end
    lengths = [item.attributes["length"].value for item in drawing.objects[:2]]
    assert sum(lengths) == 40


def test_points_and_nothing():
    drawing, _ = written(made(Marker("point", [(5, 5)]), Line([(1, 1), (1, 1)], INK)))
    assert kinds(drawing) == {"junction": 2}
    drawing, _ = written(made())
    assert not drawing.objects


def test_what_is_lost_is_noted():
    area = Area([[(0, 0), (10, 0), (10, 10)]], Fill(RED))
    _, notes = written(made(area, Line([(0, 0), (30, 0)], Pen(colour=RED)), Arc((5, 5), 3, 0, math.tau, INK)))
    for words in ("filled area", "colour", "curve"):
        assert any(words in note for note in notes), words
    large = Text((0, 0), 'A "big" word', "Times New Roman", 50, 40, pen=INK)
    drawing, notes = written(made(large, Line([(0, 0), (300, 0)], INK)), "inp")
    assert drawing.objects[-1].shapes[0].text == "A 'big' word"
    assert sum("An .inp" in note for note in notes) == 2


def test_white_on_black():
    drawing = made(Line([(0, 0), (10, 0)], Pen(colour=WHITE)), Line([(0, 5), (10, 5)], INK), paper=(0, 0, 0))
    found, notes = written(drawing)
    assert kinds(found) == {"pipe": 1, "junction": 2}
    assert any("colour of the paper" in note for note in notes)
    picture, _ = raster.draw(found)
    assert picture.convert("L").getextrema() == (0, 255)


@pytest.mark.parametrize("name", ["winrail/shapes.ral", "draftchoice/shapes.dch", "easymodel/house.emd"])
def test_drawings_from_other_programs(name):
    folder, file = name.split("/")
    path = next(iter((DATA / folder).rglob(file)), None) or next(
        path for path in sorted((DATA / folder).rglob("*")) if path.suffix == Path(file).suffix
    )
    found, notes = written(oldcad.read(path))
    assert notes
    picture, _ = raster.draw(found, (200, 200))
    assert picture.convert("L").getextrema()[0] < 128


# Changes to a map.


def test_moving_a_node_takes_its_pipes_along():
    drawing = oldcad.read(MINE / "demo.net")
    moved(named(drawing, "junction", "5"), 100, -1500)
    again, notes = written(drawing)
    assert not notes
    assert kinds(again) == kinds(drawing)
    node = named(again, "junction", "5").source
    assert (node.x, node.y) == near((7381.93, 2985.98), abs=0.01)
    assert named(again, "pipe", "4").shapes[0].points[-1] == (node.x, node.y)
    assert named(again, "valve", "7").source.values == named(drawing, "valve", "7").source.values


def test_other_values():
    drawing = oldcad.read(MINE / "demo.net")
    pipe, node = named(drawing, "pipe", "3"), named(drawing, "junction", "2")
    pipe.attributes["length"] = model.Attribute(2336.45)
    pipe.attributes["description"] = model.Attribute("High Street")
    node.attributes["demand"] = model.Attribute(55)
    drawing.objects.remove(named(drawing, "pipe", "4"))
    again, notes = written(drawing)
    assert not notes
    pipe, node = named(again, "pipe", "3"), named(again, "junction", "2")
    assert pipe.attributes["length"].value == 2336.45
    assert pipe.attributes["description"].value == "High Street"
    assert node.attributes["demand"].value == 55
    assert kinds(again)["pipe"] == 4


def test_a_pipe_goes_with_its_node():
    drawing = oldcad.read(MINE / "demo.net")
    drawing.objects.remove(named(drawing, "junction", "4"))
    again, notes = written(drawing)
    assert notes == ["A pipe went with the node at its end"]
    assert kinds(again)["pipe"] == 3


def test_new_bends_and_new_lines():
    """New things are joined to the old ones, and have names of their own."""
    drawing = oldcad.read(MINE / "demo.net")
    pipe = named(drawing, "pipe", "3")
    pipe.shapes[0].points.insert(1, (4200, 5700))
    node = named(drawing, "junction", "1").source
    drawing.objects.append(model.Object(50, "", shapes=[Line([(node.x, node.y), (2000, 3000)], INK)]))
    again, _ = written(drawing)
    assert named(again, "pipe", "3").shapes[0].points[1] == (4200, 5700)
    assert named(again, "pipe", "3").source.start == "2"
    (new,) = (item for item in again.objects if item.word == "pipe" and item.source.start == "1" and item.name != "1")
    assert (new.name, new.source.end) == ("8", "8")


def test_black_maps_stay_black():
    data = bytearray((MINE / "fine" / "pipe.net").read_bytes())
    network = Document.parse(bytes(data)).network
    place = len(data) - len(network.display)
    data[place + 25] = 0
    drawing = epanet.read(bytes(data))
    assert drawing.paper == (0, 0, 0)
    drawing.objects.append(model.Object(50, "", shapes=[Line([(0, 0), (500, 0)], Pen(colour=WHITE))]))
    again, _ = written(drawing)
    assert again.paper == (0, 0, 0)
    assert kinds(again) == {"pipe": 2, "junction": 4}


def test_a_changed_map_of_places():
    drawing = oldcad.read(MINE / "demo.map")
    moved(drawing.objects[0], 10, 0)
    again, _ = written(drawing)
    assert again.source.kind == "map"
    assert again.objects[0].source.x == near(2619.03)
    again, notes = written(drawing, "inp")
    assert kinds(again) == {"junction": 7, "label": 1}
    assert notes == ["A node from a .map is a junction now"]


def test_what_is_left_of_a_damaged_file():
    data = (MINE / "demo.net").read_bytes()
    for size in range(200, len(data), 150):
        for version in ("net", "inp", "map"):
            found = epanet.read(data[:size], tolerant=True)
            again = epanet.read(epanet.write(found, version)[0]) if len(found.objects) > 12 else None
            assert not again or not again.problem


def test_refuses():
    with pytest.raises(oldcad.FormatError, match="no kind"):
        epanet.write(made(), "dxf")
    drawing = replace(oldcad.read(MINE / "demo.net"), unit="mm")
    again, _ = written(drawing)
    assert set(kinds(again)) == {"pipe", "junction", "label"}


@pytest.mark.parametrize("name", ["barn", "changed"])
def test_the_program_kept_it(name):
    """It opened our `.inp` and saved a `.net`, which has the same things in the same places."""
    ours, theirs = (
        epanet.read((MINE / "written" / file).read_bytes()) for file in (f"{name}.inp", f"{name}-inp-saved.net")
    )
    assert len(ours.objects) == len(theirs.objects)
    for one, other in zip(ours.objects, theirs.objects, strict=True):
        assert (one.word, one.name, one.attributes) == (other.word, other.name, other.attributes)
        for shape, same in zip(one.shapes, other.shapes, strict=True):
            for point, place in zip(points_of(shape), points_of(same), strict=True):
                assert point == near(place, abs=0.02)
    assert ours.unit == theirs.unit


def test_the_backdrop_stays():
    path = MINE / "fine" / "backdrop.net"
    drawing = oldcad.read(path)
    drawing.objects[1].attributes.clear()
    again, _ = written(drawing)
    assert again.source.network.backdrop == drawing.source.network.backdrop
    del drawing.objects[0]
    again, _ = written(drawing)
    assert again.source.network.backdrop == ""
