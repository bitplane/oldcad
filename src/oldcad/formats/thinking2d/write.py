"""Turns a general drawing into a Thinking2D file.

Whatever came from one and hasn't changed keeps its records. Anything else is moved to the top left of the sheet,
which is where the program looks, and made smaller if it wouldn't fit there.
"""

import itertools
import math
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.thinking2d import document as raw
from oldcad.formats.thinking2d import labels, own, tables
from oldcad.formats.thinking2d.convert import CENTRE, chord_of, convert, corner_of
from oldcad.formats.thinking2d.document import Document, Record
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import (
    BY_LAYER,
    Arc,
    Area,
    Bezier,
    Colour,
    Dimension,
    Ellipse,
    Line,
    Marker,
    Outline,
    Pen,
    Text,
)
from oldcad.shared import curves, geometry, lettering, native, parts, ruling
from oldcad.shared.extent import around
from oldcad.shared.fonts.autosketch import FONTS
from oldcad.shared.lettering import nearest
from oldcad.shared.simplify import Limits, at_real_size, simplify

ROOM = 260, 180  # millimetres of the sheet that show at once in a window that's 1120 by 840
TINY, LEAST = 25, 50  # millimetres. Anything that's smaller than the first is made at least as big as the second
MOST_STEPS = 15  # of 1, 2, 5, 10 and so on, that something tiny can get bigger by
MARGIN = 5  # millimetres from its corner to a new drawing
FURTHEST = 32000  # units that a curve can go, as Windows 98 can't draw what's past 32767
MOST_RECORDS = 200000
MOST_DASHES = 20000  # in one line
MOST_LETTERS = 250  # on a measured line
PICK = 5000  # units from the middle of an arc to the points for its ends, at least, so that they're exact
RULE = 1.5  # pixels between the lines that fill an area, which are two wide
FINE = 0.05  # millimetres on the sheet that short lines can be from a curve
NEAR = 1.5  # how many times longer or shorter dashes can get without a note
LETTERS = FONTS["romans"]
ALIKE = {"×": "x", "–": "-", "—": "-", "‘": "'", "’": "'", "“": '"', "”": '"', "ø": "o", "µ": "u"}  # to its letters
_FONT = lettering.KNOWN[LETTERS]


def _whole(curve):
    return abs(curve.end - curve.start) >= math.tau * (1 - 1e-9)


def _keeps(thing):
    if isinstance(thing, Outline):
        return bool(parts.arc_of(thing) or chord_of(thing) or _round_box(thing))
    if isinstance(thing, Bezier):
        return thing.degree == 3
    if isinstance(thing, Line):
        return thing.closed and parts.is_box([point[:2] for point in thing.points]) and not any(thing.ends)
    if isinstance(thing, Dimension):
        return isinstance(thing.style, labels.Style) and len(thing.points) == 2
    return isinstance(thing, (Arc, Ellipse))


def _round_box(outline):
    """The box of an outline that has the corners that the program gives one of that size."""
    found = parts.box_of(outline)
    if not found:
        return None
    left, bottom, right, top, *corner = found
    wide, high = right - left, top - bottom
    theirs = (min(corner_of(wide, high), side / 2) for side in (wide, high))
    near = 0.02 * max(corner)
    return found[:4] if all(abs(a - b) <= near for a, b in zip(corner, theirs, strict=True)) else None


