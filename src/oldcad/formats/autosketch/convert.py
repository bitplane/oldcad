"""Turns what's in an AutoSketch 5 file into a general drawing."""

import itertools
import math

from oldcad.errors import FormatError
from oldcad.formats.autosketch import dimensions, tables
from oldcad.formats.autosketch import document as raw
from oldcad.model import drawing
from oldcad.model.shapes import (
    BY_LAYER,
    BY_SYMBOL,
    Arc,
    Area,
    Bezier,
    BSpline,
    Colour,
    Dimension,
    Fill,
    Line,
    Outline,
    Pen,
    Place,
    Reference,
    Text,
    named,
)
from oldcad.shared import curves, looking, ruling

CLOSED, SPLINE, FITTED, WIDE = 1, 8, 0x10, 0x20  # bits of a poly
SHEET = 1  # the number of the one view
MAIN = b"Main"
BACKGROUND, HIDDEN = 2, 3  # states of a layer
FIRST = 16  # the number of the first colour in the palette
LARGEST = 1e6  # inches that a sheet can be, and how many times smaller things can be on it
LINK = "hyperlink"
KINDS = {
    raw.LINE: "line",
    raw.CIRCLE: "circle",
    raw.ARC: "arc",
    raw.POLY: "poly",
    raw.TEXT: "text",
    raw.MARKER: "marker",
    raw.INSERT: "symbol",
}
VALUES = {1: "text", 2: "number", 3: "formula"}  # of a field
USUAL = {raw.SHOWN_UNIT: 0, raw.SPACING: 0.25, raw.DIGITS: 2, raw.ANGLE_DIGITS: 2}


def convert(document, tolerant=False):
    return _Converter(document, tolerant).run()


