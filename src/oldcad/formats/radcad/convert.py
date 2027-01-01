"""Turns a Rad CAD file into a general drawing."""

import math

from oldcad.formats.radcad import document as raw
from oldcad.model import drawing
from oldcad.model.shapes import Colour, Line, Lines, Marker, Pen, Place
from oldcad.model.solids import Mesh

PROGRAM = "Rad CAD 1.01"
WHITE, BLACK = (255, 255, 255), (0, 0, 0)
LAYER = 0
SCREEN = 1  # the view that shows a drawing with 3D shapes in it
KINDS = {raw.POINTS: "points", raw.LINE: "line", raw.OUTLINE: "outline", raw.SPUN: "3D shape"}
OTHER = "other position"  # of the object before it. It's hidden, and the program goes to and fro between them
NEAR = 0.01  # dots


def convert(document):
    new = drawing.Drawing(
        PROGRAM,
        [],
        paper=BLACK,
        layers={LAYER: drawing.Layer(LAYER, Colour(rgb=WHITE))},
        problem=document.problem,
        source=document,
    )
    for record in document.records:
        for state in (record, record.other):
            if state is None:
                continue
            item = drawing.Object(len(new.objects) + 1, KINDS[state.kind], LAYER, source=state)
            item.shapes, item.drawn = shapes(state, document.down)
            if state is not record:
                item.word, item.visible = OTHER, False
            new.objects.append(item)
    if any(point[2] for item in new.objects for point in item.source.points):
        # It's always seen from the front. Which way is the near one can't be told, as nothing is ever hidden.
        new.views[SCREEN] = drawing.View("screen", turn=Place())
        for item in new.objects:
            item.view = SCREEN
    if document.rest and not document.problem:
        new.note("object-info: There's something after the last object, which the program doesn't show")
    return new


def shapes(record, down):
    """What an object is, and what to draw for it if that's something else."""
    deep = any(z for _, _, z in record.points)
    points = [(x, down - y, z) if deep else (x, down - y) for x, y, z in record.points]
    if record.kind == raw.POINTS:
        return [Marker("point", points)], [Lines([[point, point] for point in points], Pen())]
    if record.kind == raw.SPUN:
        return [_spun(points, record.per)], None
    return [_line(points)], None


def _meet(one, other):
    """Whether an outline ends where it starts. The ends of a circle are worked out on their own."""
    return math.dist(one, other) < NEAR


def _line(points):
    closed = len(points) > 3 and _meet(points[0], points[-1])
    return Line(points[:-1] if closed else points, Pen(), closed)


def _spun(points, per):
    """An outline that was copied round a line, with the last copy joined to the first."""
    if per == len(points):
        return _line(points)
    if per == 1:
        return Line(points, Pen(), True)
    closed = per > 3 and all(_meet(points[start], points[start + per - 1]) for start in range(0, len(points), per))
    if closed:
        points = [point for place, point in enumerate(points) if place % per < per - 1]
        per -= 1
    return Mesh(points, faces(len(points) // per, per, closed), Pen())


def faces(copies, per, closed):
    """The faces of an outline that was spun, given how many points are in each copy of it."""
    found = []
    for copy in range(copies):
        here, there = copy * per, (copy + 1) % copies * per
        for place in range(per if closed else per - 1):
            after = (place + 1) % per
            found.append([here + place, here + after, there + after, there + place])
    return found
