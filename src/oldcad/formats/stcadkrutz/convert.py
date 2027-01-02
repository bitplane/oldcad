"""Turns what's in an ST-CAD file into a general drawing."""

import functools
import itertools
import math
from dataclasses import replace

from oldcad.formats.stcadkrutz import document as raw
from oldcad.formats.stcadkrutz import figures, tables
from oldcad.model import drawing
from oldcad.model.shapes import (
    Arc,
    Area,
    Colour,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Lines,
    Marker,
    Pen,
    Place,
    Reference,
    Text,
    named,
)

PROGRAM = "ST-CAD"
WORDS = {
    raw.LINE: "line", raw.RULE: "hatch line", raw.CIRCLE: "circle", raw.ELLIPSE: "ellipse", raw.ARC: "arc",
    raw.TEXT: "text", raw.PART: "part of an ellipse", raw.POINT: "point", raw.WORDS: "dimension text",
    raw.LENGTH: "dimension", raw.RADIUS: "dimension", raw.ANGLE: "dimension", raw.ENDLESS: "construction line",
    raw.SOLID: "filled area",
}  # fmt: skip
GROUP, HATCHING, SYMBOL = "group", "hatching", "symbol"
SHEET = 1  # the number of the one view
STRAIGHT = "first", "second", "line", "line end"
ROUND, ACROSS = ("centre", "edge"), ("far", "edge")
CORNER = "corner", "first", "second", "line"
LARGEST = 1e30


def convert(document):
    """What's in a file. Everything has its real size, in the drawing's own unit."""
    return _Converter(document).run()


