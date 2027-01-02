"""Turns a general drawing into a CADintosh file.

A drawing that came from one keeps its settings, and whatever hasn't changed keeps its records.
"""

import math
import struct
from collections import Counter
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.cadintosh import document as raw
from oldcad.formats.cadintosh import labels, own, tables
from oldcad.formats.cadintosh.convert import (  # fmt: skip
    ALIGNS,
    CURVED,
    ELLIPSE,
    END_SHIFT,
    MARKERS,
    POLYLINE,
    ROUNDED,
    SETTINGS,
    SPLINE,
    START_SHIFT,
    USUAL_POINT,
    convert,
    even_knots,
    spline,
    usual_name,
)
from oldcad.formats.cadintosh.document import Document, Record
from oldcad.model.shapes import (  # fmt: skip
    Arc,
    Area,
    Bezier,
    BSpline,
    Dimension,
    Ellipse,
    Line,
    Marker,
    Outline,
    Pen,
    Reference,
    Text,
)
from oldcad.shared import curves, geometry, native, parts, ruling
from oldcad.shared.extent import millimetre
from oldcad.shared.macfile import MacFile
from oldcad.shared.ruling import Hatch
from oldcad.shared.simplify import PAGE, Limits, at_real_size, simplify

MOST_POINTS = 2000  # in a line or around an area. The program was tried with these, and an area with 2500 goes wrong
CLOSE = 1e-6  # of the size of something, for numbers that are the same
FURTHEST = 1e9  # millimetres
WIDER = 1.2  # times longer than it should be that a text can get before its letters have to be smaller
SCALES = [step * 10**power for power in range(7) for step in (1, 2, 5)]  # how many times smaller things are on paper
FILLED = 0.9  # how much of its window a drawing can fill
CLOSEST = -3  # in halvings, that it starts at
WIDTHS = {1: 25, 2: 70, 3: 100, 4: 140}  # in 1/100 mm, of lines that are measured in dots
MOST_SYMBOLS = raw.FIRST_SYMBOL - raw.LOWEST_SYMBOL
MOST_WIDTH = 65535
FIGURES = tuple(tables.fill(kind, number) for kind, number in tables.fills().values())


def keeps(thing):
    """Whether something odd can stay: a curve that the program would make too, or one of its own dimensions."""
    if isinstance(thing, Pen):
        return thing.name == tables.BREAK_NAME
    if isinstance(thing, BSpline):
        even = not thing.weights and len(thing.points) > 2 and thing.degree == 2
        return even and thing.knots == even_knots(len(thing.points))
    if isinstance(thing, Bezier):
        return thing.degree == 2 and len(thing.points) == 3 or held(thing) is not None
    if isinstance(thing, Outline):
        return corner_of(thing) is not None
    return isinstance(thing, Dimension) and isinstance(thing.style, (labels.Style, own.Ours))


def held(curve):
    """The points that a spline goes through, if the program would make the same curve from them."""
    points = [point[:2] for point in curve.points[::3]]
    if curve.degree != 3 or len(curve.points) % 3 != 1 or len(points) < 4:
        return None
    size = max(max(axis) - min(axis) for axis in zip(*points, strict=True))
    near = (math.dist(a, b[:2]) <= size * CLOSE for a, b in zip(spline(points), curve.points, strict=True))
    return points if size and all(near) else None


def corner_of(outline):
    """The box of a rounded rectangle and the radius of its corners, if that's what an outline is."""
    found = parts.box_of(outline)
    if not found:
        return None
    *box, across, up = found
    return (tuple(box), across) if math.isclose(across, up, rel_tol=CLOSE) else None


