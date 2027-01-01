"""Turns a CAD GEM file into a general drawing."""

from oldcad.model import drawing
from oldcad.model.shapes import Colour, Line, Lines, Marker, Pen, Place

PROGRAM = "CAD GEM"
LAYER, FRONT = 0, 1  # the numbers of the only layer and view
RED, CYAN = (175, 60, 88), (126, 243, 214)  # the paper and the lines, from its pictures
EYE = 0, 0, 1000  # where the program looks from, which its pictures agree with to the dot


def convert(document):
    new = drawing.Drawing(PROGRAM, [], paper=RED, up="y", source=document, problem=document.problem)
    new.layers[LAYER] = drawing.Layer(LAYER, Colour(rgb=CYAN))
    points = [(x, -y or 0.0, -z or 0.0) for x, y, z in (point.values for point in document.points)]
    deep = any(z for _, _, z in points)
    view = FRONT if deep else None
    if deep:
        new.views[FRONT] = drawing.View("front", turn=Place(eye=EYE))
    else:
        points = [point[:2] for point in points]
    found = {}
    for place, ends in enumerate(document.lines):
        if max(ends) >= len(points):
            new.note("line-lost: A line goes to a point that isn't in the file, and was left out")
            continue
        number = len(document.figures) + place + 1
        found[place] = _line(number, [points[end] for end in ends], view, ends)
    for number, figure in enumerate(document.figures, 1):
        first, last = figure.lines
        children = [found.pop(place) for place in range(first, min(last + 1, len(document.lines))) if place in found]
        name = figure.name.decode("latin-1")
        new.objects.append(drawing.Object(number, "figure", LAYER, view, name=name, children=children, source=figure))
    new.objects += found.values()
    used = {end for ends in document.lines for end in ends}
    loose = sum(place not in used for place in range(len(points)))
    if loose:
        new.note("line-lost: A point has no lines, so the program doesn't show it", count=loose)
    return new


def _line(number, points, view, ends):
    if ends[0] != ends[1]:
        return drawing.Object(number, "line", LAYER, view, [Line(points, Pen())], source=ends)
    shapes, drawn = [Marker("point", points[:1])], [Lines([points], Pen())]
    return drawing.Object(number, "point", LAYER, view, shapes, drawn, source=ends)