class _Converter:
    def __init__(self, document):
        self.document = document
        self.numbers = itertools.count(1)
        self.is_drawing = document.start.startswith(raw.DRAWING)
        scale, unit, origin = 1, 0, (0, 0)
        if self.is_drawing:
            scale, unit = document.values[11:13]
            origin = document.values[4:6]
        self.scale = scale if math.isfinite(scale) and 1e-9 < scale < 1e9 else 1
        self.unit = unit if unit in tables.UNITS else 0
        name = tables.UNITS[self.unit]
        self.size = tables.MILLIMETRES[name]  # millimetres in one of the drawing's units
        # Places are from the corner of the sheet in the file, and from here in the program.
        self.origin = tuple(place if math.isfinite(place) and abs(place) < LARGEST else 0 for place in origin)
        self.widths = document.widths if self.is_drawing else ()
        self.new = drawing.Drawing(PROGRAM, [], name, (255, 255, 255), palette=tables.PENS, source=document)
        self.new.problem = document.problem
        self.layers = {}  # the pen and the type of line of each

    def run(self):
        if not self.is_drawing:
            self.library()
            return self.new
        document, values = self.document, self.document.values
        size = tuple(tables.near(side) if math.isfinite(side) and 0 < side < 1e9 else 0 for side in values[7:9])
        if all(size):
            self.new.sheets = [drawing.Sheet("", size, "mm")]
        ratio = float(f"{1 / self.scale:.7g}")
        origin = tuple(tables.near(place, self.size) for place in self.origin)
        self.new.views[SHEET] = drawing.View(scale=ratio, ratio=ratio, origin=origin)
        self.read_layers()
        self.read_settings(document.looks, values[14:18])
        self.new.objects = self.objects(document.records, SHEET)
        return self.new

    def read_layers(self):
        off = {record.layer for record in self.document.records if record.state & raw.OFF}
        for number, data in enumerate(self.document.layers):
            name, pen, style, seen = data, tables.BLACK, tables.SOLID, number not in off
            if self.document.version >= raw.LATEST:
                name, pen, style, flags, _ = raw.LAYER.unpack(data)
                seen = bool(flags & 1)
            elif not name and number and all(record.layer != number for record in self.document.records):
                continue
            self.layers[number] = pen, style
            name = tables.decode(name.split(b"\0")[0])
            self.new.layers[number] = drawing.Layer(number, _colour(pen), name, seen, seen)

    def read_settings(self, settings, ways):
        high, way, self.point_shape, size, font, *_ = settings
        high = high if math.isfinite(high) and 0 < high < 1000 else 3.5
        size = size if math.isfinite(size) else 0
        # A size that's less than nothing is a part of the window, which shows about the whole sheet.
        sheet = self.new.sheets[0].size[0] if self.new.sheets else 297
        self.point_size = (size if size >= 0 else min(-size, 100) / 100 * sheet) / self.scale
        self.look = figures.Look(1 / self.scale, high, way == 2, font, self.unit, ways[0] == 1, ways[2])

    def library(self):
        """The symbols of a library, which are in a row, or what's on the clipboard."""
        self.look, self.point_shape, self.point_size = figures.Look(), 3, 2
        self.new.layers[0] = drawing.Layer(0, tables.PENS[tables.BLACK])
        x, gap = 0, 10
        for symbol in self.document.symbols:
            for record in symbol.records:
                if record.layer not in self.new.layers:
                    self.new.layers[record.layer] = drawing.Layer(record.layer, tables.PENS[tables.BLACK])
            if not self.document.start.startswith(raw.LIBRARY):
                self.new.objects = self.objects(symbol.records, None)
                continue
            name = tables.decode(symbol.name)
            made = drawing.Object(next(self.numbers), SYMBOL, name=name, source=symbol)
            made.children = self.objects(symbol.records, None)
            self.new.symbols.append(made)
            box = [number for number in symbol.box if math.isfinite(number) and abs(number) < 1e9]
            if len(box) < 4:
                continue
            place = Place.at((x - min(box[::2]), -min(box[1::2])), (1, 1))
            x += max(box[::2]) - min(box[::2]) + gap
            self.new.objects.append(
                drawing.Object(next(self.numbers), SYMBOL, 0, shapes=[Reference(name, place, made.id)])
            )

    def objects(self, records, view):
        """The objects for some records. What's in a group is inside that, where the first of it is."""
        found, groups = [], {}
        for place, record in enumerate(records):
            if record.kind == raw.WORDS and place and _has_words(records[place - 1], record):
                continue  # as it's with its dimension
            after = records[place + 1] if place + 1 < len(records) else None
            words = after if after and _has_words(record, after) else None
            made = self.object(record, words, view)
            if not made:
                continue
            if not record.group:
                found.append(made)
                continue
            if record.group not in groups:
                groups[record.group] = drawing.Object(next(self.numbers), GROUP, made.layer, view)
                found.append(groups[record.group])
            groups[record.group].children.append(made)
        return [self.tidy(item) for item in found]

    def tidy(self, group):
        """A group of one thing as that, and the lines of a hatching as one thing."""
        if group.word != GROUP:
            return group
        if len(group.children) == 1:
            return group.children[0]
        looks = [
            (item.word, item.layer, getattr(item.shapes[0], "pen", None)) for item in group.children if item.shapes
        ]
        word, layer, pen = looks[0]
        if word != WORDS[raw.RULE] or any(look != looks[0] for look in looks):
            return group
        lines = Lines([item.shapes[0].places for item in group.children], pen)
        source = tuple(itertools.chain(*(item.source for item in group.children)))
        return replace(group, word=HATCHING, layer=layer, shapes=[lines], children=[], source=source)

    def object(self, record, words, view):
        made = drawing.Object(next(self.numbers), WORDS.get(record.kind, ""), record.layer, view)
        made.source = (record, words) if words else (record,)
        if record.kind in (raw.TEXT, raw.WORDS):
            text = self.text(record)
            made.shapes = [text] if text else []
            return made if text else None
        if record.kind not in WORDS:
            self.new.note("object-lost: There's something of a kind that oldcad doesn't know")
            return None
        if not all(math.isfinite(number) and abs(number) < LARGEST for number in record.numbers):
            self.new.note("object-lost: Something is in a place that isn't a number")
            return None
        if record.kind in figures.DRAW:
            made.shapes, made.drawn = self.dimension(record, words)
            made.worked_out = True
        elif record.kind == raw.POINT:
            place = self.point(record.numbers)
            made.shapes = [Marker("point", [place])]
            made.drawn = figures.point(place, self.point_shape, self.point_size / self.size, self.pen(record))
            made.worked_out = True
        else:
            made.shapes = self.simple(record)
        return made if made.shapes else None

    # Shapes.

    def near(self, number):
        return tables.near(number, self.size)

    def point(self, numbers):
        return tuple(
            float(f"{(value - start) / self.size:.7g}") if start else self.near(value)
            for value, start in zip(numbers[:2], self.origin, strict=True)
        )

    def points(self, numbers):
        return [self.point(numbers[place : place + 2]) for place in range(0, len(numbers), 2)]

    def pen(self, record):
        """The pen of an object. Its colour can be its layer's, and so can its type of line."""
        return self.look_of(record.pen, bool(record.flags & raw.BY_LAYER), record.style, record.layer)

    @functools.lru_cache  # noqa: B019
    def look_of(self, number, by_layer, style, layer):
        pen, usual = self.layers.get(layer, (tables.BLACK, tables.SOLID))
        colour = Colour(by="layer") if by_layer else _colour(number)
        number = pen if by_layer else number
        width = self.widths[number] / 1000 if number < len(self.widths) else 0
        dashes = tables.STYLES.get(style or usual, ())
        dashes = tuple(length * self.scale for length in dashes)
        return Pen(width=width, dashes=dashes, on_paper=True, round=True, colour=colour)

    def simple(self, record):
        numbers, kind = record.numbers, record.kind
        if kind == raw.SOLID:
            return self.area(record)
        pen = self.pen(record)
        if kind in (raw.LINE, raw.RULE, raw.ENDLESS):
            return [Line(self.points(numbers), pen)]
        centre, radius = self.point(numbers), abs(self.near(numbers[2]))
        if not radius:
            return []
        if kind == raw.CIRCLE:
            return [Arc(centre, radius, 0, math.tau, pen)]
        if kind == raw.ARC:
            return [Arc(centre, radius, *_sweep(*numbers[3:5]), pen)]
        up = abs(self.near(numbers[3]))
        ends = _sweep(*numbers[5:7]) if kind == raw.PART else (0, math.tau)
        return [Ellipse(centre, (radius, up), tables.near(numbers[4]), *ends, pen)] if up else []

    def area(self, record):
        """A filled area, which hides what's behind it. The style is how strong its colour is."""
        corners = self.points(record.numbers)
        corners = [a for a, b in itertools.pairwise([*corners, corners[0]]) if a != b]
        if len(corners) < 3:
            return [Line(corners, replace(self.pen(record), dashes=()))] if len(corners) == 2 else []
        pen = replace(self.look_of(record.pen, bool(record.flags & raw.BY_LAYER), tables.SOLID, record.layer))
        cover = 1 if record.style == 255 else record.style / 256
        fill = Fill(pen.colour, cover=cover, back=None if cover == 1 else tables.PENS[tables.WHITE])
        return [Area([corners], fill, pen if record.flags & raw.OUTLINED else None)]

    def text(self, record):
        x, y, high, wide, font, turn, lean, letters = record.words
        said = tables.decode(letters)
        if not said.strip() or not 0 < high < 1e6 or not all(math.isfinite(place) for place in (x, y)):
            return None
        angle, size = math.radians(turn / 10), 1 / self.scale / self.size
        height = high / tables.POINTS * size
        align = record.style & (tables.CENTRE | tables.RIGHT)
        back = wide < 0
        x, y = self.point((x, y))
        up = tables.UP.get(record.style & 7, 0) * height
        place = (x + up * math.sin(angle), y - up * math.cos(angle)) if up else (x, y)
        long = tables.length(said, high, abs(wide), font) * size
        pen = self.look_of(record.pen, bool(record.flags & raw.BY_LAYER), tables.SOLID, record.layer)
        align = {tables.CENTRE: "centre", tables.RIGHT: "right"}.get(align, "left")
        slant = -math.radians(lean / 10) if abs(lean) < 850 else 0
        return Text(
            place,
            said,
            tables.FONTS.get(font, ""),
            height,
            abs(wide) / high * height * tables.LETTER,
            # Letters that go backwards are upside down and then turned half way round.
            angle + math.pi * back,
            slant,
            align,
            mirrored=back,
            pen=Pen(colour=pen.colour),
            length=long,
        )

    def dimension(self, record, words):
        """A dimension, and the lines and the number that the program draws for it."""
        numbers, kind = record.numbers, record.kind
        look = replace(self.look, pen=replace(self.look_of(record.pen, bool(record.flags & 1), 1, record.layer)))
        said = figures.written(kind, figures.measured(kind, numbers), record.style, look)
        drawn = [self.sized(shape) for shape in figures.DRAW[kind](numbers, record.flags, said, look)]
        text = ""
        if words:
            shape = self.text(words)
            drawn += [shape] if shape else []
            text = shape.text if shape else ""
        if kind == raw.LENGTH and record.style & raw.DIAMETER_SIGN and abs(numbers[4]) < figures.CLOSE:
            points = self.points(numbers[:4])
            return [Dimension("diameter", named(ACROSS, points), math.dist(*points) / 2, text, look.pen)], drawn
        if kind == raw.LENGTH:
            points = [*self.points(numbers[:4]), *(self.around(tip) for tip in figures.tips(numbers))]
            return [Dimension("linear", named(STRAIGHT, points), text=text, pen=look.pen)], drawn
        if kind == raw.RADIUS:
            points = self.points(numbers[:4])
            return [Dimension("radius", named(ROUND, points), math.dist(*points), text, look.pen)], drawn
        corner, far = numbers[:2], numbers[6]
        sides = [figures.at(corner, way, near or far) for near, way in (numbers[2:4], numbers[4:6])]
        middle = numbers[3] + figures.measured(kind, numbers) / 2
        points = [self.around(point) for point in (corner, *sides, figures.at(corner, middle, far))]
        return [Dimension("angle", named(CORNER, points), text=text, pen=look.pen)], drawn

    def around(self, point):
        """A place that was worked out, in the drawing's unit."""
        return tuple(
            float(f"{(value - start) / self.size:.9g}") for value, start in zip(point, self.origin, strict=True)
        )

    def sized(self, shape):
        """Something that was worked out in millimetres, in the drawing's unit."""
        if self.size == 1 and not any(self.origin):
            return shape
        if isinstance(shape, Line):
            return replace(shape, points=[self.around(point) for point in shape.places])
        if isinstance(shape, Arc):
            return replace(shape, centre=self.around(shape.centre), radius=shape.radius / self.size)
        sizes = {name: getattr(shape, name) / self.size for name in ("height", "width", "length")}
        return replace(shape, position=self.around(shape.position), **sizes)


def _has_words(record, after):
    """Whether what comes after a dimension is the text that somebody typed for it."""
    return (
        record.kind in figures.DRAW
        and bool(record.style & raw.NO_NUMBER)
        and after.kind == raw.WORDS
        and record.group == after.group != 0
    )


def _colour(number):
    return tables.PENS[number] if number < len(tables.PENS) else tables.PENS[tables.BLACK]


def _sweep(start, end):
    """The start and end of an arc, which always goes anticlockwise."""
    turn = (end - start) % math.tau
    return tables.near(start), tables.near(start) + (turn if turn > 1e-6 else math.tau)