LIMITS = Limits(
    program="CADintosh",
    unit="mm",
    shapes=(Arc, Area, Ellipse, Hatch, Line, Marker, Reference, Text),
    styles=tuple(tables.DASHES[number] for number in sorted(tables.DASHES) if number != tables.BREAK),
    in_dots=True,
    weights=tuple(WIDTHS),
    fills=FIGURES,
    layers=raw.LAYERS,
    first_layer=0,
    layer_name=31,
    letters="mac_roman",
    length_of=lambda text: tables.width(text) / tables.FIGURE,
    points=MOST_POINTS,
    slants=True,
    ends=True,
    wide_pens=True,
    nested=False,
    holes=True,
    areas_on_top=True,
    furthest=FURTHEST,
    keeps=keeps,
    keeps_fill=lambda fill: (
        bool(ruling.pairs(fill)) and not ruling.marks(fill) and all(space > 0 for _, space in ruling.pairs(fill))
    ),
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source, tolerant=True) if source else None
    original = native.given_back(original, Document)
    if before and before == original:
        return source.to_bytes(), []
    same = _unchanged(before, original) if before and original.unit == before.unit else set()
    plain = replace(original, groups=[], layer_lists={})
    moved = original.unit != "mm"
    plain.objects = [item if item.id in same else _loose(item, moved) for item in original.objects]
    plain.symbols = [item if item.id in same else _loose(item, moved) for item in original.symbols]
    real = at_real_size(plain)
    new = simplify(own.remade(real, same, millimetre(real)), LIMITS, same=same)
    return _Writer(original, new, source, before, same).run(), new.notes


def _unchanged(before, original):
    """The numbers of the objects and symbols that are as they were in the file."""
    scales = {layer.scale for layer in original.layers.values()}
    if scales - {layer.scale for layer in before.layers.values()}:
        return set()
    were = {item.id: item for item in (*before.symbols, *before.objects)}
    symbols = {item.id for item in original.symbols if were.get(item.id) == item}
    gone = {item.id for item in before.symbols} - symbols
    copies = (Reference,)
    return symbols | {
        item.id
        for item in original.objects
        if were.get(item.id) == item
        and item.source is not None
        and not any(isinstance(shape, copies) and shape.target in gone for shape in item.shapes)
    }


def _loose(item, moved):
    """An object whose dimensions have no settings, if it's been moved, as those are for where it was."""
    moved = moved or item.place is not None
    if item.children:
        item = replace(item, children=[_loose(child, moved) for child in item.children])
    if moved and item.drawn is not None and any(isinstance(shape, Dimension) for shape in item.shapes):
        item = replace(item, shapes=[_unsettled(shape) for shape in item.shapes])
    return item


def _unsettled(shape):
    return replace(shape, style=None) if isinstance(getattr(shape, "style", None), labels.Style) else shape


def _whole(curve):
    return abs(curve.end - curve.start) >= math.tau - 1e-9


def _corners(centre, radii, angle):
    """The corners of a box that's turned, anticlockwise from its bottom left."""
    cos, sin = math.cos(angle), math.sin(angle)
    return [
        (centre[0] + x * cos - y * sin, centre[1] + x * sin + y * cos)
        for x, y in ((-radii[0], -radii[1]), (radii[0], -radii[1]), radii, (-radii[0], radii[1]))
    ]


def _packed(points):
    return b"".join(struct.pack(">2d", *point[:2]) for point in points)


def _bounds(points):
    xs, ys = zip(*(point[:2] for point in points), strict=True) if points else ((0.0,), (0.0,))
    return min(xs), min(ys), max(xs), max(ys)


