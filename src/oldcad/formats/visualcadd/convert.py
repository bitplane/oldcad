"""Turns what's in a Visual CADD file into a general drawing."""

import itertools
import math
import struct
from dataclasses import replace

from oldcad.formats.visualcadd import document as raw
from oldcad.formats.visualcadd import labels, tables
from oldcad.model import drawing
from oldcad.model.shapes import (
    BY_SYMBOL,
    Arc,
    Area,
    Bezier,
    Colour,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Lines,
    Marker,
    Outline,
    Pen,
    Place,
    Reference,
    Text,
    named,
)
from oldcad.shared import curves, hatching, looking, ruling

# Properties of an entity, and one of the drawing.
LOOK, LETTERS, INSERT, PATTERN, CLOSED = 33, 2, 9, 10, 32
COLOUR = 75  # where a text has the colour of its letters, and then its layer
RECOLOURED = 59  # where a copy of a symbol says that it's all in the colour of the copy
MEASURES = 12
KINDS = {
    raw.LINE: "line",
    raw.ARC: "arc",
    raw.CIRCLE: "circle",
    raw.ELLIPSE: "ellipse",
    raw.BEZIER: "curve",
    raw.POINT: "point",
    raw.INSERT: "symbol",
    raw.TEXT: "text",
    raw.LINEAR: "dimension",
    raw.ANGULAR: "dimension",
    raw.RADIAL: "dimension",
    raw.DIAMETER: "dimension",
    raw.FILL: "fill",
    raw.HATCH: "hatch",
    raw.ATTRIBUTE: "attribute",
    raw.CURVE: "curve",
    raw.ELLIPTIC: "arc",
    raw.CONTOUR: "contour",
    raw.CONTINUOUS: "curve",
    raw.LEADER: "leader",
}
DIMENSIONS = {raw.LINEAR: "linear", raw.ANGULAR: "angular", raw.RADIAL: "radial", raw.DIAMETER: "diameter"}
ALIGNS = {"C": "centre", "R": "right"}
INCH = 25.4  # in millimetres
DOT = 0.01  # inches that a dot in a line is long, so that it shows
BOLD = 600  # how heavy the letters of a bold font are, at least
FLATNESS = 1e-4  # how far from the edge of a hatch its lines can end, compared with its size
CLOSE = 1e-6  # how nearly a row of dashes starts where the last one does, compared with their length
MOST_LINES = 50000  # in one hatch
MOST_WORK = 5000000  # sides to look at, for all of the lines in one


def convert(document):
    return _Converter(document).run()


def string(data):
    return data.split(b"\0")[0].decode("cp1252", "replace")


def in_turn(lengths, size, on_paper):
    """The lengths of dashes and gaps in turn, from ones where the gaps are less than 0 and dots are 0."""
    dot = DOT if on_paper else sum(map(abs, lengths)) / 100
    parts = []
    for length in lengths:
        solid, length = length >= 0, abs(length) or dot
        if parts and parts[-1][0] == solid:
            parts[-1][1] += length
        else:
            parts.append([solid, length])
    if len(parts) % 2 and len(parts) > 1:
        parts[0][1] += parts.pop()[1]
    if len(parts) < 2:
        return ()
    if not parts[0][0]:
        parts.append(parts.pop(0))
    return tuple(length * size for _, length in parts)


def copy_of(entity):
    """The name of the symbol that something is a copy of, and whether all of it has the colour of the copy."""
    found = entity.find(INSERT)
    return (string(found.unpack("33s")).lower(), bool(found.unpack("B", RECOLOURED))) if found else ("", False)


