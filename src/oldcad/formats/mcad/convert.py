"""Turns what's in an mCAD file into a general drawing."""

import itertools

from oldcad.formats.mcad import tables
from oldcad.model import drawing
from oldcad.model.shapes import Colour, Line, Marker, Pen

PROGRAM = "mCAD"
CORNERS = 3  # that a line has to have before it can go round something


def convert(document):
    numbers = itertools.count(1)
    new = drawing.Drawing(PROGRAM, [], "", tables.PAPER, palette=tables.PENS, source=document)
    new.problem = document.problem
    group = []
    for record in document.records:
        pen = _pen(record, new)
        item = drawing.Object(next(numbers), "line", shapes=[shape(record.points, pen)], source=record)
        group.append(item)
        # The program lets go of the last one, if there's nothing after it to join.
        if not record.joined or record is document.records[-1]:
            whole = len(group) > 1
            new.objects.append(drawing.Object(next(numbers), "group", children=group) if whole else item)
            group = []
    return new


def shape(points, pen):
    """What the program shows of some points. There's nothing to see of one on its own."""
    if len(points) == 1:
        return Marker("point", list(points))
    if len(points) > CORNERS and points[0] == points[-1]:
        return Line(points[:-1], pen, True)
    return Line(list(points), pen)


def _pen(record, new):
    number = record.pen % len(tables.PENS)
    style = record.style
    if style >= len(tables.STYLES):
        new.note("dash-changed: A line has a style that mCAD doesn't have")
        style = 0
    return Pen(dots=tables.STYLES[style], colour=Colour(number, tables.PENS[number]))
