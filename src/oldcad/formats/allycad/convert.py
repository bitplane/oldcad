"""Turns what's in an AllyCAD file into a general drawing."""

import math
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.allycad import document as raw
from oldcad.formats.allycad import labels, patterns, tables
from oldcad.model import drawing
from oldcad.model.shapes import (
    BY_LAYER,
    Arc,
    Area,
    Bezier,
    Colour,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Marker,
    Outline,
    Pen,
    Picture,
    Place,
    Reference,
    named,
)
from oldcad.shared.beside import NOT_HERE, linked

HATCH, OWN_PEN = 0x0F, 0x10000  # the top byte of a fill that's a pattern, and that it has pens of its own
BY_THREES, BY_FOURS, CLOSED = 2, 4, 16  # how a polyline goes through its points
CLOCKWISE, ANTICLOCKWISE = 1, 2  # a point of a polyline that's the middle of an arc
RIGHT_ACROSS, ALONG_LINE, AWAY = 0, 1, 4
SHOWN, ATTRIBUTE = 32, 2  # kinds of data
JOINED = 1e-6  # millimetres on paper that ends can be apart
MOST_COPIES = 2000  # of a block along one line
POINT = 2  # dots across, for a point that's only a dot


def convert(document, tolerant=False):
    maker = Maker(document)
    blocks, items = document.tree()
    known = {}
    symbols = []
    for number, block in enumerate(blocks):
        known.setdefault(block.record.get("H", 6), (number, block))
    maker.blocks = {index: (1 + number, block) for index, (number, block) in known.items()}
    maker.next = len(blocks) + 1

    def objects(found):
        for item in found:
            try:
                yield maker.object(item)
            except FormatError as error:
                if not tolerant:
                    raise
                document.problem = document.problem or str(error)

    for number, block in enumerate(blocks, 1):
        symbol = drawing.Object(number, "block", name=block.record.text(54, 32), source=block)
        maker.stored = maker.stored_at(block)
        symbol.children = list(objects(block.items))
        maker.stored = 1
        symbols.append(symbol)
    return drawing.Drawing(
        program="AllyCAD",
        objects=list(objects(items)),
        unit=maker.unit,
        paper=paper_colour(document),
        layers={
            number: drawing.Layer(
                number,
                colour_of(layer.pen) if layer.pen else Colour(1, tables.PENS[1]),
                layer.name,
                layer.visible,
                layer.visible,
                document.scale / maker.zoom(number),
            )
            for number, layer in enumerate(document.layers)
        },
        symbols=symbols,
        palette=tables.PENS,
        notes=maker.notes,
        problem=document.problem,
        source=document,
    )


def paper_colour(document):
    screen = document.one(raw.SCREEN)
    return tuple(screen.data[62:65]) if screen else (255, 255, 255)


def unit_of(millimetres):
    """The name of a unit, if it has one."""
    return next((name for name, size in drawing.UNITS.items() if math.isclose(size, millimetres, rel_tol=1e-9)), "")


def colour_of(pen):
    return BY_LAYER if pen in tables.BY_LAYER else Colour(pen, tables.PENS[pen]) if pen < 256 else Colour(pen)


def fill_colour(number):
    """The colour of a solid fill, which has its red, green and blue from the lowest byte up."""
    return Colour(rgb=tuple(number.to_bytes(4, "little")[:3]))


def hatch(number, scale, colour, name=""):
    """What a pattern looks like, or None if it's the one that's only an outline."""
    if not number:
        return None
    scale = scale if 0 < scale < 1e6 else 1
    lines, marks = patterns.lines(number, scale), patterns.marks(number, scale)
    if lines:
        return Fill(colour, lines=lines)
    if marks:
        return Fill(colour, marks=marks)
    return Fill(colour, name or patterns.name(number), cover=0.35)


