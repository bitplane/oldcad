"""Drawings that oldcad makes or changes, which were opened in Master CAD and saved again there."""

import math
from pathlib import Path

import oldcad
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Bezier, Colour, Ellipse, Fill, Line, Lines, Pen, Place, Text
from oldcad.model.solids import Extrusion, Mesh, Turned

DATA = Path(__file__).parents[1] / "data" / "master-cad"
BLACK, WHITE, RED, GREY = (Colour(rgb=rgb) for rgb in ((0, 0, 0), (255, 255, 255), (255, 0, 0), (128, 128, 128)))
INK = Pen(colour=BLACK)
BOX = [[0, 1, 2, 3], [7, 6, 5, 4], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]]


def made(*shapes, unit="m", **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, unit, layers={1: model.Layer(1, BLACK)}, **more)


def box(x, y, wide, deep, low, high, fill):
    corners = [(x, y), (x + wide, y), (x + wide, y + deep), (x, y + deep)]
    return Mesh([(*corner, z) for z in (low, high) for corner in corners], BOX, INK, fill)


def one_of_each():
    square = [(-4, -7), (0, -7), (0, -3), (-4, -3)]
    return made(
        Line([(-15, 9), (-10, 9), (-10, 6)], INK),
        Line([(-15, 8), (-12, 8), (-12, 6)], INK, True),
        Lines([[(-15, 5), (-10, 5)], [(-15, 4), (-10, 4)]], Pen(colour=RED)),
        Line([(-15, 3), (-10, 3)], Pen(dots=(4, 4), colour=BLACK)),
        Line([(-15, 2), (-10, 2)], Pen(width=0.3, colour=BLACK)),
        Arc((-6, 7), 2, 0, math.tau, INK),
        Arc((-1, 6), 2, 0, math.pi / 2, INK),
        Ellipse((4, 7), (3, 1.5), 0.3, 0, math.tau, INK),
        Bezier([(8, 5), (10, 10), (12, 2), (15, 8)], INK),
        Area([square, [(-3, -6), (-1, -6), (-2, -4)]], Fill(GREY), INK),
        Text((-15, -2), "Text 123 é", "Arial", 1, 0.8, pen=INK),
        Text((-15, -7), "turned", "Arial", 1, 0.8, math.radians(30), pen=INK),
        box(3, -2, 3, 2, 0, 2, Fill(GREY)),
        box(7, -2, 3, 2, 1, 3, Fill(BLACK)),
        box(11, -2, 3, 2, 0, 4, Fill(WHITE)),
        Extrusion(Line([(3, -5), (6, -5), (6, -3)], INK), (0, 0, 2.5), INK, Fill(RED)),
        Extrusion(Arc((9, -5), 1.2, 0, math.tau, INK), (0, 0, 3), INK),
        Turned(Line([(13, -5, 0), (14.5, -5, 0), (13, -5, 4)], INK), (13, -5, 0), (0, 0, 1), step=math.pi / 8, pen=INK),
    )


def changed_ferry():
    """A step has gone, a figure has moved, the roof is higher and there's a new bench."""
    drawing = oldcad.read(DATA / "FERRY.OBJ")
    solids = [item for item in drawing.objects if item.word == "solid"]
    roof = max(
        solids, key=lambda item: max(point[2] for mesh in item.shapes for point in getattr(mesh, "points", [(0, 0, 0)]))
    )
    roof.place = Place((0, 0, 2))
    drawing.objects[-1].place = Place((3, 0, 0))
    del drawing.objects[1]
    drawing.objects.append(model.Object(500, "", 1, 1, shapes=[box(-2, 1, 4, 0.5, 0.9, 1.4, Fill(GREY))]))
    return drawing


def small():
    """A plate of 100 millimetres, which the program can only have when it's bigger."""
    plate = Line([(0, 0), (100, 0), (100, 60), (0, 60)], INK, True)
    return made(plate, *(Arc((x, y), 5, 0, math.tau, INK) for x in (15, 85) for y in (15, 45)), unit="mm")


def far_away():
    """A field on a map, 500 kilometres from 0."""
    return made(Line([(500000, 200000), (500090, 200010), (500080, 200070), (500005, 200060)], INK, True))


def changed_print():
    drawing = oldcad.read(DATA / "TOOLS.PRF")
    del drawing.objects[:10]
    frame = Line([(1, 1), (25, 1), (25, 19), (1, 19)], INK, True)
    drawing.objects += [
        model.Object(900, "", 1, shapes=[frame]),
        model.Object(901, "", 1, shapes=[Text((2, 2), "Printed", "Arial", 1, 0.8, pen=INK)]),
        model.Object(902, "", 1, shapes=[Line([(20, 10), (40, 10)], INK)]),
    ]
    return drawing


SAVED = {"ALL": one_of_each, "FERRY2": changed_ferry, "SMALL": small, "FAR": far_away}
