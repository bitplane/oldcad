"""Turns what's in a SolveSpace file into the general model. It's all in millimetres, with its z up."""

import math

from oldcad.formats.solvespace import surface
from oldcad.model import drawing
from oldcad.model.drawing import Attribute, Constraint, Layer, Object
from oldcad.model.shapes import (
    Arc,
    Area,
    Bezier,
    Colour,
    Dimension,
    Fill,
    Line,
    Marker,
    Outline,
    Pen,
    Place,
    Text,
    named,
)
from oldcad.shared import arial, curves, triangles

PROGRAM = "SolveSpace"
PAPER = (0, 0, 0)
DOTS = 5  # to a millimetre, when what's measured in them is exported
SKETCH, FLAT_SKETCH, EXTRUDE, LATHE, ROTATE, TRANSLATE, IMPORT = 5000, 5001, 5100, 5101, 5200, 5201, 5300
GROUPS = {EXTRUDE: "extrude", LATHE: "lathe", ROTATE: "rotate", TRANSLATE: "translate", IMPORT: "import"}
POINT, LINE, CUBIC, LOOP, CIRCLE, ARC, TEXT = 101, 11000, 12000, 12001, 13000, 14000, 15000
WORDS = {LINE: "line", CUBIC: "cubic", LOOP: "closed cubic", CIRCLE: "circle", ARC: "arc", TEXT: "text"}
WORKPLANE = 10000
LENGTH, FROM_LINE, ALONG, DIAMETER, ANGLE, COMMENT = 30, 32, 34, 90, 120, 1000
# What else has to stay true, and the ones that are sizes.
RULES = {
    20: "same point", 30: "distance", 31: "distance", 32: "distance", 33: "distance", 34: "distance", 41: "on a plane",
    42: "on a line", 43: "on a plane", 50: "equal length", 51: "length ratio", 52: "equal length", 53: "equal distance",
    54: "equal angle", 55: "equal length", 56: "length difference", 60: "symmetric", 61: "symmetric", 62: "symmetric",
    63: "symmetric", 70: "middle", 80: "horizontal", 81: "vertical", 90: "diameter", 100: "on a circle",
    110: "same direction", 120: "angle", 121: "parallel", 122: "perpendicular", 123: "tangent", 124: "tangent",
    125: "tangent", 130: "equal radius", 200: "fixed",
}  # fmt: skip
SIZES = 30, 31, 32, 33, 34, 51, 56, 90, 120
# The looks that everything has without a style of its own.
WHITE, BROWN, GREEN, PINK = (255, 255, 255), (128, 76, 0), (26, 179, 26), (255, 26, 255)
EDGES = Pen(colour=Colour(rgb=(204, 204, 204)))
WIDTH, LETTERS = 1.5, 11.5  # in dots
ACROSS = 0.75  # how far it is from a letter to the next one, for each unit of its height
DERIVED = 0x80000000  # in the handle of what a group makes
FIRST_STYLE = 0x100
LEFT, RIGHT, BOTTOM, TOP = 1, 2, 4, 8
SOLID = 0  # the layer that it's on, as the groups are from 1
SMOOTH = math.pi / 4


def convert(document):
    """The drawing in a file."""
    return _Converter(document).run()


