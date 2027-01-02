"""A dimension that somebody changes gets a new picture when the drawing is saved or shown."""

from dataclasses import replace

import pytest

import oldcad
from oldcad.model.drawing import Drawing
from oldcad.model.shapes import Area, Dimension, DimensionStyle, Line, Numbers, Place, Text
from oldcad.shared import curves, dimensions, styles
from oldcad.shared.dimensions import measure_of
from oldcad.shared.redrawn import up_to_date
from tests.dimension_sheet import SHEET, sheet

near = pytest.approx
HAVE_OWN = "justcad", "allycad", "deltacad", "felixcad", "draftchoice", "risccad", "dxf"


def read(name, *names, **more):
    return oldcad.read(oldcad.dumps(sheet(*names, **more), name), format=name)


def only(drawing):
    (item,) = (item for item in drawing.objects if any(isinstance(shape, Dimension) for shape in item.shapes))
    return item, item.shapes[0]


def text_of(drawing):
    item, _ = only(drawing)
    return dimensions.Pictures(drawing).drawn(item, None, None, None)[-1]


def new(text="", style=None, kind="level", unit="mm"):
    drawing = Drawing(unit=unit)
    shape = replace(SHEET[kind][1], text=text, style=style or DimensionStyle(on_paper=False))
    drawing.add(shape)
    return drawing


@pytest.mark.parametrize("name", HAVE_OWN)
def test_nothing_is_done_to_what_was_read(name):
    drawing = read(name)
    assert up_to_date(drawing) is drawing


@pytest.mark.parametrize("name", [name for name in HAVE_OWN if name != "allycad"])  # which has one size for a file
def test_it_has_another_height_in_every_format(name):
    drawing = read(name, "level")
    _, shape = only(drawing)
    before, arrow = shape.style.height, shape.style.arrow_size
    arrow *= 2 if name == "draftchoice" else 1  # as that has one size for both
    shape.style = replace(shape.style, height=2 * before, arrow_size=arrow)
    _, after = only(oldcad.read(oldcad.dumps(drawing, name), format=name))
    assert after.style.height == near(2 * before, rel=0.05)
    assert after.style.arrow_size == near(arrow, rel=0.05)


def test_the_drawing_itself_stays_as_it_was():
    drawing = read("justcad", "level")
    item, shape = only(drawing)
    shape.style = replace(shape.style, height=1)
    before = item.drawn
    changed = up_to_date(drawing)
    assert item.drawn is before and only(changed)[0].drawn is not before
    assert up_to_date(changed) is changed


@pytest.mark.parametrize("place", [Place.at((5, 5), (3, 3), 0.5), Place.at((0, 0), (1, 1), 1, mirrored=True)])
def test_one_that_moves_with_its_picture_stays(place):
    drawing = read("justcad", "level")
    item, shape = only(drawing)
    item.shapes = [curves.moved(shape, place, 1e-6)]
    item.drawn = [curves.moved(part, place, 1e-6) for part in item.drawn]
    assert up_to_date(drawing) is drawing


def test_one_that_moves_without_its_picture_is_drawn_again():
    drawing = read("justcad", "level")
    item, shape = only(drawing)
    item.shapes = [curves.moved(shape, Place.at((50, 0)), 1e-6)]
    assert text_of(up_to_date(drawing)).position[0] == near(text_of(drawing).position[0] + 50, abs=0.5)


def test_another_length_has_another_number():
    drawing = read("justcad", "level")
    _, shape = only(drawing)
    shape.points["second"] = (shape.points["second"][0] + 1, *shape.points["second"][1:])  # an inch
    changed = up_to_date(drawing)
    assert float(text_of(changed).text) == near(float(text_of(drawing).text) + 25, abs=1)
    _, after = only(oldcad.read(oldcad.dumps(drawing, "justcad"), format="justcad"))
    assert measure_of(after).value == near(measure_of(shape).value, rel=1e-4)


def test_other_words_are_drawn():
    drawing = read("justcad", "level")
    only(drawing)[1].text = "about <>"
    number = text_of(drawing).text
    assert text_of(up_to_date(drawing)).text == f"about {number}"


