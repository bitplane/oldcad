"""Turns what's in a DESI-III file into a general drawing."""

import itertools
import math
import struct
from dataclasses import replace

from oldcad.formats.desi import curves, dimensions, letters, tables
from oldcad.formats.desi import document as raw
from oldcad.model import drawing
from oldcad.model.shapes import (
    Arc,
    Area,
    Bezier,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Lines,
    Outline,
    Pen,
    Place,
    Reference,
    named,
)
from oldcad.shared import geometry, ruling

PROGRAM = "DESI-III"
KINDS = {
    raw.LINE: "line",
    raw.TEXT: "text",
    raw.SYMBOL: "symbol",
    raw.POLYGON: "polygon",
    raw.SIDE_POLYGON: "polygon",
    raw.ARC: "arc",
    raw.SECTOR: "sector",
    raw.SEGMENT: "segment",
    raw.ELLIPSE: "ellipse",
    raw.ELLIPSE_SECTOR: "ellipse sector",
    raw.ELLIPSE_SEGMENT: "ellipse segment",
    raw.RECTANGLE: "rectangle",
    raw.CURVE: "curve",
    raw.AREA: "area",
    raw.CHAIN: "chain",
}
ENDS = {raw.AREA: raw.AREA_END, raw.CHAIN: raw.CHAIN_END}
MOST_SIDES = 1000
MOST_STEPS = 1000
CLOSE = 1e-3  # millimetres on the paper between ends that meet
DEEPEST_NUMBER = 1e6  # that a place can be from the corner of the sheet, in millimetres
SPECIAL_NOTE = "dash-lost: The shapes along a special line aren't drawn, so it's plain"


def convert(document):
    return _Converter(document).run()


def short(value):
    """A 32-bit number as it was typed, without the noise that's in its last digits."""
    near = float(f"{value:.7g}")
    return near if struct.pack("<f", near) == struct.pack("<f", value) else value


def unit_of(length):
    """The name of a unit that's so many millimetres long, or nothing."""
    return next((name for name, size in drawing.UNITS.items() if math.isclose(size, length, rel_tol=1e-6)), "")


class Frame:
    """What turns places on the paper into real ones."""

    def __init__(self, header, size=None):
        self.origin = tuple(map(short, header.origin))
        self.scale = short(header.scale)
        self.unit = unit_of(header.unit) or "mm"
        good = all(map(math.isfinite, (*self.origin, self.scale))) and 1e-6 < self.scale < 1e6
        if not good:
            self.origin, self.scale = (0, 0), 1
        self.size = size or self.scale * drawing.UNITS[self.unit]  # millimetres on the paper for 1

    def at(self, point):
        x, y = ((short(value) - start) / self.size for value, start in zip(point, self.origin, strict=True))
        return x, y

    def long(self, length):
        return short(length) / self.size


