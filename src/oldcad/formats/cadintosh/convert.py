"""Turns what's in a CADintosh file into a general drawing."""

import itertools
import math
import struct
from collections import Counter
from dataclasses import replace

from oldcad.formats.cadintosh import document as raw
from oldcad.formats.cadintosh import labels, tables
from oldcad.model import drawing
from oldcad.model.shapes import (  # fmt: skip
    Arc,
    Area,
    Bezier,
    BSpline,
    Colour,
    Dimension,
    Ellipse,
    Hatch,
    Line,
    Marker,
    Pen,
    Place,
    Reference,
    Text,
)
from oldcad.shared import looking, parts

PROGRAM = "CADintosh"
POLYLINE, CURVED, SPLINE, MARKERS, ELLIPSE, ROUNDED = 0, 1, 2, 3, 11, 12  # the kinds of curve
START_SHIFT, END_SHIFT = 3, 6  # bits, of what's on the ends of a line
ENDLESS = 0x03  # a bit for each end
ENDLESS_NAME, SCALE_NAME, CODE_NAME = "endless", "scale", "code"  # attributes
ALIGNS = "left", "centre", "right"
CENTRE_POINT, USUAL_POINT = 4, 6  # which of the nine points around a text is its place
SCALE_CODE = "^07"  # a text that shows the drawing's scale
STYLE = struct.Struct(">I5H")  # of a text in a box: its start, line height, ascent, font, face and size
QUARTER = 0.25  # millimetres, that those are in
SETTINGS = {"under": 0x7C6, "over": 0x7CE, "gap": 0x7D6, "arrow": 0x7BE}  # places of the sizes for dimensions
HALF_ANGLE = 0x92E
MOST_SIZE = 1000  # millimetres, for any of those


def convert(document, tolerant=False):
    return _Converter(document).run()


def pairs(values):
    return list(zip(values[::2], values[1::2], strict=True))


def spline(points):
    """The points of the Bézier curves for a curve through some others. How it bends goes by how far apart they are."""
    steps = [math.dist(a, b) or 1e-9 for a, b in itertools.pairwise(points)]
    last = len(points) - 1
    slopes = [[(b - a) / step for a, b in zip(*ends, strict=True)]
              for ends, step in zip(itertools.pairwise(points), steps, strict=True)]  # fmt: skip
    # The bend is even at each point, and there's none at the ends.
    factors, bends = [0.0] * (last + 1), [(0.0, 0.0)] * (last + 1)
    for place in range(1, last):
        before, after = steps[place - 1], steps[place]
        share = 2 * (before + after) - before * factors[place - 1]
        factors[place] = after / share
        bends[place] = tuple(
            (6 * (b - a) - before * old) / share
            for a, b, old in zip(slopes[place - 1], slopes[place], bends[place - 1], strict=True)
        )
    for place in range(last - 1, 0, -1):
        bends[place] = tuple(
            bend - factors[place] * later for bend, later in zip(bends[place], bends[place + 1], strict=True)
        )
    found = [tuple(points[0])]
    for place, step in enumerate(steps):
        a, b, slope = points[place], points[place + 1], slopes[place]
        one, other = bends[place], bends[place + 1]
        found.append(tuple(p + step * (s - step * (2 * m + n) / 6) / 3
                           for p, s, m, n in zip(a, slope, one, other, strict=True)))  # fmt: skip
        found.append(tuple(p - step * (s + step * (m + 2 * n) / 6) / 3
                           for p, s, m, n in zip(b, slope, one, other, strict=True)))  # fmt: skip
        found.append(tuple(b))
    return found


def even_knots(count, degree=2):
    """The knots of a curve that starts and ends at its first and last points."""
    inside = count - degree
    return (0.0,) * (degree + 1) + tuple(float(knot) for knot in range(1, inside)) + (float(inside),) * (degree + 1)


def sound_scale(value):
    return math.isfinite(value) and 1e-6 <= value <= 1e6


