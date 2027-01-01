"""Drawings that oldcad makes or changes, which were opened in 3D Studio and saved again there."""

import math
from pathlib import Path

import oldcad
from oldcad.model import drawing as model
from oldcad.model.shapes import Arc, Area, Colour, Fill, Line, Lines, Pen, Place, Text
from oldcad.model.solids import Extrusion, Mesh, Turned

DATA = Path(__file__).parents[1] / "data" / "cpc-cobra-3d-studio"
BLACK, WHITE, RED = (Colour(rgb=rgb) for rgb in ((0, 0, 0), (255, 255, 255), (255, 0, 0)))
INK = Pen(colour=BLACK)
BOX = [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]


def made(*shapes, unit="mm", **more):
    objects = [model.Object(number, "", 1, shapes=[shape]) for number, shape in enumerate(shapes, 1)]
    return model.Drawing("test", objects, unit, layers={1: model.Layer(1, BLACK)}, **more)


def box(wide, deep, high, **more):
    corners = [(0, 0), (wide, 0), (wide, deep), (0, deep)]
    return Mesh([(*corner, z) for z in (0, high) for corner in corners], BOX, INK, **more)


def plate():
    """A flat drawing, with a round hole that gets corners and a slanted line."""
    return made(
        Line([(0, 0), (80, 0), (80, 50), (0, 50)], INK, True),
        Arc((55, 25), 12, 0, math.tau, INK),
        Lines([[(8, 10), (30, 10)], [(8, 20), (30, 40)]], Pen(colour=RED)),
        Text((8, 42), "K7", "Arial", 5, 4, pen=INK),
    )


def solids():
    """A box, a six-sided post and a cone, with y up."""
    return made(
        box(6, 4, 2),
        Extrusion(
            Line([(8 + math.cos(k * math.pi / 3), 2 + math.sin(k * math.pi / 3)) for k in range(6)], INK, True),
            (0, 0, 3),
            INK,
        ),
        Turned(Line([(12, 2, 0), (13.5, 2, 0), (12, 2, 4)], INK), (12, 2, 0), (0, 0, 1), step=math.pi / 4, pen=INK),
        up="y",
    )


def changed_house():
    """The house is higher up, and has a path to its door."""
    drawing = oldcad.read(DATA / "fine" / "everything-house.OBJ")
    drawing.objects[0].place = Place((0, 0, 1.25))
    drawing.objects.append(model.Object(9, "", 1, 1, shapes=[Line([(4, 2, 0), (7.5, 2, 0), (7.5, 3, 0)], INK)]))
    return drawing


def holes():
    """A washer with a hole, and a five-sided area."""
    return made(
        Area([Arc((0, 0), 10, 0, math.tau, None), Arc((0, 0), 4, 0, math.tau, None)], Fill(RED), INK),
        Area([[(15, -8), (25, -8), (28, 2), (20, 8), (12, 2)]], Fill(RED), INK),
    )


def full():
    """As many lines as there's room for."""
    return made(Lines([[(x, 0), (x, 5 + x % 7)] for x in range(42)] + [[(x, 0), (x + 1, 0)] for x in range(41)], INK))


SAVED = {"PLATE": plate, "SOLIDS": solids, "HOUSE2": changed_house, "HOLES": holes, "FULL": full}
