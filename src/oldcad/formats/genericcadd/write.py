"""Turns a general drawing into a Generic CADD 6 file."""

import itertools
import math
import struct
from dataclasses import replace

from oldcad.formats.firstcadd import places
from oldcad.formats.genericcadd import document as raw
from oldcad.formats.genericcadd import letters, own, tables
from oldcad.formats.genericcadd.convert import FINE, PROGRAM, SHOWN, convert, unit_of
from oldcad.formats.genericcadd.document import Document, Record, record, row
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import (
    Arc,
    Area,
    Bezier,
    BSpline,
    Conic,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Marker,
    Outline,
    Pen,
    Place,
    Reference,
    Spline,
    Text,
)
from oldcad.shared import curves, extent, geometry, lettering, native, ruling
from oldcad.shared.ruling import Hatch
from oldcad.shared.simplify import Limits, at_real_size, simplify

CURVES = Spline, BSpline, Conic
CURVE_POINTS = 100  # in one curve that's written here
FINENESS = 5000  # how many times smaller than a curve its errors have to be
MOST_RULES = 5000  # lines in one piece of hatching
SAME = 1e-6  # how far off a number can be and still be the same, as a part of the biggest
NAME, LAYER_NAME = 8, 9  # letters in the name of a component or a view, and in that of a layer
LETTER = 0.8  # how wide one is taken to be, in sizes of a text
GAP, SPACE = letters.GAP / letters.SIZE, letters.SPACE / letters.SIZE
FONT = b"OLDCAD"  # the name of the one that new letters are in
OTHER_LETTERS = "DESI-III"  # the font of those that aren't in the one that's nearly the program's own
SWAPPED = str.maketrans("ØøØ⌀", "φφφφ")  # as the letters of DOS only have that one
MAIN = b"ENGINEER"  # the font that the program has for dimensions
DEFINED = 99  # the colour that the definition of a letter has
DEFINITIONS = 255  # components that the program has room for
IN_DEFINITION = 255  # what's in the place of a component's number in the start of an area's definition
LINE_END = 0x7FFE


def _keeps(shape):
    """What the program has that's odd: its own dimensions, curves, and edges that are made of several things."""
    if isinstance(shape, Dimension):
        return isinstance(shape.style, own.Ours)
    if isinstance(shape, Outline):
        return all(isinstance(part, (Arc, Line)) for part in shape.parts)
    return isinstance(shape, CURVES)


def glyph(letter):
    """The lines of a letter, in sizes of a text."""
    found, size = letters.CELLS.get(letter), letters.SIZE
    if found is None and not letter.isspace():
        font = lettering.KNOWN[OTHER_LETTERS]
        letter = lettering.nearest("Ø" if letter == "φ" and "φ" not in font.letters else letter, font.letters)
        found, size = font.letters[letter], font.height
    return [[(x / size, y / size) for x, y in line] for line in found or ()]


def ends(letter):
    """The left and the right of what's drawn of a letter."""
    xs = [x for line in glyph(letter) for x, _ in line]
    return (min(xs), max(xs)) if xs else (0, SPACE)


def length_of(text):
    """How long a text is, in the widths of a letter."""
    wide = sum(right - left for left, right in map(ends, text))
    return (wide + GAP * max(len(text) - 1, 0)) / LETTER


DOTTED = tuple(tables.dashes(style, 1)[0] for style in tables.PATTERNS)

