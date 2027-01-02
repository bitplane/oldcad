"""Turns what's in a CadStd file into a general drawing."""

import itertools
import math
import operator

from oldcad.formats.cadstd import document as raw
from oldcad.formats.cadstd import figures, letters, tables
from oldcad.model import drawing
from oldcad.model.shapes import Arc, BSpline, Dimension, Line, Pen, named

PROGRAM = "CadStd"
WORDS = {
    raw.ARROW: "arrow", raw.ARC: "arc", raw.LINE: "line", raw.DIMENSION: "dimension", raw.TEXT: "text",
    raw.CIRCLE: "circle", raw.SPLINE: "spline", raw.ROUND: "dimension", raw.CORNER: "dimension",
}  # fmt: skip
WAYS = {0: "aligned", 1: "horizontal", 2: "vertical"}
LENGTH = "first", "second", "line"
ROUND = "centre", "", "towards"
ANGLE = "corner", "first", "second", "line"
SHEET = 1  # the number of the one view
MOST_PLACES = 9
TALL = 0.75  # how high the window is for its width


def convert(document):
    """What's in a drawing. Everything has its real size, in the drawing's own unit."""
    setup = Setup(document)
    new = drawing.Drawing(PROGRAM, [], setup.unit, tables.BLACK, palette=tables.PENS, source=document)
    new.problem = document.problem
    left, bottom, right, top = document.get(raw.EDGES, "4i")
    size = tuple(round(abs(b - a) * setup.scale * tables.UNIT, 2) for a, b in ((left, right), (bottom, top)))
    if all(size):
        new.sheets = [drawing.Sheet("", size, "mm")]
    corner = tuple(-setup.place(value) for value in (left, bottom))
    new.views[SHEET] = drawing.View(scale=1 / setup.scale, ratio=1 / setup.scale, origin=corner)
    hidden = document.hidden
    new.layers = {
        number: drawing.Layer(number, colour, "", number not in hidden, number not in hidden)
        for number, colour in enumerate(tables.PENS)
    }
    new.last_view = setup.window()
    for item in document.items:
        if item.whole and item.layer < raw.LAYERS and (shapes := shapes_of(item, setup)):
            shapes, drawn = shapes
            made = drawing.Object(len(new.objects) + 1, WORDS[item.kind], item.layer, SHEET, shapes, drawn)
            made.worked_out, made.source = drawn is not None, item
            new.objects.append(made)
        elif item.whole and item.layer >= raw.LAYERS:
            new.note("object-lost: Something is on a layer that the program doesn't have")
    return new


STEPS = 12  # lines from one point of a curve to the next, when it's drawn


class Setup:
    """The settings of a drawing, and how to read its places."""

    def __init__(self, document):
        self.document = document
        number = document.get(raw.UNIT)
        self.number = number if number < len(tables.UNITS) else tables.MILLIMETRES
        self.unit = tables.UNITS[self.number]
        self.size = 1 / tables.per(self.unit)  # of one of the units in the file
        scale = document.get(raw.SCALE, "d")
        self.scale = scale if math.isfinite(scale) and 1e-9 < scale < 1e9 else 1
        self.sizes = tables.sizes(document.get(raw.KIND), self.number)
        self.places = {}
        slashed, slanted = document.get(raw.SLASHED), document.get(raw.SLANTED)
        self.look = figures.Look(
            self.paper(1),
            self.paper(self.sizes[tables.MEASURED]),
            document.get(raw.WORDS),
            document.get(raw.HEADS),
            letters.SLASHED if slashed else letters.FONT,
            math.atan(letters.LEAN) if slanted else 0,
            Pen(width=tables.width(tables.THIN), on_paper=True, round=True),
            self.number,
            tuple(min(document.get(place), MOST_PLACES) for place in (raw.PLACES, raw.ROUND_PLACES, raw.ANGLE_PLACES)),
            bool(document.get(raw.DECIMAL)),
        )

    def paper(self, size):
        """How long something is in the drawing, that has a fixed length on paper."""
        return size * self.size / self.scale

    def height(self, number):
        return self.paper(self.sizes[tables.PLACES.get(number, tables.MEASURED)])

    def place(self, value):
        """A place in the drawing's unit, with no more figures than it takes to say which one it is."""
        if value not in self.places:
            self.places[value] = tables.shortest(value, self.size)
        return self.places[value]

    def point(self, point):
        return self.place(point[0]), self.place(point[1])

    def window(self):
        """What was on the screen when it was saved."""
        wide, x, y = self.document.get(raw.WINDOWS, "dii")
        if not (math.isfinite(wide) and wide > 0):
            return None
        x, y, half, up = (value * self.size for value in (x, -y, wide / 2, wide * TALL / 2))
        return drawing.SavedView(box=(x - half, y - up, x + half, y + up), view=SHEET)

    def pen(self, item):
        style = item.style if 0 < item.style <= len(tables.STYLES) else tables.THICK
        if style == tables.OWN_WIDTH:
            return Pen(width=item.width * self.size, round=True)
        return Pen(width=tables.width(style), dashes=tables.dashes(style), on_paper=True, round=True)