class _Writer:
    def __init__(self, original, new, source, before, same):
        self.original, self.new, self.source, self.before, self.same = original, new, source, before, same
        self.main = self.size = self.scale()  # from real sizes to what's stored
        self.symbols = {}  # their numbers, by the objects' own
        self.boxes = {}  # and how far they reach
        self.layer = min(new.layers)
        self.settings = source.settings if source and source.settings else tables.new_settings(raw.SETTINGS)

    def scale(self):
        """How many times bigger things are on paper than they really are."""
        found = Counter(layer.scale for layer in self.new.layers.values() if layer.scale)
        if found:
            return round(1 / found.most_common(1)[0][0], 12)
        points = [point for item in self.new.objects for shape in item.shapes for point in _reach(shape)]
        left, bottom, right, top = _bounds(points)
        across = max(right - left, top - bottom)
        return 1 / next((size for size in SCALES if across / size <= PAGE), SCALES[-1])

    def run(self):
        source = self.source
        if source and source.symbols is not None and self.only_symbols():
            return self.library()
        if source and source.symbols is not None:
            source = self.source = None
        self.notes()
        document = self.blank() if source is None else replace(source, problem="")
        self.settings = document.settings
        inside, records = self.all_symbols(), []
        groups = self.groups()
        for item in self.new.objects:
            if item.id in self.same:
                found = [item.source]
            else:
                found = [record for shape in item.shapes for record in self.records(shape, item.layer)]
            group = groups.get(item.id, 0)
            records += [record if record.get("group") == group else record.changed(group=group) for record in found]
        # The program stops at the first thing that's in a symbol when it looks for the rest.
        document.records = records + inside
        self.dress(document)
        return document.to_bytes()

    def notes(self):
        if self.original.layer_lists and not (self.before and self.before.layer_lists == self.original.layer_lists):
            self.new.note("layer-lost: The choices of layers were left out")
        solid = False
        for item in self.new.objects:
            for shape in item.shapes:
                if solid and not isinstance(shape, Area):
                    self.new.note(
                        "fill-info: CADintosh draws areas after everything else, so one can hide what was over it"
                    )
                    return
                solid = solid or isinstance(shape, Area) and shape.fill.cover == 1 and not ruling.pairs(shape.fill)

    # The parts of a file.

    def blank(self):
        settings = bytearray(tables.new_settings(raw.SETTINGS))
        points = [
            self.point(point) for item in self.new.objects for shape in item.shapes for point in self.reach(shape)
        ]
        if points:
            # The window opens on all of it.
            left, bottom, right, top = _bounds(points)
            wide, high = tables.WINDOW
            need = max((right - left) / wide, (top - bottom) / high) / tables.DOT / FILLED
            size = tables.DOT * 2 ** max(math.ceil(math.log2(need)) if need else 0, CLOSEST)
            corner = (left + right - wide * size) / 2, (bottom + top - high * size) / 2
            struct.pack_into(">3d", settings, tables.VIEW, *corner, size)
        ours = [shape for item in self.new.everything() for shape in item.shapes if isinstance(shape, Dimension)]
        for name, size in own.settings(ours).items():
            struct.pack_into(">d", settings, SETTINGS[name], round(size * self.main, 3))
        settings = bytes(settings)
        file = MacFile.new("Drawing.CAD", raw.MAC_TYPE, raw.CREATOR, b"")
        return Document(settings, middle=raw.MIDDLE_BYTES, end=bytes(4), file=file,
                        names=[usual_name(number).encode() for number in range(raw.LAYERS)])  # fmt: skip

    def dress(self, document):
        """Put the layers in, and make sure that each thing has its own colour and width."""
        settings = bytearray(document.settings)
        kept = {id(record) for record in self.source.records} if self.source else set()
        if any(id(record) not in kept for record in document.records):
            settings[tables.BY_PEN] = 0
        shown, names = document.shown, list(document.names)
        for number, layer in self.new.layers.items():
            (shown.add if layer.visible else shown.discard)(number)
            name = layer.name or usual_name(number)
            if names[number].decode("mac_roman") != name:
                names[number] = name.encode("mac_roman", "replace")[:255]
        for number in range(raw.LAYERS):
            place, bit = raw.SHOWN + number // 8, 0x80 >> number % 8
            settings[place] = settings[place] | bit if number in shown else settings[place] & ~bit
        document.settings, document.names = bytes(settings), names

    def groups(self):
        """The number of the group that each object is in. One can only be in one of them."""
        found, used = {}, set()
        there = {item.id for item in self.new.objects}
        for group in self.original.groups:
            number = int(group.name) if group.name.isdecimal() and len(group.name) < 6 else 0
            if not 0 < number < raw.LOWEST_SYMBOL or number in used:
                number = next(number for number in range(1, raw.LOWEST_SYMBOL) if number not in used)
                self.new.note("group-changed: CADintosh only has numbers for groups")
            used.add(number)
            for member in group.members:
                if member not in there or member in found:
                    self.new.note("group-changed: Something isn't in a group any more")
                    continue
                found[member] = number
        return found

    def all_symbols(self):
        """The records for every symbol and what's in it."""
        if len(self.new.symbols) > MOST_SYMBOLS:
            raise FormatError(f"CADintosh can only have {MOST_SYMBOLS} symbols")
        records, used = [], set()
        for item in self.new.symbols:
            if item.id in self.same:
                self.symbols[item.id] = item.source.get("symbol")
                used.add(item.source.get("symbol"))
        free = (number for number in range(raw.FIRST_SYMBOL, raw.LOWEST_SYMBOL, -1) if number not in used)
        for item in self.new.symbols:
            if item.id not in self.same:
                self.symbols[item.id] = next(free)
            record, inside = self.symbol(item)
            records += [*inside, record]
        return records

    def symbol(self, item):
        """The record for a symbol, and those for what's in it, which have real sizes."""
        if item.id in self.same:
            self.boxes[item.id] = item.source.get("box")
            return item.source, [child.source for child in item.children]
        number = self.symbols[item.id]
        self.size = 1.0
        children = [(child, shape) for child in item.children for shape in child.shapes]
        inside = [record for child, shape in children for record in self.records(shape, child.layer)]
        self.size = self.main
        inside = [record.changed(group=number) for record in inside]
        box = _bounds([point for _, shape in children for point in _reach(shape)])
        self.boxes[item.id] = box
        name = item.name.encode("mac_roman", "replace")
        if len(name) > raw.LONGEST_NAME:
            self.new.note(f"name-lost: The name of a symbol was cut to {raw.LONGEST_NAME} letters")
        record = Record.new(raw.SYMBOL, box=box, symbol=number, scale=self.main)
        name = name[: raw.LONGEST_NAME]
        data = bytearray(record.data)
        data[raw.SYMBOL_NAME : raw.SYMBOL_NAME + 1 + len(name)] = bytes([len(name)]) + name
        return Record(raw.SYMBOL, bytes(data)), inside

    def only_symbols(self):
        """Whether there's still nothing in a library but a copy of each symbol, to look at."""
        known = {item.id for item in self.original.symbols}
        return all(
            item.word == "symbol copy" and len(item.shapes) == 1 and isinstance(item.shapes[0], Reference)
            and item.shapes[0].target in known and not item.children
            for item in self.original.objects
        )  # fmt: skip

    def library(self):
        if len(self.new.symbols) > raw.LIBRARY_SYMBOLS:
            raise FormatError(f"A library can only have {raw.LIBRARY_SYMBOLS} symbols")
        old = {id(symbol.record): symbol for symbol in self.source.symbols}
        self.symbols = {item.id: 0 for item in self.new.symbols}
        self.main = self.size = 1.0
        found = []
        for item in self.new.symbols:
            if item.id in self.same:
                found.append(old[id(item.source)])
                continue
            record, inside = self.symbol(item)
            name = record.text
            entry = bytes([len(name)]) + name.ljust(raw.LONGEST_NAME, b"\0") + bytes(4) + raw.ENTRY_END
            found.append(raw.Symbol(record, inside, entry))
        return replace(self.source, symbols=found, problem="").to_bytes()

    # Shapes.

    def reach(self, shape):
        """Some points that show how far a shape goes, or a copy of a symbol."""
        if not isinstance(shape, Reference):
            return _reach(shape)
        left, bottom, right, top = self.boxes.get(shape.target, (0.0, 0.0, 0.0, 0.0))
        corners = ((left, bottom), (right, bottom), (right, top), (left, top))
        return [shape.place.point(corner)[:2] for corner in corners]

    def records(self, shape, layer):
        layer = self.layer if layer is None else layer
        make = {
            Line: self.line, Arc: self.arc, Ellipse: self.ellipse, BSpline: self.curve, Bezier: self.curve,
            Outline: self.box, Hatch: self.hatch, Area: self.area, Text: self.text, Reference: self.copy,
            Marker: self.marker, Dimension: self.dimension,
        }.get(type(shape))  # fmt: skip
        return make(shape, layer) if make else []

    def point(self, point):
        return point[0] * self.size, point[1] * self.size

    def colour(self, colour, layer, line=False):
        colour = self.new.layers[layer].colour if colour.by else colour
        rgb = self.new.rgb(colour)
        if rgb is None:
            dark = sum(self.original.paper) <= 382
            rgb = (255, 255, 255) if dark else (0, 0, 0)
        seen = tuple(self.original.paper) != (255, 255, 255) if line else sum(self.original.paper) <= 382
        if seen and tuple(rgb) == (255, 255, 255):
            # The paper is always white.
            self.new.note("colour-changed: What was white is black now, as the paper is white")
            rgb = 0, 0, 0
        return tuple(value * 257 for value in rgb)

    def looks(self, pen, layer, dashed=True):
        """The numbers of a record that say how a line looks."""
        width = round(pen.width * 100) if pen.width and pen.on_paper else WIDTHS.get(pen.weight, WIDTHS[1])
        width = min(max(width, 1), MOST_WIDTH)
        number = tables.PENS.index(width) + 1 if width in tables.PENS else 1
        found = {"layer": layer, "pen": number, "width": width, "colour": self.colour(pen.colour, layer, line=True)}
        if dashed:
            styles = {dots: style for style, dots in tables.DASHES.items() if style != tables.BREAK}
            broken = pen.name == tables.BREAK_NAME
            found["style"] = tables.BREAK if broken else styles.get(tuple(pen.dots), tables.SOLID)
        return found | {"scale": self.main}

    def line(self, shape, layer):
        points = [self.point(point) for point in shape.places]
        if shape.closed and len(points) > 2:
            points.append(points[0])
        looks = self.looks(shape.pen, layer)
        arrows, others = self.ends(shape)
        other = [record for end in others for record in self.records(end, layer)]
        if len(points) == 2:
            return [Record.new(raw.LINE, points=(*points[0], *points[1]), ends=arrows, **looks), *other]
        if arrows:
            # Only a line between two points can have them.
            count = len(points) - 2
            first, last = (
                Line(part, shape.pen, ends=ends)
                for part, ends in ((shape.places[:2], (shape.ends[0], "")), (shape.places[count:], ("", shape.ends[1])))
            )
            sizes = shape.end_sizes
            first.end_sizes, last.end_sizes = (sizes[0], 0), (0, sizes[1])
            rest = Line(shape.places[1:-1], shape.pen)
            return [
                record for part in (first, rest, last) if len(part.points) > 1 for record in self.records(part, layer)
            ] + other
        return [*other, self.new_curve(POLYLINE, points, looks)] if len(points) > 2 else []

    def ends(self, shape):
        """The arrows of a line as the program has them, and shapes for those that it can't have."""
        # A library has none of its own.
        settings = self.source and self.source.settings or tables.new_settings(raw.SETTINGS)
        usual = struct.unpack_from(">d", settings, tables.END_SIZES[tables.ARROW])[0] / self.size
        found, others = 0, []
        for place, (name, size) in enumerate(zip(shape.ends, shape.end_sizes, strict=True)):
            if name == "arrow" and math.isclose(size, usual, rel_tol=0.01):
                found |= tables.ARROW << (START_SHIFT, END_SHIFT)[place]
            elif name:
                one = replace(shape, ends=tuple(name if at == place else "" for at in range(2)))
                others += parts.line_ends(one, 1 / self.main)
        return found, others

    def new_curve(self, kind, points, looks, *sizes):
        sizes = (*sizes, 10.0, 10.0, 10.0)[:3]
        return Record.new(raw.CURVE, _packed(points), kind=kind, count=len(points), sizes=sizes, **looks)

    def arc(self, shape, layer):
        start, end = self.angles(shape)
        values = {"centre": self.point(shape.centre), "radius": shape.radius * self.size, "angles": (start, end)}
        others = [record for end in parts.line_ends(shape, 1 / self.main) for record in self.records(end, layer)]
        return [Record.new(raw.ARC, **values, **self.looks(shape.pen, layer)), *others]

    @staticmethod
    def angles(shape):
        """The start and end in degrees, anticlockwise."""
        if _whole(shape):
            return 0.0, 360.0
        start, end = sorted((shape.start, shape.end))
        return math.degrees(start) % 360, math.degrees(end) % 360

    def ellipse(self, shape, layer):
        points = [self.point(point) for point in _corners(shape.centre, shape.radii, shape.angle)]
        return [self.new_curve(ELLIPSE, points, self.looks(shape.pen, layer), *self.angles(shape))]

    def curve(self, shape, layer):
        kind, points = CURVED, shape.places
        if isinstance(shape, Bezier) and shape.degree == 3:
            kind, points = SPLINE, held(shape)
        return [self.new_curve(kind, [self.point(point) for point in points], self.looks(shape.pen, layer))]

    def box(self, shape, layer):
        (left, bottom, right, top), radius = corner_of(shape)
        points = [self.point(point) for point in ((left, bottom), (right, bottom), (right, top), (left, top))]
        return [self.new_curve(ROUNDED, points, self.looks(shape.pen, layer), radius * self.size)]

    def marker(self, shape, layer):
        if shape.kind != "point":
            self.new.note("marker-lost: A mark for the screen was left out")
            return []
        looks = {"layer": layer, "pen": 1, "width": tables.PENS[0], "style": tables.SOLID, "scale": self.main}
        return [self.new_curve(MARKERS, [self.point(point) for point in shape.places], looks)]

    def hatch(self, shape, layer):
        looks = self.looks(shape.pen, layer, dashed=False)
        if shape.pen.dots:
            self.new.note("dash-changed: The lines of a hatch are solid now")
        return self.filled(shape, looks, tables.LINES, shape.spacing * self.size, shape.angle)

    def area(self, shape, layer):
        fill, found = shape.fill, []
        looks = {"layer": layer, "pen": 1, "width": tables.PENS[0], "colour": self.colour(fill.colour, layer)}
        looks["scale"] = self.main
        for angle, spacing in ruling.pairs(fill):
            found += self.filled(shape, looks, tables.LINES, spacing, angle)
        if not ruling.pairs(fill):
            kind, number = tables.fills().get(fill.dots or fill.cover, (tables.GREY, len(tables.GREYS)))
            found += self.filled(shape, looks, kind, float(number), 0.0)
        for edge in shape.boundaries if shape.pen else []:
            edge = Line(edge, shape.pen, not shape.open) if isinstance(edge, list) else replace(edge, pen=shape.pen)
            found += self.records(edge, layer)
        return found

    def filled(self, shape, looks, kind, spacing, angle):
        edges, corners, fine = [], [], 0.01 / self.size
        for edge in shape.boundaries:
            if isinstance(edge, Arc):
                edge = Ellipse(edge.centre, (edge.radius, edge.radius), 0, edge.start, edge.end, edge.pen)
            if isinstance(edge, Ellipse) and _whole(edge) and (not edge.angle or edge.radii[0] == edge.radii[1]):
                edges.append((self.point(edge.centre), self.point(edge.radii)))
                corners.append(None)
                continue
            points = [self.point(point) for point in (edge if isinstance(edge, list) else curves.flatten(edge, fine))]
            if len(points) > 1 and points[0] == points[-1]:
                points.pop()
            if len(points) > 2:
                edges.append(points)
                corners.append(points)
        values = {"kind": kind, "spacing": spacing, "angle": math.degrees(angle) % 180, **looks}
        if not edges or not spacing:
            return []
        if sum(len(points) for points in corners if points) <= MOST_POINTS:
            return [_filled(edges, corners, values)]
        self.new.note("fill-changed: An area with too many corners was cut up")
        flat = [
            points or curves.flatten(Ellipse(*edge, 0, 0, math.tau, Pen()), 0.01)[:-1]
            for edge, points in zip(edges, corners, strict=True)
        ]
        joined = [geometry.join_holes(group) for group in geometry.separate(flat)]
        pieces = [piece for points in joined for piece in geometry.cut_up(points, MOST_POINTS - 1)]
        return [_filled([piece], [piece], values) for piece in pieces if len(piece) > 2]

    def text(self, shape, layer):
        letters = shape.text.replace("\n", " ").encode("mac_roman", "replace")[:255]
        if not letters.strip() or not shape.height:
            return []
        number, known = tables.font_number(shape.font)
        if not known:
            self.new.note("text-changed: The letters are in another font, as the Macintosh doesn't have theirs")
        font = tables.font_name(number)
        height = shape.height * self.size / tables.capital(font)
        length = height * tables.width(shape.text, font)
        wanted = shape.length * self.size
        if wanted and length > wanted * WIDER:
            # The letters can't be squeezed, so a narrower text has to be smaller to fit.
            self.new.note("text-changed: A text is smaller, as the letters are wider")
            height *= wanted / length
            length = wanted
        level = math.cos(shape.angle), math.sin(shape.angle)
        place, align = self.point(shape.position), ALIGNS.index(shape.align)
        start = labels.along(place, level, -length * align / 2)
        end, up = labels.along(start, level, length), (-level[1], level[0])
        box = (*start, *end, *labels.along(end, up, height), *labels.along(start, up, height))
        values = {
            "position": place, "point": USUAL_POINT + align, "flags": 1, "height": height, "stretch": 1.0,
            "angle": math.degrees(shape.angle) % 360, "slant": math.degrees(shape.slant), "font": number, "box": box,
        }  # fmt: skip
        tail = bytes([len(letters)]) + letters + bytes(8)
        return [Record.new(raw.TEXT, tail, **values, **self.looks(shape.pen, layer, dashed=False))]

    def dimension(self, shape, layer):
        if isinstance(shape.style, own.Ours):
            sizes = {name: struct.unpack_from(">d", self.settings, place)[0] for name, place in SETTINGS.items()}
            shape = own.ready(shape, {name: size / self.size for name, size in sizes.items()})
        style = shape.style
        points = [self.point(point) for point in shape.places]
        box = tuple(value for point in style.box for value in self.point(point))
        first, second, third = points[0], points[1], (0.0, 0.0)
        if style.kind in (labels.ANGLE, labels.REFERENCE):
            third = points[2]
        elif style.kind == labels.DIAMETER:
            third = tuple((a + b) / 2 for a, b in zip(first, second, strict=True))
        elif style.kind == labels.RADIUS:
            third = 0.0, 360.0
        elif style.kind == labels.ALONG:
            third = second
        letters = shape.text.encode("mac_roman", "replace")[:255]
        radius = style.side if style.kind == labels.ANGLE else shape.radius
        values = {
            "first": first, "second": second, "third": third, "radius": radius * self.size, "box": box,
            "places": style.places, "kind": style.kind, "height": style.height * self.size, "flags": raw.USUAL_FLAGS,
        }  # fmt: skip
        tail = bytes([len(letters)]) + letters
        return [Record.new(raw.DIMENSION, tail, **values, **self.looks(shape.pen, layer, dashed=False))]

    def copy(self, shape, layer):
        place = shape.place
        across, up = place.scale
        up = -up if place.mirrored else up
        box = self.boxes.get(shape.target, (0.0, 0.0, 0.0, 0.0))
        corners = [(box[0], box[1]), (box[2], box[1]), (box[2], box[3]), (box[0], box[3])]
        corners = [place.direction(corner)[:2] for corner in corners]
        values = {
            "symbol": self.symbols[shape.target], "position": self.point(place.origin), "across": across, "up": up,
            "angle": math.degrees(place.angle) % 360, "box": [value for corner in corners for value in self.point(corner)],
        }  # fmt: skip
        return [Record.new(raw.COPY, layer=layer, scale=self.main, **values)]