class _Converter:
    def __init__(self, document, tolerant):
        self.document = document
        self.tolerant = tolerant
        self.numbers = itertools.count(1)
        self.problem = document.problem
        self.layers = {}  # their numbers, by name
        self.inside = False  # a symbol, where everything is on the layer that the symbol is put on
        self.names = {name: number for number, (name, _) in enumerate(tables.COLOURS)}

    def run(self):
        document = self.document
        self.settings = self.checked()
        shown = self.setting(raw.SHOWN_UNIT)
        self.shown = shown if shown in range(len(tables.UNITS)) else 0
        unit = tables.UNITS[self.shown]
        self.size = drawing.UNITS["in"] / drawing.UNITS[unit]
        palette = tuple(rgb for _, rgb in tables.COLOURS) + tuple(tuple(rgb[:3]) for rgb, _ in document.palette)
        self.new = drawing.Drawing("AutoSketch 5", [], unit, paper=tables.WHITE, palette=palette, source=document)
        for layer in document.layers:
            number = self.layers.setdefault(layer.name, len(self.layers) + 1)
            name = layer.name.decode("cp1252", "replace")
            colour = self.numbered(layer.colour)
            self.new.layers.setdefault(number, drawing.Layer(number, colour, name, layer.state != HIDDEN))
        if any(layer.state == BACKGROUND for layer in document.layers):
            self.new.note("colour-changed: AutoSketch draws the background layers in grey")
        self.sheet()
        symbols = document.symbols or []
        self.symbols = {}
        for symbol in symbols:
            self.symbols.setdefault(symbol.name, next(self.numbers))
        done = set()
        for symbol in symbols:
            if symbol.name not in done:
                done.add(symbol.name)
                name = symbol.name.decode("cp1252", "replace")
                self.inside = True
                inside = self.objects(symbol.items)
                self.inside = False
                number = self.symbols[symbol.name]
                self.new.symbols.append(drawing.Object(number, "symbol", name=name, children=inside, source=symbol))
        for group in document.groups:
            if group.name == MAIN:
                self.new.objects += self.objects(group.items, SHEET if self.new.views else None)
        self.new.problem = self.problem
        view = SHEET if self.new.views else None
        for name, box in document.scenes:
            looking.add(self.new, name.decode("cp1252", "replace"), box, view=view)
        return self.new

    def checked(self):
        """The settings, which a damaged file may not have."""
        try:
            return {number: value for number, (_, value) in self.document.settings().items()}
        except FormatError as error:
            if not self.tolerant:
                raise
            self.problem = self.problem or str(error)
            return {}

    def setting(self, number):
        value, usual = self.settings.get(number), USUAL[number]
        good = isinstance(value, type(usual)) and (isinstance(value, int) or 0 < value < raw.FURTHEST)
        return value if good else usual

    def sheet(self):
        """The paper, and where the drawing is on it."""
        size, page = self.settings.get(raw.PAPER), self.settings.get(raw.PAGE)
        if not (isinstance(size, tuple) and isinstance(page, tuple) and len(page) == 6):
            return
        if not (all(1 / LARGEST < length < LARGEST for length in size) and all(abs(at) < raw.FURTHEST for at in page)):
            return
        # The file also has the scale as it was typed, but some old drawings have another one there.
        scale = float(f"{(page[3] - page[0]) / size[0]:.9g}")
        if not 1 / LARGEST < scale < LARGEST:
            return
        self.new.sheets = [drawing.Sheet("", size, "in")]
        origin = -page[0] * self.size, -page[1] * self.size
        self.new.views[SHEET] = drawing.View(scale=scale, ratio=scale, origin=origin)

    @property
    def millimetre(self):
        """How long one on the paper is, in the drawing's unit."""
        view = self.new.views.get(SHEET)
        return (view.scale if view else 1) / drawing.UNITS[self.new.unit]

    def objects(self, items, view=None):
        found = []
        for item in items:
            layer = None if self.inside else self.layer(item.layer)
            made = drawing.Object(next(self.numbers), KINDS.get(item.kind, ""), layer, view, source=item)
            for name, kind, value in item.fields:
                words = value.decode("cp1252", "replace")
                made.attributes[name.decode("cp1252", "replace")] = drawing.Attribute(words, VALUES.get(kind[0], ""))
            if item.link:
                made.attributes.setdefault(LINK, drawing.Attribute(item.link.decode("cp1252", "replace"), LINK))
            try:
                self.shape(item, made)
            except FormatError as error:
                if not self.tolerant:
                    raise
                self.problem = self.problem or str(error)
            found.append(made)
        return found

    def layer(self, name):
        if name not in self.layers:
            number = self.layers[name] = len(self.layers) + 1
            self.new.layers[number] = drawing.Layer(number, self.numbered(0), name.decode("cp1252", "replace"))
        return self.layers[name]

    def shape(self, item, made):
        data = raw.Bytes(item.geometry)
        if item.kind.startswith(raw.DIMENSION):
            made.word = "dimension"
            self.dimension(item, data, made)
        elif item.kind in KINDS:
            made.shapes = getattr(self, made.word)(item, data)
        elif item.kind == raw.GRID:
            made.word = "grid"
        else:
            made.word = item.kind
            self.new.note(
                "object-lost: Something from another program, or of a kind that oldcad doesn't know, was left out"
            )

    def numbered(self, number):
        """A colour that only has its number."""
        if number == raw.BY_LAYER:
            return BY_LAYER
        if number == raw.BY_SYMBOL:
            return BY_SYMBOL
        plain = len(tables.COLOURS)
        if 0 <= number < plain:
            return Colour(number, tables.COLOURS[number][1])
        if number - FIRST < len(self.document.palette) and number >= FIRST:
            return Colour(number, tuple(self.document.palette[number - FIRST][0][:3]))
        # A bigger number is the red, green and blue themselves.
        return Colour(rgb=tuple(number.to_bytes(4, "little", signed=True)[:3]))

    def pen(self, item):
        known = {layer.name: layer for layer in self.document.layers}
        layer = known.get(item.layer) if not self.inside else None
        layer = layer or raw.Layer(b"")
        width, style = item.width, item.style.decode("cp1252", "replace")
        width = layer.width if width == raw.BY_LAYER else width
        if style.lower().replace("-", " ") == "by layer":
            style = tables.STYLES[layer.style][0] if layer.style in range(len(tables.STYLES)) else ""
        elif style.lower().replace("-", " ") == "by symbol":
            style = ""
        weight = tables.WEIGHTS[width] if width in range(len(tables.WEIGHTS)) else 1
        colour = Colour(item.colour, tuple(item.rgb[:3])) if item.colour >= 0 else self.numbered(item.colour)
        dots, dashes = tables.dashes_of(style)
        size = item.style_scale * self.size if 0 < item.style_scale < raw.FURTHEST else self.size
        name = "" if not style or dots or dashes or style == tables.STYLES[0][0] else style
        return Pen(weight, dots, dashes=tuple(length * size for length in dashes), colour=colour, name=name)

    def points(self, data, count):
        return [(x * self.size, y * self.size) for x, y in data.points(count)]

    def line(self, item, data):
        return [Line(self.points(data, 2), self.pen(item))]

    def circle(self, item, data):
        (centre,) = self.points(data, 1)
        radius = data.floats(1)[0] * self.size
        return self.filled(item, Arc(centre, radius, 0, math.tau, self.pen(item)))

    def arc(self, item, data):
        (centre,) = self.points(data, 1)
        radius, start, end = data.floats(3)
        end = start + ((end - start) % math.tau or math.tau)
        return self.filled(item, Arc(centre, radius * self.size, start, end, self.pen(item)), True)

    def filled(self, item, edge, is_open=False):
        """A line or curve, with what's in it if it's filled."""
        if not item.fill:
            return [edge]
        pen = edge.pen
        boundary = edge.points if isinstance(edge, Line) else edge
        if item.fill == raw.SOLID:
            number = self.names.get(tables.plain(item.fill_name))
            fill = Fill(Colour(number, tuple(item.fill_rgb[:3])))
            return [Area([boundary], fill, pen, open=is_open)]
        name = item.fill_name.decode("cp1252", "replace")
        spacing = self.setting(raw.SPACING) * item.pattern[0]
        if name not in tables.HATCHES or not spacing > 0:
            # The program keeps the others in a library of its own.
            fill = Fill(pen.colour, name, rules=ruling.ruled([(math.pi / 4 + item.pattern[1], tables.DOT * 12)]))
            return [Area([boundary], fill, pen, open=is_open)]
        points = curves.flatten(edge, self.millimetre / 10)
        corner = min(x for x, _ in points) / self.size, min(y for _, y in points) / self.size
        rules = tables.hatching(name, spacing, item.pattern[1], corner, self.millimetre / self.size)
        return [Area([boundary], Fill(pen.colour, rules=rules), pen, open=is_open)]

    def poly(self, item, data):
        data.floats(4)
        _, flags, _ = data.unpack("3I")
        count = data.count(24)
        data.take(16)
        points = self.points(data, count)
        pen, closed = self.pen(item), bool(flags & CLOSED)
        if count < 2:
            return []
        if flags & WIDE:
            ends = [data.floats(4) for _ in points]
            if any(values[0] or values[1] or values[2] for values in ends):
                return self.wide(item, points, ends, pen, closed)
        if flags & SPLINE:
            return self.filled(item, _spline(points, pen, closed), not closed)
        if flags & FITTED and count > 2:
            return self.filled(item, _fitted(points, pen, closed), not closed)
        return self.filled(item, Line(points, pen, closed), not closed)

    def wide(self, item, points, ends, pen, closed):
        """A line that can have arcs in it, and parts of any width."""
        size = self.size
        widths = {width * size for values in ends[: None if closed else -1] for width in values[:2]}
        parts, areas = [], []
        for place in range(len(points) if closed else len(points) - 1):
            a, b = points[place], points[(place + 1) % len(points)]
            start, end, bulge, _ = ends[place]
            part = _bulged(a, b, bulge, pen)
            parts.append(part)
            if len(widths) > 1 and (start or end):
                edge = _tapered(curves.flatten(part, self.millimetre / 20), start * size, end * size)
                areas += [Area([edge], Fill(pen.colour), Pen(colour=pen.colour))] if edge else []
        if len(widths) > 1:
            return [*(part for part, values in zip(parts, ends, strict=False) if not (values[0] or values[1])), *areas]
        pen = Pen(pen.weight, pen.dots, max(widths), pen.dashes, colour=pen.colour, name=pen.name)
        if all(isinstance(part, Line) for part in parts):
            return self.filled(item, Line(points, pen, closed), not closed)
        return self.filled(item, Outline(parts, pen, closed), not closed)

    def text(self, item, data):
        (point,) = self.points(data, 1)
        letter, height, angle, _, _ = data.floats(5)
        font = data.text().decode("cp1252", "replace")
        text = "\n".join(data.text().decode("cp1252", "replace").splitlines())
        align = data.number()
        if not text.strip() or not (letter > 0 and height > 0):
            return []
        align = align if align < 9 else 0
        letter, height = letter * self.size, height * self.size
        # It's put somewhere by the bottom of its last line, its middle or the top of its first.
        lines = text.split("\n")
        tall = (len(lines) - 1) * tables.LINE_SPACING * height + height
        up = tall * (1 - align // 3 / 2) - height
        where = point[0] - up * math.sin(angle), point[1] + up * math.cos(angle)
        length = max(tables.width(line, letter, font) for line in lines)
        side = tables.ALIGNS[align % 3]
        spacing = tables.LINE_SPACING
        pen = self.pen(item)
        return [
            Text(where, text, font, height, letter, angle, align=side, line_spacing=spacing, pen=pen, length=length)
        ]

    def marker(self, item, data):
        (point,) = self.points(data, 1)
        across, up, _, angle = data.floats(4)
        data.floats(3)
        number = data.number()
        if number > tables.LAST_MARKER:
            self.new.note("marker-lost: There's a kind of marker that oldcad doesn't know")
            return []
        return tables.marker(number, point, (across * self.size, up * self.size), angle, self.pen(item))

    def symbol(self, item, data):
        (point,) = self.points(data, 1)
        across, up, _, angle = data.floats(4)
        data.floats(3)
        name = data.text()
        cos, sin = math.cos(angle), math.sin(angle)
        place = Place((*point, 0), (cos * across, sin * across, 0), (-sin * up, cos * up, 0))
        colour = self.pen(item).colour
        return [Reference(name.decode("cp1252", "replace"), place, self.symbols.get(name), colour)]

    def dimension(self, item, data, made):
        size, pen = self.size, self.pen(item)
        letter, height, _, _, _ = data.floats(5)
        font = data.text().decode("cp1252", "replace")
        unit, digits = data.unpack("2i")
        data.floats(3)
        gap, beyond, leader, arrow = (length * size for length in data.floats(4))
        flags = data.number()
        text = data.text().decode("cp1252", "replace")
        values = data.floats((len(data.whole) - data.place) // 8)
        kind = item.codes[1]
        count = {dimensions.ANGULAR: 6, dimensions.ORDINATE: 4}.get(kind, 3 if item.kind == raw.ROUND else 4)
        rest = values[3 * count :]
        least = 0 if kind in (dimensions.ANGULAR, dimensions.ORDINATE) else 1
        if kind not in dimensions.KINDS or len(values) < 3 * count + least:
            raise FormatError("There's a dimension that oldcad doesn't know")
        points = [(x * size, y * size) for x, y in zip(values[: 3 * count : 3], values[1::3], strict=False)]
        if digits < 0:
            digits = self.setting(raw.ANGLE_DIGITS if kind == dimensions.ANGULAR else raw.DIGITS)
        if unit < 0:
            unit = 0 if kind == dimensions.ANGULAR else self.shown
        style = dimensions.Settings(
            letter * size, height * size, font, unit, digits, gap, beyond, leader, arrow, flags, text, size
        )
        rest = [rest[0] * size if item.kind == raw.ROUND else rest[0]] if rest else []
        radius = rest[0] if item.kind == raw.ROUND else 0
        words = "" if text == "<>" else text
        made.drawn = dimensions.drawn(kind, points, rest, style, pen)
        roles = dimensions.ROLES[kind]
        if "way" in roles:
            length = math.dist(*points[:2]) or 1
            points.append((points[0][0] + length * math.cos(rest[0]), points[0][1] + length * math.sin(rest[0])))
        made.shapes = [Dimension(dimensions.KINDS[kind], named(roles, points), radius, words, pen, style)]
        made.worked_out = True


def curve_points(shape):
    """The bits of a poly that's this curve, and its points, or nothing if there isn't one."""
    if (
        isinstance(shape, BSpline)
        and len(shape.places) > 3
        and shape.degree == 3
        and not (shape.knots or shape.weights)
    ):
        found = [(SPLINE, shape.places[1:-1]), (SPLINE | CLOSED, shape.places[:-3])]
        made = _spline
    elif isinstance(shape, Bezier) and shape.degree == 3 and len(shape.places) > 6 and len(shape.places) % 3 == 1:
        found = [(FITTED, shape.places[::3]), (FITTED | CLOSED, shape.places[:-1:3])]
        made = _fitted
    else:
        return None
    size = max(max(values) - min(values) for values in zip(*(point[:2] for point in shape.places), strict=True))
    for bits, points in found:
        if len(points) > 1:
            again = made(points, shape.pen, bool(bits & CLOSED)).points
            if len(again) == len(shape.places) and all(map(_near, again, shape.places, [size] * len(again))):
                return bits, points
    return None


def _near(a, b, size):
    return math.dist(a[:2], b[:2]) <= size * 1e-6


def _spline(points, pen, closed):
    """A curve that's pulled towards its points, and only reaches the ones at its ends."""
    if closed:
        return BSpline([*points, *(points * 3)[:3]], pen)
    ends = (points[0], points[1]), (points[-1], points[-2])
    before, after = (tuple(2 * p - q for p, q in zip(*pair, strict=True)) for pair in ends)
    return BSpline([before, *points, after], pen)


def _fitted(points, pen, closed):
    """A curve through its points, that goes the same way at each one as from the one before to the one after."""
    count = len(points)
    ways = []
    for place in range(count):
        a, b = points[place - 1], points[(place + 1) % count]
        length = math.dist(a, b) if closed or 0 < place < count - 1 else 0
        ways.append(((b[0] - a[0]) / length, (b[1] - a[1]) / length) if length else None)
    found = [points[0]]
    for place in range(count if closed else count - 1):
        a, b = points[place], points[(place + 1) % count]
        third = math.dist(a, b) / 3
        near = _pulled(a, ways[place], third)
        far = _pulled(b, ways[(place + 1) % count], -third)
        # An end of the curve sets off towards where the next point is pulled from.
        found += [near or _towards(a, far or b, third), far or _towards(b, near or a, third), b]
    return Bezier(found, pen)


def _pulled(point, way, distance):
    return way and (point[0] + way[0] * distance, point[1] + way[1] * distance)


def _towards(a, b, distance):
    length = math.dist(a, b)
    return tuple(p + (q - p) * distance / length for p, q in zip(a, b, strict=True)) if length else a


def _bulged(a, b, bulge, pen):
    """A line, or an arc whose bulge is the tangent of a quarter of its angle."""
    length = math.dist(a, b)
    if abs(bulge) < 1e-9 or not length:
        return Line([a, b], pen)
    turn = 4 * math.atan(bulge)
    away = length * (1 - bulge * bulge) / (4 * bulge)  # from the middle of the line to the centre
    centre = (
        (a[0] + b[0]) / 2 - (b[1] - a[1]) / length * away,
        (a[1] + b[1]) / 2 + (b[0] - a[0]) / length * away,
    )
    start = math.atan2(a[1] - centre[1], a[0] - centre[0])
    return Arc(centre, math.dist(centre, a), start, start + turn, pen)


def _tapered(points, start, end):
    """The edge of a line that gets wider or narrower as it goes."""
    lengths = [0, *itertools.accumulate(math.dist(a, b) for a, b in itertools.pairwise(points))]
    if not lengths[-1]:
        return []
    left, right = [], []
    for place, (point, length) in enumerate(zip(points, lengths, strict=True)):
        a, b = points[max(place - 1, 0)], points[min(place + 1, len(points) - 1)]
        size = math.dist(a, b) or 1
        half = (start + (end - start) * length / lengths[-1]) / 2
        across = -(b[1] - a[1]) / size * half, (b[0] - a[0]) / size * half
        left.append((point[0] + across[0], point[1] + across[1]))
        right.append((point[0] - across[0], point[1] - across[1]))
    return [*left, *reversed(right)]