class Maker:
    """Makes an object from its records."""

    def __init__(self, document):
        self.document = document
        self.layers = document.layers
        size = document.unit
        self.unit = unit_of(size)
        if not self.unit:
            self.unit, size = "mm", 1
        self.millimetre = document.scale / size  # one on the paper, where nothing is magnified
        self.sizes = labels.Sizes.parse(document.one(raw.DIMENSION_STYLE))
        self.types = dict(self.line_types())
        self.patterns = {
            record.get("H", 10): record.text(22, 32) for record in document.settings if record.kind == raw.PATTERN
        }
        self.blocks = {}
        self.next = 1
        self.notes = []
        self.layer = 0
        self.stored = 1  # how many times bigger than usual lengths in the file are, as blocks have their own scale

    def line_types(self):
        for number, _, length, _, places in tables.LINE_TYPES:
            yield number, tables.dashes_of(length, places)
        for record in self.document.settings:
            if record.kind == raw.LINE_TYPE:
                number, length = record.all("Hd", 10)
                places = [place for place in record.all("10H", 28) if place]
                yield number, tables.dashes_of(length, places)

    def number(self):
        self.next += 1
        return self.next - 1

    def note(self, text):
        new = drawing.Note(text)
        for note in self.notes:
            if note.text == new.text:
                note.count += 1
                return
        self.notes.append(new)

    def zoom(self, layer):
        """How much bigger than the rest of the drawing a layer is."""
        size = self.layers[layer].magnification if layer < len(self.layers) else 1
        return size if 1e-6 < size < 1e6 else 1

    @property
    def mm(self):
        """How long a millimetre on the paper is, on the layer that's being read."""
        return self.millimetre / self.zoom(self.layer)

    def stored_at(self, block):
        scale = block.record.get("d", 34)
        return scale / self.document.scale if 1e-9 < scale < 1e12 else 1

    def base(self, block):
        """The place in a block that goes where it's put."""
        size = self.stored_at(block) * self.millimetre / raw.MILLIMETRE
        return tuple(value * size for value in block.record.all("2d", 10))

    def points(self, record, count, place):
        size = self.mm * self.stored / raw.MILLIMETRE
        numbers = [value * size + 0.0 for value in record.all(f"{2 * count}d", place)]
        return list(zip(numbers[::2], numbers[1::2], strict=True))

    def pen(self, pen, line_type=tables.CONTINUOUS, width=0):
        if line_type == tables.TYPE_BY_LAYER:
            line_type = self.layers[self.layer].line_type if self.layer < len(self.layers) else tables.CONTINUOUS
        dashes = self.types.get(line_type, ())
        width = width / 10 if 0 < width < 1e6 else 0
        return Pen(width=width, dashes=dashes, on_paper=bool(dashes or width), colour=colour_of(pen))

    def object(self, item):
        self.layer = item.record.get("H", 116)
        parts = [part for record in item.parts if (part := self.part(record))]
        fill = self.fill(item)
        if fill:
            edges = [part for part in parts if part.source.kind in (raw.LINE, raw.ARC)]
            boundaries = self.outlines([part.shapes[0] for part in edges if part.word != "point"])
            if boundaries:
                area = drawing.Object(self.number(), "area", shapes=[Area(boundaries, fill)], source=item)
                parts = [area, *(part for part in parts if part not in edges)]
        name = item.record.text(36, 16)
        attributes = {}
        for record in item.parts:
            if record.kind == raw.DATA and record.get("H", 28) != 1:
                key, mark, value = record.text(34).partition(":" if record.get("H", 28) == ATTRIBUTE else "=")
                attributes[key if mark else f"data {len(attributes) + 1}"] = drawing.Attribute(value if mark else key)
        if len(parts) == 1:
            found = parts[0]
        else:
            found = drawing.Object(self.number(), "object" if parts else "nothing", children=parts)
        found.layer, found.name, found.visible = self.layer, name, item.visible
        found.attributes, found.source = attributes, item
        return found

    def fill(self, item):
        number, scale = item.record.get("I", 118), item.record.get("f", 100)
        if number >> 24 != HATCH:
            return Fill(fill_colour(number)) if number else None
        pens = [
            record.get("I", {raw.LINE: 48, raw.ARC: 64}[record.kind]) for record in item.parts if self.is_edge(record)
        ]
        return self.pattern(number, scale, pens[0] if pens else 0)

    def pattern(self, number, scale, pen):
        name = self.patterns.get(number & 0xFFFF, "")
        found = number & 0xFFFF
        if name and name.casefold() != patterns.name(found).casefold():
            # Somebody has changed the program's list.
            names = [known.casefold() for known in patterns.NAMES]
            found = names.index(name.casefold()) if name.casefold() in names else len(names)
        colour = Colour(1, tables.PENS[1]) if number & OWN_PEN else colour_of(pen)
        return hatch(found, scale, colour, name)

    @staticmethod
    def is_edge(record):
        return record.kind in (raw.LINE, raw.ARC)

    def outlines(self, shapes):
        """The closed outlines that lines and arcs make, one after the other."""
        near = JOINED * self.mm
        found, run = [], []
        first = last = None
        for shape in shapes:
            ends = _ends(shape)
            if isinstance(shape, (Arc, Ellipse)) and abs(shape.end - shape.start) >= math.tau:
                found.append([shape])
                continue
            if last and math.dist(last, ends[0]) > near and math.dist(last, ends[1]) <= near:
                shape, ends = _backwards(shape), ends[::-1]
            if last is None or math.dist(last, ends[0]) > near:
                run = []
                found.append(run)
                first = ends[0]
            run.append(shape)
            last = None if math.dist(first, ends[1]) <= near else ends[1]
        boundaries = []
        for run in found:
            if all(isinstance(shape, Line) for shape in run):
                corners = [shape.places[0] for shape in run]
                end = run[-1].points[-1]
                boundaries.append(corners if math.dist(corners[0], end) <= near else [*corners, end])
            else:
                boundaries.append(run[0] if len(run) == 1 else Outline(run, run[0].pen, True))
        return [one for one in boundaries if not isinstance(one, list) or len(one) > 2]

    def part(self, record):
        """Whatever one record is, or None for what's never seen."""
        kind = record.kind
        if kind not in raw.NAMES:
            return None
        shapes, drawn = self.shape(record)
        if not shapes and not drawn:
            return None
        name = raw.NAMES[kind]
        if shapes and isinstance(shapes[0], Marker):
            name = "point"
        return drawing.Object(
            self.number(), name, shapes=shapes, drawn=drawn, worked_out=drawn is not None, source=record
        )

    def shape(self, record):
        """The shapes that a record is, and what to draw if that's not the same."""
        kind = record.kind
        if kind == raw.LINE:
            return self.line(record)
        if kind == raw.ARC:
            return [self.arc(record)], None
        if kind == raw.TEXT:
            size = record.get("I", 60)
            if size < raw.SHORTEST[raw.TEXT_STYLE]:
                raise FormatError("An AllyCAD text has no style")
            return self.text(record, record.text(60 + size), raw.Style.parse(record, 60))
        if kind == raw.DATA:
            if record.get("H", 28) != SHOWN:
                return [], None
            style = self.document.one(raw.TEXT_STYLE)
            return self.text(record, record.text(34), raw.Style.parse(style) if style else raw.Style())
        if kind == raw.ARROW:
            tail, head = self.points(record, 2, 12)
            pen, length, width, shape = record.all("I2fH", 54)
            sizes = (size / 10 * self.mm for size in (length, width))
            return labels.line_with_arrows(tail, head, False, True, self.pen(pen), *sizes, shape), None
        if kind == raw.POLYLINE:
            return self.polyline(record), None
        if kind == raw.INSERT:
            return [self.insert(record)], None
        if kind == raw.BITMAP:
            return self.bitmap(record)
        return self.dimension(record)

    def line(self, record):
        points = self.points(record, 2, 12)
        pen, line_type, width = record.all("IHf", 48)
        if points[0] == points[1]:
            return [Marker("point", points[:1])], self.spot(points[0], self.pen(pen))
        if line_type >= tables.SYMBOLS and line_type - tables.SYMBOLS in self.blocks:
            return self.row(points, line_type - tables.SYMBOLS, width, self.pen(pen))
        return [Line(points, self.pen(pen, line_type, width))], None

    def spot(self, point, pen):
        """What a point looks like, which is the same for all of them."""
        screen = self.document.one(raw.SCREEN)
        style, size = (screen.get("H", 84), screen.get("d", 86)) if screen and len(screen.data) >= 94 else (0, 3)
        size = size * self.mm if 0 < size < 1e6 else 0
        x, y = point

        def line(*ends):
            return Line([(x + across * size, y + up * size) for across, up in ends], pen)

        found = {
            0: [Line([point, point], replace(pen, weight=POINT))],
            1: [],
            2: [line((-1, 0), (1, 0)), line((0, -1), (0, 1))],
            3: [line((-1, -1), (1, 1)), line((-1, 1), (1, -1))],
            4: [line((0, 0), (0, -1))],
        }.get(style & 7, [])
        if style & 32:
            found.append(Arc(point, size, 0, math.tau, pen))
        if style & 64:
            found.append(line((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1)))
        return found

    def row(self, points, index, step, pen):
        """A block again and again along a line."""
        number, block = self.blocks[index]
        length = math.dist(*points)
        step *= self.mm
        width = block.record.get("d", 104) * self.mm * self.stored_at(block) / raw.MILLIMETRE
        count = int((length - width) / step + 1 + 1e-9) if step > 0 and width < length else 0
        if count > MOST_COPIES:
            self.note("symbol-changed: A line made of symbols has too many of them to draw")
            count = 0
        angle = math.atan2(points[1][1] - points[0][1], points[1][0] - points[0][0])
        cos, sin = math.cos(angle), math.sin(angle)
        base = self.base(block)
        drawn = []
        for copy in range(count):
            place = points[0][0] + copy * step * cos, points[0][1] + copy * step * sin
            drawn.append(self.copy(number, block, place, base, (1, 1), angle, pen.colour))
        return [Line(points, replace(pen, name=block.record.text(54, 32)))], drawn or [Line(points, pen)]

    def copy(self, number, block, place, base, scale, angle, colour):
        """A reference that puts the block's own base at a place."""
        found = Place.at(place, scale, angle)
        x, y = found.direction(base)[:2]
        found = replace(found, origin=(place[0] - x, place[1] - y, 0))
        return Reference(block.record.text(54, 32), found, number, colour)

    def insert(self, record):
        index = record.get("H", 12)
        place = self.points(record, 1, 14)[0]
        scale, angle = record.all("2d", 38), record.get("d", 62)
        colour = colour_of(record.get("I", 70))
        if index not in self.blocks:
            found = Place.at(place, scale, math.radians(angle))
            return Reference(record.text(78, 32), found, None, colour)
        number, block = self.blocks[index]
        base = self.base(block)
        return self.copy(number, block, place, base, scale, math.radians(angle), colour)

    def arc(self, record):
        start, centre, end = self.points(record, 3, 12)
        clockwise = record.data[60] & 1
        pen = self.pen(*record.all("IHf", 64))
        aspect, angle = record.all("2f", 74)
        aspect, angle = aspect if aspect > 0 else 1, math.radians(angle)
        cos, sin = math.cos(angle), math.sin(angle)

        def turn(point):
            x, y = point[0] - centre[0], point[1] - centre[1]
            return math.atan2((y * cos - x * sin) * aspect, x * cos + y * sin)

        x, y = start[0] - centre[0], start[1] - centre[1]
        size = math.hypot(x * cos + y * sin, (y * cos - x * sin) * aspect)
        whole = math.dist(start, end) <= 1e-9 * size
        first, last = turn(start), turn(end)
        if clockwise:
            last = first - math.tau if whole else last - math.tau * (last >= first)
        else:
            last = first + math.tau if whole else last + math.tau * (last <= first)
        if math.isclose(aspect, 1, rel_tol=1e-6):
            return Arc(centre, size, first + angle, last + angle, pen)
        return Ellipse(centre, (size, size / aspect), angle, first, last, pen)

    def text(self, record, text, style):
        if not text.strip():
            return [], None
        shape, more = labels.written(self.points(record, 1, 12)[0], text, style, self.mm, self.pen(style.pen))
        return [shape, *more], None

    def polyline(self, record):
        flags, width = record.get("H", 12), record.get("f", 22)
        pen, fill, hatch_pen, scale, line_type, count = record.all("3If2H", 32)
        points, kinds = [], []
        if raw.SHORTEST[raw.POLYLINE] + 30 * count > len(record.data):
            raise FormatError("An AllyCAD polyline has fewer points than it says")
        for number in range(count):
            points += self.points(record, 1, 52 + 30 * number)
            kinds.append(record.get("H", 80 + 30 * number))
        closed = bool(flags & CLOSED)
        pen = self.pen(pen, line_type, width)
        if len(points) < 2:
            return [Marker("point", points)] if points else []
        if flags & (BY_THREES | BY_FOURS):
            points = [*points, points[0]] if closed else points
            shape = _curve(points, flags & BY_FOURS, pen)
            closed = False
        elif any(kinds):
            shape = _bulging(points, kinds, closed, pen)
        else:
            shape = Line(points, pen, closed)
        if fill >> 24 == HATCH:
            fill = self.pattern(fill, scale, hatch_pen)
        else:
            fill = Fill(fill_colour(fill)) if fill else None
        if not fill:
            return [shape]
        return [Area([shape.places if isinstance(shape, Line) else shape], fill, pen, open=not closed)]

    def bitmap(self, record):
        """A picture, which is in another file."""
        left, top = self.points(record, 1, 12)[0]
        across, down = record.all("2H", 28)
        wide, high = (abs(size) * self.mm * self.stored / raw.MILLIMETRE for size in record.all("2d", 32))
        name, size = record.text(52, 260), (across * wide, down * high)
        data = linked(self.document.beside, name) or b""
        if not data:
            self.note(NOT_HERE)
        return [Picture(Place.at((left, top - size[1]), size), data, name)], None

    def dimension(self, record):
        kind, mm, sizes = record.kind, self.mm, self.sizes
        first, second, place = self.points(record, 3, 12)
        pen, text_pen = self.pen(record.get("H", 94)), self.pen(sizes.style.pen)
        text = record.text({raw.DIMENSION: 106, raw.ANGLE: 120, raw.RADIUS: 104}[kind])
        box = self.points(record, 2, 60)
        style = {"kind": record.data[{raw.DIMENSION: 102, raw.ANGLE: 116, raw.RADIUS: 102}[kind]]}
        shape = Dimension(
            "", named(("first", "second", "line"), [first, second, place]), text=text, pen=pen, style=style
        )
        if kind == raw.DIMENSION:
            angle = math.radians(record.get("h", 98) / 10)
            style |= {"angle": angle}
            if style["kind"] == AWAY:
                shape.kind = "ordinate"
                drawn = labels.ordinate(second, box, sizes, mm, pen)
            else:
                shape.kind = "along"
                drawn = labels.straight([first, second], place, angle, sizes, mm, pen)
        elif kind == raw.ANGLE:
            shape.kind = "arc length" if style["kind"] else "angle"
            place = self.points(record, 1, 98)[0]
            shape.radius = math.dist(first, place)
            names = () if style["kind"] else ("corner", "first", "second", "line")
            shape.points = named(names, [first, second, self.points(record, 1, 44)[0], place])
            drawn = labels.curved(*shape.places, sizes, mm, pen)
        else:
            whole = not style["kind"]
            shape.kind, shape.radius = "diameter" if whole else "radius", math.dist(first, second)
            shape.points = named(("centre", "edge"), shape.places)
            drawn = labels.radius(first, second, place, box, whole, sizes, mm, pen)
        if text.strip():
            drawn.append(labels.in_box(box, text, sizes, mm, text_pen))
        return [shape], drawn


