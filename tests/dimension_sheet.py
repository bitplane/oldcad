"""A drawing with every kind of dimension, to write as any format that has its own."""

import math

from oldcad.model.drawing import Drawing, Layer
from oldcad.model.shapes import Arc, Colour, Dimension, Line, Pen, Place, named
from oldcad.shared import curves, dimensions

BLACK, BLUE = Pen(colour=Colour(rgb=(0, 0, 0))), Pen(colour=Colour(rgb=(0, 0, 255)))
STRAIGHT = "first", "second", "line", "line end"
CORNERS = [(80, 0), (0, 0), (40, 70)]
CIRCLE = Arc((0, 0), 50, 0, math.tau, BLACK)
# Where each goes, the dimension, and what it's of.
SHEET = {
    "level": ((0, 0), Dimension("linear", named(STRAIGHT, [(0, 0), (100, 20), (0, 50), (1, 50)])), None),
    "upright": ((150, 0), Dimension("linear", named(STRAIGHT, [(0, 0), (20, 80), (60, 0), (60, 1)])), None),
    "aligned": ((270, 0), Dimension("aligned", named(STRAIGHT[:3], [(0, 0), (80, 60), (-18, 24)])), None),
    "turned": (
        (0, 120),
        Dimension("turned", named(STRAIGHT, [(0, 0), (80, 30), (0, 70), (math.cos(0.3), 70 + math.sin(0.3))])),
        None,
    ),
    "radius": ((180, 160), Dimension("radius", named(("centre", "edge"), [(0, 0), (30, 40)]), 50), CIRCLE),
    "diameter": ((320, 160), Dimension("diameter", named(("far", "edge"), [(-40, -30), (40, 30)]), 50), CIRCLE),
    "angle": (
        (0, 240),
        Dimension(
            "angle", named(("corner", "first", "second", "line"), [CORNERS[1], CORNERS[0], CORNERS[2], (50, 35)])
        ),
        Line(CORNERS, BLACK),
    ),
    "worded": (
        (150, 240),
        Dimension("linear", named(STRAIGHT, [(0, 0), (100, 0), (0, 50), (1, 50)]), text="about 100"),
        None,
    ),
    "only words": (
        (290, 240),
        Dimension("linear", named(STRAIGHT, [(0, 0), (100, 0), (0, 50), (1, 50)]), text="see note"),
        None,
    ),
}


def sheet(*names, drawn=True, size=6):
    """A drawing in millimetres with some of them, or all. Without `drawn` there's no picture of any."""
    new = Drawing("test", unit="mm", layers={0: Layer(0, BLACK.colour, "Plan")})
    for name in names or SHEET:
        (x, y), shape, of = SHEET[name]
        place = Place.at((x, y, 0), (1, 1), 0)
        new.add(curves.moved(of or Line(shape.places[:2], BLACK), place, 0.01), layer=0)
        shape = curves.moved(shape, place, 0.01)
        shape.pen = BLUE
        measure = dimensions.measure_of(shape)
        picture = dimensions.picture(measure, shape.text, size, BLUE) if drawn else None
        new.add(shape, layer=0, word="dimension", drawn=picture)
    return new


def found(drawing):
    """What each dimension measures, and what it says."""
    shapes = [(item, shape) for item in drawing.everything() for shape in item.shapes if isinstance(shape, Dimension)]
    return [
        (dimensions.written(dimensions.measure_of(shape), 2), dimensions.wording(item.drawn)) for item, shape in shapes
    ]
