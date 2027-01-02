"""Turns a Master CAD model or print file into a general drawing."""

from oldcad.formats.mastercad import document as raw
from oldcad.formats.mastercad import tables
from oldcad.model import drawing
from oldcad.model.shapes import Line, Lines, Pen, Place
from oldcad.model.solids import Mesh

PROGRAM = "Master CAD"
LAYER = VIEW = 1
WALLS, SOLID, MIXED, LINES = "walls", "solid", "walls and faces", "lines"
PAGE = tuple(size * 1000 / raw.PRINT_STEPS for size in raw.PAGE)  # in millimetres


def convert(document):
    """A model is in metres, and is seen from above, as the program shows it when it opens one."""
    new = drawing.Drawing(PROGRAM, [], "m", paper=tables.PAPER, source=document, problem=document.problem)
    new.layers[LAYER] = drawing.Layer(LAYER, tables.BLACK)
    if isinstance(document, raw.PrintFile):
        return _printed(document, new)
    new.views[VIEW] = drawing.View("plan", turn=Place())
    found = {}
    for element in document.elements:
        found.setdefault(element.object, []).append(element)
    new.objects = [_object(number, elements) for number, elements in found.items()]
    return new


def _object(number, elements):
    """One thing that was drawn. Its faces hide what's behind them in the 3-D part, but are only wires when it's opened."""
    kinds = {element.kind for element in elements}
    lines, faces = [], {}
    for element in elements:
        corners = _corners(element.points)
        if len(corners) > 2:
            faces.setdefault(element.shade, []).append(corners)
        else:
            lines.append([_metres(point) for point in (corners * 2)[:2]])
    pen = Pen(colour=tables.BLACK)
    meshes = [_mesh(found, pen, tables.FILLS[shade]) for shade, found in faces.items()]
    shapes = [Lines(lines, pen)] if lines else []
    kind = LINES if not faces else MIXED if len(kinds) > 1 else WALLS if raw.WALL in kinds else SOLID
    item = drawing.Object(number + 1, kind, LAYER, VIEW, shapes=shapes + meshes, source=elements)
    if meshes:
        item.drawn = [Lines(lines + [edge for mesh in meshes for edge in mesh.edges], pen)]
        item.worked_out = True
    return item


def _corners(points):
    """The points without any that are the same as the one before, as the top of a cone is."""
    return [point for place, point in enumerate(points) if len(points) == 1 or point != points[place - 1]] or points[:1]


def _metres(point):
    return tuple(value / raw.STEPS for value in point)


def _mesh(faces, pen, fill):
    """Faces that share their corners, which they don't in the file."""
    places = {}
    for face in faces:
        for point in face:
            places.setdefault(point, len(places))
    return Mesh([_metres(point) for point in places], [[places[point] for point in face] for face in faces], pen, fill)


def _printed(document, new):
    """What's on the page, which is turned half round in the file."""
    new.sheets = [drawing.Sheet("page", PAGE, "mm")]
    new.views[VIEW] = drawing.View("page", scale=document.zoom, ratio=document.zoom)
    pen = Pen(colour=tables.BLACK)
    for number, line in enumerate(document.lines, 1):
        ends = [turned(line[:2], document.zoom), turned(line[2:], document.zoom)]
        new.objects.append(drawing.Object(number, "line", LAYER, VIEW, shapes=[Line(ends, pen)], source=line))
    return new


def turned(point, zoom):
    """Where a point of a print file is, in metres from the bottom left corner of the page."""
    return tuple((size * zoom - value) / raw.PRINT_STEPS for value, size in zip(point, raw.PAGE, strict=True))