def dashed(points, pen):
    """The parts of a line whose dashes start again at each point, or None if that makes no difference."""
    if not pen.dashes or len(points) < 3:
        return None
    return [Line(list(ends), pen) for ends in itertools.pairwise(points)]


def steps(points):
    """The short lines that the program draws a curve with."""
    found, near = [points[0]], [points[0], *points, points[-1]]
    for place in range(len(near) - 3):
        for step in range(1, STEPS + 1):
            t = step / STEPS
            parts = (1 - t) ** 3, 3 * t**3 - 6 * t**2 + 4, 3 * (t + t**2 - t**3) + 1, t**3
            pairs = zip(*near[place : place + 4], strict=True)
            found.append(tuple(sum(map(operator.mul, parts, values)) / 6 for values in pairs))
    return [*found, points[-1]]


def shapes_of(item, setup):
    """What something means, and what to draw for it if that's not the same."""
    points, kind = [setup.point(point) for point in item.points], item.kind
    if not all(map(math.isfinite, (*item.angles, *item.radii))):
        return None
    if kind == raw.LINE:
        line = Line(points, setup.pen(item))
        return [line], dashed(points, line.pen)
    if kind == raw.SPLINE:
        ends = [points[0]] * 2, [points[-1]] * 2
        pen = setup.pen(item)
        return [BSpline([*ends[0], *points, *ends[1]], pen)], dashed(steps(points), pen)
    if kind in (raw.CIRCLE, raw.ARC):
        radius = tables.figures(item.radii[0] * setup.size)
        if radius <= 0:
            return None
        start, end = 0, math.tau
        if kind == raw.ARC:
            start, end = item.angles[:2]
            start, end = math.radians(start), math.radians(start + ((end - start) % 360 or 360))
        return [Arc(points[0], radius, start, end, setup.pen(item))], None
    if kind == raw.ARROW:
        pen, style = setup.pen(item), setup.document.get(raw.ARROWS)
        line = Line(points, pen, ends=("arrow", ""), end_sizes=(setup.paper(tables.HEAD), 0))
        tip, after = points[:2]
        angle = math.atan2(after[1] - tip[1], after[0] - tip[0])
        head = figures.arrow(tip, angle, setup.look, style)
        return [line], [Line(points, pen), head]
    if kind == raw.TEXT:
        said = letters.said(item.letters)
        angle = math.radians(item.angles[0])
        height = setup.height(item.style)
        text = figures.text(points[0], said, height, angle, setup.look)
        return ([text], None) if said.strip() else None
    return dimension(item, points, setup)


def dimension(item, points, setup):
    """A dimension, and the lines and the number that the program draws for it."""
    # What it says is measured between the places that the file has, which are a bit off the ones that we give.
    look = setup.look
    if item.kind == raw.ROUND:
        kind = "diameter" if item.last[6] else "radius"
        radius = math.dist(*item.points[:2]) * setup.size
        shape = Dimension(kind, named(ROUND, points[:3]), radius)
        return [shape], figures.round_dimension(points, item.last[6], radius, look)
    if item.kind == raw.CORNER:
        measured = figures.corner(item.points)[1]
        return [Dimension("angle", named(ANGLE, points[:4]))], figures.angle_dimension(points, measured, look)
    way = item.style if item.style in WAYS else 0
    long = figures.length(item.points, way) * setup.size
    return [Dimension(WAYS[way], named(LENGTH, points[:3]))], figures.dimension(points, way, long, look)