class _Converter:
    def __init__(self, document):
        self.document = document
        self.new = drawing.Drawing(PROGRAM, [], "mm", PAPER, up="z", problem=document.problem, source=document)
        self.group_of = {request.handle: request.link("group") for request in document.requests}
        self.last = document.groups[-1].handle if document.groups else 0

    def run(self):
        new, document = self.new, self.document
        for group in document.groups:
            number = group.handle
            colour = Colour(rgb=WHITE if number == self.last else BROWN)
            new.layers[number] = Layer(number, colour, group.values.get("name", ""), group.flag("visible"))
        points = {request.handle << 16 for request in document.requests if request.type == POINT}
        for handle, entity in document.entities.items():
            if entity.type in WORDS or handle in points:
                new.objects.append(self.entity(handle, entity, handle in points))
        new.objects[:0] = self.contours()
        for constraint in document.constraints:
            if item := self.constraint(constraint):
                new.objects.append(item)
        new.constraints = [self.rule(one) for one in document.constraints if one.type in RULES]
        new.objects += self.solid()
        return new

    # Where things are.

    def point(self, entity, number=0):
        found = self.document.entities.get(entity.link(f"point[{number}]"))
        return found.vector("actPoint") if found else (0.0, 0.0, 0.0)

    def plane(self, entity):
        """The ways that x and y go for something flat."""
        normal = self.document.entities.get(entity.link("normal"))
        return axes_of(normal.vector("actNormal", ("w", "vx", "vy", "vz")) if normal else (1, 0, 0, 0))

    def laid(self, shape, entity, origin):
        """A shape that was drawn flat round the origin, in the plane of something."""
        x, y, z = self.plane(entity)
        place = Place(origin, x, y, z)
        return curves.moved(shape, place, 0.01)

    # How things look.

    def pen(self, entity, group):
        style = self.document.styles.get(int(entity.values.get("style") or "0", 16))
        if not style:
            building = entity.flag("construction")
            colour = GREEN if building else WHITE if group == self.last else BROWN
            return Pen(WIDTH, colour=Colour(rgb=colour))
        return self.styled(style)

    def styled(self, style):
        width, real = style.number("width"), style.flag("widthAs")
        colour = surface.colour_of(int(style.values.get("color") or "0", 16))
        return Pen(colour=colour, width=width) if real else Pen(width, colour=colour)

    def shown(self, entity):
        style = self.document.styles.get(int(entity.values.get("style") or "0", 16))
        return not style or style.flag("visible")

    # What's in the drawing.

    def entity(self, handle, entity, is_point):
        group = (handle & ~DERIVED) >> 16 if handle & DERIVED else self.group_of.get(handle >> 16, 0)
        item = Object(handle, "point" if is_point else WORDS[entity.type], group, source=entity)
        item.visible = self.shown(entity)
        if entity.flag("construction"):
            item.attributes["construction"] = Attribute(True)
        pen = self.pen(entity, group)
        if is_point:
            item.shapes = [Marker("point", flat([entity.vector("actPoint")]))]
        else:
            shape = self.shape(entity, pen)
            item.shapes = [shape] if shape else []
        return item

    def shape(self, entity, pen):
        kind = entity.type
        if kind == LINE:
            return Line(flat([self.point(entity), self.point(entity, 1)]), pen)
        if kind in (CUBIC, LOOP):
            count = sum(name.startswith("point[") for name in entity.values)
            points = [self.point(entity, number) for number in range(count)]
            return Bezier(flat(through(points, kind == LOOP)), pen)
        centre = self.point(entity)
        x, y, _ = self.plane(entity)
        if kind == CIRCLE:
            size = self.document.entities.get(entity.link("distance"))
            return self.laid(
                Arc((0, 0), size.number("actDistance") if size else 0, 0, math.tau, pen=pen), entity, centre
            )
        if kind == ARC:
            ways = [[a - b for a, b in zip(self.point(entity, number), centre, strict=True)] for number in (1, 2)]
            start, end = (math.atan2(triangles.dot(way, y), triangles.dot(way, x)) for way in ways)
            turn = (end - start) % math.tau or math.tau
            return self.laid(Arc((0, 0), math.hypot(*ways[0]), start, start + turn, pen=pen), entity, centre)
        # A text goes along from two points at its start, which are as far from each other as it's high.
        top, bottom = centre, self.point(entity, 1)
        way = [a - b for a, b in zip(top, bottom, strict=True)]
        height = math.hypot(*way)
        text = entity.values.get("str", "")
        if not text or not height:
            return None
        angle = math.atan2(triangles.dot(way, y), triangles.dot(way, x)) - math.pi / 2
        font = entity.values.get("font", "").rpartition(".")[0]
        length = arial.width(text) * height / arial.CAPITAL if font.lower() == "arial" else 0
        return self.laid(Text((0, 0), text, font, height, angle=angle, length=length, pen=pen), entity, bottom)

    def contours(self):
        """Areas in the styles that fill what they close."""
        for number, style in self.document.styles.items():
            if not style.flag("filled"):
                continue
            by_group = {}
            for item in self.new.objects:
                styled = int(item.source.values.get("style") or "0", 16) == number
                if styled and item.visible and item.shapes and not isinstance(item.shapes[0], (Marker, Text)):
                    by_group.setdefault(item.layer, []).append(item.shapes[0])
            fill = Fill(surface.colour_of(int(style.values.get("fillColor") or "0", 16)))
            for group, shapes in by_group.items():
                if edges := _closed(shapes):
                    yield Object(number, "filled contour", group, shapes=[Area(edges, fill)], source=style)

    def solid(self):
        found = surface.meshes(self.document, EDGES, SMOOTH)
        group = next((group for group in reversed(self.document.groups) if group.type in GROUPS), None)
        if not found or not group:
            return []
        # It shows even if the group that it's from doesn't.
        self.new.layers[SOLID] = Layer(SOLID, Colour(rgb=WHITE), "solid")
        item = Object(group.handle | DERIVED, "solid", SOLID, shapes=found, name=group.values.get("name", ""))
        item.source = group
        for made in self.document.groups:
            if made.type in GROUPS:
                item.recipe.append(drawing.Step(GROUPS[made.type], [], _settings(made)))
        return [item]

    # Measurements and comments.

    def rule(self, constraint):
        """What it keeps true. A point of something stands for all of it."""
        names = "ptA", "ptB", "entityA", "entityB", "entityC", "entityD"
        links = [link for link in map(constraint.link, names) if link]
        known = {item.id for item in self.new.objects}
        whole = (link if link in known else link & ~0xFFFF for link in links)
        value = constraint.number("valA") if constraint.type in SIZES else None
        if constraint.type == ANGLE:
            value = math.radians(value)
        objects = [number for number in dict.fromkeys(whole) if number in known]
        return Constraint(RULES[constraint.type], objects, value, source=constraint)

    def constraint(self, constraint):
        kind, entities = constraint.type, self.document.entities
        offset = constraint.vector("disp.offset")
        style = self.document.styles.get(int(constraint.values.get("disp.style") or "0", 16))
        pen = self.styled(style) if style else Pen(colour=Colour(rgb=PINK))
        item = Object(constraint.handle, "comment", constraint.link("group"), source=constraint)
        item.visible = not style or style.flag("visible")
        if kind == COMMENT:
            item.shapes = [self.comment(constraint, style, pen, offset)]
            return item
        points = [
            entities[link].vector("actPoint") for link in map(constraint.link, ("ptA", "ptB")) if link in entities
        ]
        of = [entities[link] for link in map(constraint.link, ("entityA", "entityB")) if link in entities]
        shape = None
        if kind == LENGTH and len(points) == 2:
            label = _plus(_middle(*points), offset)
            shape = Dimension("aligned", named(("first", "second", "line"), flat([*points, label])), pen=pen)
        elif kind == FROM_LINE and points and of and of[0].type == LINE:
            foot = _foot(points[0], self.point(of[0]), self.point(of[0], 1))
            label = _plus(_middle(points[0], foot), offset)
            shape = Dimension("aligned", named(("first", "second", "line"), flat([points[0], foot, label])), pen=pen)
        elif kind == ALONG and len(points) == 2 and of and of[0].type == LINE:
            one, two = self.point(of[0]), self.point(of[0], 1)
            label = _plus(_middle(*points), offset)
            way = _plus(points[0], [b - a for a, b in zip(one, two, strict=True)])
            shape = Dimension("along", named(("first", "second", "line", "way"), flat([*points, label, way])), pen=pen)
        elif kind == DIAMETER and of and of[0].type in (CIRCLE, ARC):
            shape = self.diameter(of[0], constraint, offset, pen)
        elif kind == ANGLE and len(of) == 2 and all(line.type == LINE for line in of):
            shape = self.angle(of, constraint.flag("other"), offset, pen)
        if not shape:
            return None
        if constraint.flag("reference"):
            item.attributes["reference"] = Attribute(True)
        item.word, item.shapes = "dimension", [shape]
        return item

    def diameter(self, circle, constraint, offset, pen):
        centre, radius = self.point(circle), abs(constraint.number("valA")) / 2
        if not radius:
            return None
        x, _, _ = self.plane(circle)
        away = math.hypot(*offset)
        way = [value / away for value in offset] if away > 1e-9 else x
        ends = [tuple(c + sign * radius * w for c, w in zip(centre, way, strict=True)) for sign in (1, -1)]
        points = flat([centre, *ends, _plus(centre, offset)])
        return Dimension("diameter", named(("centre", "edge", "far", ""), points), radius, pen=pen)

    def angle(self, lines, other, offset, pen):
        (a, b), (c, d) = ((self.point(line), self.point(line, 1)) for line in lines)
        corner = _crossing(a, b, c, d)
        if not corner:
            return None
        one, two = ([q - p for p, q in zip(*ends, strict=True)] for ends in ((a, b), (c, d)))
        if other:
            one = [-value for value in one]
        first, second = _plus(corner, one), _plus(corner, two)
        away = math.hypot(*offset) or min(math.hypot(*one), math.hypot(*two)) / 2
        half = [p / math.hypot(*one) + q / math.hypot(*two) for p, q in zip(one, two, strict=True)]
        size = math.hypot(*half)
        if size < 1e-9:
            return None
        line = tuple(c + away * value / size for c, value in zip(corner, half, strict=True))
        points = flat([corner, first, second, line])
        return Dimension("angle", named(("corner", "first", "second", "line"), points), pen=pen)

    def comment(self, constraint, style, pen, offset):
        plane = self.document.entities.get(constraint.link("workplane"))
        height = (style.number("textHeight") if style else 0) or LETTERS
        origin = int(style.values.get("textOrigin") or "0", 16) if style else 0
        text = constraint.values.get("comment", "")
        align = "left" if origin & LEFT else "right" if origin & RIGHT else "centre"
        vertical = "baseline" if origin & BOTTOM else "top" if origin & TOP else "middle"
        self.new.note("scale-info: The comments are as big as when a millimetre is 5 dots, as they stay the same size")
        angle = math.radians(style.number("textAngle")) if style else 0
        high = height / DOTS
        drop = {"baseline": 0, "middle": high / 2, "top": high}[vertical]
        at = drop * math.sin(angle), -drop * math.cos(angle)
        shape = Text(at, text, height=high, width=high * ACROSS, angle=angle, align=align, pen=pen)
        return self.laid(shape, plane or constraint, offset)