class _Converter:
    def __init__(self, document):
        self.document = document
        self.numbers = itertools.count(1)
        self.sheets = {sheet.header.name: sheet for sheet in reversed(document.sheets)}
        self.symbols = {}

    def run(self):
        document = self.document
        self.new = new = drawing.Drawing(PROGRAM, [], "mm", tables.PAPER, palette=tables.PALETTE, source=document)
        new.problem = document.problem
        symbols = (item for sheet in document.sheets for item in sheet.elements if item.kind == raw.SYMBOL)
        placed = {item.name(document.version) for item in symbols}
        mains = [sheet for sheet in document.sheets if sheet.header.name not in placed] or document.sheets
        for number, sheet in enumerate(mains):
            self.sheet(number, sheet)
        if len(mains) > 1:
            new.note("file-lost: The file has several drawings, and only the first is open")
        return new

    def sheet(self, number, sheet):
        """A whole drawing, which is a view on its own paper."""
        new, header, frame = self.new, sheet.header, Frame(sheet.header)
        if not number:
            self.main = frame
            new.unit = frame.unit
            size = tuple(map(short, header.sheet))
            if all(1 <= length <= DEEPEST_NUMBER for length in size):
                new.sheets = [drawing.Sheet(tables.sheet_name(*size), size, "mm")]
        self.frame, self.first_layer, self.view = frame, number * raw.LAYERS, number + 1
        origin = tuple(value / frame.size for value in frame.origin)
        unit = "" if frame.unit == new.unit else frame.unit
        new.views[self.view] = drawing.View(header.name, None, unit, 1 / frame.scale, origin, open=not number)
        active, picked, seen, used = header.masks
        for layer, name in enumerate(header.layer_names, 1):
            bit = 1 << layer - 1
            if name or bit & (used | active):
                shown = bool(bit & (active | picked | seen))
                key = self.first_layer + layer
                new.layers[key] = drawing.Layer(key, tables.PENS[10], name, shown, shown)
        for item in self.objects(sheet.elements):
            item.view = self.view
            new.objects.append(item)

    def symbol(self, name):
        """The number of the object for a drawing that's in another one, or None if it isn't in the file."""
        if name not in self.sheets:
            return None
        if name not in self.symbols:
            sheet = self.sheets[name]
            item = drawing.Object(next(self.numbers), "symbol", name=name, source=sheet)
            self.symbols[name] = item.id
            before = self.frame
            self.frame = Frame(sheet.header, self.main.size)
            self.first_layer, first = 0, self.first_layer
            item.children = self.objects(sheet.elements)
            self.frame, self.first_layer = before, first
            self.new.symbols.append(item)
        return self.symbols[name]

    def objects(self, elements):
        found, place = [], 0
        while place < len(elements):
            group = [elements[place]]
            kind, place = group[0].kind, place + 1
            if kind == raw.CURVE:
                while place < len(elements) and elements[place].kind == raw.MORE:
                    group.append(elements[place])
                    place += 1
            elif kind in ENDS:
                end = next((there for there in range(place, len(elements)) if elements[there].kind == ENDS[kind]), None)
                if end is not None:
                    group, place = elements[place - 1 : end + 1], end + 1
            found.append(self.object(group))
        return found

    def object(self, group):
        element = group[0]
        layer = element.layer and self.first_layer + element.layer
        kind = KINDS.get(element.kind, "dimension" if element.kind in raw.DIMENSIONS else "unknown")
        item = drawing.Object(next(self.numbers), kind, layer, source=tuple(group))
        if layer and layer not in self.new.layers:
            self.new.layers[layer] = drawing.Layer(layer, tables.PENS[10])
        numbers = [*element.first, *element.second, *element.third]
        if kind not in ("curve", "area", "chain") and element.kind in KINDS:
            numbers = numbers[4:] if element.kind in (raw.LINE, raw.SYMBOL) else numbers[-2:]
        if any(not abs(number) < DEEPEST_NUMBER for number in numbers) and kind not in ("curve", "area", "chain"):
            self.new.note("object-lost: Something without a real place was left out")
            return item
        if kind == "unknown":
            self.new.note(f"object-lost: An object of a kind that isn't known was left out: {element.kind}")
        elif kind == "dimension":
            self.dimension(item, element)
        elif kind == "symbol":
            self.reference(item, element)
        elif kind == "text":
            self.text(item, element)
        elif kind == "chain":
            self.chain(item, group)
        elif kind == "area":
            self.area(item, group)
        else:
            self.shape(item, group)
        return item

    # Looks.

    def pen(self, element, number=None):
        """A line is as thin as the screen's, where its width is only its colour."""
        pen = Pen(colour=tables.pen(element.width if number is None else number))
        if number is None and element.pattern >= tables.SPECIAL:
            self.new.note(SPECIAL_NOTE)
        elif number is None and element.pattern > 1:
            pen.dashes, pen.on_paper = tables.DASHES[element.pattern - 1], True
        return pen

    def hatching(self, item, element, edge, pen):
        """Fills something that's hatched, either solid or with lines."""
        colour = tables.pen(element.hatch_width)
        distance, mode = short(element.distance), element.hatch // 1000
        if not distance > 0 or not 0 <= mode < 2 * len(tables.RUNS) or not math.isfinite(distance):
            self.new.note("fill-lost: Hatching that isn't known was left out")
            item.shapes = [edge]
            return
        if distance <= tables.width(element.hatch_width):
            # This covers the line round it, which only shows when it's printed.
            item.shapes = [Area([edge], Fill(colour), pen and Pen(colour=colour))]
            return
        (kept, every), angle = tables.RUNS[mode // 2], math.radians(element.hatch % 1000)
        angles = (angle, angle + math.pi / 2)[: 1 + mode % 2]
        apart = distance * every / len(kept)
        area = Area([edge], Fill(colour, rules=ruling.ruled((way, apart) for way in angles)), pen)
        item.shapes = [area]
        # The general pattern has its lines evenly spaced, from a corner of the shape.
        shift = element.shift if math.isfinite(element.shift) else 0
        lines = [line for way in angles for line in self.ruled(edge, way, distance, shift, kept, every)]
        if lines:
            item.drawn, item.worked_out = [Lines(lines, Pen(colour=colour))], True
            if pen:
                item.drawn.append(edge)

    def ruled(self, edge, angle, distance, shift, kept, every):
        """Lines at whole numbers of distances from the corner of the sheet."""
        from oldcad.shared.curves import flatten

        frame = self.frame
        cos, sin = math.cos(angle), math.sin(angle)
        corners = flatten(edge, 0.02 / frame.size)
        corners = [[(x * frame.size + a) for x, a in zip(point, frame.origin, strict=True)] for point in corners]
        heights = [y * cos - x * sin for x, y in corners]
        first = math.ceil(min(heights) / distance - shift)
        last = math.floor(max(heights) / distance - shift)
        if (last - first) * max(100, len(corners)) > geometry.MOST_CORNERS:
            return []
        found = []
        for number in range(first, last + 1):
            if number % every not in kept:
                continue
            height = (number + shift) * distance
            crossings = []
            for (ax, ay), (bx, by) in itertools.pairwise(corners):
                one, two = ay * cos - ax * sin, by * cos - bx * sin
                if (one <= height) != (two <= height):
                    share = (height - one) / (two - one)
                    crossings.append((ax + (bx - ax) * share) * cos + (ay + (by - ay) * share) * sin)
            crossings.sort()
            for pair in zip(crossings[::2], crossings[1::2], strict=False):
                ends = [(x * cos - height * sin, x * sin + height * cos) for x in pair]
                found.append(
                    [tuple((a - b) / frame.size for a, b in zip(end, frame.origin, strict=True)) for end in ends]
                )
        return found

    # Objects.

    def shape(self, item, group):
        """Anything with an edge, which can be hatched if it's closed."""
        element, pen = group[0], self.pen(group[0])
        edge = self.edge(group, pen)
        if edge is None:
            self.new.note("object-lost: An object without a size was left out")
            return
        if element.hatched and (element.kind != raw.CURVE or element.closed):
            self.hatching(item, element, edge, pen)
        else:
            item.shapes = [edge]
        if isinstance(edge, Bezier):
            # It's drawn with so many straight lines between each two points.
            chopped = Line(curves.chopped(edge.points, min(element.steps, MOST_STEPS)), pen)
            if item.drawn is None:
                item.drawn = [
                    chopped if shape is edge else replace(shape, boundaries=[chopped.points[:-1]])
                    for shape in item.shapes
                ]
            else:
                item.drawn[1:] = [chopped]
            item.worked_out = True

    def edge(self, group, pen):
        element, at, long = group[0], self.frame.at, self.frame.long
        kind = element.kind
        if kind == raw.LINE:
            return Line([at(element.second), at(element.third)], pen)
        if kind == raw.CURVE:
            return self.curve(group, pen)
        x, y = at(element.third)
        if kind == raw.RECTANGLE:
            wide, high, turn = long(element.across), long(element.up), element.turn
            if not all(map(math.isfinite, (wide, high, turn))):
                return None
            place = Place.at((x, y), angle=turn)
            return Line([place.point(corner) for corner in ((0, 0), (wide, 0), (wide, high), (0, high))], pen, True)
        radius, start = long(element.radius), element.start
        if not all(map(math.isfinite, (radius, start))) or radius <= 0:
            return None
        if kind in (raw.POLYGON, raw.SIDE_POLYGON):
            if not 3 <= element.sides <= MOST_SIDES:
                return None
            sides = round(element.sides)
            middle = x - radius * math.cos(start), y - radius * math.sin(start)
            turns = [start + math.tau * side / sides for side in range(sides)]
            return Line(
                [(middle[0] + radius * math.cos(a), middle[1] + radius * math.sin(a)) for a in turns], pen, True
            )
        return self.round(element, (x, y), radius, start, pen)

    def round(self, element, centre, radius, start, pen):
        """A circle or an ellipse, or a part of one that can go back to its middle or straight across."""
        ratio, turn, sweep = short(element.ratio), element.turn, element.sweep
        if not all(map(math.isfinite, (ratio, turn, sweep))) or abs(sweep) > 10:
            return None
        whole = abs(sweep) > math.tau - 1e-5
        end = start + (math.copysign(math.tau, sweep) if whole else sweep)
        if element.kind < raw.ELLIPSE:
            shape = Arc(centre, radius, start, end, pen)
        elif ratio > 0:
            shape = Ellipse(centre, (radius, radius * ratio), turn, start, end, pen)
        else:
            return None
        if whole or element.kind in (raw.ARC, raw.ELLIPSE):
            return shape
        ends = [_on(shape, angle) for angle in (end, start)]
        middle = [centre] if element.kind in (raw.SECTOR, raw.ELLIPSE_SECTOR) else []
        return Outline([shape, Line([ends[0], *middle, ends[1]], pen)], pen, True)

    def curve(self, group, pen):
        element = group[0]
        points = [point for part in group for point in part.points][: max(0, element.count)]
        if len(points) < element.count:
            self.new.note("curve-changed: Some points of a curve aren't in the file")
        if any(not abs(value) < DEEPEST_NUMBER for point in points for value in point) or len(points) < 2:
            return None
        points, closed = [self.frame.at(point) for point in points], bool(element.closed) and len(points) > 2
        if element.steps < 1 or len(points) == 2:
            return Line(points, pen, closed)
        return Bezier(curves.bezier(points, closed), pen)

    def joined(self, group):
        """The edges of the objects between the first and the last of a group, each the right way round for the next."""
        found, rest = [], self.pieces(group[1:-1])
        for piece in rest:
            piece = [piece, *map(tuple, _ends(piece))]
            if found and math.dist(found[-1][2], piece[1]) > math.dist(found[-1][2], piece[2]):
                piece = [_back(piece[0]), piece[2], piece[1]]
            if len(found) == 1:
                first, near = found[0], min(piece[1:], key=lambda end: math.dist(end, found[0][1]))
                if math.dist(first[1], near) < min(math.dist(first[2], end) for end in piece[1:]):
                    found[0] = [_back(first[0]), first[2], first[1]]
                    if math.dist(found[0][2], piece[1]) > math.dist(found[0][2], piece[2]):
                        piece = [_back(piece[0]), piece[2], piece[1]]
            found.append(piece)
        return found

    def pieces(self, elements):
        found = []
        for item in self.objects(elements):
            found += [shape for shape in item.shapes if isinstance(shape, (Line, Arc, Ellipse, Bezier))]
        return found

    def area(self, item, group):
        """Hatching between lines that are in the drawing themselves too."""
        found = self.joined(group) if len(group) > 1 else []
        if not found or group[-1].kind != raw.AREA_END:
            self.new.note("fill-lost: Hatching without an edge was left out")
            return
        edge = Outline([part for part, _, _ in found], self.pen(group[0]), True)
        self.hatching(item, group[0], edge, None)
        item.shapes = [shape for shape in item.shapes if isinstance(shape, Area)]

    def chain(self, item, group):
        if len(group) < 2 or group[-1].kind != raw.CHAIN_END:
            return
        inside = self.objects(group[1:-1])
        found = self.joined(group)
        meet = all(math.dist(a[2], b[1]) * self.frame.size < CLOSE for a, b in itertools.pairwise(found))
        if len(found) != len(inside) or not meet or len({repr(part.pen) for part, _, _ in found}) > 1:
            item.children = inside
            return
        closed = len(found) > 1 and math.dist(found[-1][2], found[0][1]) * self.frame.size < CLOSE
        parts = [part for part, _, _ in found]
        item.shapes = [Outline(parts, parts[0].pen, closed)] if parts else []

    def reference(self, item, element):
        name, (size, turn) = element.name(self.document.version), element.second
        up, across = element.mirrors
        target = self.symbol(name)
        scale = short(size) * self.main.size / self.frame.size
        if not 0 < abs(scale) < DEEPEST_NUMBER or not math.isfinite(turn):
            self.new.note("object-lost: An object without a size was left out")
            return
        place = Place.at(self.frame.at(element.third), (math.copysign(scale, across), math.copysign(scale, up)), turn)
        item.name = name
        item.shapes = [Reference(name, place, target, tables.pen(element.width))]
        if target is None:
            item.drawn = []
            self.new.note("symbol-lost: A symbol that isn't in the file was left out")

    def text(self, item, element):
        said, size, underlined = letters.parsed(element.text, element.text_size)
        if not said:
            return
        height, angle = tables.size(size), element.angle if math.isfinite(element.angle) else 0
        zone = element.zone if element.zone > 0 else 3
        gap = height / 4 if zone > 20 else tables.OLD_GAP if zone > 10 and self.document.version in raw.OLD else 0
        column, row = divmod((zone - 1) % 10 % 9, 3)
        # It starts, has its middle or ends at its place, and is under it, level with it or above it.
        wide = letters.length_of(said, element.font) * height
        along = (gap, -wide / 2, -wide - gap)[column]
        up = (-height - gap, -height / 2, gap)[row]
        pen = self.pen(element, element.text_colour)
        item.shapes = [self.lettering(element.third, along, up, said, height, angle, element.font, pen, underlined)]
        frames = letters.frames(item.shapes[0])
        if frames:
            item.drawn, item.worked_out = [*item.shapes, *frames], True

    def lettering(self, place, along, up, said, height, angle, font, pen, underlined=False):
        cos, sin = math.cos(angle), math.sin(angle)
        x, y = place
        start = x + along * cos - up * sin, y + along * sin + up * cos
        origin, size = self.frame.origin, self.frame.size
        start = tuple((value - a) / size for value, a in zip(start, origin, strict=True))
        return letters.text(start, said, height / size, angle, font, pen, underlined)

    def dimension(self, item, element):
        old = self.document.version in raw.OLD
        found = dimensions.drawn(element, old)
        origin, size, at = self.frame.origin, self.frame.size, self.frame.at

        def real(point):
            return tuple((value - a) / size for value, a in zip(point, origin, strict=True))

        pen = self.pen(element)
        lines = [[real(point) for point in line] for line in found.lines]
        item.drawn = [Lines(lines, pen)]
        item.drawn += [Arc(real(centre), radius / size, *ways, pen) for centre, radius, *ways in found.arcs]
        item.drawn += [Area([[real(point) for point in head]], Fill(pen.colour), pen) for head in found.heads]
        for dot in found.dots:
            item.drawn.append(Area([Arc(real(dot), dimensions.ROUND / size, 0, math.tau, pen)], Fill(pen.colour), pen))
        for place, said, angle in found.texts:
            look = Pen(colour=tables.pen(found.size))
            height = tables.size(found.size)
            item.drawn.append(self.lettering(place, 0, 0, said, height, angle, element.font, look))
        item.worked_out = True
        said, settings = element.text.strip(), dimensions.Settings.of(element, old)
        a, b = at(element.second), at(element.third)
        kind, points, roles = {1: "horizontal", 2: "vertical"}.get(settings.direction, "aligned"), [a, b], None
        if settings.kind == raw.ANGLE:
            ends = [b, a] if settings.clockwise else [a, b]
            kind, points, roles = "angle", [at(element.first), *ends], ("corner", "start", "end")
        elif said.startswith(dimensions.DIAMETER):
            kind, roles = "diameter", ("far", "edge")
        elif settings.kind == raw.ARROW:
            kind, roles = ("radius", ("centre", "edge")) if said.startswith("R") else ("leader", ("", ""))
        if roles is None:
            points.append(real(found.ends[1]))
            roles = "first", "second", "line"
        item.shapes = [Dimension(kind, named(roles, points), text=said, pen=pen, style=settings)]


def _on(shape, angle):
    """Where an angle is on an arc or an ellipse."""
    if isinstance(shape, Arc):
        return shape.centre[0] + shape.radius * math.cos(angle), shape.centre[1] + shape.radius * math.sin(angle)
    x, y = shape.radii[0] * math.cos(angle), shape.radii[1] * math.sin(angle)
    cos, sin = math.cos(shape.angle), math.sin(shape.angle)
    return shape.centre[0] + x * cos - y * sin, shape.centre[1] + x * sin + y * cos


def _ends(shape):
    if isinstance(shape, (Line, Bezier)):
        return shape.places[0], shape.places[0 if getattr(shape, "closed", False) else -1]
    return _on(shape, shape.start), _on(shape, shape.end)


def _back(shape):
    """The same line or curve from its other end."""
    if isinstance(shape, (Line, Bezier)):
        return replace(shape, points=shape.places[::-1])
    return replace(shape, start=shape.end, end=shape.start)
