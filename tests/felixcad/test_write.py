"""FelixCAD files that we make or change."""

import math
from dataclasses import replace
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import felixcad
from oldcad.formats.felixcad import document as raw
from oldcad.formats.felixcad import tables
from oldcad.formats.felixcad.document import Document
from oldcad.formats.felixcad.write import faces
from oldcad.model.drawing import Drawing, Group, Layer, Object
from oldcad.model.shapes import (
    BY_SYMBOL,
    Arc,
    Area,
    Colour,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Marker,
    Outline,
    Pen,
    Place,
    Reference,
    Text,
)
from oldcad.model.solids import Extrusion, Mesh, Turned
from oldcad.shared.dimensions import measure_of
from tests.dimension_sheet import sheet

DATA = Path(__file__).parents[1] / "data"
FELIX = DATA / "felixcad-31b"
PEN = Pen()


def coloured(number, **fields):
    return Pen(colour=Colour(number), **fields)


def mixed():
    """One of nearly everything that's flat."""
    texts = [
        Text((5, 1 + place), f"{align} 45° ±1 Ø2 50%", "SIMPLEX", 0.4, 0.264, align=align)
        for place, align in enumerate(("left", "centre", "right"))
    ]
    texts += [
        Text((9, 1), "Leaning", "COMPLEX", 0.5, 0.33, math.radians(30), math.radians(15)),
        Text((9, 4), "Upside", "TXT", 0.5, 0.33, mirrored=True),
        Text((9, 5), "Long one", "ISO", 0.3, 0.2, length=4),
    ]
    styles = (), (0.5, 0.25), (0.1, 0.1, 0.4, 0.1), (0, 0.2)
    lines = [Line([(0, 1 + n * 0.4), (4, 1.2 + n * 0.4)], Pen(dashes=dashes)) for n, dashes in enumerate(styles)]
    bend = [Line([(0, 7), (2, 7)], PEN), Arc((2, 8), 1, -math.pi / 2, math.pi / 2, PEN), Line([(2, 9), (0, 9)], PEN)]
    disc = [Arc((11, 8), 1, 0, math.tau, PEN), [(10.6, 7.6), (11.4, 7.7), (11.3, 8.4)]]
    rest = [
        Line([(0, 4), (2, 4), (2, 5), (1, 6)], coloured(1, width=0.2)),
        Outline(bend, Pen(width=0.1), True),
        Arc((5, 6), 1, 0.3, 4, coloured(3, width=0.15, dashes=(0.4, 0.2))),
        Arc((5, 6), 0.5, 5.5, 7, coloured(4)),
        Arc((7.5, 6), 0.5, 0, math.tau, PEN),
        Area([[(7, 7), (9, 7), (9, 9), (8, 7.5), (7, 9)]], Fill(Colour(2)), PEN),
        Area(disc, Fill(Colour(6))),
        Ellipse((4, 8.3), (1, 0.4), 0.4, 0, math.tau, coloured(5)),
        Marker("point", [(4, 8.3)]),
        Reference("my part", Place.at((12, 1), (1, 2), 0.3), 100, Colour(1)),
        Reference("my part", Place.at((12, 3), (1, 1), 0.3, True), 100, Colour(3)),
        Reference("outer", Place.at((12, 5)), 110),
    ]
    layers = {id(line): 2 for line in lines} | {id(rest[6]): 3}
    shapes = [*texts, *lines, *rest]
    inner = [
        Object(101, "line", shapes=[Line([(0, 0), (1, 0), (1, 0.5)], Pen(colour=BY_SYMBOL), True)]),
        Object(102, "line", 3, shapes=[Line([(0, 0), (0.5, 0.5)], PEN)]),
    ]
    copy = Reference("my part", Place.at((0, 0), (1, 1), 0.5), 100, Colour(5))
    return Drawing(
        "",
        [Object(number, "thing", layers.get(id(shape), 1), shapes=[shape]) for number, shape in enumerate(shapes, 1)],
        "in",
        layers={
            1: Layer(1, Colour(0, (0, 0, 0)), "Walls and doors"),
            2: Layer(2, Colour(0, (0, 0, 255)), "Two"),
            3: Layer(3, Colour(0, (0, 128, 0)), "Green"),
        },
        symbols=[
            Object(110, "symbol", name="outer", children=[Object(111, "copy", shapes=[copy])]),
            Object(100, "symbol", name="my part", children=inner),
        ],
        groups=[Group("PAIR", [1, 2])],
        palette=tables.COLOURS,
    )