@pytest.mark.parametrize(
    ("numbers", "unit", "text"),
    [
        (Numbers(), "mm", "100"),
        (Numbers(decimals=2), "mm", "100"),
        (Numbers(decimals=2, zeros=True, point=","), "mm", "100,00"),
        (Numbers(unit="in", decimals=3), "mm", "3.937"),
        (Numbers(unit="in", fraction=16), "mm", "3 15/16"),
        (Numbers(unit="ft in", fraction=2), "in", "8'-4\""),
        (Numbers(before="~", after=" mm"), "mm", "~100 mm"),
        (Numbers(times=0.5), "mm", "50"),
    ],
)
def test_numbers_are_written_as_the_style_says(numbers, unit, text):
    drawing = up_to_date(new(style=DimensionStyle(on_paper=False, numbers=numbers), unit=unit))
    assert text_of(drawing).text == text
    if numbers.unit == "ft in":
        assert replace(styles.numbers_of(text), fraction=2) == replace(numbers, decimals=0)


def test_a_radius_and_an_angle_have_their_signs():
    assert text_of(up_to_date(new(kind="radius"))).text == "R50"
    assert text_of(up_to_date(new(kind="angle"))).text.endswith("°")


@pytest.mark.parametrize("kind", ["level", "upright", "aligned", "turned", "radius", "diameter", "angle"])
@pytest.mark.parametrize(
    "style",
    [
        DimensionStyle(on_paper=False),
        DimensionStyle(on_paper=False, text="in line", arrows=("slash", "slash")),
        DimensionStyle(on_paper=False, text="below", arrows=("open", "open"), past=3, offset=2),
        DimensionStyle(on_paper=False, level=True, arrows=("dot", "circle"), height=4),
        DimensionStyle(on_paper=False, outside=True, gap=2, arrow_width=0.5),
    ],
)
def test_the_picture_looks_like_the_style(kind, style):
    """What's measured of the picture is what it was drawn from."""
    item, _ = only(up_to_date(new(kind=kind, style=style)))
    found = styles.style_of(dimensions.look_of(item, 1), 1)
    names = ["height"] if style.text == "in line" else ["height", "gap"]
    names += [] if style.arrows[0] == "slash" and kind in ("radius", "diameter", "angle") else ["arrow_size"]
    names += ["offset", "past"] if kind in ("level", "upright", "turned") else []
    for name in names:
        assert getattr(found, name) == near(getattr(style, name), rel=0.02, abs=1e-6), name
    assert found.text == style.text
    if kind != "radius":
        assert found.arrows == style.arrows


def test_a_style_on_paper_goes_by_the_scale():
    drawing = new(style=DimensionStyle(height=5))
    drawing.objects[0].scale = 10
    assert text_of(up_to_date(drawing)).height == near(50)


def test_tolerances_are_two_small_texts():
    drawing = new(style=DimensionStyle(on_paper=False, numbers=Numbers(more=0.1, less=0.05)))
    item, _ = only(up_to_date(drawing))
    assert [part.text for part in item.drawn if isinstance(part, Text)] == ["100", "+0.1", "-0.05"]
    assert styles.limits_of(item, dimensions.look_of(item, 1))[0] == ("+0.1", "-0.05")


def test_a_leader_keeps_its_text():
    drawing = Drawing(unit="mm")
    drawing.add(
        Dimension("leader", {"tip": (0, 0), "text": (30, 20)}, text="weld", style=DimensionStyle(on_paper=False))
    )
    drawn = only(up_to_date(drawing))[0].drawn
    assert [type(part) for part in drawn] == [Line, Area, Text] and drawn[-1].text == "weld"


def test_a_picture_shows_it():
    drawing = read("justcad", "level")
    before = oldcad.dumps(drawing, "svg")
    _, shape = only(drawing)
    shape.style = replace(shape.style, arrows=("slash", "slash"))
    assert oldcad.dumps(drawing, "svg") != before


def test_a_dxf_style_that_changed_is_another_in_the_file():
    drawing = read("dxf", "level", "upright")
    shape = next(shape for item in drawing.everything() for shape in item.shapes if isinstance(shape, Dimension))
    shape.style = replace(shape.style, height=9, text="in line")
    after = oldcad.read(oldcad.dumps(drawing, "dxf"), format="dxf")
    found = [shape.style for item in after.everything() for shape in item.shapes if isinstance(shape, Dimension)]
    assert [(style.height, style.text) for style in found] == [(near(9), "in line"), (near(6), "above")]
    assert len({style.name for style in found}) == 2