def axes_of(quaternion):
    """The ways that x, y and z go after a turn."""
    w, a, b, c = quaternion
    size = math.sqrt(w * w + a * a + b * b + c * c) or 1
    w, a, b, c = (value / size for value in (w, a, b, c))
    return (
        (w * w + a * a - b * b - c * c, 2 * (a * b + w * c), 2 * (a * c - w * b)),
        (2 * (a * b - w * c), w * w - a * a + b * b - c * c, 2 * (b * c + w * a)),
        (2 * (a * c + w * b), 2 * (b * c - w * a), w * w - a * a - b * b + c * c),
    )


def flat(points):
    """Points without their heights, if none of them has any."""
    return [tuple(point[:2]) for point in points] if not any(point[2] for point in points) else list(points)


def through(points, closed):
    """The Bézier curves through some points, or the points themselves if there are only four of an open one.

    The second and the last but one of an open one aren't on it, but pull on its ends.
    """
    if not closed and len(points) == 4:
        return points
    if closed:
        on, count = points, len(points)
        sides = [[3 * (b - a) for a, b in zip(on[n - 1], on[(n + 1) % count], strict=True)] for n in range(count)]
        ways = _round(sides)
        on, ways = [*on, on[0]], [*ways, ways[0]]
    else:
        on = [points[0], *points[2:-2], points[-1]]
        first = [3 * (b - a) for a, b in zip(points[0], points[1], strict=True)]
        last = [3 * (b - a) for a, b in zip(points[-2], points[-1], strict=True)]
        sides = [[3 * (b - a) for a, b in zip(on[n - 1], on[n + 1], strict=True)] for n in range(1, len(on) - 1)]
        if sides:
            sides[0] = [a - b for a, b in zip(sides[0], first, strict=True)]
            sides[-1] = [a - b for a, b in zip(sides[-1], last, strict=True)]
        ways = [first, *_solved(sides), last]
    found = [on[0]]
    for a, b, way, after in zip(on, on[1:], ways, ways[1:], strict=False):
        found += [
            tuple(p + w / 3 for p, w in zip(a, way, strict=True)),
            tuple(p - w / 3 for p, w in zip(b, after, strict=True)),
            tuple(b),
        ]
    return found


