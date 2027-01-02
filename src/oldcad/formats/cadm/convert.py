"""Turns a CAD-M file into a general drawing."""

from oldcad.model import drawing
from oldcad.model.shapes import Colour, Line, Lines, Marker, Pen, Place
from oldcad.shared import c64

PROGRAM = "CAD-M"
LAYER, FRONT = 0, 1  # the numbers of the only layer and view
EYE = 0, 0, 30000  # where the program looks from, measured in its pictures
DOTS = 2, 2  # for what shows its back


def convert(document):
    paper, *colours = (c64.COLOURS[number] for number in document.colours)
    new = drawing.Drawing(PROGRAM, [], paper=paper, up="y", palette=c64.COLOURS, source=document)
    new.problem = document.problem
    new.comment = document.text
    new.layers[LAYER] = drawing.Layer(LAYER, Colour(document.colours[1], colours[0]))
    deep = any(z for polygon in document.polygons for _, _, z in polygon.points)
    if deep:
        new.views[FRONT] = drawing.View("front", turn=Place(eye=EYE))
    for number, polygon in enumerate(document.polygons, 1):
        pen = Pen(colour=Colour(document.colours[polygon.colour], colours[polygon.colour - 1]))
        points = [point if deep else point[:2] for point in polygon.points]
        item = drawing.Object(number, "polygon", LAYER, FRONT if deep else None, source=polygon)
        if len(points) == 1:
            item.shapes, item.drawn = [Marker("point", points)], [Lines([points * 2], pen)]
        else:
            item.shapes = [Line(points, pen, len(points) > 2)]
        if len(points) > 2 and not polygon.faces(EYE):
            dotted = Pen(dots=DOTS, colour=pen.colour)
            item.drawn, item.worked_out = [Line(points, dotted, True)], True
        new.objects.append(item)
    return new
