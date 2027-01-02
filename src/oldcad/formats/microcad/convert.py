"""Turns what's in a MicroCAD diagram into a general drawing."""

import itertools
import math

from oldcad.formats.microcad import document as raw
from oldcad.formats.microcad import letters, sizes, tables
from oldcad.model import drawing
from oldcad.model.shapes import (
    Arc,
    Area,
    Colour,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Marker,
    Outline,
    Pen,
    Place,
    Text,
    named,
)
from oldcad.model.solids import Mesh
from oldcad.shared.lettering import KNOWN

PROGRAM = "MicroCAD"
KINDS = {raw.POINT: "point", raw.LINE: "line", raw.RECTANGLE: "rectangle", raw.TEXT: "text", raw.BOX: "box"}
UNITS = {raw.FEET: ("in", 1), raw.SIXTEENTHS: ("in", 1 / 16), raw.TENTHS: ("", 0.1)}  # and how long a dot is
MAIN = 1  # the number of the view
# Where each part of a circle starts and ends, in quarters.
SLICES = (0, 4), (0, 2), (2, 4), (-1, 1), (1, 3), (0, 1), (3, 4), (2, 3), (1, 2)
FACES = (0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)  # of a box
ARROW = 6  # dots across and up each half of one goes
UNDER = 7  # dots from the place of a text to the bottom of its capitals
# How the model is turned in the three windows beside the main one, which are all a quarter of its size.
WINDOWS = {
    "front": Place(),
    "side": Place(x=(0, 0, -1), y=(0, 1, 0), z=(1, 0, 0)),
    "top": Place(x=(1, 0, 0), y=(0, 0, 1), z=(0, -1, 0)),
}
WINDOW_SCALE = 4


def convert(document):
    return _Converter(document).run()


def turning(tilt, roll, spin, about=(0, 0, 0)):
    """A turn about a point, in the program's degrees: first it's spun, then rolled and then tilted."""
    turns = [math.radians(angle % 360) for angle in (tilt, roll, spin)]
    (ct, cr, cs), (st, sr, ss) = (tuple(map(way, turns)) for way in (math.cos, math.sin))

    def turn(x, y, z):
        x, z = x * cs + z * ss, z * cs - x * ss
        x, y = x * cr - y * sr, x * sr + y * cr
        return x, y * ct + z * st, z * ct - y * st

    axes = turn(1, 0, 0), turn(0, 1, 0), turn(0, 0, 1)
    moved = turn(*about)
    return Place(tuple(a - b for a, b in zip(about, moved, strict=True)), *axes)


def undone(place):
    """What takes something back from where a turn has put it."""
    axes = place.x, place.y, place.z
    origin = tuple(-sum(a * b for a, b in zip(place.origin, axis, strict=True)) for axis in axes)
    return Place(origin, *zip(*axes, strict=True))


def facing(view, step):
    """How the model is turned in the main view, or None if it's only seen from the front."""
    if view.projection == raw.ORTHOGRAPHIC:
        return Place(z=(tables.SLANT, -tables.SLANT, 1))
    if view.projection == raw.ISOMETRIC:
        across, deep = tables.ACROSS, math.sqrt(1 / 3)
        return Place((0, 0, 0), (across, 0.5, -deep), (0, 1, deep), (across, -0.5, deep))
    turn = turning(view.tilt, view.roll, view.spin)
    return Place(turn.origin, turn.x, turn.y, turn.z, eye=(0, 0, tables.EYE * 2**view.distance * step))


