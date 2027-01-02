"""Turns what's in a DraftChoice file into a general drawing."""

import math

from oldcad.errors import FormatError
from oldcad.formats.draftchoice import document as raw
from oldcad.formats.draftchoice import labels, tables
from oldcad.model import drawing
from oldcad.model.shapes import (
    Arc,
    Area,
    Bezier,
    BSpline,
    Colour,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Marker,
    Outline,
    Pen,
    Place,
    Reference,
    named,
)
from oldcad.shared import geometry, looking, ruling

DIMENSIONS = ("along", "ordinate", "level", "bearing")
MOST_SIDES = 1000


def convert(document, tolerant=False):
    maker = Maker(document)
    objects, symbols = [], []
    left = 0
    for number, record in enumerate(document.records, 1):
        if record.kind == raw.SYMBOL:
            symbols.append(drawing.Object(number, "symbol", name=symbol_name(record), source=record))
            left = record.word(0)
        elif record.kind in raw.OBJECTS:
            try:
                item = maker.object(number, record, in_symbol=left > 0)
            except FormatError as error:
                if not tolerant:
                    raise
                document.problem = str(error)
                continue
            (symbols[-1].children if left else objects).append(item)
            left -= left > 0
    numbers = [symbol.id for symbol in symbols]
    for item in maker.uses:
        use = item.shapes[0]
        if 1 <= use.target <= len(symbols):
            use.name, use.target = symbols[use.target - 1].name, numbers[use.target - 1]
        else:
            use.name, use.target = str(use.target), None
    new = drawing.Drawing(
        program="DraftChoice",
        objects=objects,
        unit="m",
        paper=tables.PAPER,
        layers={
            layer.number: drawing.Layer(
                layer.number, colour_of(layer.colour), layer.name, layer.visible, scale=document.scale
            )
            for layer in document.layers
        },
        symbols=symbols,
        palette=tables.COLOURS,
        problem=document.problem,
        source=document,
    )
    shown, named = document.views
    for name, left, bottom, across, up in named:
        # A new drawing has eight of them, which are all the same until you save one.
        if (left, bottom, across, up) != named[0][1:] or len({view[1:] for view in named}) > 1:
            looking.add(new, name, _seen(left, bottom, across, up))
    if shown:
        looking.add(new, "", _seen(*shown), last=True)
    return new


def _seen(left, bottom, across, up):
    """What's in the window, given its corner and its scales."""
    if not across > 0 or not up > 0:
        return 0, 0, 0, 0
    wide, high = tables.WINDOW
    return left, bottom, left + wide / across, bottom + high / up


def colour_of(number):
    return Colour(number, tables.COLOURS[number & 15])


def symbol_name(record):
    data = record.data[2:]
    return data[1 : 1 + data[0]].decode("cp437") if data else ""


def fill_of(number):
    """What a number for a fill stands for, or None if it doesn't show."""
    number, clear = number & 127, bool(number & tables.SEE_THROUGH)
    if number in (tables.SOLID, tables.HATCH_SOLID):
        return Fill()
    if number in tables.HATCHES:
        _, lines, marks = tables.HATCHES[number]
        return Fill(rules=(*ruling.ruled(lines), *ruling.marked(marks)))
    if not 1 <= number < 65:
        return None
    dots = tables.DOTS.get(number, ())
    known = dots or number in tables.GREYS
    return Fill(
        pattern="" if known else tables.PATTERNS.get(number, f"number {number}"),
        cover=tables.GREYS.get(number) or (0 if number == 1 else sum(row.bit_count() for row in dots) / 64 or 0.35),
        back=None if clear else colour_of(0),
        dots=dots,
    )


def _is_spoilt(look):
    """Whether it was drawn without a line. The program gives a box a very wide one when it opens it, and no fill."""
    return look.width == tables.NO_LINE


