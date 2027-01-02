"""Turns a general drawing into a CAD/DRAW file.

Whatever hasn't changed since it was read keeps its record. The program has no texts of its own once they're drawn,
so they become lines here too, as it does that itself. It works out what a dimension says when it opens a file, at
the size on the paper, so only those that will still be right stay dimensions.
"""

import itertools
import math
import struct
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.caddraw import document as raw
from oldcad.formats.caddraw import tables
from oldcad.formats.caddraw.convert import KINDS, PROGRAM, convert
from oldcad.formats.caddraw.document import Document, Record, Symbol
from oldcad.formats.malzkassner.convert import spline
from oldcad.model import drawing
from oldcad.model.shapes import (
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
    Reference,
    Text,
)
from oldcad.shared import curves, geometry, lettering, native, parts, ruling
from oldcad.shared import dimensions as measures
from oldcad.shared.fonts import caddraw as letters
from oldcad.shared.ruling import Hatch
from oldcad.shared.simplify import DOT, Limits, at_real_size, simplify

FURTHEST = 1e6  # millimetres on the paper
# The program can't draw anything with more points than this once its curves are short lines, and a curve can become
# this many of those. Longer lines are cut up, and a hatch isn't drawn all at once but its record has to fit in 64 kB.
MOST, EACH, MOST_IN_HATCH = 2000, 20, 3000
SHEET, USED = (210, 297), 0.9  # the one that the program has if it doesn't know better, and how much of it to fill
SCALES = 1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000  # times smaller that things usually are on paper
THIN = 0.25  # millimetres, for a line that doesn't have a width
THINNEST, THICKEST = 0.1, 0.35  # that one with dashes can be, to get those right
ROUGHLY = 0.1  # how wrong a dash or a gap can be, for all of them being 1 long
MOST_DASHES = 20000  # that one line is cut up into
NUMBER = 1 << 16
FINE = 2000  # times smaller than a spline that its distance can be from the lines in its place, in an outline
DECIMALS = 2  # in what a dimension says
CLOSE = 1e-6
GROUP_AT = 64  # in a record