class _Converter:
    def __init__(self, document):
        self.document, self.view = document, document.view
        self.numbers = itertools.count(1)
        self.unit, self.step = UNITS.get(self.view.units, ("", 1))
        self.dot = self.step * 2.0**self.view.zoom  # how long a dot of the screen is
        self.colours = tables.colours(document)
        self.patterns = tables.patterns(document)
        turned = self.view.projection == raw.PERSPECTIVE and any(
            angle % 360 for angle in (self.view.tilt, self.view.roll, self.view.spin)
        )
        self.fills = not turned and self.view.projection != raw.ISOMETRIC  # which it doesn't try at an angle

    def run(self):
        document, view = self.document, self.view
        colours = [self.colours[view.registers[plane]] for plane in tables.PLANES]
        paper = self.colours[view.registers[tables.PAPER]]
        self.new = drawing.Drawing(PROGRAM, [], self.unit, paper, up="y", palette=tuple(colours), source=document)
        self.new.problem = document.problem
        if not view.mixes:
            self.new.colour_order = list(range(raw.COLOURS))
        self.centres = self.groups()
        groups = {}
        for record in document.records:
            if record.kind in raw.SHAPES:
                item = self.object(record)
                self.new.objects.append(item)
                if record.group:
                    groups.setdefault(record.group, []).append(item.id)
        self.new.groups = [drawing.Group(f"GROUP{number}", members) for number, members in sorted(groups.items())]
        if any(self.deep(record) for record in document.records) or not self.fills:
            self.views()
        return self.new

    def deep(self, record):
        """Whether an object isn't flat on the screen."""
        if record.kind not in raw.SHAPES:
            return False
        flat = not record.start[2] and (record.kind == raw.TEXT or not record.end[2])
        return not flat or bool(record.tilt % 360 or record.spin % 360)

    def views(self):
        views = self.new.views
        views[MAIN] = drawing.View("3D", turn=facing(self.view, self.step))
        for number, (name, turn) in enumerate(WINDOWS.items(), MAIN + 1):
            views[number] = drawing.View(name, scale=WINDOW_SCALE, open=False, turn=turn, same_as=MAIN)
        for item in self.new.objects:
            item.view = MAIN

    def groups(self):
        """Where each group turns about, which is the middle of all their middles. What's erased still counts."""
        middles = {}
        for record in self.document.records:
            if record.group and record.kind in raw.SHAPES:
                middles.setdefault(record.group, []).append(self.middle(record))
        return {
            number: tuple(sum(values) / len(values) for values in zip(*found, strict=True))
            for number, found in middles.items()
        }

    def middle(self, record):
        ends = self.point(record.start), self.point(record.end)
        return tuple((a + b) / 2 for a, b in zip(*ends, strict=True))

    def point(self, point):
        (x, y, z), (left, up, _) = point, self.view.shift
        across, high = tables.MIDDLE
        return (x - left - across) * self.step, (high - y + up) * self.step, -z * self.step

    def object(self, record):
        item = drawing.Object(next(self.numbers), KINDS.get(record.kind, ""), visible=not record.erased, source=record)
        turn = None
        if record.turned:
            middle = self.centres.get(record.group) or self.middle(record)
            turn = turning(record.tilt, record.roll, record.spin, middle)
        pen = Pen(colour=self.colour(record))
        if record.kind == raw.TEXT:
            # It always faces you, and only its place is turned.
            item.shapes = self.text(record, turn or Place(), pen)
            return item
        item.place = turn
        a, b = self.point(record.start), self.point(record.end)
        if record.kind == raw.POINT:
            item.shapes = [Marker("point", [_plain(a)])]
            item.drawn, item.worked_out = [Line([_plain(a)] * 2, pen)], True
        elif record.kind == raw.ELLIPSE:
            self.ellipse(item, record, a, b, pen)
        else:
            pen.dashes = tuple(length * self.dot for length in tables.DASHES[record.style])
            {raw.LINE: self.line, raw.RECTANGLE: self.rectangle, raw.BOX: self.box}[record.kind](
                item, record, a, b, pen
            )
            if self.view.units and record.slice != raw.NO_SIZES:
                plain = Pen(colour=pen.colour)
                item.children = [
                    self.size(ends, record.erased, turn, plain) for ends in sizes.edges(record) if ends[0] != ends[1]
                ]
        return item

    def colour(self, record):
        return Colour(record.colour, self.new.palette[record.colour])

    def line(self, item, record, a, b, pen):
        longest = max(abs(p - q) for p, q in zip(a, b, strict=True))
        if longest and pen.dashes:
            # They're counted along whichever way the line mostly goes.
            pen.dashes = tuple(length * math.dist(a, b) / longest for length in pen.dashes)
        shape = Line([_plain(a), _plain(b)], pen)
        item.shapes = [shape]
        arrows = record.mode & (raw.RIGHT | raw.LEFT)
        level, upright = a[1:] == b[1:], (a[0], a[2]) == (b[0], b[2])
        if not arrows or level == upright:
            return  # the program only draws them on a line that's level or upright
        far = b > a if level else b[1] > a[1]
        ends = [bool(arrows & raw.LEFT), bool(arrows & raw.RIGHT)][:: 1 if far else -1]
        shape.ends = tuple("arrow" if end else "" for end in ends)
        shape.end_sizes = tuple(ARROW * self.dot if end else 0 for end in ends)
        item.drawn, item.worked_out = [Line(shape.places, pen)], True
        solid = Pen(colour=pen.colour)
        for tip, tail, there in zip((a, b), (b, a), ends, strict=True):
            if there:
                item.drawn.append(Line(_barbs(tip, tail, ARROW * self.dot), solid))

    def fill(self, record, colour):
        """What's in a rectangle or a circle, or None."""
        pattern = record.mode >> 3
        if record.mode & raw.STYLED or not record.mode & (raw.SOLID | raw.PATTERNED):
            return None
        if not pattern:
            return Fill(colour)
        rows = self.patterns[pattern]
        if record.mode & raw.SOLID:
            rows = rows.translate(tables.OPPOSITE)
        dots = sum(row.bit_count() for row in rows)
        return Fill(colour, cover=dots / 64, dots=tuple(rows))

    def filled(self, item, edge, record, pen, standing=False):
        """An area, which the program only shows the edge of if it's at an angle, or the edge if it isn't filled."""
        fill = self.fill(record, pen.colour)
        if not fill:
            item.shapes = [edge]
            return
        lined = record.kind == raw.RECTANGLE and record.mode & raw.OUTLINED
        inside = edge.points if isinstance(edge, Line) else edge
        item.shapes = [Area([inside], fill, pen if lined else None)]
        if record.turned or standing or not self.fills:
            item.drawn, item.worked_out = [edge], True

    def rectangle(self, item, record, a, b, pen):
        corners = [a, (b[0], a[1], a[2]), b, (a[0], b[1], b[2])]
        if a[0] == b[0]:
            corners = [a, (a[0], b[1], a[2]), b, (a[0], a[1], b[2])]
        elif a[1] == b[1]:
            corners = [a, (b[0], a[1], a[2]), b, (a[0], a[1], b[2])]
        self.filled(item, Line(list(map(_plain, corners)), pen, True), record, pen, a[2] != b[2])

    def ellipse(self, item, record, a, b, pen):
        """A circle or part of one. If the diagram was turned by a quarter, it can stand on its edge."""
        middle = tuple((p + q) / 2 for p, q in zip(a, b, strict=True))
        wide, high, deep = (abs(p - q) / 2 for p, q in zip(a, b, strict=True))
        standing = None
        if deep and not wide:
            wide, standing = deep, Place(middle, (0, 0, -1), (0, 1, 0), (1, 0, 0))
        elif deep and not high:
            high, standing = deep, Place(middle, (1, 0, 0), (0, 0, -1), (0, 1, 0))
        if standing:
            item.place = standing.inside(item.place) if item.place else standing
        start, end = (quarter * math.pi / 2 for quarter in SLICES[record.slice])
        centre = (0, 0) if standing else _plain(middle)
        whole = record.slice == 0
        if math.isclose(wide, high):
            shape = Arc(centre, wide, start, end, pen)
            item.word = "circle" if whole else "arc"
        else:
            shape = Ellipse(centre, (wide, high), 0, start, end, pen)
            item.word = "ellipse"
        item.shapes = [shape]
        if not wide or not high:
            item.drawn, item.worked_out = [], True
        elif item.word != "ellipse" and self.fill(record, pen.colour):
            edge = shape
            if not whole:
                ends = [(centre[0] + wide * math.cos(way), centre[1] + wide * math.sin(way)) for way in (end, start)]
                ends = [(*point, *centre[2:]) for point in ends]
                # Half of one is cut straight across, and a quarter goes to the middle.
                back = [ends[0], centre, ends[1]] if end - start < 2 else ends
                edge = Outline([shape, Line(back, pen)], pen, True)
            self.filled(item, edge, record, pen, standing is not None)
            if item.drawn:
                item.drawn = [shape]

    def box(self, item, record, a, b, pen):
        """One that you can see through, whose nearest side comes first."""
        near, far = max(a[2], b[2]), min(a[2], b[2])
        sides = [(a[0], a[1]), (b[0], a[1]), (b[0], b[1]), (a[0], b[1])]
        corners = [(*side, near) for side in sides] + [(*side, far) for side in sides]
        item.shapes = [Mesh(corners, [list(face) for face in FACES], pen)]

    def text(self, record, turn, pen):
        found = self.document.text(record)
        said = (found or b"").decode("cp437")
        x, y, z = turn.point(self.point(record.start))
        return [self.lettered(said, (x, y - UNDER * self.dot, z), record.mode & raw.LARGE, pen)] if said else []

    def lettered(self, said, place, large, pen, align="left"):
        name = letters.LARGE if large else letters.SMALL
        font = KNOWN[name]
        size = self.dot
        length = font.starts(said)[1] * size
        return Text(
            _plain(place), said, name, font.height * size, font.width * size, align=align, length=length, pen=pen
        )

    def size(self, ends, erased, turn, pen):
        """How long something is, which is written beside it."""
        a, b = (self.point(end) for end in ends)
        said = sizes.written(math.dist(*ends), self.view.units)
        level, upright = a[1:] == b[1:], (a[0], a[2]) == (b[0], b[2])
        flat = a[2] == b[2]
        middle = tuple((p + q) / 2 for p, q in zip(a, b, strict=True))
        if turn:
            middle = turn.point(middle)
        across, up = sizes.LEVEL if level else sizes.UPRIGHT if upright or not flat else sizes.SLOPING
        place = middle[0] + across * self.dot, middle[1] + up * self.dot, middle[2]
        text = self.lettered(said, place, False, pen, "right")
        text.length -= sum(letter in sizes.NARROW for letter in said) * self.dot
        item = drawing.Object(next(self.numbers), "dimension", visible=not erased, worked_out=True)
        # What it's on moves it, and it's still level then.
        item.place = undone(turn) if turn else None
        kind = "horizontal" if level else "vertical" if upright else "aligned"
        points = [turn.point(point) if turn else point for point in (a, b, a)]
        if flat and not turn:
            item.shapes = [Dimension(kind, named(("first", "second", "line"), list(map(_plain, points))), pen=pen)]
            item.drawn = [text]
        else:
            item.shapes, item.worked_out = [text], False
        return item


def _plain(point):
    """A point without its height if that's nothing."""
    return point if point[2] else point[:2]


def _barbs(tip, tail, size):
    way = [math.copysign(size, b - a) if a != b else 0 for a, b in zip(tip[:2], tail[:2], strict=True)]
    level = bool(way[0])
    found = []
    for side in (-size, size):
        x, y = (way[0], side) if level else (side, way[1])
        found.append(_plain((tip[0] + x, tip[1] + y, tip[2])))
    return [found[0], _plain(tip), found[1]]