class Maker:
    """Makes an object from a record."""

    def __init__(self, document):
        self.document = document
        self.old = document.real_version < 200
        self.unit, self.decimals = document.unit
        self.uses = []

    def object(self, number, record, in_symbol=False):
        look = self.document.look(record)
        shape, drawn = self.shape(record, look, self.pen(look, record), self.fill(look))
        item = drawing.Object(
            id=number,
            word=raw.OBJECTS[record.kind],
            layer=None if in_symbol else look.layer,
            shapes=shape if isinstance(shape, list) else [shape] if shape else [],
            drawn=drawn,
            worked_out=drawn is not None,
            visible=self.shows(record, look),
            source=record,
        )
        if record.kind == raw.USE:
            self.uses.append(item)
        return item

    def shows(self, record, look):
        if record.kind in raw.LABELS:
            return True  # their widths are something else
        return not (15 <= look.width < tables.NO_LINE or self.old and look.style == tables.OLD_HIDDEN)

    def fill(self, look):
        fill = None if _is_spoilt(look) else fill_of(look.fill)
        if fill and ruling.spacing(fill) and look.spacing > 0 and self.document.scale:
            size = look.spacing * 1000 / tables.STEP / self.document.scale
            # The program rounds it, but doesn't draw it any different.
            return fill if abs(size - 1) < 0.01 else ruling.spaced(fill, ruling.spacing(fill) * size)
        return fill

    def pen(self, look, record):
        if _is_spoilt(look):
            return Pen(tables.WIDEST, inside=True) if record.kind == raw.POLYLINE else None
        styles, names = (tables.OLD_STYLES, tables.OLD_STYLE_NAMES) if self.old else (tables.STYLES, tables.STYLE_NAMES)
        pattern = styles[look.style] if look.style < len(styles) else ()
        dashes = tuple(length * look.spacing for length in pattern) if look.spacing > 0 else ()
        weight = tables.WEIGHTS[min(look.width, 2)]
        inside = weight > 1 and record.kind == raw.POLYLINE and look.font == tables.BOX
        return Pen(weight, inside=inside, dashes=dashes, name=names.get(look.style, "") if look.spacing > 0 else "")

    def shape(self, record, look, pen, fill):
        """What a record is, and the lines and text that the program would make for it if that isn't in the file."""
        kind, start = record.kind, self.document.look_size
        line = pen or Pen()

        def reals(count, after=0):
            return record.reals(start + after, count)

        def filled(boundary, closed):
            """An outline and what's in it."""
            if fill is None:
                boundary.pen = line
                return (boundary if pen else None), None
            if isinstance(boundary, Line):
                boundary = boundary.points
            return Area([boundary], fill, pen, open=not closed), None

        if kind == raw.LINE:
            x, y, across, up = reals(4)
            return Line([(x, y), (x + across, y + up)], line) if pen else None, None
        if kind == raw.ARROW:
            x, y, length, half, angle = reals(5)
            heads = labels.head((x, y), angle, length, half, look.font, line, fill)
            return (heads[0] if heads and (pen or fill) else None), None
        if kind == raw.CIRCLE:
            x, y, radius = reals(3)
            aspect, angle = reals(2, 24)
            up = radius / aspect if aspect else radius
            if up == radius:
                return filled(Arc((x, y), radius, 0, math.tau, line), True)
            return filled(Ellipse((x, y), (radius, up), -angle, 0, math.tau, line), True)
        if kind == raw.ARC:
            shape = self.arc(reals(6), line)
            return filled(shape, abs(shape.end - shape.start) >= math.tau)
        if kind == raw.TEXT:
            return self.text(record, reals(6), start + 36, line), None
        if kind == raw.BOX:
            x, y, across, up, angle = reals(5)
            place = Place.at((x, y), angle=-angle)
            corners = [place.point(point) for point in ((0, 0), (across, 0), (across, up), (0, up))]
            return filled(Line(corners, line, True), True)
        if kind == raw.BEZIER:
            x, y, across, up, *control = reals(6)
            points = [(x, y), (x + control[0], y + control[1]), (x + across, y + up)]
            return filled(Bezier(points, line, 2), False)
        if kind == raw.POLYGON:
            x, y, radius, aspect, angle, sides = reals(6)
            sides = max(1, min(MOST_SIDES, round(sides)))
            turns = [angle + math.tau * side / sides for side in range(sides)]
            up = radius / aspect if aspect else radius
            corners = [(x + radius * math.cos(turn), y - up * math.sin(turn)) for turn in turns]
            return filled(Line(corners, line, True), True)
        if kind == raw.USE:
            x, y, across, up, angle = reals(5)
            place = Place.at((x, y), (across, up), angle)
            return Reference("", place, record.word(start + 36)), None
        if kind in (raw.POLYLINE, raw.SPLINE):
            points = self.steps(record, reals(2), start + 16, record.word(start + 14))
            closed = len(points) > 2 and math.dist(points[0], points[-1]) < 1e-9
            if closed:
                points[-1] = points[0]
            if kind == raw.SPLINE:
                return filled(spline(points, closed, line), closed)
            if len(points) < 4 and fill:
                return None, None  # the program doesn't show it
            return filled(Line(points[:-1] if closed else points, line, closed), closed)
        if kind == raw.TAPE:
            return self.tape(record, reals(2), reals(1, 14)[0], start, line, filled), None
        if kind == raw.MARK:
            return Marker("cross", [tuple(reals(2))]), None
        if kind == raw.PICTURE:
            return self.picture(record, reals(5), start + 30), None
        return self.label(record, look, Pen(), reals)

    def unit_for(self, number):
        """What a label needs to write a length, which other programs can have their own sizes for."""
        return number

    def label(self, record, look, pen, reals):
        kind, unit = record.kind, self.unit_for(look.style)
        x, y, *rest = reals(5 if kind == raw.LEADER else 6)
        start, step = (x, y), rest[:2]
        end = x + step[0], y + step[1]
        style = {"unit": self.unit, "decimals": self.decimals}
        if kind == raw.DIMENSION:
            height, width = rest[2:]
            style = {"unit": look.style, "decimals": look.details & 15, "arrow": look.details >> 6}
            shape = Dimension(
                DIMENSIONS[look.details >> 4 & 3], named(("first", "second"), [start, end]), pen=pen, style=style
            )
            drawn = labels.dimension(start, step, height, width, look, unit, pen)
        elif kind == raw.RADIUS:
            width, height = rest[2:]
            style = {"unit": look.style, "decimals": look.details & 15}
            shape = Dimension(
                "radius", named(("centre", "edge"), [start, end]), math.hypot(*step), pen=pen, style=style
            )
            if look.details & 0x40:
                shape.kind, shape.points = "diameter", named(("far", "edge"), [start, end])
            drawn = labels.radius(start, step, width, height, look, unit, pen)
        elif kind == raw.ANGLE:
            arc = self.arc((x, y, *rest), pen)
            if not isinstance(arc, Arc):
                raise FormatError("The arc of an angle isn't round")
            ends = [_on(arc, arc.start), _on(arc, arc.end), _on(arc, (arc.start + arc.end) / 2)]
            shape = Dimension(
                "angle", named(("corner", "first", "second", "line"), [start, *ends]), arc.radius, pen=pen, style=style
            )
            drawn = labels.angle(arc, self.document.text_size, self.decimals, pen)
        elif kind == raw.COORDINATE:
            width, height, cos, sin = rest
            numbers = (labels.measure(value, self.unit_for(self.unit), self.decimals, padded=False) for value in start)
            shape = Dimension("coordinate", named(("point",), [start]), pen=pen, style=style)
            drawn = [labels.written(start, f"({','.join(numbers)})", height, width, math.atan2(sin, cos), pen)]
        elif kind == raw.LEADER:
            length = record.reals(self.document.look_size + 30, 1)[0]
            shape = Dimension("leader", named(("tip", "text"), [start, end]), pen=pen)
            choice = record.word(self.document.look_size + 36) & 63
            drawn = labels.leader(start, step, rest[2], length, choice, pen)
        else:
            shape = Dimension("balloon", named(("tip", "text"), [start, end]), rest[2], pen=pen)
            drawn = labels.balloon(start, step, rest[2], rest[3], pen)
        if shape.style:
            shape.style["unit"] = tables.UNITS.get(style["unit"], ("",))[0]
        return shape, drawn

    def arc(self, numbers, pen):
        """An arc, which goes clockwise."""
        x, y, radius, aspect, start, end = numbers
        if end < start and not self.old:
            end += math.tau
        up = radius / aspect if aspect else radius
        if up == radius:
            return Arc((x, y), radius, -start, -end, pen)
        return Ellipse((x, y), (radius, up), 0, -start, -end, pen)

    def text(self, record, numbers, start, pen):
        x, y, width, height, cos, sin = numbers
        text = record.data[start + 1 : start + 1 + record.data[start]] if start < len(record.data) else b""
        size = math.hypot(cos, sin)
        shape = labels.written((x, y), text.decode("cp437"), height * size, width * size, math.atan2(sin, cos), pen)
        shape.font = str(self.document.look(record).font)
        if shape.height <= 0 or shape.width <= 0:
            shape.height = shape.width = 0
        return shape

    def steps(self, record, first, start, count):
        points = [tuple(first)]
        numbers = record.reals(start, 2 * count)
        for across, up in zip(numbers[::2], numbers[1::2], strict=True):
            points.append((points[-1][0] + across, points[-1][1] + up))
        return points

    def tape(self, record, first, width, start, pen, filled):
        """A line with another beside it, joined at the ends."""
        points = self.steps(record, first, start + 22, record.word(start + 20))
        points = [p for p, q in zip(points, [None, *points]) if p != q]
        edge = geometry.offset(points, width) if len(points) > 1 else points
        return filled(Line([*points, *reversed(edge)], pen, True), True)[0]

    def picture(self, record, numbers, place):
        """A picture is rows of runs, which come out as one area, with a box round it."""
        left, top, wide, high, across = numbers
        rows = record.word(place)
        place += 2
        runs, tall = [], {}  # by where they start and end, with the first row that they're in

        def finish(tall, row):
            for (start, end), first in tall.items():
                x, x2, y, y2 = left + start * wide, left + end * wide, top - first * high, top - row * high
                runs.append([(x, y), (x2, y), (x2, y2), (x, y2)])

        for row in range(rows):
            count, here = record.word(place), {}
            # The first run is just how wide the row is.
            for run in range(1, count):
                start, end = record.word(place + 2 + 4 * run), record.word(place + 4 + 4 * run)
                # One that's just like the one above it makes that taller.
                first = tall.pop((start, end), row)
                here[start, end] = first
            place += 2 + 4 * count
            finish(tall, row)
            tall = here
        finish(tall, rows)
        right, bottom = left + across * wide, top - rows * high
        frame = [(left, top), (right, top), (right, bottom), (left, bottom)]
        return [*([Area(runs, Fill())] if runs else []), Line(frame, Pen(), True)]


def _on(arc, angle):
    return arc.centre[0] + arc.radius * math.cos(angle), arc.centre[1] + arc.radius * math.sin(angle)


def spline(points, closed, pen):
    """The program cuts the corners off again and again, then joins the ends to where they were."""
    if len(points) < 3:
        return Line(points, pen)
    if closed:
        return BSpline([*points, points[1]], pen, 2)
    first, last = (middle(*pair) for pair in (points[:2], points[-2:]))
    return Outline([Line([points[0], first], pen), BSpline(points, pen, 2), Line([last, points[-1]], pen)], pen)


def middle(a, b):
    return tuple((p + q) / 2 for p, q in zip(a, b, strict=True))