def _solved(sides):
    """What x is if each one, four times over, and the ones beside it add up to these."""
    found, shares = [], []
    for side in sides:
        share = 1 / (4 - (shares[-1] if shares else 0))
        before = found[-1] if found else [0] * len(side)
        shares.append(share)
        found.append([(value - old) * share for value, old in zip(side, before, strict=True)])
    for number in range(len(found) - 2, -1, -1):
        found[number] = [a - shares[number] * b for a, b in zip(found[number], found[number + 1], strict=True)]
    return found


def _round(sides):
    """The same, where the first and the last are beside each other."""
    count, found = len(sides), [list(side) for side in sides]
    if count < 3:
        return [[0.0] * 3 for _ in sides]
    found = [[value / 6 for value in side] for side in sides]
    for _ in range(60):  # which gets at least twice as close each time
        found = [
            [(s - p - q) / 4 for s, p, q in zip(sides[n], found[n - 1], found[(n + 1) % count], strict=True)]
            for n in range(count)
        ]
    return found


def _closed(shapes):
    """The shapes that close something, each as the edge of an area."""
    found = [shape for shape in shapes if isinstance(shape, Arc) and abs(shape.end - shape.start) >= math.tau - 1e-9]
    left = []
    for shape in shapes:
        if shape not in found:
            ends = curves.flatten(shape, 0.01)
            (found if math.dist(ends[0], ends[-1]) < 1e-4 else left).append(shape)
    parts = [(shape, curves.flatten(shape, 0.01)) for shape in left]
    while parts:
        shape, line = parts.pop(0)
        chain, start, end = [shape], line[0], line[-1]
        while math.dist(start, end) >= 1e-4:
            after = next((part for part in parts if min(math.dist(part[1][n], end) for n in (0, -1)) < 1e-4), None)
            if not after:
                break
            parts.remove(after)
            chain.append(after[0])
            end = after[1][-1] if math.dist(after[1][0], end) < 1e-4 else after[1][0]
        else:
            if all(isinstance(shape, Line) for shape in chain):
                found.append([_start(one, after) for one, after in zip(chain, [*chain[1:], chain[0]], strict=True)])
            else:
                found.append(Outline(chain, closed=True))
    return found


