"""Turns a Giga-CAD object or macro into a general drawing."""

from oldcad.model import drawing
from oldcad.model.shapes import Colour, Line, Pen, Place
from oldcad.shared import c64

PROGRAM = "Giga-CAD 1.0"
LAYER, FRONT = 0, 1  # the numbers of the only layer and view
PAPER, INK = c64.COLOURS[c64.LIGHT_GREY], c64.COLOURS[c64.DARK_GREY]


def convert(document):
    new = drawing.Drawing(PROGRAM, [], paper=PAPER, up="y", source=document, problem=document.problem)
    new.layers[LAYER] = drawing.Layer(LAYER, Colour(rgb=INK))
    shapes = [surface.points for surface in document.surfaces]
    deep = any(z for points in shapes for _, _, z in points)
    if deep:
        new.views[FRONT] = drawing.View("front", turn=Place())
    macros = [[] for _ in document.names]
    for number, (surface, points) in enumerate(zip(document.surfaces, shapes, strict=True), 1):
        points = points if deep else [point[:2] for point in points]
        shape = Line(points, Pen(), len(points) > 2)
        item = drawing.Object(number, "surface", LAYER, FRONT if deep else None, [shape], source=surface)
        new.objects.append(item)
        if 0 < surface.macro <= len(macros):
            macros[surface.macro - 1].append(number)
        elif surface.macro:
            new.note("symbol-lost: A surface is in a macro that isn't in the file")
    if document.number is not None:
        macros = [[item.id for item in new.objects]]
    names = [name.decode("latin-1") for name in document.names]
    new.groups = [drawing.Group(name, members) for name, members in zip(names, macros, strict=True)]
    return new