class _Converter:
    def __init__(self, document):
        self.document = document
        self.numbers = itertools.count(1)
        records = [*document.records, *(record for symbol in document.symbols or [] for record in symbol.records)]
        scaled = [record for record in records if record.kind not in (raw.SYMBOL, raw.TEXT, raw.DIMENSION)]
        scales = Counter(
            record.get("scale")
            for record in scaled or [record for record in records if record.kind == raw.DIMENSION]
            if sound_scale(record.get("scale")) and record.get("group") <= raw.LOWEST_SYMBOL
        )
        self.main = scales.most_common(1)[0][0] if scales else 1.0
        self.main = 1.0 if document.symbols is not None else self.main
        self.ratio = self.real = round(1 / self.main, 9)  # from what's stored to real sizes

    def run(self):
        document = self.document
        self.new = drawing.Drawing(PROGRAM, [], "mm", source=document)
        self.new.problem = document.problem
        if document.symbols is not None:
            self.ratio = 1.0
            for symbol in document.symbols:
                name = raw.string_at(symbol.entry, 0) or symbol.record.text
                self.new.symbols.append(self.symbol(name, symbol.records, symbol.record))
            self.show_symbols()
        else:
            self.drawing()
        self.layers()
        if document.symbols is None:
            self.look_at()
        return self.new

    def look_at(self):
        """The views that were saved, and what the window showed."""
        document = self.document
        for row in document.views:
            looking.add(
                self.new, raw.string_at(row, 0).decode("mac_roman"), struct.unpack_from(">4d", row, raw.VIEW_BOX)
            )
        if len(document.settings) >= tables.VIEW + 24:
            left, bottom, dot = struct.unpack_from(">3d", document.settings, tables.VIEW)
            top, start, low, end = struct.unpack_from(">4h", document.settings, tables.PLACE)
            wide, high = end - start - tables.BARS[0], low - top - tables.BARS[1]
            if dot > 0:
                looking.add(self.new, "", (left, bottom, left + wide * dot, bottom + high * dot), last=True)

    def drawing(self):
        records = self.document.records
        symbols = {record.get("symbol"): record for record in records if record.kind == raw.SYMBOL}
        inside, loose = {number: [] for number in symbols}, []
        for record in records:
            if record.kind != raw.SYMBOL:
                inside.get(record.get("group"), loose).append(record)
        self.targets = {number: next(self.numbers) for number in symbols}
        self.names = {number: record.text.decode("mac_roman") for number, record in symbols.items()}
        for number, record in symbols.items():
            self.new.symbols.append(self.symbol(record.text, inside[number], record, self.targets[number]))
        self.ratio = self.real
        self.new.objects = [self.object(record) for record in loose]
        groups = {}
        for item in self.new.objects:
            if number := item.source.get("group"):
                groups.setdefault(number, []).append(item.id)
        self.new.groups = [drawing.Group(str(number), members) for number, members in sorted(groups.items())]

    def symbol(self, name, records, record, number=None):
        """A symbol, whose own things have real sizes in the file."""
        self.ratio = 1.0
        number = number or next(self.numbers)
        children = [self.object(child) for child in records]
        return drawing.Object(number, "symbol", name=name.decode("mac_roman"), children=children, source=record)

    def show_symbols(self):
        """A copy of each symbol of a library in a row, as there's nothing else in one to see."""
        across = 0.0
        for symbol, record in zip(self.new.symbols, self.document.symbols, strict=True):
            left, bottom, right, top = record.record.get("box")
            left, right, bottom = min(left, right), max(left, right), min(bottom, top)
            place = Place.at((across - left, -bottom))
            shape = Reference(symbol.name, place, symbol.id)
            self.new.objects.append(drawing.Object(next(self.numbers), "symbol copy", shapes=[shape]))
            across += (right - left) * 1.2 or 10.0

    def layers(self):
        document, scale = self.document, self.real
        used = {item.layer for item in self.new.everything() if item.layer is not None}
        shown, names = None, {}
        if document.symbols is None:
            shown = document.shown
            names = {number: name.decode("mac_roman") for number, name in enumerate(document.names)}
            used |= {number for number, name in names.items() if name != usual_name(number)}
            used |= set(range(raw.LAYERS)) - shown
        for number in sorted(used or {1}):
            visible = shown is None or number in shown or number >= raw.LAYERS
            layer = drawing.Layer(number, Colour(rgb=(0, 0, 0)), names.get(number, ""), visible, visible, scale)
            self.new.layers[number] = layer
        for view in document.views:
            name = raw.string_at(view[: raw.VIEW_SHOWN], 0).decode("mac_roman")
            mask = view[raw.VIEW_SHOWN : raw.VIEW_SHOWN + raw.LAYERS // 8]
            self.new.layer_lists[name] = [
                number for number in self.new.layers if number < raw.LAYERS and mask[number // 8] << number % 8 & 0x80
            ]

    # Records.

    def object(self, record):
        item = drawing.Object(next(self.numbers), record.kind, record.get("layer"), source=record)
        {
            raw.LINE: self.line,
            raw.ARC: self.arc,
            raw.TEXT: self.text,
            raw.DIMENSION: self.dimension,
            raw.COPY: self.copy,
            raw.CURVE: self.curve,
            raw.HATCH: self.hatch,
        }[record.kind](record, item)
        scale = record.get("scale")
        if self.ratio == self.real and record.kind != raw.COPY and sound_scale(scale) and scale != self.main:
            item.attributes[SCALE_NAME] = drawing.Attribute(round(1 / scale, 9), "ratio")
        return item

    def point(self, values):
        return values[0] * self.ratio, values[1] * self.ratio

    def colour(self, record):
        return Colour(rgb=tuple(value >> 8 for value in record.get("colour")))

    def pen(self, record):
        dots = tables.DASHES.get(record.get("style"), ()) if "style" in raw.FIELDS[record.kind] else ()
        return Pen(width=record.get("width") / 100, dots=dots, on_paper=True, colour=self.colour(record))

    @staticmethod
    def seen(record):
        """Whether its line style is one that shows."""
        return record.get("style") in tables.DASHES

    def setting(self, place, usual):
        """One of the lengths in the settings, in real millimetres, or the usual one if it can't be right."""
        settings = self.document.settings
        value = struct.unpack_from(">d", settings, place)[0] if settings else usual
        return value if math.isfinite(value) and 0 <= value <= MOST_SIZE else usual

    def line(self, record, item):
        first, second = (self.point(values) for values in pairs(record.get("points")))
        flags = record.get("ends")
        ends = [flags >> shift & 7 for shift in (START_SHIFT, END_SHIFT)]
        sizes = [
            (end, self.setting(tables.END_SIZES[end], tables.USUAL_SIZE) * self.ratio if end in tables.END_SIZES else 0)
            for end in ends
        ]
        names = tuple("arrow" if end == tables.ARROW else "" for end in ends)
        lengths = tuple(size if name else 0 for name, (_, size) in zip(names, sizes, strict=True))
        plain = Line([first, second], self.pen(record))
        # Only arrows are something that other programs have too.
        others = labels.ends(plain, [(0, 0) if name else end for name, end in zip(names, sizes, strict=True)])
        broken = record.get("style") == tables.BREAK
        pen = replace(plain.pen, name=tables.BREAK_NAME) if broken else plain.pen
        item.shapes = [replace(plain, pen=pen, ends=names, end_sizes=lengths), *others]
        if flags & ENDLESS:
            item.attributes[ENDLESS_NAME] = drawing.Attribute(("", "start", "end", "both")[flags & ENDLESS])
        if any(names) or broken:
            line = labels.zigzag(plain, tables.DOT * self.ratio) if broken else plain
            item.drawn, item.worked_out = [line, *labels.ends(plain, sizes)], True
        if not self.seen(record):
            item.drawn, item.worked_out = [], True

    def arc(self, record, item):
        start, end = map(math.radians, record.get("angles"))
        whole = abs(end - start) >= math.tau - 1e-9
        start, end = (0, math.tau) if whole else (start % math.tau, end % math.tau)
        end = end if end > start else end + math.tau
        centre, radius = self.point(record.get("centre")), abs(record.get("radius")) * self.ratio
        item.shapes = [Arc(centre, radius, start, end, self.pen(record))]
        if not self.seen(record):
            item.drawn, item.worked_out = [], True

    def text(self, record, item):
        letters, pen = record.text.decode("mac_roman").replace("\r", "\n"), Pen(colour=self.colour(record))
        box = [self.point(values) for values in pairs(record.get("box"))]
        if any(not abs(value) <= raw.FURTHEST for point in box for value in point):
            box = [self.point(record.get("position"))] * 4
        if not letters.strip():
            return
        if record.boxed:
            item.shapes = [self.boxed(record, letters, box, pen)]
            return
        font, height = tables.font_name(record.get("font")), abs(record.get("height")) * self.ratio
        angle, slant = (math.radians(record.get(name)) for name in ("angle", "slant"))
        slant = slant if abs(slant) < math.pi / 3 else 0
        shape = labels.text_in(box, letters, font, height, pen, angle, slant=slant)
        point = record.get("point")
        shape.align = ALIGNS[point % 3] if point < 9 else "left"
        shape.position = labels.along(shape.position, (math.cos(angle), math.sin(angle)),
                                      shape.length * ALIGNS.index(shape.align) / 2)  # fmt: skip
        item.shapes = [shape]
        flags, arrow = record.get("flags"), self.point(record.get("arrow"))
        thin = Pen(width=record.get("width") / 100, on_paper=True, colour=self.colour(record))
        if all(abs(value) <= raw.FURTHEST for value in arrow) and box[0] != box[1]:
            item.shapes += labels.around(box, flags, arrow, thin, self.ratio)
        if letters == SCALE_CODE and self.document.settings and self.document.scale:
            item.attributes[CODE_NAME] = drawing.Attribute(letters)
            shape.text = self.document.scale
            shape.length = height * tables.width(shape.text, font)

    def boxed(self, record, letters, box, pen):
        """A text with several lines, from the top of its box. Its first style is taken to be that of all of it."""
        style = record.data[raw.SIZES[raw.TEXT] + 4 + len(record.text) + 8 + 2 :]
        spacing, ascent, font, size = 18, 14, 0, 14
        if len(style) >= STYLE.size:
            _, spacing, ascent, font, _, size = STYLE.unpack_from(style)
        unit = QUARTER * self.ratio
        font, size = tables.font_name(font), (size or 12) * unit
        up = labels.way(box[0], box[3], (0.0, 1.0))
        place = labels.along(box[3], up, -ascent * unit)
        capital = size * tables.capital(font)
        level = labels.way(box[0], box[1])
        return Text(
            place, letters, font, capital, size * tables.letter(font), math.atan2(level[1], level[0]), pen=pen,
            line_spacing=(spacing or 18) * unit / capital,
            length=max(tables.width(line, font) for line in letters.splitlines()) * size,
        )  # fmt: skip

    def dimension(self, record, item):
        kind, pen = record.get("kind"), Pen(width=record.get("width") / 100, on_paper=True, colour=self.colour(record))
        first, second, third = (self.point(record.get(name)) for name in ("first", "second", "third"))
        box = tuple(self.point(values) for values in pairs(record.get("box")))
        if kind not in labels.KINDS or any(not abs(value) <= raw.FURTHEST for point in box for value in point):
            item.drawn, item.worked_out = [], True
            return
        usual = labels.Style(kind, box, 0)
        sizes = {name: self.setting(place, getattr(usual, name)) * self.ratio for name, place in SETTINGS.items()}
        half = self.setting(HALF_ANGLE, math.degrees(tables.ARROW_HALF))
        half = math.radians(half) if half < 60 else tables.ARROW_HALF
        height = record.get("height")
        height = height * self.ratio if 0 < height < MOST_SIZE else math.dist(box[0], box[3])
        style = labels.Style(kind, box, height, record.get("places"), half=half, **sizes)
        points = {
            labels.DIAMETER: [first, second, box[0]],
            labels.RADIUS: [first, second, box[0]],
            labels.ANGLE: [first, second, third, box[0]],
            labels.REFERENCE: [first, second, third, labels.level_with(third, first, box)],
        }.get(kind, [first, second, labels.along(box[0], labels.way(box[3], box[0]), style.under)])
        radius = abs(record.get("radius")) * self.ratio if kind not in labels.LINEAR else 0
        if kind == labels.ANGLE:
            style, radius = replace(style, side=radius), math.dist(first, third)
        text = record.text.decode("mac_roman")
        shape = Dimension(labels.KINDS[kind], points, radius, text, pen, style, roles=labels.ROLES[kind])
        item.shapes, item.drawn, item.worked_out = [shape], labels.dimension(shape), True

    def copy(self, record, item):
        scale, number = record.get("scale"), record.get("symbol")
        scale = (scale if sound_scale(scale) else 1.0) * self.ratio
        place = Place.at(
            self.point(record.get("position")),
            (record.get("across") * scale, record.get("up") * scale),
            math.radians(record.get("angle")),
        )
        item.word = "symbol copy"
        item.shapes = [Reference(self.names.get(number, ""), place, self.targets.get(number))]

    def curve(self, record, item):
        kind, pen = record.get("kind"), self.pen(record)
        points = [self.point(point) for point in record.points]
        sizes = record.get("sizes")
        if len(points) < 2:
            return
        if kind == POLYLINE:
            closed = len(points) > 3 and points[0] == points[-1]
            item.word = "polyline"
            item.shapes = [Line(points[:-1] if closed else points, pen, closed)]
        elif kind == CURVED and len(points) > 2:
            item.shapes = [BSpline(points, pen, 2, even_knots(len(points)))]
        elif kind == SPLINE and len(points) > 3:
            item.word = "spline"
            item.shapes = [Bezier(spline(points), pen)]
        elif kind in (CURVED, SPLINE):
            item.shapes = [Line(points, pen)]
        elif kind == MARKERS:
            item.word = "markers"
            item.shapes = [Marker("point", points)]
        elif kind in (ELLIPSE, ROUNDED) and len(points) == 4:
            self.boxed_curve(kind, points, sizes, pen, item)
        else:
            item.shapes = [Line(points, pen)]
            item.drawn, item.worked_out = [], True
        if not self.seen(record):
            item.drawn, item.worked_out = [], True

    def boxed_curve(self, kind, points, sizes, pen, item):
        """An ellipse or a rounded rectangle, from the corners around it."""
        low, right, _, left = points
        level, radii = labels.way(low, right), (math.dist(low, right) / 2, math.dist(low, left) / 2)
        angle, centre = math.atan2(level[1], level[0]), tuple((a + b) / 2 for a, b in zip(low, points[2], strict=True))
        if kind == ELLIPSE:
            item.word = "ellipse"
            start, end = (math.radians(value) for value in sizes[:2])
            whole = abs(end - start) >= math.tau - 1e-9
            start, end = (0, math.tau) if whole else (start % math.tau, end % math.tau)
            item.shapes = [Ellipse(centre, radii, angle, start, end if end > start else end + math.tau, pen)]
            return
        item.word = "rounded rectangle"
        radius = abs(sizes[0]) * self.ratio
        if angle or not radius:
            item.shapes = [Line(points, pen, True)]
        else:
            box = centre[0] - radii[0], centre[1] - radii[1], centre[0] + radii[0], centre[1] + radii[1]
            item.shapes = [parts.rounded(box, radius, radius, pen)]

    def hatch(self, record, item):
        kind, spacing = record.get("kind"), record.get("spacing")
        thin = Pen()
        edges = []
        for edge in record.contours:
            if isinstance(edge, list):
                points = [self.point(point) for point in edge]
                edges.append(points[:-1] if len(points) > 1 and points[0] == points[-1] else points)
            else:
                x, y, across, up = (value * self.ratio for value in edge)
                edges.append(Ellipse((x, y), (abs(across), abs(up)), 0, 0, math.tau, thin))
        if not edges:
            return
        if kind == tables.LINES:
            if spacing > 0:
                angle = math.radians(record.get("angle"))
                item.shapes = [Hatch(edges, spacing * self.ratio, angle, self.pen(record))]
            return
        if kind not in (tables.MATERIAL, tables.GREY, tables.PATTERN):
            return
        number = round(spacing) if 0 <= spacing <= 1000 else 0
        known = {tables.MATERIAL: tables.MATERIALS, tables.PATTERN: tables.PATTERNS}.get(kind, {})
        item.name = known.get(number, ("",))[0]
        item.shapes = [Area(edges, tables.fill(kind, number, self.colour(record)))]


def usual_name(number):
    return f"Layer_{number:04}"
