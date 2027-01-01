"""Turns what's in a Sailcut CAD file into the general model."""

from itertools import pairwise

from oldcad.formats.sailcut.document import CUT, CUTS, DEFINITION, FLAT, RIG, SIDES
from oldcad.formats.sailcut.shape import Shape, both_wings
from oldcad.model import drawing
from oldcad.model.drawing import Attribute, Object
from oldcad.model.shapes import Colour, Fill, Line, Pen, Place, Text
from oldcad.model.solids import Mesh

PROGRAM = "Sailcut CAD"
SIDE = 1  # the view that it opens with
BLUE, RED = Colour(rgb=(0, 0, 255)), Colour(rgb=(255, 0, 0))  # of a finished panel, and where to cut the cloth
CLOTHS = tuple(Fill(Colour(rgb=rgb)) for rgb in ((200, 196, 110), (190, 190, 178)))  # which take turns
APART = 0.05  # of its height, between a flat panel and the next
UNITS = {"Deg": "°", "P": "%"}  # by what the name of a number ends in
COUNTS = "nbSections", "nbGores", "nbLuffGores"


def convert(document):
    """The sail, panels or rig in a file, seen from the side as the program starts."""
    return _Converter(document).run()


class _Converter:
    def __init__(self, document):
        self.document = document
        self.new = drawing.Drawing(PROGRAM, [], "mm", up="y", problem=document.problem, source=document)
        self.last = 0

    def run(self):
        self.new.views[SIDE] = drawing.View("From the side", turn=Place())
        if self.document.kind == DEFINITION:
            self.definition()
        for sail in self.document.sails:
            self.sail(sail)
        return self.new

    def number(self):
        self.last += 1
        return self.last

    def definition(self):
        values = self.document.values
        item = Object(self.number(), "sail", view=SIDE, drawn=[], worked_out=True, name=str(values.get("sailID", "")))
        self.new.objects.append(item)
        item.attributes = {name: Attribute(value, unit=_unit(name)) for name, value in values.items()}
        for place, profile in zip(("foot", "middle", "top"), self.document.profiles, strict=False):
            item.attributes |= {f"{place} {name}": Attribute(value) for name, value in profile.items()}
        try:
            rows = Shape(values, self.document.profiles).grid()
        except (ValueError, OverflowError, TypeError) as error:
            self.new.note(f"solid-lost: The sail can't be worked out from its numbers. {error}")
            return
        halves = both_wings(rows, values) if values.get("sailType") == "WING" else [rows]
        item.drawn = [_surface(rows, CLOTHS[0]) for rows in halves]
        self.new.note("solid-info: A sail is drawn in one piece, without the seams that the program works out")

    def sail(self, sail):
        item = Object(self.number(), "sail", view=SIDE, name=sail.name, source=sail)
        if any(sail.origin):
            item.place = Place(sail.origin)
        if self.document.kind == RIG:
            item.attributes = {"file": Attribute(sail.file), "type": Attribute(sail.kind)}
        low = 0
        for number, panel in enumerate(sail.panels):
            if panel.empty:
                continue
            shapes = self.flat(panel) if is_flat(panel) else self.sewn(panel, number)
            name = str(panel.label.get("name", number))
            made = Object(self.number(), "panel", view=SIDE, shapes=shapes, name=name, source=panel)
            if is_flat(panel):
                # Each of them starts at 0 in the file, so they'd all be on top of each other.
                heights = [point[1] for points in panel.sides.values() for point in points]
                made.place = Place((0, low - min(heights), 0))
                low += (max(heights) - min(heights)) * (1 + APART)
            item.children.append(made)
        if low:
            self.new.note("place-info: Flat panels are one above the other, as the file doesn't say where they go")
        self.new.objects.append(item)

    def sewn(self, panel, number):
        """A panel in the shape of the sail."""
        sides = [panel.sides.get(name, []) for name in SIDES]
        left, top, right, bottom = sides
        if top and top == bottom and set(left) == {top[0]} and set(right) == {top[-1]}:
            return [Line(top, Pen(colour=BLUE))]  # which is how oldcad writes one
        if len(left) != len(right) or len(top) != len(bottom) or min(map(len, sides)) < 2:
            return [Line(ring(sides), Pen(colour=BLUE), closed=True)]
        return [_surface(_patch(*sides), CLOTHS[number % 2])]

    def flat(self, panel):
        """A panel on the cloth, with the line to cut round it."""
        shapes = []
        for names, colour in ((SIDES, BLUE), (CUTS, RED), ((FLAT,), BLUE), ((CUT,), RED)):
            sides = [panel.sides.get(name) for name in names]
            if all(sides):
                points = ring(sides) if len(sides) == 4 else sides[0]
                shapes.append(Line([point[:2] for point in _once(points)], Pen(colour=colour), closed=True))
        label = panel.label
        height = label.get("height", 0)
        if label.get("name") and label.get("origin") and float(height) > 0:
            shapes.append(Text(label["origin"][:2], label["name"], height=float(height), pen=Pen(colour=BLUE)))
        return shapes


def is_flat(panel):
    """Whether it's on the cloth and not in the shape of the sail. Only those have a line to cut."""
    return CUTS[0] in panel.sides or CUT in panel.sides or FLAT in panel.sides


def ring(sides):
    """The points round a panel, from its left, top, right and bottom."""
    left, top, right, bottom = sides
    return [*left, *top, *reversed(right), *reversed(bottom)]


def _once(points):
    """A closed line without the points that are there twice, as each side starts where the last one ends."""
    found = [point for point, after in zip(points, [*points[1:], points[0]], strict=True) if point != after]
    return found or points[:1]


def _patch(left, top, right, bottom):
    """Rows of points between four edges."""
    rows = []
    for row, (start, end) in enumerate(zip(left, right, strict=True)):
        up = row / (len(left) - 1)
        points = []
        for column, (low, high) in enumerate(zip(bottom, top, strict=True)):
            along = column / (len(top) - 1)
            points.append(
                tuple(
                    start[axis] * (1 - along)
                    + end[axis] * along
                    + low[axis] * (1 - up)
                    + high[axis] * up
                    - (1 - up) * ((1 - along) * bottom[0][axis] + along * bottom[-1][axis])
                    - up * ((1 - along) * top[0][axis] + along * top[-1][axis])
                    for axis in range(3)
                )
            )
        rows.append(points)
    return rows


def _surface(rows, fill):
    """Triangles between rows of points, with a line only round the outside."""
    numbers, faces, hidden = {}, [], []
    placed = [[numbers.setdefault(_rounded(point), len(numbers)) for point in row] for row in rows]
    last, end = len(rows) - 2, len(rows[0]) - 2
    for row, (low, high) in enumerate(pairwise(placed)):
        for column in range(end + 1):
            a, b, c, d = low[column], low[column + 1], high[column + 1], high[column]
            for face, sides in (
                ((a, b, c), (row > 0, column < end, True)),
                ((a, c, d), (True, row < last, column > 0)),
            ):
                if len(set(face)) == 3:
                    faces.append(face)
                    hidden.append(sides)
    return Mesh(list(numbers), faces, Pen(colour=BLUE), fill, hidden=hidden)


def _rounded(point):
    return tuple(round(value, 6) + 0.0 for value in point)


def _unit(name):
    if name in COUNTS or name.startswith("sail"):
        return ""
    if name == "vertpos":
        return "%"
    return next((unit for end, unit in UNITS.items() if name.endswith(end)), "mm")