def _ends(shape):
    if isinstance(shape, Line):
        return shape.places[0], shape.places[-1]
    radii = shape.radii if isinstance(shape, Ellipse) else (shape.radius, shape.radius)
    angle = shape.angle if isinstance(shape, Ellipse) else 0
    place = Place.at(shape.centre, angle=angle)
    return tuple(
        place.point((radii[0] * math.cos(turn), radii[1] * math.sin(turn))) for turn in (shape.start, shape.end)
    )


def _backwards(shape):
    if isinstance(shape, Line):
        return replace(shape, points=shape.places[::-1])
    return replace(shape, start=shape.end, end=shape.start)


def _curve(points, by_fours, pen):
    """The curve that a polyline's points guide. It leaves out any that are too few for another piece.

    By threes, each piece goes from the middle of one side to the middle of the one after next.
    """
    if len(points) < 4:
        return Line(points, pen)
    if by_fours:
        return Bezier(points[: (len(points) - 1) // 3 * 3 + 1], pen)
    places = []
    for number in range(0, len(points) - 3, 2):
        first, second, third, last = points[number : number + 4]
        places += [] if places else [_middle(first, second)]
        places += [second, third, _middle(third, last)]
    return Bezier(places, pen)


def _middle(a, b):
    return (a[0] + b[0]) / 2, (a[1] + b[1]) / 2


def _bulging(points, kinds, closed, pen):
    """Lines and arcs, where some of the points are the middles of the arcs."""
    corners = list(zip(points, kinds, strict=True))
    if closed:
        corners.append(corners[0])
    parts, last, middle = [], None, None
    for point, kind in corners:
        if kind in (CLOCKWISE, ANTICLOCKWISE):
            middle = point, kind
            continue
        if last and middle:
            (x, y), way = middle
            radius = math.dist(last, (x, y))
            start, end = (math.atan2(b - y, a - x) for a, b in (last, point))
            if way == CLOCKWISE:
                end -= math.tau * (end >= start)
            else:
                end += math.tau * (end <= start)
            parts.append(Arc((x, y), radius, start, end, pen))
        elif last and last != point:
            parts.append(Line([last, point], pen))
        last, middle = point, None
    return Outline(parts, pen, closed) if parts else Line(points, pen, closed)
