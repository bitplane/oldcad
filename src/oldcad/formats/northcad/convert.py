"""Turns what's in a NorthCAD-3D file into a general drawing."""

import math

from oldcad.formats.northcad import document as raw
from oldcad.formats.northcad import tables
from oldcad.model import drawing
from oldcad.model.shapes import Colour, Line, Pen, Place
from oldcad.shared import looking

PROGRAM = "NorthCAD-3D"
MAIN = 1  # the number of the view
EXACT = 15  # decimals, so that a view from the top is level


def facing(rotation, tip):
    """How the model is turned to face you, after you've gone round it to the right and then up, in degrees."""
    cos, sin, along, up = (
        round(way(math.radians(angle % 360)), EXACT) for angle in (rotation, tip) for way in (math.cos, math.sin)
    )
    return Place(x=(cos, -sin * up, sin * along), y=(sin, cos * up, -cos * along), z=(0, along, up))


def place_of(point):
    """Where a point is, with y away from you and z up, as the program shows it."""
    across, up, towards = point
    return across, -towards, up


def convert(document):
    settings = document.settings
    palette = tables.shown(settings.palette)
    new = drawing.Drawing(PROGRAM, [], "", palette[settings.background], palette=palette, source=document)
    new.problem = document.problem
    new.views[MAIN] = drawing.View("saved", turn=facing(settings.rotation, settings.tip))
    looking.add(new, "", settings.window, last=True, view=MAIN)
    new.layers[0] = drawing.Layer(0, _colour(settings.colour, palette))
    # The program takes a file at its word if that says it's empty.
    shown = bool(settings.has_lines)
    for number, line in enumerate(document.lines, 1):
        ends = document.ends(line)
        if not ends:
            new.note("line-lost: A line goes to a point that isn't in the file, and was left out")
            continue
        if not 0 <= line.colour < raw.COLOURS:
            new.note("colour-changed: A line has a colour that the program doesn't have")
        pen = Pen(colour=_colour(line.colour, palette))
        shapes = [Line([place_of(point) for point in ends], pen)]
        new.objects.append(drawing.Object(number, "line", 0, MAIN, shapes, visible=shown, source=line))
    if new.objects and not shown:
        new.note("line-info: The file says that it's empty, so the program doesn't show the lines that are in it")
    if document.surfaces:
        new.note("object-lost: What comes after the points isn't known, and could be surfaces")
    return new


def _colour(number, palette):
    return Colour(number, palette[number if 0 <= number < raw.COLOURS else -1])