def _start(line, after):
    """The end of a line that isn't where the next one meets it."""
    a, b = line.points
    return a if min(math.dist(b, point) for point in after.points) < 1e-4 else b


def _settings(group):
    found = {}
    if count := group.number("valA"):
        found["copies"] = int(count)
    if group.type == IMPORT:
        found["file"] = group.values.get("impFileRel", "")
        found["scale"] = group.number("scale", 1)
    found["way"] = ("union", "difference", "assemble")[min(2, int(group.number("meshCombine")))]
    return found


def _plus(point, offset):
    return tuple(a + b for a, b in zip(point, offset, strict=True))


def _middle(a, b):
    return tuple((p + q) / 2 for p, q in zip(a, b, strict=True))


def _foot(point, a, b):
    """The nearest place to a point that's in line with two others."""
    way = [q - p for p, q in zip(a, b, strict=True)]
    size = triangles.dot(way, way) or 1
    along = triangles.dot(way, [q - p for p, q in zip(a, point, strict=True)]) / size
    return tuple(p + along * w for p, w in zip(a, way, strict=True))


def _crossing(a, b, c, d):
    """Where two lines cross, or the nearest to it on the first one."""
    one, two, off = ([q - p for p, q in zip(*ends, strict=True)] for ends in ((a, b), (c, d), (a, c)))
    aa, bb, ab = triangles.dot(one, one), triangles.dot(two, two), triangles.dot(one, two)
    size = aa * bb - ab * ab
    if size <= 1e-12 * aa * bb:
        return None
    along = (triangles.dot(off, one) * bb - triangles.dot(off, two) * ab) / size
    return tuple(p + along * w for p, w in zip(a, one, strict=True))
