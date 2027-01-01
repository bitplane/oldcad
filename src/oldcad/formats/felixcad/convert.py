"""Turns a FelixCAD file into a general drawing."""

import itertools
import math
import re
from dataclasses import replace

from oldcad.formats.felixcad import document as raw
from oldcad.formats.felixcad import tables
from oldcad.model import drawing
from oldcad.model.shapes import (
    BY_LAYER,
    BY_SYMBOL,
    Arc,
    Area,
    BSpline,
    Colour,
    Dimension,
    Fill,
    Line,
    Lines,
    Marker,
    Outline,
    Pen,
    Place,
    Reference,
    Text,
)
from oldcad.model.solids import Extrusion, Mesh
from oldcad.shared import curves, geometry
from oldcad.shared.facing import has_depth

DIMENSIONS = ("turned", "aligned", "angle", "diameter", "radius", "angle", "ordinate")
MODEL, LAYOUT = 1, 2  # the numbers of the views. Each window on the layout has one after them
STRAIGHT = 1e-9  # a side that bends less than this doesn't
MOST_DASHES = 20000  # in one object
MOST_COPIES = 10000  # of a part in rows and columns
INCHES = 50  # that a sheet can be across, before it's more likely to be in millimetres
SIGN = re.compile(r"%%(?:(\d{3})|(.))")


def convert(document, tolerant=False):
    return _Maker(document, tolerant).run()


def tilted(direction):
    """The place for something flat that looks in a direction. The program works out its x axis from that."""
    x, y, z = direction
    size = math.hypot(x, y, z)
    if not size or not x and not y and z > 0:
        return None
    x, y, z = x / size, y / size, z / size
    # Something that's nearly level gets its x axis from the y axis, as there's none to get from the z axis.
    across = (z, 0, -x) if abs(x) < 1 / 64 and abs(y) < 1 / 64 else (-y, x, 0)
    size = math.hypot(*across)
    a, b, c = (length / size for length in across)
    return Place((0, 0, 0), (a, b, c), (y * c - z * b, z * a - x * c, x * b - y * a), (x, y, z))


def facing(direction, twist=0, target=(0, 0, 0)):
    """How to turn a drawing to look at it from a direction."""
    x, y, z = direction
    size = math.hypot(x, y, z) or 1
    x, y, z = x / size, y / size, z / size
    level = math.hypot(x, y)
    right = (-y / level, x / level, 0) if level > 1e-9 else (1, 0, 0)
    up = y * right[2] - z * right[1], z * right[0] - x * right[2], x * right[1] - y * right[0]
    if level <= 1e-9:
        up = (0, 1 if z >= 0 else -1, 0)
    cos, sin = math.cos(twist), math.sin(twist)
    right, up = (
        tuple(cos * a - sin * b for a, b in zip(right, up, strict=True)),
        tuple(sin * a + cos * b for a, b in zip(right, up, strict=True)),
    )
    turn = Place((0, 0, 0), *zip(right, up, (x, y, z), strict=True))
    return Place(tuple(-length for length in turn.point(tuple(target))), turn.x, turn.y, turn.z)


def flat(point):
    """A point without its height, if that's 0."""
    return tuple(point[:2]) if len(point) == 3 and not point[2] else tuple(point)


def flat_line(points):
    """The same for several, which all have a height if one has."""
    return [tuple(point) for point in points] if any(point[2] for point in points) else [point[:2] for point in points]


def triples(values):
    return [tuple(values[place : place + 3]) for place in range(0, len(values), 3)]


def bulging(start, end, bulge, pen):
    """An arc between two points, whose bulge is how high it is for half its length. It's to the right if it's over 0."""
    across, up = end[0] - start[0], end[1] - start[1]
    along = math.hypot(across, up)
    if not along or abs(bulge) < STRAIGHT:
        return Line([start, end], pen)
    away = (1 - bulge * bulge) / (4 * bulge)
    centre = (start[0] + end[0]) / 2 - up * away, (start[1] + end[1]) / 2 + across * away
    first = math.atan2(start[1] - centre[1], start[0] - centre[0])
    radius = along * (1 + bulge * bulge) / (4 * abs(bulge))
    return Arc((*centre, *start[2:]), radius, first, first + 4 * math.atan(bulge), pen)


