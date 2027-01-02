"""Buildings in the programs that are for models, which have to get the solids and not the plan."""

import pytest

import oldcad
from oldcad.model import buildings
from oldcad.model.drawing import Drawing
from oldcad.model.shapes import Colour, Fill, Line, Pen
from oldcad.shared.facing import has_depth, in_space

MODELS = ["anim8or", "cad3d", "cobra", "cycas", "cycasamiga", "designworkshop", "easymodel", "metasequoia"]
RED = Colour(rgb=(200, 0, 0))


def house():
    wall = buildings.Wall((0, 0), (4, 0), 0.5, 3)
    item = buildings.wall(1, wall, Pen(colour=RED), Fill(RED), layer=0)
    item.drawn = [Line([(0, -0.25), (4, -0.25), (4, 0.25), (0, 0.25)], Pen(colour=RED), True)]
    return Drawing("House", [item], "m")


@pytest.mark.parametrize("name", MODELS)
def test_a_wall_stands_up(name):
    format = oldcad.FORMATS[name]
    new = format.read(format.write(house())[0])
    new = in_space(new)  # as some have a plan of it too
    assert any(has_depth(shape) for shape in new.walk())
    points = [point for shape in new.find() for point in getattr(shape, "points", ()) if len(point) == 3]
    sizes = sorted(max(point[axis] for point in points) - min(point[axis] for point in points) for axis in range(3))
    assert sizes[1] / sizes[2] == pytest.approx(3 / 4, rel=0.03) and sizes[0] / sizes[2] == pytest.approx(
        1 / 8, rel=0.1
    )
