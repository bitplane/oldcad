"""Turns what's in a TurboDraw drawing into a general drawing."""

import math

from oldcad.formats.turbodraw import document as raw
from oldcad.formats.turbodraw import tables
from oldcad.formats.turbodraw.letters import SIZES, decoded
from oldcad.formats.turbodraw.tables import UNITS
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Area, Bezier, Ellipse, Fill, Line, Pen, Text
from oldcad.shared.lettering import KNOWN

PROGRAM = "TurboDraw"
MAIN = 1  # the number of the view
KINDS = {
    raw.LINE: "line",
    raw.ELLIPSE: "ellipse",
    raw.THROUGH: "arc",
    raw.BEZIER: "curve",
    raw.DOT: "dot",
    raw.RING: "ring",
    raw.ARROW: "arrowhead",
    raw.TEXT: "text",
    raw.ARC: "arc",
}


def convert(document):
    return _Converter(document).run()


def signed(number):
    return number - 0x10000 if number & 0x8000 else number


class _Converter:
    def __init__(self, document):
        self.document = document
        self.sheet = tables.SHEETS[document.header.sheet]
        self.new = drawing.Drawing(PROGRAM, [], "in", tables.BLACK, palette=tables.RGB, source=document)
        self.new.problem = document.problem

    def run(self):
        new, sheet = self.new, self.sheet
        new.sheets = [drawing.Sheet(sheet.name, sheet.size, "in")]
        new.views[MAIN] = drawing.View(corner=sheet.margins)
        groups = []
        for element in self.document.elements:
            if element.first or not groups:
                groups.append([])
            groups[-1].append(element)
        for number, elements in enumerate(groups, 1):
            new.objects.append(self.object(number, elements))
        return new

    def object(self, number, elements):
        kinds = {element.type for element in elements if element.type != raw.NAME}
        kind = KINDS.get(min(kinds), "unknown") if len(kinds) == 1 and len(elements) < 3 else "object"
        made = drawing.Object(number, kind, view=MAIN, source=elements)
        for element in elements:
            if element.type == raw.NAME:
                made.name = decoded(element.letters).strip()
            elif element.type in KINDS:
                made.shapes += self.shapes(element)
            else:
                self.new.note(f"object-lost: There's something of kind {element.type}, and nobody knows what that is")
        return made

    def at(self, x, y):
        return signed(x) / UNITS, self.sheet.room[1] - signed(y) / UNITS

    def shapes(self, element):
        """What an element looks like. It's nothing for some curves that the program doesn't draw either."""
        colour = tables.COLOURS[element.colour]
        weight, dots = tables.LINES[element.look]
        plain = Pen(colour=colour)
        if element.type == raw.TEXT:
            return self.text(element, plain)
        points = [self.at(*point) for point in element.points]
        if element.type == raw.LINE:
            return [Line(points, Pen(weight, dots, colour=colour))]
        if element.type == raw.DOT:
            return [Area([Arc(points[0], tables.DOT / UNITS, 0, math.tau, plain)], Fill(colour))]
        if element.type == raw.RING:
            return [Arc(points[0], tables.RING / UNITS, 0, math.tau, plain)]
        if element.type == raw.ARROW:
            return [Line(barbs(*points), plain)] if points[0] != points[1] else []
        # Curves are never any wider.
        pen = Pen(dots=dots, colour=colour)
        if element.type == raw.BEZIER:
            return [Bezier(points, pen)]
        if element.type == raw.ELLIPSE:
            return ellipse(*points, pen)
        found = arc(*points, element.sweep / tables.HALF_TURN, pen) if element.type == raw.ARC else through(points, pen)
        return [found] if found else []

    def text(self, element, pen):
        if element.look & 3 >= len(SIZES):
            self.new.note("text-changed: A text has a font that the program doesn't have")
            return []
        said = decoded(element.letters)
        size = SIZES[element.look & 3]
        font = KNOWN[size.name]
        if any(letter not in font.letters and letter not in " \n" for letter in said):
            self.new.note("text-lost: Some letters are pieces of the program's fill patterns, which aren't shown")
        (x, y) = self.at(*element.points[0])
        across, down = tables.ACROSS / UNITS, tables.DOWN / UNITS
        longest = max((font.starts(row)[1] for row in said.splitlines() if row), default=0)
        text = Text(
            (x, y - size.under * down),
            said,
            size.name,
            font.height * down,
            font.width * across,
            line_spacing=size.rows / font.height,
            proportional=False,
            pen=pen,
            length=longest * across,
        )
        return [text] if said.strip() else []


def barbs(tail, tip):
    """The lines of an arrowhead."""
    long, half = (size / UNITS for size in tables.ARROW)
    way = math.atan2(tail[1] - tip[1], tail[0] - tip[0])
    cos, sin = math.cos(way), math.sin(way)
    ends = [(tip[0] + long * cos - side * sin, tip[1] + long * sin + side * cos) for side in (half, -half)]
    return [ends[0], tip, ends[1]]


def ellipse(one, other, pen):
    centre = tuple((a + b) / 2 for a, b in zip(one, other, strict=True))
    wide, high = (abs(a - b) / 2 for a, b in zip(one, other, strict=True))
    if not wide or not high:
        return []
    if wide == high:
        return [Arc(centre, wide, 0, math.tau, pen)]
    return [Ellipse(centre, (wide, high), 0, 0, math.tau, pen)]


def arc(start, end, bulge, pen):
    """An arc from its ends, and the tangent of a quarter of its angle. It goes clockwise if that's less than 0.

    The program isn't exact: what it stores can be for 5 degrees less than was drawn, and it shows a few straight lines.
    """
    if not bulge or start == end:
        return None
    across, up = end[0] - start[0], end[1] - start[1]
    away = (1 / bulge - bulge) / 4
    centre = (start[0] + end[0]) / 2 - up * away, (start[1] + end[1]) / 2 + across * away
    first = math.atan2(start[1] - centre[1], start[0] - centre[0])
    return Arc(centre, math.dist(start, centre), first, first + 4 * math.atan(bulge), pen)


def through(points, pen):
    """An arc through three points, or None if they're in a line."""
    a, b, c = points
    (bx, by), (cx, cy) = ((x - a[0], y - a[1]) for x, y in (b, c))
    cross = bx * cy - by * cx
    if abs(cross) < 1e-9:
        return None
    # The angle at the middle point is half of what's left of the circle.
    before, after = (a[0] - b[0], a[1] - b[1]), (c[0] - b[0], c[1] - b[1])
    inside = math.atan2(abs(cross), before[0] * after[0] + before[1] * after[1])
    return arc(a, c, math.copysign(math.tan((math.pi - inside) / 2), cross), pen)