def deep():
    """Things with some depth."""
    shapes = [
        Extrusion(Line([(0, 0), (4, 0), (4, 3), (0, 3)], PEN, True), (0, 0, 2)),
        Extrusion(Arc((2, 1.5), 1, 0, math.tau, coloured(1)), (0, 0, 3)),
        Turned(Line([(6, 0), (7, 0), (7, 2), (6, 1)], coloured(3), True), (5, 0), (0, 1)),
        Line([(0, 0, 0), (4, 3, 2), (0, 3, 4)], coloured(4)),
        Arc((0, 0), 1, 0, 5, PEN),
    ]
    items = [Object(number, "thing", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    items[-1].place = Place((8, 8, 1), (1, 0, 0), (0, 0, 1), (0, -1, 0))
    return Drawing("", items, "mm", layers={1: Layer(1, Colour(7), "A")}, palette=tables.COLOURS)


def made(*shapes, **fields):
    items = [Object(number, "thing", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    data, notes = felixcad.write(Drawing("", items, layers={1: Layer(1, Colour(7), "A")}, **fields))
    return oldcad.read(data), [str(note) for note in notes]


def test_every_font_gets_one_style():
    """A second one once took all the memory there was."""
    fonts = ["TXT", "SIMPLEX", "COMPLEX", "ISO", "SIMPLEX", "Unheard Of"]
    drawing, _ = made(*(Text((0, n), "Test", font, 1, 0.66) for n, font in enumerate(fonts)))
    assert [item.shapes[0].font for item in drawing.objects] == [*fonts[:5], "TXT"]
    assert [style.name for style in drawing.source.styles] == ["STANDARD", "SIMPLEX", "COMPLEX", "ISO"]


def test_a_tangle_does_not_take_all_the_memory(monkeypatch):
    monkeypatch.setitem(faces.__globals__, "MOST_FACES", 1000)
    comb = [(n % 2 * 100 + n / 1000, n * 37 % 211) for n in range(210)]
    with pytest.raises(oldcad.FormatError, match="tangled"):
        faces([comb])


def _values(document):
    """Everything in a file, apart from places in the program's memory and what's only there to say what follows."""
    left_out = {"address", "address 2", "handle", "mask", "flags"}
    usual = {"x scale": 1, "y scale": 1, "z scale": 1, "z scale 2": 1, "angle": 0}
    for part in (document, *sorted(document.parts, key=lambda part: part.name)):
        for entity in part.entities:
            for item in (entity, *entity.items):
                values = usual | item.values if entity.kind == 23 else item.values
                yield item.kind, {name: value for name, value in values.items() if name not in left_out}


@pytest.mark.parametrize(("name", "drawing"), [("mixed", mixed()), ("deep", deep())])
def test_felixcad_opened_it_and_saved_the_same(name, drawing):
    ours = Document.parse(felixcad.write(drawing)[0])
    theirs = Document.parse((FELIX / "written" / f"{name}.flx").read_bytes())
    for (kind, mine), (its, saved) in zip(_values(ours), _values(theirs), strict=True):
        assert (kind, mine.keys()) == (its, saved.keys())
        for value in mine:
            assert mine[value] == pytest.approx(saved[value], abs=1e-9), (kind, value)
    for table in ("layers", "line_types"):
        names = [[(one.name, one.index) for one in getattr(document, table)] for document in (ours, theirs)]
        assert names[0] == names[1]


def test_what_is_lost_is_said():
    _, notes = felixcad.write(deep())
    found = [str(note) for note in notes]
    assert found.pop(0).startswith("Something has another colour, because the paper does")
    assert found == [
        "A solid became a mesh (3 times)",
        "The file doesn't say what unit its numbers are in",
    ]


def test_changes_to_a_file_leave_the_rest_alone():
    drawing = oldcad.read(FELIX / "fine" / "layers-three.flx")
    first, _, last = drawing.objects
    items = [
        replace(first, shapes=[Line([(1, 1), (9, 8)], Pen(dashes=(0.5, 0.25)))]),
        last,
        Object(901, "text", 1, shapes=[Text((2, 6), "Added", "SIMPLEX", 0.5, 0.33)]),
        Object(902, "line", 4, shapes=[Line([(3, 6), (5, 7)], PEN)]),
    ]
    layers = drawing.layers | {4: Layer(4, Colour(5), "NEW")}
    layers[2] = replace(layers[2], name="RENAMED", visible=False)
    changed = replace(drawing, objects=items, layers=layers, groups=[Group("G", [901, 902])])
    data, notes = felixcad.write(changed)
    again = oldcad.read(data)
    assert notes == []
    assert again.objects[1].source == last.source
    assert again.objects[0].source["handle"] == first.source["handle"]
    assert again.objects[0].shapes == items[0].shapes
    assert [(layer.name, layer.visible) for layer in again.layers.values()][1:] == [
        ("RENAMED", False),
        (drawing.layers[3].name, True),
        ("NEW", True),
    ]
    assert again.groups == [Group("G", [again.objects[2].id, again.objects[3].id])]
    assert again.source.thumbnail == drawing.source.thumbnail


def test_a_new_line_on_a_layout_stays_there():
    drawing = oldcad.read(FELIX / "fine" / "viewport.flx")
    line = Object(900, "line", 1, 2, shapes=[Line([(1, 1), (2, 2)], PEN)])
    again = oldcad.read(felixcad.write(replace(drawing, objects=[*drawing.objects, line]))[0])
    assert (again.objects[-1].view, again.objects[-1].shapes) == (2, line.shapes)
    # The layout comes after everything else now.
    handles = [sorted(item.source["handle"] for item in one) for one in (again.objects[:-1], drawing.objects)]
    assert handles[0] == handles[1]


def test_faces_cover_an_area_once():
    hole = [(1, 1), (2, 1), (1.5, 2)]
    pieces = faces([[(0, 0), (4, 0), (4, 3), (2, 2.5), (0, 3)], hole])

    def size(points):
        return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(points, [*points[1:], points[0]], strict=True)) / 2

    assert sum(map(size, pieces)) == pytest.approx(11 - 0.5)
    assert faces([[(0, 0), (1, 0), (0, 1)]]) == [((0, 0), (1, 0), (0, 1), (0, 1))]


@pytest.mark.parametrize("path", ["xcad/windpump.xdr", "draftchoice/shed.dch", "minicad-mac-1/extrude-deep.mcd"])
def test_drawings_from_other_programs(path):
    drawing = oldcad.read(DATA / path)
    again = oldcad.read(felixcad.write(drawing)[0])
    assert len(list(again.walk())) >= 1
    assert not again.problem


def test_a_solid_without_lines_still_shows():
    box = Mesh([(0, 0, 0), (9, 0, 0), (9, 9, 0), (0, 0, 9)], [[0, 1, 2], [0, 1, 3], [1, 2, 3], [0, 2, 3]], None, Fill())
    data, _ = felixcad.write(Drawing("New", [Object(1, "solid", shapes=[box])], "mm"))
    (found,) = felixcad.read(data).objects
    assert len(found.shapes[0].edges) == 6


@pytest.mark.parametrize("drawn", [True, False])
def test_every_kind_of_dimension(drawn):
    data, notes = oldcad.FORMATS["felixcad"].write(sheet(drawn=drawn))
    made = [entity for entity in oldcad.FORMATS["felixcad"].read(data).source.entities if entity.kind == raw.DIMENSION]
    assert [(one["type"], one.get("text", "")) for one in made] == [
        (0, ""), (0, ""), (1, ""), (0, ""), (4, ""), (3, ""), (5, ""), (0, "about 100"), (0, "see note")
    ]  # fmt: skip
    assert [one["part"] for one in made] == [f"*D{number}" for number in range(9)]
    assert "A dimension became lines and text" not in [note.text for note in notes]


def test_the_picture_of_a_dimension_is_in_its_part():
    data, _ = oldcad.FORMATS["felixcad"].write(sheet("level"))
    (part,) = oldcad.FORMATS["felixcad"].read(data).source.parts
    assert part.name == "*D0"
    assert [entity["text"] for entity in part.entities if entity.kind == raw.TEXT] == ["100"]


def test_a_dimension_goes_into_an_old_file():
    drawing = oldcad.read(DATA / "felixcad" / "fine" / "dim-hor.flx")
    (new,) = (item for item in sheet("upright").objects if isinstance(item.shapes[0], Dimension))
    new.id = max(item.id for item in drawing.everything()) + 1
    new.layer = next(iter(drawing.layers))
    drawing.objects.append(new)
    data, _ = oldcad.FORMATS["felixcad"].write(drawing)
    source = oldcad.FORMATS["felixcad"].read(data).source
    assert [one["part"] for one in source.entities if one.kind == raw.DIMENSION] == ["*D0", "*D1"]
    assert source.parts[0].entities == drawing.source.parts[0].entities


def test_a_dimension_on_a_sheet_with_a_scale_has_its_real_length():
    drawing = oldcad.read(DATA / "risccad-8" / "fine" / "dim-scale-1-50,020")
    again = oldcad.FORMATS["felixcad"].read(oldcad.FORMATS["felixcad"].write(drawing)[0])
    (shape,) = (shape for item in again.objects for shape in item.shapes if isinstance(shape, Dimension))
    assert measure_of(shape).value == pytest.approx(3000)
