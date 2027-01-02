"""Turns a general drawing into a MultiCAD file."""

import math
from dataclasses import replace
from fractions import Fraction

from oldcad.formats.multicad import document as raw
from oldcad.formats.multicad import letters, tables
from oldcad.formats.multicad.convert import DOT, SEE_THROUGH, convert
from oldcad.formats.multicad.document import Document, Header, Item
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Area, Ellipse, Fill, Line, Text
from oldcad.shared import atari, curves, geometry, parts, ruling
from oldcad.shared.atari import DOTS, encode
from oldcad.shared.black_and_white import in_black_and_white, is_plain
from oldcad.shared.ends import ARROW
from oldcad.shared.extent import around
from oldcad.shared.lettering import KNOWN
from oldcad.shared.simplify import Limits, at_real_size
from oldcad.shared.writer import Writer

REPLACE = 1  # the usual writing mode
MOST_POINTS = 255  # that there's room for in one line or area
MOST_LETTERS = 65  # that the program's own box takes. It crashed when a file had 160
WIDEST = 21  # dots
FREE = 5000  # bytes that the free version can work on
MOST = 249000  # bytes that there's room for, unless somebody gives it more
SETTINGS = b"MULTICAD.INF"  # which is always there
THIN = 0.5  # millimetres on paper, for lines that don't need to be areas
MARGIN = 0.95  # how much of the sheet a drawing takes up, at most
LONGER = 1.02  # how much longer a text can be than it was
ROUND = 1e-3  # how far short lines can be from a curve, in radii
SHEETS = (210, 297), (297, 420), (420, 594), (594, 841), (841, 1189), (1189, 1682)
_UNITS = {unit: number for number, unit in tables.UNITS.items()}
_FILLS = {dots: style for style, dots in reversed(DOTS.items())}
_STYLES = {dots: number for number, dots in reversed(atari.DASHES.items())}


def _fills():
    yield from (Fill(tables.INK), Fill(tables.PAPER))
    for style in DOTS:
        for back in (True, False):
            yield tables.fill(*style, 1, back)


