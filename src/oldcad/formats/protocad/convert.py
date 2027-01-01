"""Turns the records of a ProtoCAD 3D drawing into a general drawing, whose z goes towards you."""

import itertools
import math

from oldcad.formats.protocad import document as raw
from oldcad.formats.protocad import letters, patches, views
from oldcad.model.drawing import Drawing, Layer, Object, View
from oldcad.model.shapes import Bezier, BSpline, Colour, Line, Pen, Text
from oldcad.model.solids import Mesh

PROGRAM = "ProtoCAD 3D"
PAPER = 101, 101, 101  # the grey of its screen
MAIN = 0  # the number of the only view
LEVEL = 1e-6  # radians that a text can be turned by and still be flat
NAMES = {
    raw.LINE: "line",
    raw.BEZIER: "curve",
    raw.SPLINE: "spline",
    raw.GROUP: "group",
    raw.MESH: "mesh",
    raw.HOLES: "face with holes",
    raw.PATCH: "patch",
    raw.TEXT: "text",
    raw.FACE: "face",
}


def convert(document):
    """The drawing in a file. Every object has the record that it came from."""
    return _Converter(document).run()


class _Converter:
    def __init__(self, document):
        self.document = document
        self.new = Drawing(PROGRAM, [], document.unit, PAPER, up="y", problem=document.problem, source=document)
        self.number = 0

    def run(self):
        for number, layer in self.document.layers.items():
            colour = Colour(rgb=layer.rgb)
            self.new.layers[number] = Layer(number, colour, layer.name, layer.visible, layer.visible)
        self.new.objects = self.objects(self.document.objects)
        looking = self.document.looking
        if looking:
            points = [point for record in self.document.objects for point in corners(record)]
            self.new.views[MAIN] = View(views.NAMES.get(looking.view, ""), turn=views.turn(looking, points))
            for item in self.new.objects:
                item.view = MAIN
        return self.new

    def objects(self, records):
        """An object for each record, with the ones that are in it. They can't be deep, as the reader has a limit."""
        found = []
        for record in records:
            self.number += 1
            made = Object(self.number, NAMES.get(record.type, "unknown"), record.layer, source=record)
            made.children = self.objects(record.parts)
            if not raw.fault(record):
                self.shapes(record, made)
            found.append(made)
        return found

    def shapes(self, record, made):
        pen = Pen()
        if record.type == raw.TEXT:
            self.text(record, made, pen)
        elif record.type in (raw.LINE, raw.BOX, raw.OUTLINE, raw.FACE):
            points = _without_repeats(turned_over(record.points))
            closed = len(points) > 3 and points[0] == points[-1]
            if record.type == raw.FACE and len(points) > 2 and not closed:
                points, closed = [*points, points[0]], True
            if record.type in (raw.BOX, raw.OUTLINE):
                made.word = "face" if closed else "outline"
            if len(points) > 1:
                made.shapes = [Line(points[:-1] if closed else points, pen, closed)]
        elif record.type == raw.BEZIER:
            points = turned_over(record.points)
            if len(points) == 3:
                made.shapes = [Bezier(points, pen, 2)]
            else:
                self.new.note("curve-lost: A curve doesn't have three points")
        elif record.type == raw.SPLINE:
            points = turned_over(record.points)
            if len(points) > 3 and points[0] == points[-1]:
                # It has no corner where it closes, so it goes around evenly.
                made.shapes = [BSpline([*points, points[1]], pen, 2)]
            elif len(points) > 1:
                made.shapes = [BSpline([points[0], *points, points[-1]], pen, 2)]
        elif record.type == raw.MESH:
            made.shapes = mesh(record.points, *record.grid, pen)
        elif record.type == raw.PATCH:
            self.patch(made, pen)
        elif record.type not in raw.WITH_PARTS:
            self.new.note(f"object-lost: There's an object of type {record.type}, which oldcad doesn't know")

    def text(self, record, made, pen):
        said = raw.words(record)
        if not said.text.strip():
            return
        where = turned_over([said.place])[0]
        x, y, z = (angle if abs(angle) > LEVEL else 0 for angle in said.turns)
        up = said.height * letters.DROP
        if x or y:
            made.place = views.standing(where, x, y, z)
            where, z = (0, up), 0
        else:
            where = (where[0] - up * math.sin(z), where[1] + up * math.cos(z), *where[2:])
        height, width = said.height * letters.TALL, said.width
        made.shapes = [Text(where, said.text, letters.FONT, height, width, z, pen=pen)]
        made.shapes[0].length = letters.length(said.text) * width

    def patch(self, made, pen):
        """The file only has the edges, so the surface between them is worked out as the program does."""
        record = made.source
        grid = patches.surface([patches.along(part) for part in record.parts])
        if grid is None:
            self.new.note("line-changed: A patch only has its edges, as there aren't four that meet")
            return
        made.layer, made.children = record.parts[0].layer, []
        made.shapes = mesh([point for row in grid for point in row], len(grid[0]), len(grid), pen)


def corners(record):
    """Every place in a record and its parts, as they are in the file."""
    for one in record.everything():
        if raw.fault(one) or one.type not in NAMES and one.type not in (raw.BOX, raw.OUTLINE):
            continue
        if one.type == raw.TEXT:
            yield raw.words(one).place
        elif one.type not in raw.WITH_PARTS:
            yield from one.points


def turned_over(points):
    """Places with z towards you, which are only flat ones if they're all at 0."""
    if not any(z for _, _, z in points):
        return [(x, y) for x, y, _ in points]
    return [(x, y, -z + 0.0) for x, y, z in points]


def mesh(points, across, rows, pen):
    """The faces between rows of points. Places that come more than once are one corner."""
    numbers, places = {}, []
    for x, y, z in points:
        places.append(numbers.setdefault((x, y, -z + 0.0), len(numbers)))
    if across < 2 or rows < 2:
        points = _without_repeats(list(numbers))
        return [Line(points, pen)] if len(points) > 1 else []
    faces = []
    for row in range(rows - 1):
        for place in range(row * across, row * across + across - 1):
            four = places[place], places[place + 1], places[place + across + 1], places[place + across]
            face = [corner for corner, after in zip(four, (*four[1:], four[0]), strict=True) if corner != after]
            if len(set(face)) == len(face) > 2:
                faces.append(face)
    return [Mesh(list(numbers), faces, pen)] if faces else []


def _without_repeats(points):
    return points[:1] + [point for before, point in itertools.pairwise(points) if point != before]