LIMITS = Limits(
    program=PROGRAM,
    unit="",
    shapes=(Line, Arc, Ellipse, Bezier, Area, Hatch, Text, Marker, Reference),
    styles=((), *tables.PATTERNS.values()),
    dotted=DOTTED,
    weights=tuple(range(1, tables.WIDTHS)),
    fills=(Fill(),),
    keeps_fill=lambda fill: ruling.is_ruled(fill),
    palette=tables.COLOURS,
    paper=tables.COLOURS[tables.PAPER],
    layers=256,
    first_layer=0,
    layer_name=LAYER_NAME,
    hides_layers=False,
    text=250,
    letters="cp437",
    aligns=("left",),
    length_of=length_of,
    degree=3,
    slants=True,
    mirrored_text=True,
    spacing=True,
    holes=True,
    several=True,
    saved_views=True,
    keeps=_keeps,
    furthest=raw.FURTHEST,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was. A component or a font stays
    one if there's nothing new beside it.
    """
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    original = native.given_back(original, Document)
    if before and before == replace(original, format=before.format, notes=before.notes):
        return source.to_bytes(), []
    usable = before and before.unit == original.unit and source.version != raw.OLD and not original.front
    same = _unchanged(before, original) if usable else set()
    shown = {item.id for item in original.objects if item.word == SHOWN and item.id in same}
    only_shown = bool(shown) and len(shown) == len(original.objects) and not source.head
    if not only_shown:
        same -= shown
    return _Writer(original, source if usable else None, same, only_shown).run()


def _unchanged(before, original):
    """The numbers of the objects and symbols that are as they were in the file, and still mean the same."""
    were = {item.id: item for item in (*before.objects, *before.symbols)}
    names = {item.id: item.name for item in before.symbols}
    now = {item.id: item.name for item in original.symbols}

    def is_same(item):
        parts = [item, *item.children]
        if item.layer in original.layers and not original.layers[item.layer].visible:
            return False
        targets = {shape.target for part in parts for shape in part.shapes if isinstance(shape, Reference)}
        return were.get(item.id) == item and all(now.get(target) == names.get(target) for target in targets)

    return {item.id for item in (*original.objects, *original.symbols) if is_same(item)}


def _has_copy(item):
    return any(isinstance(shape, Reference) for shape in item.shapes)


def _extents(new):
    """How far everything goes, in millimetres, as the program doesn't look for itself before it shows it all."""
    symbols, known = {symbol.id: symbol for symbol in new.symbols}, {}

    def around(items):
        points = [point[:2] for item in items for shape in item.picture for point in reach(shape)]
        if not points:
            return []
        xs, ys = zip(*points, strict=True)
        return [(x, y) for x in (min(xs), max(xs)) for y in (min(ys), max(ys))]

    def reach(shape):
        if isinstance(shape, Reference):
            if shape.target not in known:
                known[shape.target] = ()  # if it's in itself
                known[shape.target] = around(symbols[shape.target].children) if shape.target in symbols else ()
            return [shape.place.point(corner) for corner in known[shape.target]]
        if isinstance(shape, (Arc, Ellipse)):
            return curves.flatten(shape, math.inf)
        if isinstance(shape, Dimension) and isinstance(shape.style, own.Ours):
            _, rows = own.packed(shape, 1)
            return [struct.unpack_from("<2f", row, 2) for row in rows[4:6]]  # the corners of all of it
        points = extent.points_of(shape)
        if isinstance(shape, Text):
            up = -math.sin(shape.angle) * shape.height, math.cos(shape.angle) * shape.height
            points = [*points, *((x + up[0], y + up[1]) for x, y in points)]
        return points

    corners = around(new.objects)
    unit = UNITS.get(new.unit, 1)
    return tuple(value * unit for value in (*corners[0], *corners[-1])) if corners else None


class _Writer:
    def __init__(self, original, source, same, only_shown):
        self.source, self.same, self.only_shown = source, same, only_shown
        self.unit = next((code for code, name in tables.NAMES.items() if name == original.unit), tables.MILLIMETRES)
        self.size = tables.per_inch(self.unit)
        if source:
            self.unit, self.size = unit_of(source)
        self.original, self.known = original, {item.id: item for item in original.everything()}
        # The letters, areas and attributes of the old file, as what's the same needs them.
        self.letters, self.areas, self.fields, self.was = {}, {}, {}, {}
        if source:
            self.collect(source)
        self.new_areas, self.components = [], {}
        self.names, self.numbers = {}, {}
        self.inside = 0

    def collect(self, source):
        known = {raw.LETTER: self.letters, raw.COMPONENT: self.was, raw.ATTRIBUTE: self.fields}
        name_at = {raw.LETTER: 1, raw.COMPONENT: 1, raw.ATTRIBUTE: 4}
        open_ones = []
        for one in source.records:
            if one.kind in raw.STARTS:
                members = []
                if one.kind in known:
                    known[one.kind].setdefault(one.name(name_at[one.kind]), members)
                else:
                    self.areas[round(one.numbers(0)[1])] = members
                open_ones.append(members)
            if open_ones:
                open_ones[-1].append(one)
                if one.kind in raw.STARTS.values():
                    open_ones.pop()

    def run(self):
        limits = replace(LIMITS, unit=tables.NAMES[self.unit], keeps_copy=_Copies(self.original).fits)
        original = self.original
        plain = _with_letters(own.remade(original, self.same, extent.millimetre(original)), self.same)
        plain = at_real_size(plain)
        new = simplify(plain, limits, same=self.same)
        if len(new.symbols) > DEFINITIONS:
            shapes = tuple(kind for kind in LIMITS.shapes if kind is not Reference)
            self.same -= {item.id for item in original.objects if _has_copy(item)}
            new = simplify(plain, replace(limits, shapes=shapes), same=self.same)
            new.symbols = []
        self.new = new
        self.millimetre = extent.millimetre(new)
        self.across = max(1e-9, _across(extent.around(new)) / 25.4 * tables.per_inch(self.unit))
        self.line_scale = self.scale_of_lines()
        self.name_components()
        for symbol in new.symbols:
            self.component(symbol)
        self.inside = 0
        loose = [] if self.only_shown else [one for item in new.objects for one in self.item(item)]
        same = [one for members in (loose, *self.components.values()) for one in members]
        records = [] if self.only_shown else [*self.layer_names(), *self.views()]
        records += self.definitions(same)
        records += [one for members in self.components.values() for one in members]
        records += loose
        head = b"" if self.only_shown else self.head(records)
        return Document(head, records).to_bytes(), new.notes

    def definitions(self, used):
        """The letters, areas and attributes that something has."""
        if self.only_shown and not self.was:
            return [one for members in self.letters.values() for one in members]
        names, numbers, fields = set(), set(), set()
        for one in used:
            if one.kind == raw.PLACED_LETTER:
                names.add(one.name(3))
            elif one.kind == raw.TEXT:
                count = int.from_bytes(one.rows[0][:2], "little")
                said = b"".join(one.rows[6:])[:count]
                names |= {one.name(4) + bytes([code]) for code in said}
            elif one.kind in (raw.PLACED_FILL, raw.PLACED_HATCH):
                numbers.add(round(one.numbers(2)[1]))
            elif one.kind in (raw.PLACED_ATTRIBUTE, raw.INNER_ATTRIBUTE):
                fields.add(one.name(4))
        found = [members for name, members in self.letters.items() if name in names or fields and name[:4] == b"MAIN"]
        found += [members for number, members in self.areas.items() if number in numbers]
        found += [members for name, members in self.fields.items() if name in fields]
        return [one for members in found for one in members]

    # The header.

    def scale_of_lines(self):
        """How long a pattern of the first size is, so that the patterns of all the lines are a few times that."""
        if self.source:
            return (self.source.setting(raw.LINE_SCALE) or 1) * self.size
        found = {
            sum(shape.pen.dashes)
            for item in self.new.everything()
            for shape in item.shapes
            if isinstance(getattr(shape, "pen", None), Pen) and any(shape.pen.dashes)
        }
        if not found:
            return self.size
        if max(found) > tables.LONGEST * min(found):
            self.new.note("dash-changed: A line has the nearest style there is")
        return max(min(found), max(found) / tables.LONGEST)

    def head(self, records):
        """The settings, with the box round everything and how many rows there are."""
        if self.source and self.source.head:
            head = bytearray(self.source.head)
        else:
            head = bytearray(tables.header())
            struct.pack_into("<H", head, raw.UNIT, self.unit)
            head[raw.UNIT_AGAIN] = self.unit
            struct.pack_into("<f", head, raw.PER_UNIT, self.size)
            head[raw.METRIC] = self.unit in (tables.MILLIMETRES, tables.CENTIMETRES, tables.METRES)
            sign = tables.SIGNS[self.unit].encode()
            head[raw.SIGN : raw.SIGN + 1 + len(sign)] = bytes([len(sign)]) + sign
            struct.pack_into("<f", head, raw.LINE_SCALE, self.line_scale / self.size)
        struct.pack_into("<I", head, raw.COUNT, sum(len(one.rows) + 1 for one in records) + 1)
        box = _extents(self.new) or (0, 0, 1, 1)
        inches = 1 / 25.4
        left, bottom, right, top = (value * inches for value in box)
        struct.pack_into("<4f", head, raw.BOX, left, right, bottom, top)
        view = self.new.last_view
        view = [value / self.size for value in view.box] if view and view.box else [left, bottom, right, top]
        struct.pack_into("<4f", head, raw.SCREEN, *view)
        return bytes(head)

    def layer_names(self):
        for number, layer in sorted(self.new.layers.items()):
            name = layer.name.encode("cp437", "replace")[:LAYER_NAME]
            if name and layer.name != str(number):
                yield record(raw.LAYER, [_named(name)], layer=number)

    def views(self):
        for view in self.new.saved_views:
            left, bottom, right, top = view.box
            name = view.name.encode("cp437", "replace")[:NAME]
            yield record(raw.VIEW, [self.at(1, (left, bottom)), self.at(2, (right, top)), _named(name), row(4)])

    # Components.

    def name_components(self):
        taken = set()
        for symbol in self.new.symbols:
            # One that's the same keeps its name, whatever that is.
            name = symbol.name.encode("cp437", "replace")
            if symbol.id in self.same and name in self.was and name not in taken:
                self.names[symbol.id] = name
                taken.add(name)
        for number, symbol in enumerate(self.new.symbols, 1):
            if symbol.id not in self.names:
                self.names[symbol.id] = self.name(symbol, taken)
                taken.add(self.names[symbol.id])
            self.numbers[self.names[symbol.id]] = number

    def name(self, symbol, taken):
        """A name like that of a DOS file."""
        found = "".join(letter if letter.isalnum() else "_" for letter in symbol.name.upper())
        plain = found.encode("ascii", "replace").replace(b"?", b"_") or b"PART"
        short, number = plain[:NAME], 1
        while short in taken:
            number += 1
            end = b"%d" % number
            short = plain[: NAME - len(end)] + end
        if symbol.name and short.decode() != symbol.name:
            self.new.note(
                f"symbol-changed: The names of some symbols were changed, as they have up to {NAME} letters, all capitals"
            )
        return short

    def component(self, symbol):
        name = self.names[symbol.id]
        number = self.inside = self.numbers[name]
        if symbol.id in self.same:
            self.components[name] = [self.numbered(one) for one in self.was[name]]
            return
        members = [one for item in symbol.children or [symbol] for one in self.item(item)]
        start = record(raw.COMPONENT, [row(1), _named(name), row(3)], colour=tables.WHITE, width=number)
        end = record(raw.COMPONENT_END, [row(1)], inside=number, colour=tables.WHITE)
        self.components[name] = [start, *members, end]

    def numbered(self, one):
        """A record from the old file, with the numbers that components have now."""
        head = bytearray(one.head)
        if one.kind == raw.COMPONENT:
            head[7] = self.inside
        else:
            head[4] = self.inside
        if one.kind == raw.PLACED_COMPONENT:
            head[7] = self.numbers.get(one.name(3), 0)
        return Record(bytes(head), one.rows)

    # Objects.

    def item(self, item):
        """The records for an object that's been cut down to what there is."""
        if item.id in self.same:
            return [self.numbered(one) for one in item.source]
        found = []
        for shape in item.shapes:
            layer = item.layer if shape.layer is None else shape.layer
            found += self.shape(shape, layer or 0, item)
        return found + [one for child in item.children for one in self.item(child)]

    def at(self, number, point):
        return row(number, *(value / self.size for value in point[:2]))

    def add(self, kind, rows, layer, pen):
        colour = pen.colour
        if colour.number is None or colour.by:
            layers = self.new.layers
            colour = layers[layer if layer in layers else min(layers)].colour
        width = pen.weight if pen.weight > 1 else 0
        return record(kind, rows, layer, self.inside, colour.number, self.style(pen), width)

    def drawn(self, kind, points, layer, pen):
        return self.add(kind, [self.at(number, point) for number, point in enumerate(points, 1)], layer, pen)

    def style(self, pen):
        """The number of a line type."""
        if pen.dots in DOTTED:
            return DOTTED.index(pen.dots) + 1
        if not any(pen.dashes):
            return 0
        long = sum(pen.dashes)
        parts = [length / long for length in pen.dashes]
        alike = {
            number: max(map(lambda a, b: abs(a - b), parts, self.whole(pattern)))
            for number, pattern in tables.PATTERNS.items()
            if len(pattern) == len(parts)
        }
        number = min(alike, key=alike.get, default=3)
        times = min(max(round(long / sum(tables.PATTERNS[number]) / self.line_scale), 1), tables.LONGEST)
        return times * tables.SIZES + number

    @staticmethod
    def whole(pattern):
        return [part / sum(pattern) for part in pattern]

    def shape(self, shape, layer, item):
        if isinstance(shape, Marker):
            # The colour isn't in the shape, but in the sign that was drawn for it.
            old = self.known.get(item.id)
            ours = old and isinstance(old.source, list) and old.drawn
            pen = ours[0].pen if ours else Pen()
            return [self.drawn(raw.POINT, [point], layer, replace(pen, weight=1)) for point in shape.places]
        if isinstance(shape, Reference):
            return [self.copy(shape, layer)]
        if isinstance(shape, Dimension):
            kind, rows = own.packed(shape, self.size)
            return [self.add(kind, rows, layer, shape.pen)]
        if isinstance(shape, Text):
            return self.text(shape, layer)
        if isinstance(shape, Hatch):
            return self.hatch(shape.boundaries, [(shape.angle, shape.spacing)], (), layer, shape.pen)
        if isinstance(shape, Area):
            return self.area(shape, layer)
        return [self.drawn(kind, points, layer, shape.pen) for kind, points in self.parts(shape)]

    def parts(self, shape):
        """The kinds and points of the records for a line or a curve."""
        if isinstance(shape, Outline):
            found = [part for one in shape.parts for part in self.parts(one)]
            start, end = (curves.flatten(shape.parts[place], math.inf)[place] for place in (0, -1))
            if shape.closed and math.dist(start[:2], end[:2]) > SAME * self.across:
                found.append((raw.LINE, [end, start]))
            return found
        if isinstance(shape, Arc):
            return [_arc(shape)]
        if isinstance(shape, Ellipse):
            return _ellipse(shape)
        if isinstance(shape, Bezier):
            return [(raw.BEZIER, shape.places)]
        if isinstance(shape, CURVES):
            return self.curve(shape)
        points = list(shape.places)
        if shape.closed and len(points) > 2:
            points.append(points[0])
        pairs = [pair for pair in itertools.pairwise(points) if pair[0][:2] != pair[1][:2]] or [points[:2]]
        if len(pairs) > 1:
            self.new.note("line-changed: A line with corners became single lines")
        return [(raw.LINE, list(pair)) for pair in pairs]

    def curve(self, shape):
        """Curves that go through enough of the points of any other kind of curve."""
        if isinstance(shape, Spline) and self.original.program == PROGRAM:
            return [(raw.CURVE, shape.places)]
        size = _size(curves.flatten(shape, math.inf))
        tolerance = size / FINENESS or 1e-9
        points = curves.flatten(shape, tolerance / 4)
        self.new.note(
            "curve-changed: A curve goes through points of the old one, and the program bends it between them",
            tolerance,
        )
        found = []
        for run in places.runs(points):
            for start in range(0, len(run) - 1, CURVE_POINTS - 1):
                part = places.fewest(run[start : start + CURVE_POINTS], tolerance, *FINE)
                found.append((raw.LINE if len(part) == 2 else raw.CURVE, part))
        return found

    def copy(self, shape, layer):
        name = self.names[shape.target]
        across, up = shape.place.scale
        rows = [
            self.at(1, shape.place.origin),
            row(2, across, -up if shape.place.mirrored else up),
            row(3, math.degrees(shape.place.angle) % 360),
            _named(name),
            row(5),
        ]
        made = self.add(raw.PLACED_COMPONENT, rows, layer, Pen(colour=shape.colour))
        made.head = made.head[:7] + bytes([self.numbers[name]]) + made.head[8:]
        return made

    # Areas.

    def area(self, shape, layer):
        fill = shape.fill
        pen = Pen(colour=fill.colour)
        if ruling.is_ruled(fill):
            ruled = [(angle, spacing * self.millimetre) for angle, spacing in ruling.pairs(fill)]
            found = self.hatch(shape.boundaries, ruled, ruling.marks(fill), layer, pen)
        else:
            found = self.placed(raw.FILL, shape.boundaries, [], layer, pen)
        if shape.pen:
            for edge in shape.boundaries:
                edge = Line(edge, shape.pen, not shape.open) if isinstance(edge, list) else edge
                found += [self.drawn(kind, points, layer, shape.pen) for kind, points in self.parts(edge)]
        return found

    def hatch(self, boundaries, ruled, marks, layer, pen):
        """A pattern, which has all of its lines in the file."""
        corners = curves.boundaries(Area(boundaries, None), self.across / 20000)
        corners = [[point[:2] for point in edge] for edge in corners if len(edge) > 2]
        if not corners:
            return []
        xs, ys = ([point[axis] for edge in corners for point in edge] for axis in (0, 1))
        lines = []
        for angle, spacing in ruled:
            across = abs((max(xs) - min(xs)) * math.sin(angle)) + abs((max(ys) - min(ys)) * math.cos(angle))
            if across > spacing * MOST_RULES:
                self.new.note("fill-changed: Hatching with very many lines has fewer")
                spacing = across / MOST_RULES
            lines += geometry.hatch_lines(corners, spacing, angle, geometry.MOST_CORNERS)
        if marks:
            lines += geometry.repeated_marks(corners, marks, self.millimetre, geometry.MOST_CORNERS)
        pairs = [pair for line in lines for pair in itertools.pairwise(line) if pair[0][:2] != pair[1][:2]]
        return self.placed(raw.HATCH, boundaries, pairs, layer, replace(pen, dots=(), dashes=()))

    def placed(self, kind, boundaries, lines, layer, pen):
        """An area, whose definition has its edges and the lines in it, from its first corner."""
        edges = [
            part
            for edge in boundaries
            if edge
            for part in self.parts_of_edge(Line(edge, closed=True) if isinstance(edge, list) else edge)
        ]
        if not edges:
            return []
        number = max(self.areas, default=0) + 1
        x, y = edges[0][1][0][:2]
        one = self.add(kind, [], layer, pen)
        colour, was = one.colour, self.inside
        members = [
            record(kind, [self.at(at, (px - x, py - y)) for at, (px, py, *_) in enumerate(points, 1)], colour=colour)
            for kind, points in (*edges, *((raw.LINE, pair) for pair in lines))
        ]
        size = sum(len(member.rows) + 1 for member in members)
        start = [len(edges).to_bytes(4, "little") + bytes(2) + struct.pack("<f", number)]
        start.append(struct.pack("<H4xI", 2, size + 3))
        self.areas[number] = [
            record(kind, start, inside=IN_DEFINITION, colour=colour),
            *members,
            record(raw.STARTS[kind], [row(1)], colour=colour),
        ]
        rows = [self.at(1, (x, y)), row(2, 1, 1), row(3, 0, number), struct.pack("<HHI2x", 4, number & 0xFFFF, 0)]
        placed = raw.PLACED_FILL if kind == raw.FILL else raw.PLACED_HATCH
        return [record(placed, rows, layer, was, colour, 0, 1)]

    def parts_of_edge(self, edge):
        notes = list(self.new.notes)
        found = self.parts(edge)
        self.new.notes = notes  # as the corners of an area aren't lost
        return found

    # Texts.

    def text(self, shape, layer):
        said, font = shape.text.encode("cp437", "replace"), shape.font.encode("cp437", "replace")
        if not said.strip():
            return []
        pen = replace(shape.pen, dots=(), dashes=())
        if all(font + bytes([code]) in self.letters for code in said):
            wide = [self.known_ends(font + bytes([code])) for code in said]
            gap = GAP + shape.letter_spacing * LETTER
        else:
            if font != FONT:
                self.new.note("text-changed: The letters of a text are in a font of oldcad's, which is in the file")
            font, gap = FONT, GAP
            wide = [ends(letter) for letter in said.decode("cp437")]
            for letter in said.decode("cp437"):
                self.define(letter)
        units = sum(right - left for left, right in wide) + gap * (len(said) - 1)
        if not shape.proportional:
            units = len(said) - 1 + LETTER
        size = shape.length / units if shape.length and units > 0 else shape.width / LETTER
        up = -shape.height if shape.mirrored else shape.height
        lines = [said[start : start + raw.ROW].ljust(raw.ROW, b"\0") for start in range(0, len(said), raw.ROW)]
        rows = [
            struct.pack("<H2f", len(said), *(value / self.size for value in shape.position[:2])),
            (b"LP" if shape.proportional else b"LM") + struct.pack("<2f", size / self.size, up / self.size),
            struct.pack("<H2f", len(lines), math.degrees(shape.angle) % 360, math.degrees(shape.slant)),
            row(4, gap, (units if shape.proportional else len(said)) * size / self.size),
            _named(font),
            row(1, 1.5),
        ]
        rows += lines
        # Where each letter's definition is. The program finds that by itself.
        rows += [row(len(lines) + 1 + number) for number in range((len(said) + 1) // 2)]
        cos, sin = math.cos(shape.angle), math.sin(shape.angle)
        far = units * size * cos - up * sin, units * size * sin + up * cos
        rows += [self.at(LINE_END, far), row(LINE_END)]
        return [self.add(raw.TEXT, rows, layer, pen)]

    def known_ends(self, name):
        start = self.letters[name][0].rows[0]
        return [int.from_bytes(start[place : place + 2], "little", signed=True) / 10000 for place in (6, 8)]

    def define(self, letter):
        """Put one of our own letters in the file."""
        name = FONT + letter.encode("cp437")
        if name in self.letters:
            return
        lines = [
            record(raw.LINE, [row(1, *a), row(2, *b)])
            for stroke in glyph(letter)
            for a, b in itertools.pairwise(stroke)
        ]
        first = struct.pack("<H4x2h", 1, *(round(value * 10000) for value in ends(letter)))
        rows = [first, _named(name), struct.pack("<HI4x", ord(name[-1:]), 0)]
        start = record(raw.LETTER, rows, colour=DEFINED)
        self.letters[name] = [start, *lines, record(raw.LETTER_END, [row(1)])]


class _Copies:
    """Which copies the program would draw as they are. It adds up the angles of ones inside each other, even if the
    outer one is stretched or mirrored."""

    def __init__(self, original):
        self.symbols = {item.id: item for item in original.symbols}
        self.about = {}

    def fits(self, target, place):
        across, up = place.scale
        even = math.isclose(across, up, rel_tol=SAME) and not place.mirrored
        return even or not self.turns(target)

    def turns(self, symbol):
        """Whether there's a turned copy in a symbol, however deep it is."""
        if symbol.id not in self.about:
            self.about[symbol.id] = False  # for one that's in itself
            left, found = [symbol], False
            while left and not found:
                item = left.pop()
                left += item.children
                found = bool(item.place and math.sin(item.place.angle))
                for shape in item.shapes:
                    if isinstance(shape, Reference):
                        found = found or abs(math.remainder(shape.place.angle, math.pi)) > SAME
                        found = found or shape.target in self.symbols and self.turns(self.symbols[shape.target])
            self.about[symbol.id] = found
        return self.about[symbol.id]


def _with_letters(original, same):
    """A drawing with the signs for a diameter in its texts as the letter that the file can have for it."""

    def changed(shapes):
        return shapes and [
            replace(shape, text=shape.text.translate(SWAPPED))
            if isinstance(shape, Text) and shape.text != shape.text.translate(SWAPPED)
            else shape
            for shape in shapes
        ]

    def change(item):
        if item.id in same:
            return item
        children = [change(child) for child in item.children]
        return replace(item, shapes=changed(item.shapes), drawn=changed(item.drawn), children=children)

    return replace(
        original, objects=[change(item) for item in original.objects], symbols=[change(one) for one in original.symbols]
    )


def _named(name):
    return (bytes([len(name)]) + name)[: raw.ROW].ljust(raw.ROW, b"\0")


def _arc(shape):
    x, y = shape.centre[:2]
    turn = shape.end - shape.start

    def at(angle):
        return x + shape.radius * math.cos(angle), y + shape.radius * math.sin(angle)

    if abs(turn) >= math.tau * (1 - 1e-9):
        return raw.CIRCLE, [(x, y), at(shape.start)]
    points = [at(shape.start + turn * part) for part in (0, 0.5, 1)]
    if shape.radius * (1 - math.cos(turn / 2)) <= SAME * max(abs(value) for point in points for value in point):
        # The program can't find the circle for something this flat.
        return raw.LINE, points[::2]
    return raw.ARC, points


def _ellipse(shape):
    place = Place.at(shape.centre[:2], shape.radii, shape.angle)
    turn = shape.end - shape.start
    if abs(turn) >= math.tau * (1 - 1e-9):
        return [(raw.ELLIPSE, [place.point(point) for point in ((-1, 0), (1, 0), (0, -1), (0, 1))])]
    steps = max(1, math.ceil(abs(turn) / (math.pi / 8)))  # too short for anybody to see the difference
    step = turn / steps
    reach = 4 / 3 * math.tan(step / 4)
    found = []
    for number in range(steps):
        a, b = shape.start + step * number, shape.start + step * (number + 1)
        points = [
            (math.cos(a), math.sin(a)),
            (math.cos(a) - reach * math.sin(a), math.sin(a) + reach * math.cos(a)),
            (math.cos(b) + reach * math.sin(b), math.sin(b) - reach * math.cos(b)),
            (math.cos(b), math.sin(b)),
        ]
        found.append((raw.BEZIER, [place.point(point) for point in points]))
    return found


def _size(points):
    return max((math.dist(points[0], point) for point in points), default=0)


def _across(box):
    left, bottom, right, top = box
    return math.hypot(right - left, top - bottom)