def written(text):
    """What a text says, and which of its letters are underlined."""
    letters, lines = [], []
    place, line = 0, None
    for found in SIGN.finditer(text):
        letters += text[place : found.start()]
        place = found.end()
        number, sign = found.group(1), (found.group(2) or "").lower()
        if number:
            letters.append(bytes([int(number) & 255]).decode("cp1252", "replace"))
        elif sign == "u":
            if line is not None:
                lines.append((line, len(letters)))
            line = len(letters) if line is None else None
        elif sign == "%":
            letters.append("%")
        elif sign in tables.SIGNS:
            letters.append(tables.SIGNS[sign])
        elif sign != "o":
            letters += found.group()
    letters += text[place:]
    if line is not None:
        lines.append((line, len(letters)))
    return "".join(letters), [(start, end) for start, end in lines if end > start]


class _Maker:
    def __init__(self, document, tolerant):
        self.document = document
        self.settings = document.settings
        self.tolerant = tolerant
        self.next = 1
        self.styles = {style.name.upper(): style for style in document.styles}
        self.line_types = {kind.index: kind for kind in document.line_types}
        self.layers = {layer.index: layer for layer in document.layers}
        self.symbols = {}
        self.handles = {}
        self.scale = self.settings.get("LTSCALE", 1) or 1

    def run(self):
        document = self.document
        # A part can use one that comes after it, so they all need a number first.
        symbols = []
        for part in document.parts:
            symbol = drawing.Object(self.number(), "part", name=part.name, source=part)
            self.symbols.setdefault(part.name.upper(), symbol)
            symbols.append(symbol)
        for symbol, part in zip(symbols, document.parts, strict=True):
            if part.file is not None:
                symbol.attributes["file"] = drawing.Attribute(part.file, "file")
                continue
            symbol.children = [self.object(entity, True) for entity in part.entities]
        objects = [self.object(entity) for entity in document.entities]
        self.hatches(objects)
        made = drawing.Drawing(
            program="FelixCAD",
            objects=objects,
            unit="in" if self.settings.get("LUNITS") in (3, 4) else "",  # feet and inches
            paper=tables.PAPER,
            layers={layer.index + 1: self.layer(layer) for layer in document.layers},
            symbols=symbols,
            groups=self.groups(),
            palette=tables.COLOURS,
            problem=document.problem,
            source=document,
        )
        self.views(made)
        return made

    def number(self):
        self.next += 1
        return self.next - 1

    def layer(self, layer):
        shown = layer.colour >= 0 and not layer.status & 1
        return drawing.Layer(layer.index + 1, Colour(abs(layer.colour)), layer.name, shown, shown)

    def groups(self):
        found = []
        for group in self.document.groups:
            members = [self.handles[handle] for handle in group.handles if handle in self.handles]
            found.append(drawing.Group(group.name, members))
        return found

    def hatches(self, objects):
        """Join each hatch to its outlines."""
        for item in objects:
            hatch = _hatch_of(item.source)
            if not hatch:
                continue
            item.kind = "hatch"
            outlines = [self.handles[handle] for handle in hatch.pop("outlines") if handle in self.handles]
            item.recipe = [drawing.Step("hatch", outlines, hatch)]

    def views(self, made):
        """What the screen showed, if it's more than the flat drawing."""
        windows = [entity for entity in self.document.entities if entity.kind == raw.VIEWPORT]
        paper = any(entity.get("paper") for entity in self.document.entities)
        on_layout = paper and not self.settings.get("TILEMODE", 1)
        screen = self.document.screen or raw.Screen()
        turn = facing(screen.direction, math.radians(screen.twist))
        level = turn == Place()
        if level and not paper and not any(map(has_depth, made.walk())):
            return
        for item in made.objects:
            item.view = LAYOUT if item.source.get("paper") else MODEL
        made.views[MODEL] = drawing.View("model", turn=turn, open=not on_layout)
        if not paper:
            return
        made.views[LAYOUT] = layout = drawing.View("layout", open=on_layout)
        if not on_layout:
            return
        made.sheet = sheet = self.sheet(made)
        left, bottom = self.corner
        layout.unit, layout.origin = sheet.unit, (-left, -bottom)
        for window in windows:
            # The first is the window that shows the layout itself.
            if window["number"] == 1 or not window["status"] or not window["height"] or not window["view height"]:
                continue
            wide, high = window["width"], window["height"]
            scale = window["view height"] / high
            middle = window["view centre"]
            made.views[max(made.views) + 1] = drawing.View(
                f"window {window['number']}",
                (wide * scale, high * scale),
                sheet.unit,
                scale,
                origin=(wide * scale / 2 - middle[0], high * scale / 2 - middle[1]),
                corner=(window["centre"][0] - wide / 2 - left, window["centre"][1] - high / 2 - bottom),
                ratio=scale,
                turn=facing(window["direction of view"], math.radians(window["twist"]), window["target"]),
                same_as=MODEL,
            )

    def sheet(self, made):
        """The paper goes from one limit to the other, or round what's on it if that's more."""
        low, high = self.settings.get("PLIMMIN", (0, 0)), self.settings.get("PLIMMAX", (0, 0))
        points = []
        for item in made.objects:
            for shape in item.shapes if item.view == LAYOUT and item.visible else []:
                points += shape.points if isinstance(shape, Line) else []
        xs, ys = ([point[axis] for point in points] for axis in (0, 1))
        fits = all(low[0] <= x <= high[0] for x in xs) and all(low[1] <= y <= high[1] for y in ys)
        if points and (not fits or high[0] <= low[0] or high[1] <= low[1]):
            edge = max(max(xs) - min(xs), max(ys) - min(ys)) / 40
            low, high = (min(xs) - edge, min(ys) - edge), (max(xs) + edge, max(ys) + edge)
        self.corner = low
        size = tuple((b - a) if b > a else 1 for a, b in zip(low, high, strict=True))
        return drawing.Sheet("layout", size, "in" if max(size) <= INCHES else "mm")

    def object(self, entity, in_part=False):
        """What an entity is."""
        index = entity.get("layer", 0)
        item = drawing.Object(
            id=self.number(),
            kind=raw.KINDS[entity.kind],
            # What's on the first layer of a part goes on whichever layer the part is on.
            layer=None if in_part and not index else index + 1,
            source=entity,
        )
        self.handles.setdefault(entity["handle"], item.id)
        pen = Pen(colour=colour_of(entity), dashes=self.dashes(entity))
        make = getattr(self, raw.KINDS[entity.kind].replace(" ", "_").lower().replace("3d", "deep"))
        make(entity, item, pen)
        item.attributes |= {
            name: drawing.Attribute(values) for name, values in _extras(entity).items() if name != "FCAD"
        }
        if entity.kind == raw.DEFINITION and in_part:
            item.visible = False  # each copy of the part has its own
        return item

    def dashes(self, entity):
        """The lengths of the dashes and gaps in a line, by turns."""
        index = entity.get("line type", raw.BY_LAYER)
        if index >= raw.BY_PART:
            # Nobody can say yet what layer a part will be on, so what's in it has the line type of its own.
            layer = self.layers.get(entity.get("layer", 0))
            index = layer.line_type if layer else 0
        kind = self.line_types.get(index)
        if not kind or not any(kind.dashes):
            return ()
        lengths = []
        for length in kind.dashes:
            gap = length < 0
            if gap == len(lengths) % 2:
                lengths.append(abs(length) * self.scale)
            elif lengths:
                lengths[-1] += abs(length) * self.scale
            else:
                lengths += [0, abs(length) * self.scale]
        return tuple(lengths)

    def solid(self, item, entity, shape):
        """Add a shape, which can be pushed along to give it some depth."""
        thick = entity.get("thickness", 0)
        item.shapes.append(Extrusion(shape, (0, 0, thick), shape.pen) if thick else shape)
        if shape.pen.dashes and not thick:
            item.drawn = dashed(shape)
            item.worked_out = item.drawn is not None

    def tilt(self, item, entity):
        item.place = tilted(entity.get("direction", (0, 0, 1)))

    # One of these for each kind of entity.

    def point(self, entity, item, pen):
        at, thick = entity["at"], entity.get("thickness", 0)
        item.shapes = [Marker("point", [flat(at)])]
        if thick:
            x, y, z = (tilted(entity.get("direction", (0, 0, 1))) or Place()).z
            item.shapes.append(Line([at, (at[0] + x * thick, at[1] + y * thick, at[2] + z * thick)], pen))
        style, size = self.settings.get("PDMODE", 0), self.settings.get("PDSIZE", 0)
        pen = Pen(colour=pen.colour)
        item.drawn = [*point_sign(flat(at), style, abs(size) / 2, pen), *item.shapes[1:]]
        item.worked_out = True

    def line(self, entity, item, pen):
        start, end = entity["start"], entity["end"]
        shape = Line(flat_line([start, end]), pen)
        thick = entity.get("thickness", 0)
        if thick:
            way = tilted(entity.get("direction", (0, 0, 1))) or Place()
            shape = Extrusion(shape, tuple(length * thick for length in way.z), pen)
            item.shapes = [shape]
        else:
            self.solid(item, entity, shape)

    def circle(self, entity, item, pen):
        self.tilt(item, entity)
        self.solid(item, entity, Arc(flat(entity["centre"]), entity["radius"], 0, math.tau, pen))

    def arc(self, entity, item, pen):
        self.tilt(item, entity)
        start, end = math.radians(entity["start"]), math.radians(entity["end"])
        end += math.tau * math.ceil((start - end) / math.tau) if end <= start else 0
        self.solid(item, entity, Arc(flat(entity["centre"]), entity["radius"], start, end, pen))

    def face(self, entity, item, pen):
        self.tilt(item, entity)
        a, b, c, d = triples(entity["corners"])
        # The last two are the other way round, so that the corners go in a Z.
        corners = [p for p, q in zip([a, b, d, c], [None, a, b, d], strict=True) if p != q]
        corners = flat_line(corners)
        item.shapes = [Area([corners], Fill(pen.colour), Pen(colour=pen.colour))]
        if entity.get("thickness"):
            self.solid(item, entity, Line(corners, Pen(colour=pen.colour), True))

    def deep_face(self, entity, item, pen):
        corners, hidden = triples(entity["corners"]), entity["hidden"]
        item.shapes = [mesh(corners, [[(place, not hidden >> place & 1) for place in range(4)]], pen)]

    def text(self, entity, item, pen):
        self.tilt(item, entity)
        item.shapes = self.words(entity, entity["text"], pen)

    def attribute_definition(self, entity, item, pen):
        self.tilt(item, entity)
        item.name = entity["tag"]
        item.attributes = {
            name: drawing.Attribute(entity[name]) for name in ("text", "prompt", "switches") if entity[name]
        }
        item.shapes = self.words(entity, entity["tag"], pen)

    def words(self, entity, text, pen, place=None):
        """A text, and any lines under it."""
        style = self.styles.get(entity["style"].upper())
        font = tables.font_name(style.font) if style else "TXT"
        text, lines = written(text)
        height, wide = entity["height"], entity["height"] * entity["width"]
        angle, turned = math.radians(entity["angle"]), entity["turned"]
        across, up = entity["across"], entity["up"]
        # The start is always there, and the point that the user gave only counts if it isn't that.
        align = {1: "centre", 2: "right"}.get(across, "left") if not up else "left"
        at = entity["at"] if align == "left" else entity["aligned at"]
        size = -1 if turned & 2 else 1
        pen = Pen(colour=pen.colour)
        shape = Text(
            flat(at),
            text,
            font,
            height,
            tables.LETTER * wide,
            angle + (math.pi if turned & 2 else 0),
            math.radians(entity["slant"]),
            align,
            mirrored=turned in (2, 4),
            pen=pen,
            length=tables.length_of(text, font) * wide,
        )
        start = Place.at(entity["at"], (size * wide, -height if turned & 4 else height), angle)
        found = [shape]
        for first, last in lines:
            ends = tables.length_of(text[:first] + " ", font) - tables.length_of(" ", font), 0
            ends = ends[0] - tables.GAP / 2, tables.length_of(text[:last], font) + tables.GAP / 2
            found.append(Line([flat(start.point((x, -tables.UNDERLINE, 0))) for x in ends], pen))
        return found

    def part(self, entity, item, pen):
        way = tilted(entity.get("direction", (0, 0, 1))) or Place()
        scale = entity.get("x scale", 1.0), entity.get("y scale", 1.0)
        place = Place.at(entity["at"], scale, math.radians(entity.get("angle", 0)))
        place = Place(place.origin, place.x, place.y, (0, 0, entity.get("z scale", 1.0)))
        symbol = self.symbols.get(entity["part"].upper())
        target = symbol.id if symbol and symbol.source.file is None else None
        columns, rows = max(1, entity.get("columns", 1)), max(1, entity.get("rows", 1))
        columns, rows = min(columns, MOST_COPIES), min(rows, max(1, MOST_COPIES // columns))
        level = Place.at((0, 0), angle=math.radians(entity.get("angle", 0)))
        for row in range(rows):
            for column in range(columns):
                step = level.direction((column * entity.get("column step", 0), row * entity.get("row step", 0)))
                origin = tuple(a + b for a, b in zip(place.origin, step, strict=True))
                where = Place(origin, place.x, place.y, place.z).inside(way)
                item.shapes.append(Reference(entity["part"], where, target, colour_of(entity)))
        if symbol and symbol.source.file is not None:
            item.attributes["file"] = drawing.Attribute(symbol.source.file, "file")
        for attribute in entity.items:
            item.attributes[attribute["tag"]] = drawing.Attribute(attribute["text"])
            if self.shows(attribute):
                self.written_on(attribute, item)

    def shows(self, attribute):
        """Whether an attribute is seen. A setting can hide or show all of them."""
        mode = self.settings.get("ATTMODE", 1)
        return mode == 2 or mode == 1 and not attribute["switches"] & 1

    def written_on(self, attribute, item):
        colour = colour_of(attribute)
        layer = attribute.get("layer", 0) + 1
        way = tilted(attribute.get("direction", (0, 0, 1)))
        for shape in self.words(attribute, attribute["text"], Pen(colour=colour)):
            shape.layer = layer if layer != item.layer else None
            if way:
                # Only one place can move an object, and the part has its own.
                shape = curves.moved(shape, way, 0)
            item.shapes.append(shape)

    def dimension(self, entity, item, pen):
        kind = entity["type"] & 7
        names = {
            0: ("first", "second", "line at"),
            1: ("first", "second", "line at"),
            2: ("first", "line at", "third", "second", "arc at"),
            3: ("line at", "third"),
            4: ("line at", "third"),
            5: ("third", "first", "second", "line at"),
        }.get(kind, ("first", "second"))
        points = [flat(entity[name]) for name in names]
        radius = math.dist(entity["line at"], entity["third"]) / (kind == 3 and 2 or 1) if kind in (3, 4) else 0
        style = {"name": entity["style"], "angle": math.radians(entity["angle"])}
        if entity["slant"]:
            style["slant"] = math.radians(entity["slant"])
        if kind == 6:
            style["axis"] = "x" if entity["type"] & 64 else "y"
        name = DIMENSIONS[min(kind, 6)]
        item.shapes = [Dimension(name, points, radius, entity.get("text", ""), Pen(colour=pen.colour), style)]
        symbol = self.symbols.get(entity["part"].upper())
        if symbol:
            item.drawn = [Reference(entity["part"], Place(), symbol.id, colour_of(entity))]

    def viewport(self, entity, item, pen):
        """The window that shows the layout itself has no edge, and neither has one that's off."""
        if entity["number"] == 1:
            item.visible = False
        (x, y, _), wide, high = entity["centre"], entity["width"] / 2, entity["height"] / 2
        corners = [(x - wide, y - high), (x + wide, y - high), (x + wide, y + high), (x - wide, y + high)]
        item.shapes = [Line(corners, Pen(colour=pen.colour), True)]

    def polyline(self, entity, item, pen):
        flags = entity["polyline flags"]
        if entity.kind == raw.COMPACT:
            self.tilt(item, entity)
            self.compact(entity, item, pen)
        elif flags & raw.POLYFACE:
            self.polyface(entity, item, pen)
        elif flags & raw.MESH:
            self.net(entity, item, pen)
        else:
            corners = entity.items
            if flags & (raw.SPLINE | raw.CURVED):
                control = [corner["at"] for corner in corners if corner.get("vertex flags", 0) & raw.CONTROL]
                corners = [corner for corner in corners if not corner.get("vertex flags", 0) & raw.CONTROL]
            if not flags & 8:
                self.tilt(item, entity)
            usual = entity["start width"], entity["end width"]
            sides = [
                (corner.get("start width", usual[0]), corner.get("end width", usual[1]), corner.get("bulge", 0))
                for corner in corners
            ]
            self.path([corner["at"] for corner in corners], sides, flags & raw.CLOSED, entity, item, pen)
            degree = tables.CURVES.get(entity["curve"])
            if flags & raw.SPLINE and degree and len(control) > degree and not flags & raw.CLOSED:
                item.drawn = item.shapes
                inside = tuple(range(1, len(control) - degree))
                knots = (0,) * (degree + 1) + inside + (len(control) - degree,) * (degree + 1)
                item.shapes = [BSpline(flat_line(control), item.drawn[0].pen, degree, knots)]
                if any(width for side in sides for width in side[:2]) or entity.get("thickness"):
                    item.shapes, item.drawn = item.drawn, None

    def compact(self, entity, item, pen):
        values, flags = entity["points"], entity["polyline flags"]
        points = [(*point, 0) for point in zip(values[::2], values[1::2], strict=True)]
        sides = triples(entity.get("sides", ())) or [(entity["width"], entity["width"], 0)] * len(points)
        if not flags & 0x20:
            sides = [(entity["width"], entity["width"], bulge) for _, _, bulge in sides]
        self.path(points, sides, flags & 0x200, entity, item, pen)

    def path(self, points, sides, closed, entity, item, pen):
        """Lines and arcs from one point to the next, which can each get wider or thinner."""
        points = flat_line(points)
        if len(points) < 2:
            item.shapes = [Line([points[0], points[0]], pen)] if points else []
            return
        count = len(points) if closed else len(points) - 1
        sides = sides[:count]
        widths = {width for side in sides for width in side[:2]}
        bent = any(bulge for _, _, bulge in sides)
        if len(widths) == 1:
            pen = Pen(colour=pen.colour, dashes=pen.dashes, width=max(0, *widths))
            if not bent:
                shape = Line(points, pen, bool(closed))
            else:
                shape = Outline(self.bends(points, sides, count, pen), pen)
                shape.closed = bool(closed)
            if pen.width and entity.get("thickness"):
                item.shapes.append(shape)
                shape = Line(points, Pen(colour=pen.colour), bool(closed)) if not bent else shape
            self.solid(item, entity, shape)
            if pen.width and closed and item.drawn is None:
                ring = joined(shape, pen)
                item.drawn = ring and [ring, *item.shapes[1:]]
                item.worked_out = bool(ring)
            return
        item.shapes = tapered(self.bends(points, sides, count, pen), sides, closed, pen)

    def bends(self, points, sides, count, pen):
        ends = [*points[1:], points[0]]
        return [bulging(a, b, bulge, pen) for a, b, (_, _, bulge) in zip(points[:count], ends, sides, strict=False)]

    def net(self, entity, item, pen):
        """A grid of points with faces between them."""
        flags, (across, down, fine_across, fine_down) = entity["polyline flags"], entity["mesh"]
        corners = entity.items
        if flags & raw.SPLINE and any(corner.get("vertex flags", 0) & raw.MADE for corner in corners):
            # It's been smoothed, and has the points that it was made from as well.
            corners = [corner for corner in corners if not corner.get("vertex flags", 0) & raw.CONTROL]
            across, down = fine_across or across, fine_down or down
        if across < 2 or down < 2 or across * down > len(corners):
            entity_problem = f"A mesh of {across} by {down} doesn't have that many corners"
            if not self.tolerant:
                raise raw.FormatError(entity_problem)
            self.document.problem = self.document.problem or entity_problem
            return
        faces = [
            [
                m * down + n,
                (m + 1) % across * down + n,
                (m + 1) % across * down + (n + 1) % down,
                m * down + (n + 1) % down,
            ]
            for m in range(across if flags & raw.CLOSED else across - 1)
            for n in range(down if flags & raw.CLOSED_ACROSS else down - 1)
        ]
        item.shapes = [Mesh([corner["at"] for corner in corners[: across * down]], faces, Pen(colour=pen.colour))]

    def polyface(self, entity, item, pen):
        """Corners, and then faces that have the numbers of theirs. One below 0 has no line to the next."""
        points = [corner["at"] for corner in entity.items if corner.get("vertex flags", 0) & raw.IS_MESH]
        faces = []
        for face in entity.items:
            if face.get("vertex flags", 0) & raw.IS_MESH:
                continue
            numbers = [face.get(f"corner {place}", 0) for place in range(1, 5)]
            corners = [(abs(number) - 1, number > 0) for number in numbers if number]
            if corners and all(place < len(points) for place, _ in corners):
                faces.append(corners)
        item.shapes = [mesh(points, faces, pen)]


def mesh(points, faces, pen):
    """Faces with a line along some of their sides. Each has the numbers of its corners, and if the next side shows."""
    found, hidden = [], []
    for face in faces:
        corners = [
            (place, shown)
            for (place, shown), (after, _) in zip(face, [*face[1:], face[0]], strict=True)
            if points[place] != points[after]
        ]
        if len(corners) < 3:
            continue
        found.append([place for place, _ in corners])
        hidden.append([not shown for _, shown in corners])
    shape = Mesh([tuple(point) for point in points], found, Pen(colour=pen.colour))
    if any(map(any, hidden)):
        shape.hidden = hidden
    return shape


def dashed(shape):
    """The dashes of a line, or None if there are too many. The program fits them to each side by itself.

    A side has a whole number of patterns, that starts and ends with half of the first dash.
    """
    pen = replace(shape.pen, dashes=())
    lines, arcs, count = [], [], 0
    for side in _sides(shape):
        length = side.radius * abs(side.end - side.start) if isinstance(side, Arc) else math.dist(*side.points)
        ends = fitted(length, shape.pen.dashes)
        count += len(ends)
        if count > MOST_DASHES:
            return None
        for first, last in ends:
            if isinstance(side, Arc):
                turn = (side.end - side.start) / (length or 1)
                arcs.append(replace(side, start=side.start + first * turn, end=side.start + last * turn, pen=pen))
            else:
                a, b = side.points
                line = [
                    tuple(p + (q - p) * at / (length or 1) for p, q in zip(a, b, strict=True)) for at in (first, last)
                ]
                lines.append(line)
    return [*([Lines(lines, pen)] if lines else []), *arcs]


def fitted(length, dashes):
    """Where each dash on a line starts and ends."""
    pattern = sum(dashes)
    if length < pattern or length / pattern * len(dashes) > MOST_DASHES * 2:
        return [(0, length)]
    # The program rounds down if the pattern starts with a dot.
    count = max(1, math.floor(length / pattern + (0.5 if dashes[0] else 0)))
    size = length / (count * pattern)
    found, at = [], -dashes[0] / 2 * size
    for number in range(count + 1):
        for dash, gap in itertools.zip_longest(dashes[::2], dashes[1::2], fillvalue=0):
            start, end = max(0, at), min(length, at + dash * size)
            if end >= start - 1e-9 * length:
                found.append((min(start, end), end))
            at += (dash + gap) * size
            if number == count:
                break
    return found


def _sides(shape):
    if isinstance(shape, Arc):
        return [shape]
    if isinstance(shape, Outline):
        return [side for part in shape.parts for side in _sides(part)]
    points = [*shape.points, shape.points[0]] if shape.closed else shape.points
    return [Line([a, b], shape.pen) for a, b in itertools.pairwise(points)]


def _fine(part):
    """The points along a side, close enough together for a curve to look round."""
    if isinstance(part, Line):
        return part.points
    return geometry.flatten_ellipse(
        part.centre, (part.radius, part.radius), 0, part.start, part.end, part.radius / 2000 or 1
    )


def _without_repeats(points):
    """Every point that's somewhere else on the flat than the one before it."""
    return points[:1] + [q for p, q in itertools.pairwise(points) if math.dist(p[:2], q[:2])]


def joined(shape, pen):
    """The area of a wide line that comes back to where it started, or None if it has no size."""
    points = _without_repeats([tuple(point) for side in _sides(shape) for point in _fine(side)])
    while len(points) > 1 and math.dist(points[0][:2], points[-1][:2]) < 1e-9 * (abs(pen.width) + 1):
        points.pop()
    if len(points) < 3:
        return None
    around = [points[-1], *points, points[0]]
    flat_around = [point[:2] for point in around]
    edges = [geometry.offset(flat_around, side * pen.width / 2)[1:-1] for side in (1, -1)]
    if len(points[0]) == 3:
        edges = [[(*edge, point[2]) for edge, point in zip(line, points, strict=True)] for line in edges]
    return Area(edges, Fill(pen.colour))


def tapered(parts, sides, closed, pen):
    """The areas of the sides of a line that's wider in some places. Straight ones that are as wide meet in a corner."""
    found = []
    for place, (part, (start, end, _)) in enumerate(zip(parts, sides, strict=True)):
        points = _without_repeats(_fine(part))
        if len(points) < 2:
            continue
        near = [None, None]
        for which, other, wide, theirs in ((0, place - 1, start, 1), (1, place + 1, end, 0)):
            other = other % len(parts) if closed else other
            if 0 <= other < len(parts) and wide and sides[other][theirs] == wide:
                beside = _without_repeats(_fine(parts[other]))
                near[which] = [beside[-2 if which == 0 else 1]] if len(beside) > 1 else None
        left, right = [], []
        for number, point in enumerate(points):
            half = (start + (end - start) * number / (len(points) - 1)) / 2
            before = points[number - 1 : number] if number else near[0] or []
            after = points[number + 1 : number + 2] or near[1] or []
            line = [corner[:2] for corner in (*before, point, *after)]
            middle = len(before)
            for edge, side in ((left, half), (right, -half)):
                edge.append((*geometry.offset(line, side)[middle], *point[2:]))
        found.append(Area([[*left, *reversed(right)]], Fill(pen.colour), Pen(colour=pen.colour)))
    return found


def point_sign(at, style, size, pen):
    """How a point looks. The low bits are a dot, nothing, a plus, a cross or a tick, and a circle and a box go round."""
    x, y, *deep = at

    def line(*steps, closed=False):
        return Line([(x + a * size, y + b * size, *deep) for a, b in steps], pen, closed)

    if not size:
        return [Line([at, at], pen)] if style != 1 else []
    signs = {
        0: [Line([at, at], pen)],
        2: [line((-2, 0), (2, 0)), line((0, -2), (0, 2))],
        3: [line((-2, -2), (2, 2)), line((-2, 2), (2, -2))],
        4: [line((0, 0), (0, 1))],
    }
    found = signs.get(style & 7, [])
    if style & 32:
        found.append(Arc(at, size, 0, math.tau, pen))
    if style & 64:
        found.append(line((-1, -1), (1, -1), (1, 1), (-1, 1), closed=True))
    return found


def colour_of(entity):
    number = entity.get("colour", 256)
    return BY_LAYER if number >= 256 else Colour(number) if number else BY_SYMBOL


def _extras(entity):
    """What other programs wrote about an entity, by the name of each."""
    found, name = {}, None
    for code, value in entity.get("extra", ()):
        if code == 1001:
            name = value
            found[name] = []
        elif name is not None:
            found[name].append(value)
    return found


def _hatch_of(entity):
    """What a hatch was made with."""
    values = _extras(entity).get("FCAD", [])
    if entity.kind != raw.INSERT or not values or values[0] != "HATCH" or len(values) < 9:
        return None
    _, _, _, pattern, _, file, scale, angle, *handles = values
    return {
        "pattern": pattern,
        "file": file,
        "scale": scale,
        "angle": angle,
        "outlines": [int(handle, 16) for handle in handles if re.fullmatch("[0-9A-Fa-f]{1,16}", str(handle))],
    }