def _filled(edges, corners, values):
    """The record for an area. An edge is either corners, or the centre and radii of an ellipse if it has none."""
    data, reach = [], []
    for edge, points in zip(edges, corners, strict=True):
        if points is None:
            centre, radii = edge
            data.append(struct.pack(">H4d", raw.ROUND, *centre, *radii))
            reach += _corners(centre, radii, 0)
        else:
            data.append(struct.pack(">H", len(points)) + _packed([*points, points[0]]))
            reach += points
    return Record.new(raw.HATCH, b"".join(data), count=(len(edges) - 2) & 0xFFFF, box=_bounds(reach), **values)


def _reach(shape):
    """Some points that show how far a shape goes."""
    if isinstance(shape, Reference):
        return [shape.place.origin[:2]]
    if isinstance(shape, Text):
        return [shape.position]
    if isinstance(shape, (Marker, Dimension)):
        return shape.places
    if isinstance(shape, (Area, Hatch)):
        edges = (edge if isinstance(edge, list) else _reach(edge) for edge in shape.boundaries)
        return [point for edge in edges for point in edge]
    if isinstance(shape, Arc) and _whole(shape):
        return _corners(shape.centre, (shape.radius, shape.radius), 0)
    size = max(shape.radius if isinstance(shape, Arc) else max(getattr(shape, "radii", (0,))), 1)
    return curves.flatten(shape, size / 100)