def around(edges):
    """The corners of an area, and the middle of the box round them, which is where its pattern is measured from."""
    area = Area(edges, Fill())
    xs, ys = zip(*(point[:2] for points in curves.boundaries(area, math.inf) for point in points), strict=True)
    size = max(max(xs) - min(xs), max(ys) - min(ys))
    corners = [[point[:2] for point in points] for points in curves.boundaries(area, size * FLATNESS or 1)]
    xs, ys = zip(*(point for points in corners for point in points), strict=True)
    return corners, ((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2)


class _Converter:
    def __init__(self, document):
        self.document = document
        self.numbers = itertools.count(1)
        self.symbols = {}  # their numbers, by the names in the file and whether they have the colour of each copy
        self.recoloured = None  # it's True or False inside a symbol
        self.styles = {}

    def run(self):
        document = self.document
        measures = document.setting(MEASURES)
        way = measures.unpack("H", 10) if measures else 0
        unit = tables.MEASURES[way] if way < len(tables.MEASURES) else "in"
        self.size = 1 / tables.INCHES[unit]  # how many of the drawing's unit there are in an inch
        self.new = drawing.Drawing(
            "Visual CADD",
            [],
            unit,
            paper=tables.BLACK,
            palette=tables.PALETTE,
            source=document,
            problem=document.problem,
        )
        styles = {style.number: (style.dashes, style.kind == raw.REAL_SIZE) for style in document.line_types}
        for number, (lengths, real) in (({} if document.line_types else tables.STYLES) | styles).items():
            self.styles[number] = in_turn(lengths, self.size if real else INCH, not real), real
        self.patterns = {string(pattern.name).lower(): pattern for pattern in document.patterns}
        if document.header:
            self.new.objects = [self.object(entity) for symbol in document.symbols[:1] for entity in symbol.entities]
        else:
            self.definitions()
        self.new.objects += map(self.object, document.entities)
        self.layers()
        shown = document.setting(raw.VIEW) if not document.header else None
        if shown and len(shown.extra) >= 44:
            box = (length * self.size for length in struct.unpack_from("<4d", shown.extra, 12))
            looking.add(self.new, "", tuple(box), last=True)
        return self.new

    def definitions(self):
        """The symbols. One that has both copies in its own colours and in another is there twice."""
        known = {}
        for symbol in self.document.symbols:
            known.setdefault(string(symbol.name).lower(), symbol)
        left = [copy_of(entity) for entity in self.document.entities if entity.kind == raw.INSERT]
        used = set()
        while left:
            name, recoloured = left.pop()
            if name in known and (name, recoloured) not in used:
                used.add((name, recoloured))
                inside = (entity for entity in known[name].entities if entity.kind == raw.INSERT)
                # The copy on the outside decides it for the ones inside.
                left += [(copy_of(entity)[0], recoloured) for entity in inside]
        wanted = [(name, way) for name in known for way in (False, True) if (name, way) in used or not way]
        wanted = [(name, way) for name, way in wanted if way or (name, True) not in used or (name, False) in used]
        for version in wanted:
            self.symbols[version] = next(self.numbers)
        for version in wanted:
            symbol = known[version[0]]
            self.recoloured = version[1]
            inside = list(map(self.object, symbol.entities))
            name = string(symbol.name)
            self.new.symbols.append(
                drawing.Object(self.symbols[version], "symbol", name=name, children=inside, source=symbol)
            )
        self.recoloured = None

    def layers(self):
        """Only the ones that have something on them, or a name, or that are hidden."""
        stored = dict(enumerate(self.document.layers))
        used = {item.layer for item in self.new.everything() if item.layer is not None}
        used |= {number for number, layer in stored.items() if layer.name or not layer.shown}
        for number in sorted(used):
            layer = stored.get(number, raw.Layer())
            name = string(layer.name)
            colour = Colour(0, tables.WHITE)
            self.new.layers[number] = drawing.Layer(number, colour, name, bool(layer.shown), bool(layer.shown))

    def colour(self, number):
        if self.recoloured:
            return BY_SYMBOL
        return Colour(number, tables.PALETTE[number] if number < len(tables.PALETTE) else tables.WHITE)

    def pen(self, colour, style=0, weight=0, width=0):
        dashes, real = self.styles.get(style, ((), False))
        # The first two are as thin as each other on the screen.
        weight = {"width": width * self.size} if width > 0 else {"weight": max(1, weight)}
        name = "" if style in self.styles or not style else f"number {style}"
        return Pen(dashes=dashes, on_paper=bool(dashes) and not real, colour=self.colour(colour), name=name, **weight)

    def looks(self, entity):
        """The colour, layer, line type, weight and width of an entity."""
        found = entity.find(LOOK)
        if not found:
            return 0, None, 0, 0, 0
        colour, layer, *more = found.unpack("4H")
        if entity.kind == raw.TEXT and entity.find(LETTERS):
            # It has its own, which are the ones that count.
            colour, layer = entity.find(LETTERS).unpack("2H", COLOUR)
        return colour, layer, *more, found.unpack("f", 12)

    def object(self, entity):
        colour, layer, *more = self.looks(entity)
        pen = self.pen(colour, *more)
        shapes, drawn = self.shapes(entity, pen)
        kind = KINDS.get(entity.kind, "")
        if not kind:
            self.new.note("object-lost: There's a kind of object that oldcad doesn't know")
        return drawing.Object(
            next(self.numbers), kind, layer, shapes=shapes, drawn=drawn, worked_out=drawn is not None, source=entity
        )

    def shapes(self, entity, pen):
        """What an entity is, and the lines that it's drawn with if that's something else."""
        kind = entity.kind
        points = [(x * self.size, y * self.size) for x, y in entity.points]
        if kind == raw.POINT:
            return [Marker("point", points)], None
        if kind == raw.TEXT:
            return self.text(entity, points[0], pen), None
        if kind == raw.INSERT:
            return self.insert(entity, points[0], pen), None
        if kind in DIMENSIONS:
            return self.dimension(entity, points, pen)
        if kind == raw.LEADER:
            drawn = labels.leader(entity, points, self.size, pen)
            text = "\n".join(shape.text for shape in drawn if isinstance(shape, Text))
            return [Dimension("leader", named(("tip",), points), text=text, pen=pen)], drawn
        if kind == raw.FILL:
            return self.fill(entity, pen), None
        if kind == raw.HATCH:
            return self.hatch(entity, pen)
        if kind == raw.ATTRIBUTE:
            self.new.note("object-lost: An attribute isn't shown")
        return self.outline(entity, points, pen), None

    def outline(self, entity, points, pen):
        """A line or a curve, or nothing if it's something else."""
        kind = entity.kind
        if kind == raw.LINE:
            return [Line(points, pen)]
        if kind == raw.CONTOUR and len(points) > 1:
            closed = entity.find(CLOSED)
            return [Line(points, pen, bool(closed and closed.unpack("H")))]
        if kind == raw.CIRCLE:
            radius = math.dist(*points)
            return [Arc(points[0], radius, 0, math.tau, pen)] if radius else []
        if kind == raw.ARC:
            return [arc_through(*points, pen)]
        if kind in (raw.BEZIER, raw.CURVE, raw.CONTINUOUS) and len(points) > 3:
            return [Bezier(points[: len(points) - (len(points) - 1) % 3], pen)]
        if kind in (raw.ELLIPSE, raw.ELLIPTIC):
            return ellipse(points, pen)
        return []

    def text(self, entity, point, pen):
        found = entity.find(LETTERS)
        if not found:
            return []
        own, height, wide, angle, slant = found.unpack("3xB4d")
        weight, italic, align, font, spacing, line_spacing, proportional = found.unpack("HBxc32s6x2dB", 36)
        underlined, aspect = found.unpack("Bxf", 97)
        text = found.extra[4 : 4 + int.from_bytes(found.extra[2:4], "little")]
        text = string(text).replace("\r", "").rstrip("\n")
        height *= self.size
        if not text.strip() or not height > 0:
            return []
        font = string(font)
        wide = abs(wide * aspect) or 1
        pen = replace(pen, dashes=(), on_paper=False, name="")
        length = 0
        if own:
            proportional = bool(proportional)
            length = max(tables.width(row, font, spacing, proportional) for row in text.split("\n")) * height * wide
        else:
            line_spacing /= tables.CAPITAL
            height *= tables.CAPITAL
            slant = slant or math.radians(12) * bool(italic)
        return [
            Text(
                point,
                text,
                font,
                height,
                tables.LETTER * height * wide,
                angle,
                slant,
                ALIGNS.get(align.decode("latin-1").upper(), "left"),
                letter_spacing=spacing / tables.LETTER if own else 0,
                line_spacing=line_spacing,
                proportional=bool(proportional),
                underlined=bool(underlined) and not own,  # its own letters never are on the screen
                bold=weight >= BOLD and not own,
                pen=pen,
                length=length,
            )
        ]

    def insert(self, entity, point, pen):
        found = entity.find(INSERT)
        if not found:
            return []
        name, angle, across, up = found.unpack("33s3d")
        name = string(name)
        place = Place.at(point, (across, up), angle)
        recoloured = copy_of(entity)[1] if self.recoloured is None else self.recoloured
        return [Reference(name, place, self.symbols.get((name.lower(), recoloured)), pen.colour)]

    def dimension(self, entity, points, pen):
        label = labels.Label(entity, points, self.size, self.pen)
        drawn = label.draw()
        style = label.style
        radius = math.dist(*points[:2]) if entity.kind in (raw.RADIAL, raw.DIAMETER) else 0
        typed = style.strings[2].replace("\r", "").strip("\n") if style.typed else ""
        roles = {raw.LINEAR: ("first", "second", "line"), raw.ANGULAR: ("corner", "first", "second", "line")}
        roles = roles.get(entity.kind, ("centre", "edge", "towards"))
        roles += ("",) * (len(points) - len(roles))
        if entity.kind == raw.LINEAR:
            (x, y), length = points[0], math.dist(*points[:2]) or 1
            points.append((x + length * math.cos(label.angle), y + length * math.sin(label.angle)))
            roles += ("way",)
        return [Dimension(DIMENSIONS[entity.kind], named(roles, points), radius, typed, pen)], drawn

    def edges(self, entity, pen):
        """The boundaries of a filled area, as lists of points or closed shapes."""
        found = []
        for loop in entity.loops:
            sides = []
            for side in loop:
                points = [(x * self.size, y * self.size) for x, y in side.points]
                sides += self.outline(side, points, pen)
            if len(sides) == 1:
                (side,) = sides
                if isinstance(side, Line) and len(side.points) > 2:
                    found.append(side.points)
                elif (
                    isinstance(side, Arc)
                    and side.end - side.start == math.tau
                    or isinstance(side, Ellipse)
                    and side.end - side.start == math.tau
                ):
                    found.append(side)
                elif not isinstance(side, Line):
                    found.append(Outline([side], pen, True))
            elif sides:
                found.append(Outline(joined(sides), pen, True))
        return found

    def fill(self, entity, pen):
        edges = self.edges(entity, pen)
        return [Area(edges, Fill(pen.colour), Pen(colour=pen.colour))] if edges else []

    def hatch(self, entity, pen):
        """The families of lines in a hatch, and all of the lines, as those can start and stop anywhere."""
        found = entity.find(PATTERN)
        edges = self.edges(entity, pen)
        if not found or not edges:
            return [], None
        name, angle, scale = found.unpack("33s2d")
        # The pattern has a colour of its own too, which the program doesn't use.
        pen = Pen(colour=pen.colour)
        name = string(name)
        scale *= self.size
        drawn = [Line(edge, pen, True) if isinstance(edge, list) else replace(edge, pen=pen) for edge in edges]
        pattern = self.patterns.get(name.lower())
        if not pattern:
            self.new.note(f"fill-lost: The pattern {name} of a hatch isn't in the file")
            return [Area(edges, Fill(pen.colour, cover=0.25), pen)], None
        rules, lines = [], []
        corners, middle = around(edges)
        for strokes in pattern.strokes:
            spacing = abs(strokes.step[1] * scale)
            if not spacing:
                continue
            family = self.family(middle, strokes, angle, scale)
            rules.append(hatching.rule_of(family, pen))
            lines += self.strokes(corners, middle, strokes, angle, scale, MOST_LINES - len(lines))
        if lines:
            drawn.append(Lines(lines, pen))
        return [ruling.hatched(edges, *rules)] if rules else [], drawn

    def family(self, middle, strokes, angle, scale):
        cos, sin = math.cos(angle), math.sin(angle)
        x, y = (value * scale for value in strokes.start)
        start = middle[0] + x * cos - y * sin, middle[1] + x * sin + y * cos
        step, dashes = (tuple(value * scale for value in values) for values in (strokes.step, strokes.dashes))
        return hatching.Family(angle + strokes.angle, start, step, dashes)

    def strokes(self, corners, middle, strokes, angle, scale, most):
        """All of the lines of one family, measured from the middle of what they're in."""
        cos, sin = math.cos(angle), math.sin(angle)
        x, y = (value * scale for value in strokes.start)
        origin = middle[0] + x * cos - y * sin, middle[1] + x * sin + y * cos
        cos, sin = math.cos(angle + strokes.angle), math.sin(angle + strokes.angle)
        turned = [
            [
                ((x - origin[0]) * cos + (y - origin[1]) * sin, (y - origin[1]) * cos - (x - origin[0]) * sin)
                for x, y in points
            ]
            for points in corners
        ]
        along, across = (value * scale for value in strokes.step)
        heights = [y for points in turned for _, y in points]
        rows = sorted((min(heights) / across, max(heights) / across))
        if rows[1] - rows[0] > min(most, MOST_WORK / len(heights)):
            self.new.note("fill-lost: A hatch has too many lines to draw")
            return []
        lengths = [length * scale for length in strokes.dashes]
        repeat = sum(map(abs, lengths))
        dot = repeat / 100
        found = []
        for row in range(math.ceil(rows[0]), math.floor(rows[1]) + 1):
            for start, end in _cuts(turned, row * across):
                if not any(length < 0 for length in lengths) or not repeat:
                    pieces = [(start, end)]
                elif (end - start) / repeat * len(lengths) > most - len(found):
                    self.new.note("fill-lost: A hatch has too many lines to draw")
                    return []
                else:
                    pieces = _dashes(start, end, row * along, lengths, repeat, dot)
                y = row * across
                found += [
                    [(origin[0] + x * cos - y * sin, origin[1] + x * sin + y * cos) for x in piece] for piece in pieces
                ]
        return found


def _cuts(edges, height):
    """The parts of a level line that are in an area."""
    crossings = []
    for points in edges:
        for (ax, ay), (bx, by) in zip(points, [*points[1:], points[0]], strict=True):
            if (ay <= height) != (by <= height):
                crossings.append(ax + (bx - ax) * (height - ay) / (by - ay))
    crossings.sort()
    return zip(crossings[::2], crossings[1::2], strict=True)


def _dashes(start, end, first, lengths, repeat, dot):
    """The dashes between two places on a line, when one of them starts at `first`."""
    found = []
    place = first + math.floor((start - first) / repeat) * repeat
    while place < end:
        begin = place
        for length in lengths:
            long = max(abs(length), dot if not length else 0)
            if length >= 0 and place < end and place + long > start:
                found.append((max(place, start), min(place + long, end)))
            place += abs(length)
        if place <= begin:
            break
    return found


def arc_through(a, b, c, pen):
    """The arc through three points, or lines if they're in a row."""
    bx, by, cx, cy = b[0] - a[0], b[1] - a[1], c[0] - a[0], c[1] - a[1]
    cross = 2 * (bx * cy - by * cx)
    if abs(cross) <= 1e-9 * math.hypot(bx, by) * math.hypot(cx, cy):
        return Line([a, b, c], pen)
    b2, c2 = bx * bx + by * by, cx * cx + cy * cy
    x, y = (cy * b2 - by * c2) / cross, (bx * c2 - cx * b2) / cross
    centre, radius = (a[0] + x, a[1] + y), math.hypot(x, y)
    start, middle, end = (math.atan2(y - centre[1], x - centre[0]) for x, y in (a, b, c))
    turn = (end - start) % math.tau or math.tau
    if (middle - start) % math.tau > turn:
        turn -= math.tau
    return Arc(centre, radius, start, start + turn, pen)


def ellipse(points, pen):
    """An ellipse from the ends of its axes, or the part of it through three more points."""
    left, right, low, high = points[:4]
    centre = (left[0] + right[0]) / 2, (left[1] + right[1]) / 2
    radii = math.dist(left, right) / 2, math.dist(low, high) / 2
    if not all(radii):
        return [Line([left, right] if radii[0] else [low, high], pen)]
    angle = math.atan2(right[1] - left[1], right[0] - left[0])
    cos, sin = math.cos(angle), math.sin(angle)

    def way(point):
        x, y = point[0] - centre[0], point[1] - centre[1]
        return math.atan2((y * cos - x * sin) / radii[1], (x * cos + y * sin) / radii[0])

    if len(points) < 7:
        return [Ellipse(centre, radii, angle, 0, math.tau, pen)]
    start, middle, end = map(way, points[4:7])
    turn = (end - start) % math.tau or math.tau
    if (middle - start) % math.tau > turn:
        turn -= math.tau
    return [Ellipse(centre, radii, angle, start, start + turn, pen)]


def joined(sides):
    """The sides of an area, each turned so that it starts where the last one ended."""
    ends = [curves.flatten(side, math.inf) for side in sides]
    found = []
    last = None
    for number, (side, points) in enumerate(zip(sides, ends, strict=True)):
        first, end = points[0], points[-1]
        if last is None:
            after = ends[(number + 1) % len(ends)]
            turn = min(math.dist(first, after[0]), math.dist(first, after[-1])) < min(
                math.dist(end, after[0]), math.dist(end, after[-1])
            )
        else:
            turn = math.dist(last, end) < math.dist(last, first)
        found.append(_turned(side) if turn else side)
        last = first if turn else end
    return found


def _turned(side):
    if isinstance(side, (Arc, Ellipse)):
        return replace(side, start=side.end, end=side.start)
    return replace(side, points=side.points[::-1])
