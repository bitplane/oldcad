"""Turns a general drawing into a MultiCAD file."""

import math
from dataclasses import replace
from fractions import Fraction

from oldcad import curves, drawing, geometry, parts
from oldcad.extent import around
from oldcad.gem.tables import DOTS, encode
from oldcad.lettering import KNOWN
from oldcad.multicad import document as raw
from oldcad.multicad import letters, tables
from oldcad.multicad.convert import ARROW, DOT, SEE_THROUGH, convert
from oldcad.multicad.document import Document, Header, Item
from oldcad.shapes import Arc, Area, Ellipse, Fill, Line, Reference, Text
from oldcad.simplify import Limits, at_real_size, simplify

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
_STYLES = {dots: number for number, dots in reversed(tables.DASHES.items())}


def _is_plain(fill):
    return not (fill.dots or fill.lines or fill.marks or fill.shade or fill.pattern or fill.cover < 1)


def _fills():
    yield from (Fill(tables.INK), Fill(tables.PAPER))
    for style in DOTS:
        for back in (True, False):
            yield tables.fill(*style, 1, back)


GREYS = [tables.fill(2, style) for style in range(1, 9)]  # the ones that are only even dots
WIDTH = KNOWN[letters.LINE].width
LIMITS = Limits(
    program="MultiCAD",
    unit="mm",
    shapes=(Line, Arc, Ellipse, Area, Text),
    styles=((), *(dots for dots in tables.DASHES.values() if dots)),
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
    keeps_fill=lambda fill: (fill.dots in _FILLS or _is_plain(fill)) and not fill.lines and not fill.marks,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was. A block stays
    one, and anything else becomes a drawing.
    """
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    if before and before == original:
        return source.to_bytes(), []
    same = set()
    if before and (before.unit, before.sheet, before.views) == (original.unit, original.sheet, original.views):
        were = {item.id: item for item in before.objects}
        same = {item.id for item in original.objects if were.get(item.id) == item}
    else:
        source = source if source and not source.header and not original.sheet else None
    paper = _Paper(original, source)
    plain, coloured = _in_ink(at_real_size(original), same)
    if source and not source.header:
        plain.unit = paper.unit  # as a block doesn't have one, and nothing changes that
    new = simplify(plain, replace(LIMITS, unit=paper.unit), same=same)
    if coloured:
        new.note("Its colours are black and white, as the Atari's screen was")
    names = before.layers if before else {}
    lost = [
        layer
        for number, layer in new.layers.items()
        if layer.name not in ("", tables.NAMES.get(number)) and layer != names.get(number)
    ]
    if lost:
        new.note("The names of the layers were left out, as MultiCAD keeps them in another file")
    items = _Items(new, paper, same).run()
    document = Document(paper.header(source, items), items)
    data = document.to_bytes()
    size = len(data) - raw.HEADER
    if size > MOST:
        new.note(f"It takes up {size} bytes, and MultiCAD only has room for {MOST}, unless it's set to have more")
    elif size > FREE:
        new.note(f"It takes up {size} bytes, and the free version of MultiCAD only shows what's over {FREE}")
    return data, new.notes


def _in_ink(original, same):
    """The drawing in black and white, and whether it had any colours."""
    coloured = False

    def ink(colour, layer=None):
        nonlocal coloured
        rgb = original.rgb(colour, layer)
        if rgb is not None and tuple(rgb) == tuple(original.paper):
            return tables.PAPER
        coloured |= rgb is not None and tuple(rgb) != tables.BLACK and original.paper == tables.WHITE
        return tables.INK

    def filled(fill, layer):
        colour, back = ink(fill.colour, layer), fill.back and ink(fill.back, layer)
        rgb = original.rgb(fill.colour, layer)
        plain = _is_plain(fill)
        if colour == tables.INK and plain and rgb and any(rgb) and tuple(original.paper) == tables.WHITE:
            # A light colour is a light pattern.
            red, green, blue = rgb
            dark = 1 - (0.3 * red + 0.59 * green + 0.11 * blue) / 255
            return min(GREYS, key=lambda grey: abs(grey.cover - dark))
        if back == colour:
            back = tables.PAPER if colour == tables.INK else tables.INK
        return replace(fill, colour=colour, back=back)

    def changed(shape, layer):
        layer = layer if shape.layer is None else shape.layer
        looks = {}
        if getattr(shape, "pen", None):
            looks["pen"] = replace(shape.pen, colour=ink(shape.pen.colour, layer))
        if getattr(shape, "fill", None):
            looks["fill"] = filled(shape.fill, layer)
        if isinstance(shape, Reference):
            looks["colour"] = tables.INK
        return replace(shape, **looks)

    def inside(item, layer=None):
        if item.id in same:
            return item
        layer = layer if item.layer is None else item.layer
        drawn = item.drawn and [changed(shape, layer) for shape in item.drawn]
        shapes = [changed(shape, layer) for shape in item.shapes]
        return replace(item, shapes=shapes, drawn=drawn, children=[inside(child, layer) for child in item.children])

    objects = [inside(item) for item in original.objects]
    symbols = [inside(item) for item in original.symbols]
    layers = {number: replace(layer, colour=tables.INK) for number, layer in original.layers.items()}
    plain = replace(original, objects=objects, symbols=symbols, layers=layers)
    return replace(plain, paper=tables.WHITE, palette=tables.PALETTE), coloured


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
        if original.sheet:
            self.use(original.millimetres)
            if at_real_size(original) is not original:
                ((_, view),) = original.views.items()
                size = drawing.UNITS.get(view.unit or original.unit, 1) * millimetre
                inch = drawing.UNITS[original.sheet.unit] * view.scale * millimetre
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


class _Items:
    """Makes the items of a file."""

    def __init__(self, new, paper, same):
        self.new, self.paper, self.same = new, paper, same
        self.found = []

    def run(self):
        for item in self.new.objects:
            if item.id in self.same:
                self.found.append(item.source)
                continue
            self.was = item.source
            for shape in item.shapes:
                layer = item.layer if shape.layer is None else shape.layer
                self.layer = min(self.new.layers) if layer is None else layer
                self.shape(shape)
        if self.paper.offset != (0, 0) and self.paper.chosen:
            self.new.note("It was moved, as the corner of the sheet is always at 0")
        return self.found

    def add(self, kind, numbers, look, text=b""):
        spare = bytes(1 - len(text) % 2) if text or kind in (raw.LABEL, raw.TEXT) else b""
        self.found.append(Item(kind, self.layer, tuple(map(float, numbers)), bytes(look), text, spare))

    def at(self, point):
        return tuple(
            (value + away) * self.paper.stretch for value, away in zip(point[:2], self.paper.offset, strict=True)
        )

    def long(self, length):
        return length * self.paper.stretch

    def shape(self, shape):
        if isinstance(shape, Area):
            self.area(shape)
        elif isinstance(shape, Text):
            self.text(shape)
        elif shape.pen.width:
            self.wide(shape)
        else:
            self.line(shape)

    # Lines.

    def wide(self, shape):
        """A line with a real width. It's an area if that's more than a few dots, as the program's own thick lines are."""
        pen = shape.pen
        if pen.width / self.paper.dot * DOT <= THIN:
            self.line(replace(shape, pen=replace(pen, width=0)))
            return
        if any(pen.dots):
            self.new.note("A wide line lost its dashes")
        for points in curves.strokes(replace(shape, pen=replace(pen, width=0, dots=())), self.paper.dot / 4):
            for start in range(0, max(1, len(points) - 1), MOST_POINTS // 2 - 2):
                edge = geometry.widen(points[start : start + MOST_POINTS // 2 - 1], pen.width)
                if edge:
                    edge = edge[:-1] if edge[0] == edge[-1] else edge
                    self.area(Area([edge], Fill(pen.colour), replace(pen, weight=1, width=0, dots=())))

    def line(self, shape):
        pen, ends = shape.pen, getattr(shape, "ends", ("", ""))
        if any(ends):
            usual = [
                end == "arrow" and (not size or 0.5 < size / (10 * self.paper.dot) < 2)
                for end, size in zip(ends, shape.end_sizes, strict=True)
            ]
            if not all(good for good, end in zip(usual, ends, strict=True) if end):
                self.line(replace(shape, ends=("", ""), end_sizes=(0, 0)))
                for part in parts.line_ends(shape, self.paper.dot / DOT):
                    self.area(replace(part, pen=replace(part.pen, weight=1), fill=Fill(part.fill.colour)))
                return
        style = _STYLES.get(pen.dots, 1)
        look = [pen.weight, _ink(pen.colour), style, *(ARROW if end == "arrow" else 0 for end in ends), REPLACE]
        plain = pen.weight == 1 and style == 1
        if isinstance(shape, Line):
            if len(shape.points) == 2:
                self.add(raw.LINE, [*self.at(shape.points[0]), *self.at(shape.points[1])], look)
            elif plain and shape.closed and _is_box(shape.points):
                self.box(shape.points, _hollow(look[1]))
            else:
                points = [*shape.points, shape.points[0]] if shape.closed else shape.points
                self.add(raw.POLYLINE, [value for point in points for value in self.at(point)], [*look, 0])
            return
        shape = _straight(shape)
        if shape is None or isinstance(shape, Ellipse) and shape.angle:
            self.new.note("A curve became short lines", self.paper.dot / 4)
            for points in curves.strokes(shape, self.paper.dot / 4):
                for start in range(0, len(points) - 1, MOST_POINTS - 1):
                    self.line(Line(points[start : start + MOST_POINTS], pen))
            return
        turn = shape.end - shape.start
        if abs(turn) >= math.tau * (1 - 1e-6):
            if plain and not any(ends):
                self.round(shape, _hollow(look[1]))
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
        self.add(kind, [*self.at(shape.centre), *map(self.long, radii), *angles], look)

    # Areas.

    def round(self, shape, look):
        if isinstance(shape, Arc):
            self.add(raw.CIRCLE, [*self.at(shape.centre), self.long(shape.radius)], look)
        else:
            self.add(raw.ELLIPSE, [*self.at(shape.centre), *map(self.long, shape.radii)], look)

    def box(self, points, look):
        left, bottom = self.at(tuple(map(min, *points)))
        right, top = self.at(tuple(map(max, *points)))
        self.add(raw.RECTANGLE, [left, bottom, right - left, top - bottom], look)

    def area(self, shape):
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
        edge = edge if isinstance(edge, list) else _straight(edge)
        whole = not isinstance(edge, list) and abs(edge.end - edge.start) >= math.tau * (1 - 1e-6)
        if not isinstance(edge, list) and (not whole or isinstance(edge, Ellipse) and edge.angle):
            self.new.note("A curve became short lines", self.paper.dot / 4)
            edge = curves.flatten(edge, self.paper.dot / 4)
            edge = edge[:-1] if math.dist(edge[0], edge[-1]) < 1e-9 else edge
        if not isinstance(edge, list):
            self.round(edge, look)
        elif _is_box(edge):
            self.box(edge, look)
        else:
            for points in geometry.cut_up(edge, MOST_POINTS) if len(edge) > MOST_POINTS else [edge]:
                self.add(raw.POLYGON, [value for point in points for value in self.at(point)], look[:5])
        if pen and not around:
            self.line(replace(edge, pen=pen) if not isinstance(edge, list) else Line(edge, pen, not shape.open))

    # Texts.

    def text(self, shape):
        if not shape.text.strip() or shape.height <= 0:
            return
        said, angle = bytes(encode(shape.text)), math.degrees(shape.angle) % 360
        colour = _ink(shape.pen.colour)
        if shape.font == letters.SYSTEM and not shape.mirrored and self.label(shape, said, angle, colour):
            return
        name = shape.font if shape.font in letters.FONTS else letters.LINE
        if set(shape.text) - {" "} - set(KNOWN[name].letters):
            self.new.note("MultiCAD doesn't have some of the letters")
        grid = shape.height / KNOWN[name].height
        usual = letters.length(shape.text, name) * grid
        if shape.length and usual > shape.length * LONGER:
            grid *= shape.length * LONGER / usual
            self.new.note("Some texts are smaller, as MultiCAD's letters are wider")
        size = grid * letters.STEPS.get(name, 15)
        up = letters.UNDER * size * (1 if shape.mirrored else -1)
        x, y = shape.position[0] - up * math.sin(shape.angle), shape.position[1] + up * math.cos(shape.angle)
        look = (2, colour, 8, 1) if name in letters.SOLID else (1, colour, 1, 1)
        if isinstance(self.was, Item) and self.was.kind == raw.TEXT and self.was.look[1] == letters.FONTS.index(name):
            look = self.was.look[2], colour, *self.was.look[4:6]
        way = letters.UPSIDE_DOWN if shape.mirrored else 0
        look = 0, letters.FONTS.index(name), *look, way, REPLACE
        self.add(raw.TEXT, [*self.at((x, y)), angle, self.long(size)], look, said)

    def label(self, shape, said, angle, colour):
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
        self.add(raw.LABEL, self.at((x, y)), look, said)
        return True


def _ink(colour):
    return 0 if colour == tables.PAPER or colour.rgb == tables.WHITE else 1


def _hollow(colour):
    """The look of an area that's only a line round what's behind it."""
    return tables.HOLLOW, colour, 1, 1, SEE_THROUGH, 0


def _is_box(points):
    """Whether some corners are of an upright rectangle."""
    if len(points) != 4:
        return False
    a, b, c, d = points
    if a[0] == b[0]:
        b, d = d, b
    return a[1] == b[1] and b[0] == c[0] and c[1] == d[1] and d[0] == a[0] and a[0] != b[0] and a[1] != d[1]


def _straight(shape):
    """An ellipse that's turned by quarters, without that."""
    if not isinstance(shape, Ellipse) or not shape.angle:
        return shape
    quarters = shape.angle / (math.pi / 2)
    if abs(quarters - round(quarters)) > 1e-9:
        return shape
    turn = round(quarters) * math.pi / 2
    radii = shape.radii[::-1] if round(quarters) % 2 else shape.radii
    return replace(shape, radii=radii, angle=0, start=shape.start + turn, end=shape.end + turn)


def _degrees(angle):
    """An angle from 0 to 360, as the program has them."""
    near = round(angle, 6)
    return near if 0 <= near <= 360 else near % 360