LIMITS = Limits(
    program="Thinking2D",
    unit="mm",
    shapes=(Arc, Area, Bezier, Ellipse, Line, Marker, Text),
    styles=((), *tables.DASHES.values()),
    weights=tuple(range(1, 101)),
    fills=tuple(tables.fill(style, BY_LAYER) for style in (tables.FILLED, *tables.RULED, *tables.DOTS)),
    paper=tables.WHITE,
    first_layer=0,
    layers=1 << 16,
    layer_name=0,
    hides_layers=False,
    text=MOST_LETTERS,
    letters="cp1252",
    length_of=lambda text: _FONT.starts(_plain(text))[1] / _FONT.width,
    line_spacing=True,
    degree=3,
    slants=True,
    mirrored_text=True,
    underlines=True,
    wide_lines=True,
    bare=False,
    holes=True,
    several=True,
    keeps=_keeps,
    # Any others get a colour that's a mix of theirs.
    keeps_fill=lambda fill: not ruling.is_ruled(fill),
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    original = native.given_back(original, Document)
    if before and before == original:
        return source.to_bytes(), []
    if before and before.unit != original.unit:
        before = None
    were = {item.id: item for item in before.objects} if before else {}
    same = {item.id for item in original.objects if were.get(item.id) == item}
    real = at_real_size(original)
    # Labels only have one size on the sheet, so how big the drawing is there matters to them.
    sheet = _Sheet(simplify(real, LIMITS, same=same), bool(before))
    new = simplify(own.remade(real, same, sheet.size * UNITS.get(real.unit, 1)), LIMITS, same=same)
    if len({item.layer for item in new.objects}) > 1:
        new.note("layer-changed: Thinking2D doesn't have layers, so everything is on one")
    records = _Writer(new, _Sheet(new, bool(before)), same).run()
    if len(records) > MOST_RECORDS:
        raise FormatError(f"Thinking2D would need {len(records)} lines and shapes for this, which is too many")
    return Document(records).to_bytes(), new.notes


class _TooFar(Exception):
    pass


class _Sheet:
    """Where things go on the sheet, and how big they are there."""

    def __init__(self, new, stays):
        self.size, self.left, self.top = 1, 0, 0  # in millimetres
        if stays:
            return
        left, bottom, right, top = around(replace(new, objects=[_with_letters(item) for item in new.objects]))
        wide, high = right - left, top - bottom
        steps = [step * 10**power for power in range(30) for step in (1, 2, 5)]
        smaller = next((step for step in steps if wide <= ROOM[0] * step and high <= ROOM[1] * step), steps[-1])
        size = max(wide, high)
        bigger = next((step for step in steps[:MOST_STEPS] if size * step >= LEAST), 1) if size < TINY else 1
        if smaller > 1:
            new.note(f"scale-changed: It's {smaller:g} times smaller, to fit on the sheet")
        elif bigger > 1:
            new.note(f"scale-changed: It's {bigger:g} times bigger, as it would be tiny")
        self.size = bigger / smaller
        self.left, self.top = MARGIN - left * self.size, -MARGIN - top * self.size

    def at(self, place):
        """A point in the units of the file."""
        found = place[0] * self.size + self.left, place[1] * self.size + self.top
        return tuple(_int(value * tables.UNIT) for value in found)


def _int(value):
    if not abs(value) < raw.FURTHEST - 1:
        raise _TooFar
    return math.floor(value + 0.5)


class _Writer:
    def __init__(self, new, sheet, same):
        self.new, self.sheet, self.same = new, sheet, same
        self.found = []

    def run(self):
        for item in self.new.objects:
            if item.id in self.same:
                self.found.append(item.source)
                continue
            self.crossed = any(isinstance(shape, Marker) and shape.kind == CENTRE for shape in item.shapes)
            for shape in item.shapes:
                self.layer = item.layer if shape.layer is None else shape.layer
                before = len(self.found)
                try:
                    self.draw(shape)
                except _TooFar:
                    del self.found[before:]
                    self.new.note("object-lost: Something was too far away for the sheet, and was left out")
        return self.found

    def draw(self, shape):
        if isinstance(shape, Area):
            self.area(shape)
        elif isinstance(shape, Text):
            self.text(shape)
        elif isinstance(shape, Marker):
            self.marker(shape)
        elif isinstance(shape, Dimension):
            words = shape.text.encode("cp1252", "replace")
            if len(words) > MOST_LETTERS:
                self.new.note(f"text-lost: A text with more than {MOST_LETTERS} letters was cut")
            self.add(raw.MEASURE, map(self.sheet.at, shape.places), shape.pen.colour, (1,), words[:MOST_LETTERS])
        else:
            self.line(shape)

    def add(self, kind, points, colour, numbers, text=b""):
        """Add a record, whose points are in the units of the file."""
        points = [tuple(point) for point in points]
        self.found.append(Record(kind, points, tables.stored(self.rgb(colour)), numbers, text))

    def rgb(self, colour):
        layer = self.layer if self.layer in self.new.layers else min(self.new.layers)
        return tuple(self.new.rgb(colour, layer) or tables.BLACK)

    @property
    def fine(self):
        """How far short lines can be from a curve, in the drawing."""
        return FINE / self.sheet.size

    @property
    def pixel(self):
        return tables.PIXEL / self.sheet.size

    # Lines and curves.

    def width(self, pen):
        return max(1, _int(pen.width / self.pixel if pen.width else pen.weight))

    def style(self, pen):
        """The number of a line style, which only has the one size."""
        if not any(pen.dashes):
            return tables.SOLID
        length = sum(pen.dashes)

        def apart(style):
            theirs = tables.DASHES[style]
            if len(theirs) != len(pen.dashes):
                return math.inf
            return sum(abs(a / length - b / sum(theirs)) for a, b in zip(pen.dashes, theirs, strict=True))

        return min(tables.DASHES, key=apart)

    def line(self, shape):
        width, style = self.width(shape.pen), self.style(shape.pen)
        if style != tables.SOLID:
            pattern = tables.DASHES[style]
            size = sum(shape.pen.dashes) * self.sheet.size / sum(pattern)
            straight = isinstance(shape, Line)
            points = shape.places if straight else []
            short = len(points) > 2 and not parts.is_box(points)
            if width > 1 or short or straight and not 1 / NEAR < size < NEAR:
                # The program starts its dashes again on each line, doesn't have them on a wide one, and only has
                # one size of them. So each is a line.
                self.dashes(shape, [length * size / self.sheet.size for length in pattern], width)
                return
            if not 1 / NEAR < size < NEAR:
                self.new.note("dash-changed: The dashes of a curve have another length")
        self.solid(shape, width, style)

    def dashes(self, shape, pattern, width):
        lines = curves.strokes(shape, self.fine)
        length = sum(math.dist(a[:2], b[:2]) for points in lines for a, b in itertools.pairwise(points))
        if length / sum(pattern) * len(pattern) > MOST_DASHES:
            self.new.note("dash-lost: A line with too many dashes doesn't have any")
            pieces = lines
        else:
            pieces = geometry.split_dashes(lines, pattern, MOST_DASHES)
        for points in pieces:
            self.solid(Line(points, shape.pen), width, tables.SOLID)

    def solid(self, shape, width, style):
        colour, look = shape.pen.colour, (width, int(self.crossed), style)
        shape = parts.untilted(shape)
        if isinstance(shape, Line):
            points = [self.sheet.at(point) for point in shape.places]
            if shape.closed and parts.is_box(points):
                self.add(raw.RECTANGLE, points[::2], colour, look)
                return
            points = [*points, points[0]] if shape.closed else points
            points = [point for place, point in enumerate(points) if not place or point != points[place - 1]]
            if len(points) == 1:
                # A thin line that goes nowhere doesn't show.
                points = [points[0], (points[0][0] + _int(tables.PIXEL * tables.UNIT), points[0][1])]
            for ends in itertools.pairwise(points):
                self.add(raw.LINE, ends, colour, (width, style))
            return
        if isinstance(shape, Bezier):
            for start in range(0, len(shape.places) - 3, 3):
                self.add(raw.BEZIER, map(self.sheet.at, shape.places[start : start + 4]), colour, (width, 0, style))
            return
        kind, found = raw.ARC, shape
        if isinstance(shape, Outline):
            box = _round_box(shape)
            if box:
                self.add(raw.ROUNDED, map(self.sheet.at, (box[:2], box[2:])), colour, look)
                return
            wedge = parts.arc_of(shape)
            kind, found = (raw.PIE, wedge) if wedge else (raw.CHORD, chord_of(shape))
        elif _whole(shape):
            kind = raw.CIRCLE
        places = self.round(found, kind != raw.CIRCLE)
        if places:
            self.add(kind, places, colour, look)
        elif isinstance(found, Ellipse) and found.angle and found is shape:
            self.solid(Bezier(_curves(found), shape.pen), width, style)
        else:
            lines = curves.strokes(shape, self.fine)
            for points in lines:
                self.solid(Line(points, shape.pen), width, tables.SOLID)

    def round(self, shape, picks):
        """The points of something round, or None if the program can't have it just like that."""
        shape = parts.untilted(shape)
        radii = (shape.radius, shape.radius) if isinstance(shape, Arc) else tuple(map(abs, shape.radii))
        if isinstance(shape, Ellipse) and shape.angle:
            return None
        x, y = shape.centre[:2]
        corners = [self.sheet.at((x + side * radii[0], y + side * radii[1])) for side in (-1, 1)]
        if any(abs(value) > FURTHEST for corner in corners for value in corner):
            return None
        if not picks:
            return corners
        if corners[0][0] == corners[1][0] or corners[0][1] == corners[1][1]:
            return None
        middle = [sum(values) / 2 for values in zip(*corners, strict=True)]
        wide, high = ((b - a) / 2 for a, b in zip(*corners, strict=True))
        away = max(1, PICK / min(wide, high))
        away = min(away, (FURTHEST - max(map(abs, middle))) / max(wide, high))
        ends = sorted((shape.start, shape.end))
        ends = ends[:1] * 2 if _whole(shape) else ends
        ways = ((wide * math.cos(angle), high * math.sin(angle)) for angle in ends)
        places = [(_int(middle[0] + x * away), _int(middle[1] + y * away)) for x, y in ways]
        # A small part of an arc whose ends are at one place would be all of the ellipse.
        return [*corners, *places] if places[0] != places[1] or _whole(shape) else None

    # Areas.

    def area(self, shape):
        edge = shape.boundaries[0]
        style, colour = self.fill(shape.fill)
        found = self.whole_area(edge) if len(shape.boundaries) == 1 else None
        if found:
            kind, points = found
            self.add(kind, points, colour, (style, int(self.crossed)))
        else:
            self.polygon(shape, style, colour)
        pen = shape.pen
        plain = pen and self.width(pen) == 1 and not any(pen.dashes)
        if pen and not (found and plain and self.rgb(pen.colour) == self.rgb(colour)):
            crossed, self.crossed = self.crossed, False
            for edge in shape.boundaries:
                self.line(Line(edge, pen, not shape.open) if isinstance(edge, list) else replace(edge, pen=pen))
            self.crossed = crossed

    def whole_area(self, edge):
        """The kind of an area that the program has, and its points, or None if it's any other."""
        if isinstance(edge, list):
            points = [self.sheet.at(point) for point in edge]
            return (raw.FILLED_RECTANGLE, points[::2]) if parts.is_box(points) else None
        if isinstance(edge, Outline):
            box = _round_box(edge)
            if box:
                return raw.FILLED_ROUNDED, map(self.sheet.at, (box[:2], box[2:]))
            wedge = parts.arc_of(edge)
            arc, kind = (wedge, raw.FILLED_PIE) if wedge else (chord_of(edge), raw.FILLED_CHORD)
        else:
            arc = edge if isinstance(edge, (Arc, Ellipse)) else None
            kind = raw.FILLED_CIRCLE if arc and _whole(arc) else raw.FILLED_CHORD
        points = self.round(arc, kind != raw.FILLED_CIRCLE) if arc else None
        return (kind, points) if points else None

    def fill(self, fill):
        """The number of a fill and its colour."""
        colour = Colour(rgb=self.rgb(fill.colour))
        for style in (tables.FILLED, *tables.RULED, *tables.DOTS):
            theirs = tables.fill(style, colour)
            back = fill.back and Colour(rgb=self.rgb(fill.back))
            if replace(fill, colour=colour, back=back) == theirs:
                return style, colour
        if ruling.pairs(fill):
            return next(style for style in tables.RULED if tables.fill(style, colour).rules == fill.rules), colour
        cover = 0.5 if fill.shade else fill.cover
        if any(fill.dots):
            cover = sum(byte.bit_count() for byte in fill.dots) / (8 * len(fill.dots))
        if cover < 1 or fill.pattern:
            self.new.note("fill-info: A pattern became one colour, as the program has others")
        back = self.rgb(fill.back) if fill.back else tables.WHITE
        mixed = (round(a * cover + b * (1 - cover)) for a, b in zip(colour.rgb, back, strict=True))
        return tables.FILLED, Colour(rgb=tuple(mixed))

    def polygon(self, shape, style, colour):
        """Lines all over an area that isn't one of the program's."""
        self.new.note(
            "fill-changed: An area was filled with lines, as the program can only fill boxes and round shapes"
        )
        edges = [points for points in curves.boundaries(shape, self.fine) if len(points) > 2]
        if not edges:
            return
        if style in tables.RULED:
            for angle, apart in tables.RULED[style]:
                for ends in geometry.hatch_lines(edges, apart * self.pixel, angle, geometry.MOST_CORNERS):
                    self.add(raw.LINE, map(self.sheet.at, ends), colour, (1, tables.SOLID))
            return
        if style in tables.DOTS:
            self.new.note("fill-changed: A pattern became one colour, as only boxes and round shapes can have it")
            bits = tables.DOTS[style]
            cover = sum(byte.bit_count() for byte in bits) / (8 * len(bits))
            level = tables.WHITE[0] * (1 - cover)
            colour = Colour(rgb=tuple(round(value * cover + level) for value in self.rgb(colour)))
        inside = self.pixel  # from the end of a line to the edge, as the ends are round
        for a, b in geometry.hatch_lines(edges, RULE * self.pixel, 0, geometry.MOST_CORNERS):
            left, right = sorted((a[0], b[0]))
            if right - left > 2 * inside:
                ends = (left + inside, a[1]), (right - inside, b[1])
                self.add(raw.LINE, map(self.sheet.at, ends), colour, (2, tables.SOLID))
        for points in edges:
            for ends in itertools.pairwise([*points, points[0]]):
                self.add(raw.LINE, map(self.sheet.at, ends), colour, (1, tables.SOLID))

    # The rest.

    def marker(self, shape):
        if shape.kind == "point":
            self.solid(Line(shape.places[:1] * 2, Pen()), 1, tables.SOLID)
        elif shape.kind != CENTRE:
            self.new.note("marker-lost: A mark for the screen was left out")

    def text(self, shape):
        """A text as lines, unless it was one of the program's. It shows those at a size that nobody can know."""
        if not shape.text.strip() or not shape.height:
            return
        words = shape.text.encode("cp1252", "replace")
        same = math.isclose(shape.height * self.sheet.size, tables.HEIGHT, rel_tol=0.01)
        same = same and not (shape.angle or shape.slant or shape.mirrored or shape.underlined)
        fits = len(words) <= tables.MOST_LETTERS and "\n" not in shape.text and shape.align == "left"
        if shape.font == tables.FONT and same and fits:
            x, y = shape.position[:2]
            place = self.sheet.at((x, y + tables.DROP / self.sheet.size))
            self.add(raw.TEXT, [place, place], shape.pen.colour, (), words)
            return
        self.new.note("text-changed: A text became lines, as the program doesn't keep the size of one")
        if _plain(shape.text) != shape.text:
            self.new.note("text-changed: Some of the letters became the nearest ones that there are lines for")
        for points in _letters(shape).lines:
            self.solid(Line(points, shape.pen), max(1, _int(shape.pen.weight)), tables.SOLID)


def _letters(shape):
    """The lines of a text."""
    width = shape.width or shape.height * _FONT.width / _FONT.height
    return lettering.lines(replace(shape, text=_plain(shape.text), font=LETTERS, width=width))


def _with_letters(item):
    """An object with lines for its texts, as how high those go matters to where everything can be."""
    shapes = [
        _letters(one) if isinstance(one, Text) and one.text.strip() and one.height else one for one in item.shapes
    ]
    return replace(item, shapes=shapes)


def _plain(text):
    return "".join(_nearest(letter) for letter in text)


def _nearest(letter):
    """The nearest letter that there are lines for."""
    letter = ALIKE.get(letter, letter)
    return nearest(letter, _FONT.letters)


def _curves(shape):
    """Bézier curves for part of an ellipse that's turned."""
    count = max(1, math.ceil(abs(shape.end - shape.start) / (math.pi / 2) - 1e-9))
    step = (shape.end - shape.start) / count
    reach = 4 / 3 * math.tan(step / 4)
    cos, sin = math.cos(shape.angle), math.sin(shape.angle)

    def put(x, y):
        x, y = x * shape.radii[0], y * shape.radii[1]
        return shape.centre[0] + x * cos - y * sin, shape.centre[1] + x * sin + y * cos

    points = []
    for number in range(count + 1):
        angle = shape.start + number * step
        x, y = math.cos(angle), math.sin(angle)
        if number:
            points.append(put(x + reach * y, y - reach * x))
        points.append(put(x, y))
        if number < count:
            points.append(put(x - reach * y, y + reach * x))
    return points