LIMITS = Limits(
    program=PROGRAM,
    about=("title", "author", "comment"),
    unit="mm",
    shapes=(Line, Lines, Arc, Ellipse, Bezier, Area, Text, Marker, Dimension),
    weights=tuple(range(1, 33)),
    fills=(Fill(),),
    paper=tables.PAPER,
    layers=raw.LAYER_COUNT,
    layer_name=0,
    hides_layers=False,
    text=65535,
    letters="latin-1",
    length_of=lambda text: lettering.KNOWN[letters.FONT].starts(text)[1] / letters.WIDTH,
    line_spacing=True,
    points=MOST,
    degree=3,
    slants=True,
    mirrored_text=True,
    underlines=True,
    wide_pens=True,
    wide_lines=True,
    several=True,
    groups=True,
    dashes=64,
    holes=True,
    keeps=lambda thing: _keeps(thing),
    keeps_fill=lambda fill: _pattern(fill) is not None,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    original = native.given_back(original, Document)
    if before and before == original:
        return source.to_bytes(), []
    if source and source.library:
        return _library(original, before)
    placed = ("unit", "sheets", "views")
    if before and any(getattr(before, name) != getattr(original, name) for name in placed):
        before = None
    were = {item.id: item for item in before.objects} if before else {}
    same = {item.id for item in original.objects if were.get(item.id) == item and _shown(original, before, item)}
    place = _Paper(source) if before else _Paper.of(original)
    return _Writer(original, same, place).run(source)


def _shown(original, before, item):
    """Whether the layer of something hasn't changed since it was read."""
    return original.layers.get(item.layer) == before.layers.get(item.layer)


def _library(original, before):
    """A library, which only has the symbols and not the copies that show them."""
    source = original.source
    were = {item.id: item for item in before.symbols}
    known = {item.id for item in original.symbols}
    notes, found = [], []
    number = max((_number_of(symbol) for symbol in source.symbols), default=0)
    for item in original.symbols:
        if were.get(item.id) == item:
            found.append(item.source)
            continue
        plain = replace(original, objects=[replace(item, source=None)], symbols=[], groups=[], source=None)
        # Copies of other symbols in it get the shapes of those.
        plain.symbols = [other for other in original.symbols if other.id != item.id]
        writer = _Writer(plain, set(), _Paper())
        records = writer.records()
        notes += [note for note in writer.new.notes if note not in notes]
        number += 1
        old = item.source if isinstance(item.source, Symbol) else None
        found.append(_symbol(item.name, _number_of(old) if old else number, records))
    if any(
        item.children or any(not isinstance(shape, Reference) or shape.target not in known for shape in item.shapes)
        for item in original.objects
    ):
        notes.append(drawing.Note("symbol-lost: A library only has symbols, so other things were left out"))
    return replace(source, symbols=found).to_bytes(), notes


def _number_of(symbol):
    return raw.SYMBOL.unpack_from(symbol.head)[-2]


def _symbol(name, number, records):
    box = _around([record.box for record in records]) or (0, 0, 0, 0)
    name = name.encode("cp1252", "replace")[: raw.SHORT - 1]
    head = raw.SYMBOL.pack(0, raw.SYMBOL_HEAD, *box, box[2] - box[0], box[3] - box[1], number, name)
    head = raw.IN_USE + head[len(raw.IN_USE) :]
    return Symbol(head.ljust(raw.SYMBOL_HEAD, b"\0"), records)


def _around(boxes):
    if not boxes:
        return None
    lefts, bottoms, rights, tops = zip(*boxes, strict=True)
    return min(lefts), min(bottoms), max(rights), max(tops)


class _Paper:
    """How the drawing's own millimetres go on the paper, whose middle is at 0."""

    def __init__(self, document=None):
        self.scale = document.scale if document else 1
        self.origin = document.origin if document else (0, 0)
        self.known = True
        self.on_sheet = False  # everything has the size that it has there already

    @classmethod
    def of(cls, original):
        """The place that the drawing says that it has on its sheet, if it has one."""
        place, real = cls(), at_real_size(original)
        if original.front:
            size = original.millimetres
            place.origin = tuple(-length / 2 for length in size)
            if real is original:
                scale = next((layer.scale for layer in original.layers.values() if layer.scale), 1)
                place.on_sheet, place.scale = bool(original.views), 1 if original.views else 1 / scale
                return place
            view = next(iter(original.views.values()))
            unit, sheet = drawing.UNITS.get(original.unit, 1), drawing.UNITS[original.front.unit]
            place.scale = 1 / view.scale
            place.origin = tuple(
                start * unit * place.scale + corner * sheet - length / 2
                for start, corner, length in zip(view.origin, view.corner, size, strict=True)
            )
            return place
        scale = next((layer.scale for layer in original.layers.values() if layer.scale), None)
        place.scale, place.known = 1 / scale if scale else None, False
        return place

    def fit(self, boxes):
        """Put a drawing that doesn't say where it goes in the middle of a sheet, and smaller if it's too big."""
        left, bottom, right, top = _around(boxes) or (0, 0, 0, 0)
        if not self.scale:
            sides = zip((right - left, top - bottom), SHEET, strict=True)
            least = max(side / (length * USED) for side, length in sides)
            self.scale = 1 / next((scale for scale in SCALES if scale >= least), max(1, least))
        self.origin = -(left + right) / 2 * self.scale, -(bottom + top) / 2 * self.scale
        self.known = True

    def __call__(self, point):
        return tuple(value * self.scale + start for value, start in zip(point[:2], self.origin, strict=True))


class _Writer:
    def __init__(self, original, same, place):
        self.original, self.same, self.place = original, same, place
        self.known = {item.id: item for item in original.everything()}
        self.notes = {}  # what the new drawing gets, as it isn't there yet
        self.groups = self.numbers()
        plain = replace(original, groups=[])
        plain.objects = [item if item.id in same else self.plain(item, True) for item in original.objects]
        plain.symbols = [self.plain(item, False) for item in original.symbols]
        self.new = simplify(at_real_size(plain), LIMITS, same=same)
        for note in self.notes:
            self.new.note(note)

    def run(self, source):
        records = self.records()
        document = Document(source.head if source else _new_head(), records)
        head = bytearray(document.head)
        groups = {record.group for record in records} - {0}
        box = _around([record.box for record in records]) or (0, 0, 0, 0)
        raw.PAPER.pack_into(head, raw.PAPER_AT, self.place.scale, *self.place.origin, len(groups), *box)
        for name, (place, size) in raw.ABOUT.items():
            text = getattr(self.new, name)
            if text != document.details.get(name, ""):
                head[place : place + size] = text.encode("cp1252", "replace")[: size - 1].ljust(size, b"\0")
        document.head = bytes(head)
        return document.to_bytes(), self.new.notes

    def records(self):
        if not self.place.known:
            self.place.fit([box for item in self.new.objects for box in _boxes(item)])
        found = []
        for item in self.new.objects:
            group = self.groups.get(item.id, 0)
            if item.id in self.same:
                found.append(_in_group(item.source, group))
                continue
            made = [record for shape in self.shapes(item) for record in self.shape(*shape)]
            if len(made) > 1 and not group:
                group = self.free_number()
            found += [_in_group(record, group) for record in made]
        return found

    # What goes together.

    def numbers(self):
        """The number of the group that each object is in, which stays the same if it's still free."""
        found, self.used = {}, set()
        for group in self.original.groups:
            number = int(group.name) if group.name.isdecimal() and len(group.name) < 6 else 0
            if not number and group.name:
                self.notes["group-lost: The names of the groups were left out"] = True
            if not 0 < number < NUMBER or number in self.used:
                number = self.free_number(group.name for group in self.original.groups)
            self.used.add(number)
            for member in group.members:
                found.setdefault(member, number)
        return found

    def free_number(self, others=()):
        others = set(others)
        number = next((n for n in range(1, NUMBER) if n not in self.used and str(n) not in others), 0)
        self.used.add(number)
        return number  # or 0 if there's none left, and then they're loose

    # What has to be done before the shapes are simplified.

    def plain(self, item, flat):
        """An object with what this format has of its own, and the rest as plain shapes."""
        children = [self.plain(child, flat) for child in item.children]
        shapes, drawn = item.shapes, item.drawn
        measured = [shape for shape in shapes if isinstance(shape, Dimension)]
        if measured:
            # A copy of a symbol can have any size, and what a dimension says goes with that.
            right = flat and not item.place and len(shapes) == 1 and self.said(shapes[0]) is not None
            if right:
                # The program always measures from one point to the other.
                made, left = measures.along_itself(item)
                shapes = [*made.shapes, *left]
            if not right:
                self.notes["dimension-changed: A dimension became lines and text"] = True
                shapes = item.picture if drawn else [part for shape in shapes for part in self.lines_of(shape, item)]
            drawn = None
        elif drawn and self.original.program == PROGRAM and item.word == KINDS[raw.ZIGZAG]:
            shapes, drawn = drawn, None
        elif drawn is not None and any(isinstance(shape, (Line, Arc)) and any(shape.ends) for shape in shapes):
            shapes, drawn = drawn, None  # which has the arrows as the program drew them
        shapes = [part for shape in shapes for part in self.split(shape, item)]
        drawn = drawn and [part for shape in drawn for part in self.split(shape, item)]
        return replace(item, shapes=shapes, drawn=drawn, children=children)

    def lines_of(self, shape, item):
        if not isinstance(shape, Dimension):
            return [shape]
        layer = self.original.layers.get(item.layer)
        scale = item.scale or layer and layer.scale or 1 / (self.place.scale or 1)
        height = tables.TEXT_HEIGHT * scale / drawing.UNITS.get(self.original.unit, 1)
        measure = measures.measure_of(shape)
        if not measure:
            return parts.dimension(shape, height)
        return measures.picture(measure, shape.text, height, shape.pen or Pen())

    def split(self, shape, item):
        """The shapes to use for one with a look or letters that this format doesn't have."""
        if isinstance(shape, Text) and shape.font in lettering.KNOWN and not shape.on_paper and not shape.along:
            self.notes["text-changed: A text became lines"] = True
            lines = lettering.lines(shape)
            return [replace(lines, lines=[_twice(line) for line in lines.lines])] if lines.lines else []
        if isinstance(shape, Text):
            self.notes["text-changed: A text became lines"] = True
            text = "".join(
                letter if letter == "\n" or letters.has(letter) else "?" for letter in shape.text.translate(LIKE)
            )
            if text.count("?") > shape.text.count("?"):
                self.notes[f"text-lost: {PROGRAM} doesn't have some of the letters"] = True
            return [replace(shape, text=text, font=letters.FONT)]
        if not isinstance(shape, Area):
            return [shape]
        fill = shape.fill
        if ruling.pairs(fill) and fill.back and _pattern(fill) is None:
            back = replace(shape, fill=Fill(fill.back), pen=None)
            return [back, replace(shape, fill=replace(fill, back=None))]
        cover = sum(row.bit_count() for row in fill.dots) / (8 * len(fill.dots)) if fill.dots else fill.cover
        cover = 0.5 if fill.shade else cover
        if ruling.is_ruled(fill) or cover >= 1:
            return [shape]
        rgb = [self.rgb(colour, item, shape) for colour in (fill.colour, fill.back or Colour(rgb=self.original.paper))]
        if None in rgb:
            return [shape]
        mixed = tuple(round(a * cover + b * (1 - cover)) for a, b in zip(*rgb, strict=True))
        self.notes["fill-changed: An area with dots has the colour that they look like"] = True
        return [replace(shape, fill=Fill(Colour(rgb=mixed)))]

    def rgb(self, colour, item, shape):
        layer = self.original.layers.get(item.layer if shape.layer is None else shape.layer)
        colour = layer.colour if colour.by and layer else colour
        return self.original.rgb(colour) if not colour.by else None

    def said(self, shape):
        """What goes before and after the number of a dimension, or None if the program would say something else."""
        measure = measures.measure_of(shape)
        if not measure or measure.type == measures.ORDINATE or measure.type == measures.ANGULAR:
            return None
        if measure.type == measures.THREE_POINT:
            number, sign, unit = _number(math.degrees(measure.value)), "°", 1
            own = number + sign
        else:
            if self.place.scale != 1 or self.place.on_sheet:
                return None
            unit = drawing.UNITS.get(self.original.unit, 1)
            number, sign = _number(measure.value * unit), ""
            own = SIGNS.get(measure.type, "") + number if unit == 1 else measures.written(measure)
        text = (shape.text or "<>").replace("<>", own)
        said = measures.reading(text, measure) if unit == 1 else None
        if said:
            before, found, after = said.before, said.number, said.after
        else:
            before, found, after = text.partition(number)
        if not found or (" " + before)[-1] in DIGITS or (after + " ")[0] in DIGITS or sign and sign != after[:1]:
            return None
        most = raw.WORDS - 1
        fits = len(before) <= most and len(after) <= most and "\n" not in text
        fits = fits and text.encode("cp1252", "replace") == text.encode("cp1252", "ignore")
        return (before, number, after) if fits else None

    # The records.

    def shapes(self, item, layer=None):
        """All the shapes in an object with their layers. Lines that hatch something are together."""
        layer = layer if item.layer is None else item.layer
        original = self.known.get(item.id)
        many = original and any(isinstance(shape, (Area, Hatch)) for shape in original.picture)
        for together, shapes in itertools.groupby(item.shapes, key=lambda shape: many and _side(shape)):
            if together and len(shapes := list(shapes)) > 1:
                pen, on = together
                yield Lines([shape.places for shape in shapes], pen), layer if on is None else on
                continue
            for shape in shapes:
                yield shape, layer if shape.layer is None else shape.layer
        for child in item.children:
            yield from self.shapes(child, layer)

    def shape(self, shape, layer):
        """The records for a shape."""
        layer = layer if layer is not None else min(self.new.layers)
        at = self.place
        if isinstance(shape, Marker):
            if shape.kind != "point":
                self.new.note("marker-lost: A mark for the screen was left out")
                return []
            return [self.record(raw.MARK, [at(point)], layer, Pen()) for point in shape.places]
        if isinstance(shape, Area):
            return self.area(shape, layer)
        if isinstance(shape, Dimension):
            return [self.dimension(replace(shape, pen=self.solid(shape.pen or Pen())), layer)]
        if isinstance(shape, Text):
            if shape.font != letters.FONT:  # as it was only made now, for something else
                self.new.note("text-changed: A text became lines")
                shape = replace(shape, font=letters.FONT)
            lines = [_twice(line) for line in lettering.lines(shape).lines]
            return self.lines(lines, replace(shape.pen, width=0, dashes=()), layer)
        if not self.style(shape.pen):
            return self.cut_up(shape, layer)
        if isinstance(shape, Lines):
            lines = [line for line in shape.lines if len(line) > 1]
            if len(lines) > 1 and all(len(line) == 2 for line in lines):
                step = MOST_IN_HATCH // 2
                pieces = [lines[start : start + step] for start in range(0, len(lines), step)]
                return [
                    self.record(raw.HATCH, [at(point) for line in piece for point in line], layer, shape.pen)
                    for piece in pieces
                ]
            return self.lines(lines, shape.pen, layer)
        if isinstance(shape, Line) and (not shape.closed or len(shape.places) < 3):
            points = [*shape.places, shape.places[0]] if shape.closed else shape.places
            return self.lines([points], shape.pen, layer)
        if isinstance(shape, (Line, Outline)):
            edge = shape.places if isinstance(shape, Line) else shape
            if isinstance(shape, Outline) and not shape.closed:
                return self.shape(_chain(shape), layer)
            return [self.closed([edge], layer, shape.pen, tables.OUTLINE)]
        if isinstance(shape, Bezier) and shape.degree == 4:
            return [self.record(raw.SPLINE, [at(point) for point in _through(shape)], layer, shape.pen)]
        if isinstance(shape, Bezier):
            points = [at(point) for point in _cubic(shape)]
            step = 3 * (MOST // EACH)
            return [
                self.record(raw.BEZIER, points[start : start + step + 1], layer, shape.pen)
                for start in range(0, len(points) - 1, step)
            ]
        return [self.round(shape, layer, shape.pen, tables.OUTLINE)]

    def lines(self, lines, pen, layer):
        found = []
        for line in lines:
            for start in range(0, len(line) - 1, MOST - 1):
                points = [self.place(point) for point in line[start : start + MOST]]
                found.append(self.record(raw.LINE if len(points) == 2 else raw.POLYLINE, points, layer, pen))
        return found

    def round(self, shape, layer, pen, mode, fill=None):
        """A circle, an ellipse or part of one."""
        start, end = sorted((shape.start, shape.end))
        whole = end - start >= math.tau - 1e-9
        if isinstance(shape, Arc) or math.isclose(*shape.radii, rel_tol=1e-9):
            turn = 0 if isinstance(shape, Arc) else shape.angle
            radius = shape.radius if isinstance(shape, Arc) else shape.radii[0]
            start, end = (0, math.tau) if whole else ((start + turn) % math.tau, (end + turn) % math.tau)
            shape = Ellipse(shape.centre, (radius, radius), 0, start, end, pen)
            points, kind = [(1, 0)], raw.CIRCLE if whole else raw.ARC
        else:
            points, kind = [(0, 1), (1, 0)], raw.ELLIPSE if whole else raw.ELLIPSE_ARC
            start, end = start % math.tau, end % math.tau
        if not whole:
            points += [(math.cos(angle), math.sin(angle)) for angle in (start, end)]
        spot = _spot(shape)
        points = [self.place(shape.centre), *(self.place(spot(*point)) for point in points)]
        cos, sin = math.cos(shape.angle), math.sin(shape.angle)
        across, up = (radius * self.place.scale for radius in shape.radii)
        half = math.hypot(across * cos, up * sin), math.hypot(across * sin, up * cos)
        x, y = points[0]
        box = x - half[0], y - half[1], x + half[0], y + half[1]
        pairs = [] if whole else [(start, end)]
        return self.record(kind, points, layer, pen, mode, fill, pairs=pairs, box=box)

    def area(self, shape, layer):
        """An area, with the line round it if it has one."""
        mode = tables.FILLED if shape.pen is None else tables.FILLED + 1
        pen, edges = shape.pen or Pen(), shape.boundaries
        if shape.pen and (shape.open or not self.style(shape.pen)):
            lines = [
                Line(edge, pen, not shape.open) if isinstance(edge, list) else replace(edge, pen=pen) for edge in edges
            ]
            return [
                *self.area(replace(shape, pen=None, open=False), layer),
                *(record for line in lines for record in self.shape(line, layer)),
            ]
        if len(edges) == 1 and _whole(edges[0]):
            return [self.round(edges[0], layer, pen, mode, shape.fill)]
        if sum(_cost(edge) for edge in edges) <= MOST:
            return [self.closed(edges, layer, pen, mode, shape.fill)]
        # It has to be cut up, and then the line round it can't be part of it.
        self.new.note("fill-changed: An area with too many corners was cut up")
        tolerance = 0.02 / self.place.scale
        pieces = []
        for group in geometry.separate(curves.boundaries(shape, tolerance)):
            if sum(map(len, group)) <= MOST:
                pieces.append(group)
            else:
                pieces += [[part] for part in geometry.cut_up(geometry.join_holes(group), MOST - 1)]
        found = [self.closed(piece, layer, Pen(), tables.FILLED, shape.fill) for piece in pieces if len(piece[0]) > 2]
        for edge in edges if shape.pen else []:
            line = [*edge, edge[0]] if isinstance(edge, list) else curves.flatten(edge, tolerance)
            found += self.lines([line], pen, layer)
        return found

    def closed(self, edges, layer, pen, mode, fill=None):
        """A triangle, a quadrangle, or an outline of any number of edges."""
        if len(edges) == 1 and isinstance(edges[0], list) and len(edges[0]) in (3, 4):
            kind = raw.TRIANGLE if len(edges[0]) == 3 else raw.QUADRANGLE
            return self.record(kind, [self.place(point) for point in edges[0]], layer, pen, mode, fill)
        points, numbers = [], []
        for edge in edges:
            for step in _steps(edge):
                many = (raw.LEAVE, raw.ARRIVE, raw.CURVE_END) if len(step) == 3 else (raw.NEXT,)
                points += map(self.place, step)
                numbers += many
            start = len(points) - sum(map(len, _steps(edge)))
            numbers[start] = raw.FIRST
        return self.record(raw.OUTLINE, points, layer, pen, mode, fill, numbers=numbers)

    def dimension(self, shape, layer):
        said, measure = self.said_later(shape), measures.measure_of(shape)
        points = {code: self.place(point) for code, point in measure.points.items()}
        settings = [1, 1, 1, 1, 1, 1]
        kind = raw.LENGTH
        if measure.type == measures.THREE_POINT:
            kind = raw.ANGLE
            centre, start, end = replace(measure, points=points).arc
            radius = math.dist(centre, points[10])
            on = [_around_from(centre, radius, angle) for angle in (start, end)]
            sides = sorted((points[13], points[14]), key=lambda point: _apart(_way(centre, point), start))
            middle = _around_from(centre, radius, (start + end) / 2)
            placed = [centre, *sides, middle, *on, middle]
            pairs = [(start % math.tau, end % math.tau), (_upright((start + end) / 2 - math.pi / 2), 0)]
        elif measure.type in (measures.RADIUS, measures.DIAMETER):
            a, b = points[10], points[15]
            far = a if measure.type == measures.DIAMETER else b
            line = [far, b] if measure.type == measures.DIAMETER else [b, a]
            settings = [1, 1, 0, 1, 0, int(measure.type == measures.DIAMETER)]
            placed = [a, b, *line]
            pairs = [(_way(*line) % math.tau, _upright(_way(*line)))]
        else:
            a, b = points[13], points[14]
            line = measures.line_of(replace(measure, points=points))
            placed = [a, b, *line]
            pairs = [(_way(*line) % math.tau, _upright(_way(*line)))]
        if kind == raw.LENGTH:
            placed.append(tuple((p + q) / 2 for p, q in zip(*placed[2:4], strict=True)))
        tall = getattr(shape.text_style, "height", 0) * self.place.scale or tables.TEXT_HEIGHT
        heights = (tall, tall * tables.TOLERANCE_HEIGHT / tables.TEXT_HEIGHT)
        heights = [min(NUMBER - 1, max(1, round(height * 100))) for height in heights]
        texts = [*said, "", ""]
        return self.record(kind, placed, layer, shape.pen or Pen(), tables.FILLED + 1, pairs=pairs,
                           settings=[*heights, *settings], texts=texts)  # fmt: skip

    def said_later(self, shape):
        """The words of a dimension once it has been placed, as the new drawing is in millimetres."""
        original, self.original = self.original, self.new
        try:
            return self.said(shape) or ("", "", "")
        finally:
            self.original = original

    def record(self, kind, points, layer, pen, mode=tables.OUTLINE, fill=None, *, numbers=None, pairs=(), settings=(),
               texts=(), box=None):  # fmt: skip
        """A new record. Its places are on the paper already."""
        if any(not abs(value) <= FURTHEST for point in points for value in point):
            raise FormatError("Something is too far away for CAD/DRAW")
        line = self.colour(pen.colour, layer)
        fore, back, clear, pattern = line, (0, 0, 0), 0, tables.SOLID
        if fill:
            pattern = _pattern(fill) or tables.SOLID
            fore = self.colour(fill.colour, layer)
            back = fore if not pattern else self.colour(fill.back, layer) if fill.back else (255, 255, 255)
            clear = int(bool(pattern) and not fill.back)
        style, width = self.style(pen)
        entries = [(number, raw.POINT.pack(0, *point)[2:]) for number, point in
                   zip(numbers or [0] * len(points), points, strict=True)]  # fmt: skip
        entries += [(raw.PAIR, struct.pack("<2d", *pair)) for pair in pairs]
        entries += [(raw.SETTING, raw.ENDS.pack(*settings))] if settings else []
        entries += [(raw.TEXT, text.encode("cp1252").ljust(raw.WORDS, b"\0")) for text in texts]
        entries[-1] = entries[-1][0] | raw.LAST, entries[-1][1]
        body = b"".join(struct.pack("<H", number) + data for number, data in entries)
        xs, ys = zip(*points, strict=True)
        box = box or (min(xs), min(ys), max(xs), max(ys))
        head = raw.RECORD.pack(
            raw.RECORD.size + len(body), raw.RECORD.size, *box, kind, layer - 1, 0, 0, *line, 0, *fore, 0, *back, 0,
            clear, mode, pattern, style, round(width * 100),
        )  # fmt: skip
        return Record(head + body)

    # How things look.

    def colour(self, colour, layer):
        layer = self.new.layers.get(layer)
        rgb = self.new.rgb(layer.colour if colour.by and layer else colour)
        return tuple(rgb) if rgb else (0, 0, 0)

    def style(self, pen):
        """The style and the width of a line. The dashes of a style are longer if the line is wider."""
        width = pen.width if pen.on_paper and not pen.dashes else pen.width * self.place.scale
        width = width or (pen.weight * DOT if pen.weight > 1 else 0)
        width = min((NUMBER - 1) / 100, max(0.01, width)) if width else 0
        if not any(pen.dashes):
            return (tables.FULL, width) if width else (tables.HAIRLINE, THIN)
        dashes, length = pen.dashes * (1 + len(pen.dashes) % 2), sum(pen.dashes) * (1 + len(pen.dashes) % 2)
        found = []
        for number, style in tables.STYLES.items():
            wide = width or min(THICKEST, max(THINNEST, length / sum(style)))
            wrong = [abs(sum(style) * wide - length)]
            wrong += [abs(part * wide - dash) for part, dash in zip(style, dashes, strict=False)]
            if len(style) == len(dashes) and max(wrong) <= ROUGHLY * length:
                found.append((abs(wide - (width or THIN)), number, wide))
        return min(found)[1:] if found else None

    def solid(self, pen):
        """A pen without its dashes, if the program doesn't have a style for those."""
        return pen if self.style(pen) else replace(pen, dashes=())

    def cut_up(self, shape, layer):
        """A line whose dashes the program doesn't have, as short lines that are all one thing."""
        self.new.note("dash-changed: A line became short ones, as there's no style with its dashes")
        lines = curves.strokes(shape, 0.02 / self.place.scale)
        dashes = tuple(length / self.place.scale for length in shape.pen.dashes)
        found = geometry.split_dashes(lines, dashes, MOST_DASHES)
        pairs = [_twice(line)[:] for line in found]
        pairs = [list(pair) for line in pairs for pair in itertools.pairwise(line)]
        return self.shape(Lines(pairs * (2 if len(pairs) == 1 else 1), self.solid(shape.pen)), layer)


SIGNS = {measures.RADIUS: "R ", measures.DIAMETER: "Ø "}  # as the program has them
DIGITS = frozenset("0123456789.,")
LIKE = str.maketrans({"‘": "'", "’": "'", "“": '"', "”": '"', "–": "-", "—": "-", "…": "...", "•": "·", "⌀": "Ø",
                      "Ω": "O", "€": "E", "\t": " ", "Œ": "OE", "œ": "oe", "Š": "S", "š": "s", "Ž": "Z", "ž": "z",
                      "Ÿ": "Y", "™": "TM", "\u2212": "-"})  # fmt: skip


def _number(value):
    text = f"{value:.{DECIMALS}f}"
    return text.rstrip("0").rstrip(".")


def _way(a, b):
    return math.atan2(b[1] - a[1], b[0] - a[0])


def _apart(one, other):
    return abs(math.remainder(one - other, math.tau))


def _upright(angle):
    """The angle for a text along a line, so that it isn't upside down."""
    angle = math.remainder(angle, math.pi)
    return angle + math.pi if angle <= -math.pi / 2 + 1e-9 else angle


def _around_from(centre, radius, angle):
    return centre[0] + radius * math.cos(angle), centre[1] + radius * math.sin(angle)


def _in_group(record, group):
    if record.group == group:
        return record
    data = bytearray(record.data)
    struct.pack_into("<H", data, GROUP_AT, group)
    return Record(bytes(data))


def _new_head():
    head = bytearray(raw.HEAD)
    head[: len(raw.DRAWING)] = raw.DRAWING
    struct.pack_into("<H", head, raw.START, raw.HEAD)
    return bytes(head)


def _twice(line):
    """A dot as a line that goes nowhere, which needs both of its ends."""
    return line if len(line) > 1 else [*line, *line]


def _side(shape):
    """The look of a line with two ends, or None if it's something else."""
    if isinstance(shape, Line) and len(shape.places) == 2 and not shape.closed:
        return shape.pen, shape.layer
    return None


def _boxes(item):
    """The left, bottom, right and top of each of the shapes in an object."""
    for shape in item.shapes:
        if isinstance(shape, Text):
            shape = Line([shape.position[:2]], shape.pen)
        if isinstance(shape, Dimension):
            shape = Line(shape.places, Pen())
        points = shape.places if isinstance(shape, Marker) else [p for s in curves.strokes(shape, 1e9) for p in s]
        if isinstance(shape, Area):
            points = [point for edge in curves.boundaries(shape, 1e9) for point in edge]
        if points:
            xs, ys = zip(*(point[:2] for point in points), strict=True)
            yield min(xs), min(ys), max(xs), max(ys)
    for child in item.children:
        yield from _boxes(child)


def _pattern(fill):
    """The number of the program's own pattern that a fill has, or None if it isn't one."""
    if not ruling.is_ruled(fill) or fill.dots or fill.shade or fill.cover != 1:
        return None
    for number, lines in tables.PATTERNS.items():
        if len(lines) == len(ruling.pairs(fill)) and all(
            math.isclose(a, c, abs_tol=1e-6) and math.isclose(b, d, rel_tol=1e-6)
            for (a, b), (c, d) in zip(ruling.pairs(fill), lines, strict=True)
        ):
            return number
    return None


def _through(curve):
    """The points that a curve goes through, if it's a spline like the program's own."""
    points = [point[:2] for point in curve.points[::4]]
    if len(points) < 3 or len(points) * EACH > MOST or len(curve.points) != 4 * len(points) - 3:
        return None
    if any(a == b for a, b in itertools.pairwise(points)):
        return None
    size = max(math.dist(points[0], point) for point in points)
    same = all(math.dist(a[:2], b) <= CLOSE * size for a, b in zip(curve.points, spline(points), strict=True))
    return points if same else None


def _keeps(thing):
    """Whether something can stay as it is: a dimension that was checked before, or a line or an edge."""
    if isinstance(thing, Dimension):
        return True
    if isinstance(thing, Outline):
        known = all(isinstance(part, (Arc, Ellipse, Line)) or _keeps(part) for part in thing.parts)
        return bool(thing.parts) and known and _cost(thing) <= MOST
    if isinstance(thing, Bezier) and thing.degree == 4:
        return _through(thing) is not None
    if isinstance(thing, Bezier):
        return thing.degree in (2, 3) and (len(thing.points) - 1) % thing.degree == 0 and len(thing.points) > 1
    if isinstance(thing, Lines):
        return True
    if isinstance(thing, Line):
        return 1 < len(thing.points) < MOST
    return isinstance(thing, (Arc, Ellipse))


# Edges as steps from corner to corner. A step has one point if it's straight and three if it's a curve.


def _cubic(curve):
    """The points of a curve as cubic ones."""
    if curve.degree == 3:
        return [point[:2] for point in curve.points]
    found = [curve.points[0][:2]]
    for start in range(0, len(curve.points) - 2, 2):
        a, b, c = (point[:2] for point in curve.points[start : start + 3])
        found += [tuple((p + 2 * q) / 3 for p, q in zip(end, b, strict=True)) for end in (a, c)]
        found.append(c)
    return found


def _chain(outline):
    """An open outline as one line or curve, whose straight parts are curves as well."""
    steps = _steps(outline)
    if all(len(step) == 1 for step in steps):
        return Line([point for (point,) in steps], outline.pen)
    points = steps[0][:]
    for step in steps[1:]:
        if len(step) == 1:
            (ax, ay), (bx, by) = points[-1][:2], step[0][:2]
            points += [(ax + (bx - ax) * part / 3, ay + (by - ay) * part / 3) for part in (1, 2)]
        points += step
    return Bezier(points, outline.pen)


def _whole(edge):
    """Whether it's all of a circle or an ellipse."""
    return isinstance(edge, (Arc, Ellipse)) and abs(edge.end - edge.start) >= math.tau - 1e-9


def _spot(shape):
    """What gives a place in an ellipse, where 1 is the length of each half axis."""
    (x, y), (across, up) = shape.centre[:2], shape.radii
    cos, sin = math.cos(shape.angle), math.sin(shape.angle)
    return lambda a, b: (x + a * across * cos - b * up * sin, y + a * across * sin + b * up * cos)


def _bent(shape):
    """Part of an ellipse as curves, which are as close to it as anybody can see."""
    if isinstance(shape, Arc):
        shape = Ellipse(shape.centre, (shape.radius, shape.radius), 0, shape.start, shape.end, shape.pen)
    spot = _spot(shape)
    count = max(1, math.ceil(abs(shape.end - shape.start) / (math.pi / 2) - 1e-9))
    turn = (shape.end - shape.start) / count
    pull = 4 / 3 * math.tan(turn / 4)
    points = [spot(math.cos(shape.start), math.sin(shape.start))]
    for number in range(count):
        a, b = (shape.start + turn * place for place in (number, number + 1))
        (ax, ay), (bx, by) = ((math.cos(angle), math.sin(angle)) for angle in (a, b))
        points += [spot(ax - pull * ay, ay + pull * ax), spot(bx + pull * by, by - pull * bx), spot(bx, by)]
    return points


def _steps(edge):
    """The first point of an edge, and then the steps from there. The last goes back there by itself."""
    if isinstance(edge, list):
        return [[point] for point in edge]
    steps = []
    for part in edge.parts if isinstance(edge, Outline) else [edge]:
        if isinstance(part, Outline):
            inner = _steps(part)
        elif isinstance(part, Bezier) and part.degree == 4:
            size = max(math.dist(part.points[0], point) for point in part.points)
            inner = [[point] for point in curves.flatten(part, size / FINE)]
        elif isinstance(part, (Bezier, Arc, Ellipse)):
            points = _cubic(part) if isinstance(part, Bezier) else _bent(part)
            inner = [points[:1], *(points[start : start + 3] for start in range(1, len(points), 3))]
        else:
            inner = [[point] for point in part.points]
        if steps and math.dist(steps[-1][-1][:2], inner[0][0][:2]) < CLOSE:
            inner = inner[1:]
        steps += inner
    closed = not isinstance(edge, Outline) or edge.closed
    if closed and len(steps) > 2 and len(steps[-1]) == 1 and math.dist(steps[-1][0][:2], steps[0][0][:2]) < CLOSE:
        steps.pop()
    return steps


def _cost(edge):
    """How many points the program needs to draw an edge."""
    return len(edge) if isinstance(edge, list) else sum(1 if len(step) == 1 else EACH for step in _steps(edge))
