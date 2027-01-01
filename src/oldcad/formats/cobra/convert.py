"""Turns a 3D Studio object or animation into a general drawing."""

import math

from oldcad.formats.cobra import document as raw
from oldcad.model import drawing
from oldcad.model.shapes import Colour, Fill, Lines, Marker, Pen, Place
from oldcad.model.solids import Mesh

PROGRAM = "3D Studio"
BLACK, PAPER = (0, 0, 0), (0, 128, 128)  # as it is on the screen
PEN = Pen(colour=Colour(rgb=BLACK))
FILL = Fill(Colour(rgb=PAPER), shine=0)  # as all that a face does is hide what's behind it
LAYER = VIEW = 1
SLOPE = 0.5 * math.sqrt(0.5)  # what comes towards you is half as long, and goes down to the left at 45 degrees
OBLIQUE = Place(x=(-SLOPE, -SLOPE, 1), y=(1, 0, 0), z=(0, 1, 0))


def convert(document):
    """An object has x towards you, y to the right and z up. It's drawn as the program does unless it's told otherwise."""
    new = drawing.Drawing(PROGRAM, [], paper=PAPER, source=document, problem=document.problem)
    new.layers[LAYER] = drawing.Layer(LAYER, PEN.colour)
    if isinstance(document, raw.Animation):
        for number, picture in enumerate(document.pictures, 1):
            lines = [line if len(line) > 1 else line * 2 for line in picture]
            shapes = [Lines(lines, PEN)] if lines else []
            new.objects.append(
                drawing.Object(number, "picture", LAYER, shapes=shapes, visible=number == 1, source=picture)
            )
        if len(document.pictures) > 1:
            new.note(
                f"picture-lost: It's an animation with {len(document.pictures)} pictures, and only the first one shows"
            )
        return new
    new.views[VIEW] = drawing.View("cavalière", turn=OBLIQUE)
    shapes = _shapes(document)
    if shapes:
        new.objects = [drawing.Object(1, "object", LAYER, VIEW, shapes=shapes, source=document)]
    return new


def _shapes(document):
    """The faces, the edges that aren't on any, and the points that nothing goes to, which don't show in the program."""
    places = [point.place for point in document.points]
    edges = {frozenset(edge) for edge in document.edges}
    faces = [face for face in document.faces if len(face) > 2]
    sides = [[frozenset(side) for side in zip(face, [*face[1:], face[0]], strict=True)] for face in faces]
    shapes = []
    if faces:
        used = sorted({number for face in faces for number in face})
        order = {number: place for place, number in enumerate(used)}
        # An edge can be taken away from a face.
        hidden = [[side not in edges for side in found] for found in sides]
        mesh = Mesh(
            [places[number - 1] for number in used], [[order[number] for number in face] for face in faces], PEN, FILL
        )
        mesh.hidden = hidden if any(map(any, hidden)) else []
        shapes.append(mesh)
    beside = {side for found in sides for side in found}
    lines = [[places[a - 1], places[b - 1]] for a, b in document.edges if frozenset((a, b)) not in beside]
    if lines:
        shapes.append(Lines(lines, PEN))
    used = {number for ends in [*document.edges, *faces] for number in ends}
    loose = [place for number, place in enumerate(places, 1) if number not in used]
    if loose:
        shapes.append(Marker("point", loose))
    return shapes