WIDTH = KNOWN[letters.LINE].width
LIMITS = Limits(
    program="MultiCAD",
    unit="mm",
    shapes=(Line, Arc, Ellipse, Area, Text),
    styles=((), *(dots for dots in atari.DASHES.values() if dots)),
    in_dots=True,
    weights=tuple(range(1, WIDEST + 1, 2)),
    fills=tuple(_fills()),
    palette=tables.PALETTE,
    paper=tables.WHITE,
    layers=raw.LAYERS,
    layer_name=21,
    hides_layers=False,
    text=MOST_LETTERS,
    letters="utf-8",
    aligns=("left",),
    length_of=lambda text: letters.length(text, letters.LINE) / WIDTH,
    points=MOST_POINTS,
    turned_arcs=False,
    mirrored_text=True,
    wide_lines=True,
    ends=True,
    furthest=raw.LARGEST / 10,
    keeps=lambda thing: isinstance(thing, Arc) or isinstance(thing, Ellipse) and not thing.angle,
    keeps_fill=lambda fill: (fill.dots in _FILLS or is_plain(fill)) and not ruling.is_ruled(fill),
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was. A block stays
    one, and anything else becomes a drawing.
    """
    return _Writer(original).run()


class _Paper:
    """The sheet, whose bottom left corner is where the places are measured from."""

    def __init__(self, original, source):
        self.kept = source
        self.unit = original.unit if original.unit in _UNITS else "km" if original.unit == "mi" else "mm"
        self.size, self.landscape, self.scale, self.offset, self.chosen = None, 0, 1, (0, 0), False
        if source:
            header = source.header
            if header:
                self.scale = header.scale[0] / header.scale[1]
                # Its own unit can be any number of inches.
                self.stretch = drawing.UNITS[self.unit] / drawing.UNITS["in"] / header.inches
                self.stretch = 1 if math.isclose(self.stretch, 1, rel_tol=1e-3) else self.stretch
            else:
                self.stretch = 1
            return
        self.stretch = 1
        scales = {layer.scale for layer in original.layers.values() if layer.scale}
        millimetre = 1 / drawing.UNITS[self.unit]
        if original.front:
            self.use(original.millimetres)
            if at_real_size(original) is not original:
                ((_, view),) = original.views.items()
                size = drawing.UNITS.get(view.unit or original.unit, 1) * millimetre
                inch = drawing.UNITS[original.front.unit] * view.scale * millimetre
                self.scale = view.scale
                self.offset = tuple(
                    start * size + place * inch for start, place in zip(view.origin, view.corner, strict=True)
                )
            elif original.views:
                self.unit = "mm" if self.unit in ("km", "m") else self.unit
            elif len(scales) == 1:
                (self.scale,) = scales
            return
        self.chosen = True
        left, bottom, right, top = around(original)
        wide, high = right - left, top - bottom
        self.scale = scales.pop() if len(scales) == 1 else 0
        found = self.scale and next((size for size in SHEETS if _fits(wide, high, size, self.scale)), None)
        if not found:
            found = SHEETS[-1] if self.scale else SHEETS[0]
            if not self.scale or not _fits(wide, high, found, self.scale):
                steps = [step * 10**power for power in range(30) for step in (1, 2, 5)]
                self.scale = next((step for step in steps if _fits(wide, high, found, step)), steps[-1])
                while 0 < max(wide, high) < found[0] * self.scale / 20 and self.scale > 1e-6:
                    self.scale /= 10
        self.use(found if high >= wide else found[::-1])
        size = [length * self.scale for length in (found if high >= wide else found[::-1])]
        if left < 0 or bottom < 0 or right > size[0] or top > size[1]:
            middle = (left + right) / 2, (bottom + top) / 2
            self.offset = tuple((length / 2 - place) * millimetre for length, place in zip(size, middle, strict=True))

    def use(self, size):
        self.landscape = int(size[0] > size[1])
        self.size = size[::-1] if self.landscape else tuple(size)

    @property
    def dot(self):
        """About how long one of the screen's dots is in the drawing."""
        return DOT * self.scale / drawing.UNITS[self.unit]

    def header(self, source, items):
        if source:
            return source.header
        ratio = Fraction(self.scale).limit_denominator(1000) if self.scale >= 1 else None
        ratio = ratio or 1 / Fraction(1 / self.scale).limit_denominator(1000)
        inches = drawing.UNITS[self.unit] / drawing.UNITS["in"]
        scale = ratio.numerator, ratio.denominator
        return Header(SETTINGS, _UNITS[self.unit], self.size, scale, inches, self.landscape)


def _fits(wide, high, size, scale):
    size = sorted(size)
    return min(wide, high) <= size[0] * MARGIN * scale and max(wide, high) <= size[1] * MARGIN * scale


class _Writer(Writer):
    document = Document

    def convert(self, source):
        return convert(source)

    def begin(self):
        before, original, source = self.before, self.original, self.source
        self.names = before.layers if before else {}
        self.looks = {item.id: item.source for item in original.everything()} if before else {}
        self.fixed = before and (before.unit, before.front, before.views) == (
            original.unit,
            original.front,
            original.views,
        )
        if source and not self.fixed and (source.header or original.front):
            self.source = self.before = None
        self.paper = _Paper(original, self.source)
        self.limits = replace(LIMITS, unit=self.paper.unit)

    def unchanged(self):
        return super().unchanged() if self.fixed else {}

    def prepared(self):
        plain, coloured = in_black_and_white(at_real_size(self.original), self.same)
        if self.source and not self.source.header:
            plain.unit = self.paper.unit  # as a block doesn't have one, and nothing changes that
        if coloured:
            self.notes.append("colour-changed: Its colours are black and white, as the Atari's screen was")
        return plain

    def file(self):
        new = self.new
        if any(
            layer.name not in ("", tables.NAMES.get(number)) and layer != self.names.get(number)
            for number, layer in new.layers.items()
        ):
            new.note("layer-lost: The names of the layers were left out, as MultiCAD keeps them in another file")
        items = self.made(new.objects)
        if self.paper.offset != (0, 0) and self.paper.chosen:
            new.note("place-changed: It was moved, as the corner of the sheet is always at 0")
        data = Document(self.paper.header(self.source, items), items).to_bytes()
        size = len(data) - raw.HEADER
        if size > MOST:
            new.note(
                f"file-info: It takes up {size} bytes, and MultiCAD only has room for {MOST}, "
                "unless it's set to have more"
            )
        elif size > FREE:
            new.note(
                f"file-info: It takes up {size} bytes, and the free version of MultiCAD only shows what's over {FREE}"
            )
        return data

    def parts(self, item, layer):
        self.was = self.looks.get(item.id)  # which can say more about a text than a drawing does
        super().parts(item, layer)

    def add(self, kind, layer, numbers, look, text=b""):
        layer = min(self.new.layers) if layer is None else layer
        spare = bytes(1 - len(text) % 2) if text or kind in (raw.LABEL, raw.TEXT) else b""
        self.found.append(Item(kind, layer, tuple(map(float, numbers)), bytes(look), text, spare))

    def at(self, point):
        return tuple(
            (value + away) * self.paper.stretch for value, away in zip(point[:2], self.paper.offset, strict=True)
        )

    def long(self, length):
        return length * self.paper.stretch

    def path(self, shape, layer):
        if shape.pen.width:
            self.wide(shape, layer)
        else:
            self.drawn(shape, layer)

    round = path

    # Lines.

    def wide(self, shape, layer):
        """A line with a real width. It's an area if that's more than a few dots, as the program's own thick lines are."""
        pen = shape.pen
        if pen.width / self.paper.dot * DOT <= THIN:
            self.drawn(replace(shape, pen=replace(pen, width=0)), layer)
            return
        if any(pen.dots):
            self.new.note("dash-lost: A wide line lost its dashes")
        for points in curves.strokes(replace(shape, pen=replace(pen, width=0, dots=())), self.paper.dot / 4):
            for start in range(0, max(1, len(points) - 1), MOST_POINTS // 2 - 2):
                edge = geometry.widen(points[start : start + MOST_POINTS // 2 - 1], pen.width)
                if edge:
                    edge = edge[:-1] if edge[0] == edge[-1] else edge
                    self.area(Area([edge], Fill(pen.colour), replace(pen, weight=1, width=0, dots=())), layer)

    def drawn(self, shape, layer):
        pen, ends = shape.pen, getattr(shape, "ends", ("", ""))
        if any(ends):
            usual = [
                end == "arrow" and (not size or 0.5 < size / (10 * self.paper.dot) < 2)
                for end, size in zip(ends, shape.end_sizes, strict=True)
            ]
            if not all(good for good, end in zip(usual, ends, strict=True) if end):
                self.drawn(replace(shape, ends=("", ""), end_sizes=(0, 0)), layer)
                for part in parts.line_ends(shape, self.paper.dot / DOT):
                    part = replace(part, pen=replace(part.pen, weight=1), fill=Fill(part.fill.colour))
                    self.area(part, layer)
                return
        style = _STYLES.get(pen.dots, 1)
        look = [pen.weight, _ink(pen.colour), style, *(ARROW if end == "arrow" else 0 for end in ends), REPLACE]
        plain = pen.weight == 1 and style == 1
        if isinstance(shape, Line):
            if len(shape.places) == 2:
                self.add(raw.LINE, layer, [*self.at(shape.places[0]), *self.at(shape.places[1])], look)
            elif plain and shape.closed and parts.is_box(shape.places):
                self.box(shape.places, layer, _hollow(look[1]))
            else:
                points = [*shape.places, shape.places[0]] if shape.closed else shape.places
                self.add(raw.POLYLINE, layer, [value for point in points for value in self.at(point)], [*look, 0])
            return
        shape = parts.untilted(shape)
        if shape is None or isinstance(shape, Ellipse) and shape.angle:
            self.new.note("curve-changed: A curve became short lines", self.paper.dot / 4)
            for points in curves.strokes(shape, self.paper.dot / 4):
                for start in range(0, len(points) - 1, MOST_POINTS - 1):
                    self.drawn(Line(points[start : start + MOST_POINTS], pen), layer)
            return
        turn = shape.end - shape.start
        if abs(turn) >= math.tau * (1 - 1e-6):
            if plain and not any(ends):
                self.whole_round(shape, layer, _hollow(look[1]))
                return
            angles = 0, 360
        else:
            angles = [math.degrees(angle) for angle in (shape.start, shape.end)]
            if turn < 0:
                angles.reverse()
                look[3:5] = look[4], look[3]
            angles = [_degrees(angle) for angle in angles]
        radii = (shape.radius,) if isinstance(shape, Arc) else shape.radii
        kind = raw.ARC if isinstance(shape, Arc) else raw.ELLIPSE_ARC
        self.add(kind, layer, [*self.at(shape.centre), *map(self.long, radii), *angles], look)

    # Areas.

    def whole_round(self, shape, layer, look):
        if isinstance(shape, Arc):
            self.add(raw.CIRCLE, layer, [*self.at(shape.centre), self.long(shape.radius)], look)
        else:
            self.add(raw.ELLIPSE, layer, [*self.at(shape.centre), *map(self.long, shape.radii)], look)

    def box(self, points, layer, look):
        left, bottom = self.at(tuple(map(min, *points)))
        right, top = self.at(tuple(map(max, *points)))
        self.add(raw.RECTANGLE, layer, [left, bottom, right - left, top - bottom], look)

    def area(self, shape, layer):
        fill, pen = shape.fill, shape.pen
        interior, style = _FILLS.get(fill.dots, (2, 8))
        colour, mode = _ink(fill.colour), REPLACE
        if fill.dots:
            mode = REPLACE if fill.back else SEE_THROUGH
        elif colour == 0:
            interior, style, colour = tables.HOLLOW, 1, _ink(pen.colour) if pen else 1
        around = pen and (_ink(pen.colour) == colour and pen.weight == 1 and not any(pen.dots) and not shape.open)
        look = interior, colour, style, int(bool(around)), mode, 0
        edge = shape.boundaries[0]
        edge = edge if isinstance(edge, list) else parts.untilted(edge)
        whole = not isinstance(edge, list) and abs(edge.end - edge.start) >= math.tau * (1 - 1e-6)
        if not isinstance(edge, list) and (not whole or isinstance(edge, Ellipse) and edge.angle):
            self.new.note("curve-changed: A curve became short lines", self.paper.dot / 4)
            edge = curves.flatten(edge, self.paper.dot / 4)
            edge = edge[:-1] if math.dist(edge[0], edge[-1]) < 1e-9 else edge
        if not isinstance(edge, list):
            self.whole_round(edge, layer, look)
        elif parts.is_box(edge):
            self.box(edge, layer, look)
        else:
            for points in geometry.cut_up(edge, MOST_POINTS) if len(edge) > MOST_POINTS else [edge]:
                self.add(raw.POLYGON, layer, [value for point in points for value in self.at(point)], look[:5])
        if pen and not around:
            edge = replace(edge, pen=pen) if not isinstance(edge, list) else Line(edge, pen, not shape.open)
            self.drawn(edge, layer)

    # Texts.

    def text(self, shape, layer):
        said, angle = bytes(encode(shape.text)), math.degrees(shape.angle) % 360
        colour = _ink(shape.pen.colour)
        if shape.font == letters.SYSTEM and not shape.mirrored and self.label(shape, layer, said, angle, colour):
            return
        name = shape.font if shape.font in letters.FONTS else letters.LINE
        if set(shape.text) - {" "} - set(KNOWN[name].letters):
            self.new.note("text-lost: MultiCAD doesn't have some of the letters")
        grid = shape.height / KNOWN[name].height
        usual = letters.length(shape.text, name) * grid
        if shape.length and usual > shape.length * LONGER:
            grid *= shape.length * LONGER / usual
            self.new.note("text-changed: Some texts are smaller, as MultiCAD's letters are wider")
        size = grid * letters.STEPS.get(name, 15)
        up = letters.UNDER * size * (1 if shape.mirrored else -1)
        x, y = shape.position[0] - up * math.sin(shape.angle), shape.position[1] + up * math.cos(shape.angle)
        look = (2, colour, 8, 1) if name in letters.SOLID else (1, colour, 1, 1)
        if isinstance(self.was, Item) and self.was.kind == raw.TEXT and self.was.look[1] == letters.FONTS.index(name):
            look = self.was.look[2], colour, *self.was.look[4:6]
        way = letters.UPSIDE_DOWN if shape.mirrored else 0
        look = 0, letters.FONTS.index(name), *look, way, REPLACE
        self.add(raw.TEXT, layer, [*self.at((x, y)), angle, self.long(size)], look, said)

    def label(self, shape, layer, said, angle, colour):
        """Write a text in the Atari's own letters, if it can be one."""
        quarters = round(angle / 90)
        dot = letters.DOT * self.paper.scale / drawing.UNITS[self.paper.unit]
        dots = shape.height / dot
        points = round(dots * 13 / 12 if dots > 11.9 else dots * 6 / 7)  # the small font has bigger capitals
        if abs(angle - quarters * 90) > 1e-6 or not 1 <= points <= letters.BIG:
            return False
        up = points / 13 * dot if points > letters.SMALL else 0
        x, y = shape.position[0] + up * math.sin(shape.angle), shape.position[1] - up * math.cos(shape.angle)
        effects = 0
        if isinstance(self.was, Item) and self.was.kind == raw.LABEL:
            effects = self.was.look[3] & (letters.THICK | letters.LIGHT | letters.OUTLINED)
        look = (quarters % 4 * 900).to_bytes(2, "big") + bytes((points, effects, colour, REPLACE))
        self.add(raw.LABEL, layer, self.at((x, y)), look, said)
        return True


def _ink(colour):
    return 0 if colour == tables.PAPER or colour.rgb == tables.WHITE else 1


def _hollow(colour):
    """The look of an area that's only a line round what's behind it."""
    return tables.HOLLOW, colour, 1, 1, SEE_THROUGH, 0


def _degrees(angle):
    """An angle from 0 to 360, as the program has them."""
    near = round(angle, 6)
    return near if 0 <= near <= 360 else near % 360
