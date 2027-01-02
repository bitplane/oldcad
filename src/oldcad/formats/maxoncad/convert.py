"""Turns a MaxonCAD drawing or library into a general drawing, with everything at its real size in millimetres."""

import contextlib
import itertools
import math
from dataclasses import dataclass, replace

from oldcad.errors import FormatError
from oldcad.formats.maxoncad import document as raw
from oldcad.formats.maxoncad import letters, tables
from oldcad.model import drawing
from oldcad.model.shapes import (
    BY_LAYER,
    BY_SYMBOL,
    Arc,
    Area,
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
)
from oldcad.shared.beside import linked

PROGRAM = "MaxonCAD"
NAMES = {
    "LINE": "line",
    "CIRC": "circle",
    "CARC": "arc",
    "ELLP": "ellipse",
    "EARC": "elliptical arc",
    "RELL": "ellipse",
    "REAC": "elliptical arc",
    "POLY": "freehand",
    "POIN": "point",
    "TEXT": "text",
    "SYMB": "symbol",
    "MLIN": "dimension line",
    "MARC": "dimension line",
}
GROUPS = {
    raw.USER: "group",
    raw.BOX: "rectangle",
    raw.CHAIN: "polygon",
    raw.HATCH: "hatching",
    raw.POLYGON: "regular polygon",
}
MEASURES = {
    raw.LEVEL: ("linear", ("first", "second", "line", "line end")),
    raw.RADIUS: ("radius", ("centre", "edge")),
    raw.DIAMETER: ("diameter", ("far", "edge")),
    raw.ANGLE: ("angle", ("corner", "start", "end", "line")),
}
ENDS = {0: "", tables.NOTHING: "", tables.DOT: "bullet", tables.ARROW: "arrow"}
SYMBOL = "symbol"
IN_A_ROW, BETWEEN = 8, 0.2  # symbols of a library, and how far apart they are in sizes of the biggest
JOINED = 2  # thousandths of a millimetre between the ends of lines that are one
NOT_HERE = "symbol-lost: A symbol isn't drawn, as it's in a library that isn't beside the drawing"
MOST_LIBRARIES = 50


@dataclass(frozen=True)
class Ours:
    """What else one of the program's own dimensions has."""

    ends: int
    size: float  # of its arrows
    measure: raw.Measure
    kind: int  # of its group


def convert(document):
    return _Converter(document).run()


def find_libraries(document, beside):
    """Put the symbols that a drawing uses in it, from the libraries that are beside that."""
    for library in document.libraries[:MOST_LIBRARIES]:
        path = library.path.replace(b":", b":/").rstrip(b"/")
        data = linked(beside, b"/".join(filter(None, (path, library.name))).decode("latin-1"))
        known = []
        if data:
            with contextlib.suppress(FormatError):
                known = raw.Document.parse(data, tolerant=True).symbols
        document.others.append([symbol for symbol in known if symbol.name in library.symbols])


class _Converter:
    def __init__(self, document):
        self.document = document
        self.numbers = itertools.count(1)
        self.found = {}  # the number of each symbol, by its library and name
        self.inside = False  # a symbol
        self.scale = 1 / document.scale if 0 < document.scale < math.inf else 1
        self.dyed = {layer.number for layer in document.layers if layer.flags & raw.OWN_COLOUR}

    def run(self):
        document = self.document
        self.new = new = drawing.Drawing(PROGRAM, [], "mm", tables.PAPER, palette=tables.COLOURS, source=document)
        new.problem = document.problem
        for layer in document.layers:
            colour = tables.PENS[layer.colour if 0 < layer.colour < len(tables.PENS) else tables.BLACK]
            shown = bool(layer.flags & raw.SHOWN)
            name = layer.name.decode("latin-1")
            new.layers[layer.number] = drawing.Layer(layer.number, colour, name, shown, shown, self.scale)
        # What's drawn first is the newest, and it's on top.
        new.layer_order = [layer.number for layer in reversed(document.layers)]
        if document.is_library:
            self.library()
            return new
        self.libraries()
        new.objects = [self.item(one) for one in reversed(document.elements)]
        for number, x, y, zoom in document.views:
            if 0 < zoom < math.inf and math.isfinite(x) and math.isfinite(y):
                left, bottom = x / tables.MICROMETRES, y / tables.MICROMETRES
                box = left, bottom, *(a + b / zoom for a, b in zip((left, bottom), tables.WINDOW, strict=True))
                new.saved_views.append(drawing.SavedView(str(number), box))
        return new

    # Symbols.

    def symbol(self, symbol):
        item = drawing.Object(next(self.numbers), SYMBOL, name=symbol.name.decode("latin-1"), source=symbol)
        self.inside, before = True, self.inside
        item.children = [self.item(one) for one in reversed(symbol.elements)]
        self.inside = before
        self.new.symbols.append(item)
        return item

    def library(self):
        """A copy of each symbol in rows, as there's nothing else in a library to see."""
        boxes = [[value / tables.MICROMETRES for value in symbol.box] for symbol in self.document.symbols]
        boxes = [box if all(map(math.isfinite, box)) else [0] * 4 for box in boxes]
        sizes = [max(abs(box[2] - box[0]), abs(box[3] - box[1])) for box in boxes]
        step = max(sizes, default=0) * (1 + BETWEEN) or 1
        for number, (symbol, box) in enumerate(zip(self.document.symbols, boxes, strict=True)):
            item = self.symbol(symbol)
            row, column = divmod(number, IN_A_ROW)
            place = Place.at((column * step - box[0], -row * step - box[1]))
            copy = Reference(item.name, place, item.id, tables.PENS[tables.BLACK])
            self.new.objects.append(drawing.Object(next(self.numbers), SYMBOL, shapes=[copy]))

    def libraries(self):
        """The symbols that are used, from other files."""
        for number, symbols in enumerate(self.document.others):
            for symbol in symbols:
                if (number, symbol.name) not in self.found:
                    self.found[number, symbol.name] = self.symbol(symbol).id

    # Objects.

    def item(self, one):
        item = drawing.Object(next(self.numbers), NAMES.get(one.tag, ""), self.layer(one), source=one)
        if one.tag == "GRP ":
            self.group(item, one)
            return item
        made = self.shapes(one)
        if made is None:
            self.new.note("object-lost: There's something that oldcad doesn't know")
            return item
        item.shapes, drawn = made
        if drawn is not None:
            item.drawn, item.worked_out = drawn, True
        return item

    def group(self, item, one):
        item.word, item.layer = GROUPS.get(one.kind, "group"), None
        if one.measure and one.kind in MEASURES and self.dimension(item, one):
            return
        alike = len({(member.layer, member.pen) for member in one.members}) == 1
        if alike and all(member.tag == "LINE" for member in one.members):
            lines = [[self.at(*line.numbers[at : at + 2]) for at in (0, 2)] for line in one.members]
            pen, shape = self.pen(one.members[0]), None
            if one.kind == raw.HATCH:
                shape = Lines(lines, pen)
            elif one.kind in (raw.BOX, raw.CHAIN, raw.POLYGON):
                shape = _chain([line.numbers for line in one.members], lines, pen)
            if shape:
                item.layer, item.shapes = self.layer(one.members[0]), [shape]
                return
        item.children = [self.item(member) for member in reversed(one.members)]

    def layer(self, one):
        """Its layer. What's in a symbol is on that of each copy."""
        return None if self.inside else one.layer

    def at(self, x, y):
        return x / tables.MICROMETRES, y / tables.MICROMETRES

    def colour(self, one):
        if self.inside:
            return BY_SYMBOL  # whatever its pen says
        if one.layer in self.dyed:
            return BY_LAYER
        return tables.PENS[one.pen[2] if one.pen[2] < len(tables.PENS) else tables.BLACK]

    def pen(self, one):
        width, style, _ = one.pen
        return Pen(
            width=tables.WIDTHS[min(width, len(tables.WIDTHS) - 1)],
            dashes=tables.DASHES[style] if style < len(tables.DASHES) else (),
            on_paper=True,
            colour=self.colour(one),
        )

    def shapes(self, one):
        """What an object is, and what's drawn for it if that isn't the same. It's None if nobody knows."""
        numbers, pen = one.numbers, self.pen(one)
        if one.tag == "LINE":
            return [Line([self.at(*numbers[:2]), self.at(*numbers[2:])], pen)], None
        if one.tag == "POLY":
            xs, ys = (list(itertools.accumulate(numbers[start::2])) for start in (0, 1))
            return [Line([self.at(*point) for point in zip(xs, ys, strict=True)], pen)], None
        if one.tag == "POIN":
            return self.point(one, replace(pen, width=0, weight=1, dashes=()))
        if one.tag == "TEXT":
            return self.text(one, pen)
        if one.tag == "SYMB":
            return self.copy(one), None
        if one.tag in ("MLIN", "MARC"):
            drawn = self.measured(one, pen)
            plain = self.with_ends(one, drawn[0])
            return ([plain], drawn) if plain else (drawn, None)
        if one.tag in raw.NUMBERS:
            return [self.round(one, pen)], None
        return None

    def point(self, one, pen):
        """A sign that always has the same size on the screen and on paper."""
        kind, place = tables.POINTS.get(one.kind, "point"), self.at(*one.numbers)
        x, y, size = *place, tables.POINT_SIZE * self.scale
        sign = [Lines([[place, place]], pen)]
        if kind == "cross":
            sign = [Lines([[(x - size, y - way * size), (x + size, y + way * size)] for way in (1, -1)], pen)]
        elif kind == "circle":
            sign = [Arc(place, size, pen=pen)]
        return [Marker(kind, [place])], sign

    def round(self, one, pen):
        """A circle, an ellipse or a part of one, which goes anticlockwise."""
        numbers = one.numbers
        centre = self.at(*numbers[:2])
        across, *rest = numbers[2:]
        across, up, turn = across / tables.MICROMETRES, None, 0
        if one.tag in ("ELLP", "EARC", "RELL", "REAC"):
            up, *rest = rest
            up /= tables.MICROMETRES
        if one.tag in ("RELL", "REAC"):
            turn, *rest = rest
        start, end = _turns(*rest[:2]) if rest else (0, math.tau)
        if up is None:
            return Arc(centre, across, start, end, pen)
        if across == up:
            return Arc(centre, across, start + turn * bool(rest), end + turn * bool(rest), pen)
        return Ellipse(centre, (across, up), turn, start, end, pen)

    def copy(self, one):
        x, y, a, b, c, d = one.numbers
        place = Place((*self.at(x, y), 0), (a, c, 0), (b, d, 0))
        target = self.found.get((one.library, one.text))
        if target is None:
            self.new.note(NOT_HERE)
        return [Reference(one.text.decode("latin-1"), place, target, self.colour(one))]

    def measured(self, one, pen):
        """The line of a dimension with what's on its ends."""
        if one.tag == "MLIN":
            a, b, c, d = (self.at(*one.numbers[place : place + 2]) for place in (0, 2, 4, 6))
            way = math.atan2(d[1] - c[1], d[0] - c[0])
            ways = [(c, way), (d, way + math.pi)]
            found = [Line([a, b], pen)]
        else:
            x, y, radius, *angles = one.numbers
            centre, radius = self.at(x, y), radius / tables.MICROMETRES
            found = [Arc(centre, radius, *_turns(*angles[:2]), pen)]
            ways = [
                ((centre[0] + radius * math.cos(angle), centre[1] + radius * math.sin(angle)), angle + turn)
                for angle, turn in zip(angles[2:], (math.pi / 2, -math.pi / 2), strict=True)
            ]
        solid = replace(pen, dashes=())
        for number, (tip, way) in enumerate(ways):
            found += self.end(one.kind >> 4 * number & 15, tip, way + math.pi * bool(one.kind & tables.OUTSIDE),
                              one.size / tables.MICROMETRES, solid)  # fmt: skip
        return found

    def with_ends(self, one, line):
        """A line with what's at its ends, or None if that isn't where it ends or is something odd."""
        numbers, kinds = one.numbers, (one.kind & 15, one.kind >> 4 & 15)
        away = numbers[:4] != numbers[4:] if one.tag == "MLIN" else numbers[3:5] != numbers[5:]
        if away or one.kind & tables.OUTSIDE or not {*kinds} <= ENDS.keys():
            return None
        sizes = {tables.ARROW: one.size / tables.MICROMETRES, tables.DOT: 2 * tables.DOT_SIZE * self.scale}
        return replace(line, ends=tuple(map(ENDS.get, kinds)), end_sizes=tuple(sizes.get(kind, 0) for kind in kinds))

    def end(self, kind, tip, way, size, pen):
        """What's at one end, whose line goes some way from there."""
        if kind == tables.DOT:
            return [Arc(tip, tables.DOT_SIZE * self.scale, pen=pen)]
        if kind == tables.SLASH:
            return [Line([(tip[0] - size, tip[1] - size), (tip[0] + size, tip[1] + size)], pen)]
        if kind != tables.ARROW or not size:
            return []
        cos, sin, half = math.cos(way) * size, math.sin(way) * size, tables.HALF
        sides = [(tip[0] + cos - side * sin, tip[1] + sin + side * cos) for side in (half, -half)]
        return [Area([[tip, *sides]], Fill(pen.colour))]

    def dimension(self, item, one):
        """One of the program's dimensions, which has all of its lines and its text. False if something's missing."""
        line = next((member for member in one.members if member.tag in ("MLIN", "MARC")), None)
        text = next((member for member in one.members if member.tag == "TEXT"), None)
        if not line or (line.tag == "MARC") != (one.kind == raw.ANGLE):
            return False
        measure, kind = one.measure, one.kind
        if one.kind == raw.ANGLE:
            x, y, radius, _, _, *angles = line.numbers
            start, end = _turns(*angles)
            points = [(x, y)] + [
                (x + radius * math.cos(angle), y + radius * math.sin(angle))
                for angle in (start, end, (start + end) / 2)
            ]
        elif one.kind == raw.LEVEL:
            ends = line.numbers[4:6], line.numbers[6:8]
            points = [measure.first, measure.second, *ends] if measure.first != measure.second else [*ends, *ends]
        else:
            points = [measure.first, measure.second]
            if one.kind == raw.DIAMETER and _beside(points, line.numbers[4:]):
                kind, points = raw.LEVEL, [*points, line.numbers[4:6], line.numbers[6:8]]
        kind, roles = MEASURES[kind]
        item.word, item.layer = "dimension", self.layer(line)
        drawn = []
        for member in reversed(one.members):
            shapes, pieces = self.shapes(member) or ([], None)
            drawn += [
                replace(shape, layer=None if member.layer == line.layer else self.layer(member))
                for shape in (shapes if pieces is None else pieces)
            ]
        words, size = "", 0
        if text:
            whole = self.text(text, self.pen(text))[0][0]
            words, size = whole.text, whole.height
        ours = Ours(line.kind, line.size / tables.MICROMETRES, measure, one.kind)
        points = [self.at(*point) for point in points]
        item.shapes = [Dimension(kind, points, text=words, pen=self.pen(line), style=ours, roles=roles)]
        item.drawn = drawn
        return bool(size) or not text

    def text(self, one, pen):
        """A text, and each part of it if some of its letters are smaller or look different."""
        x, y, height, width, angle, slant = one.numbers
        name = letters.name_of(one.font)
        grid, size = letters.grid_of(name), height / tables.MICROMETRES
        found, long = letters.pieces(one.text, one.looks, name)
        start = {raw.CENTRE: -long / 2, raw.RIGHT: -long}.get(one.kind, 0)
        pen = replace(pen, dashes=())
        corner = self.at(x, y)
        cos, sin = math.cos(angle), math.sin(angle)

        def made(text, along, piece, align="left", length=0):
            tall = size * piece.size
            lean = slant if piece.look & raw.ITALIC else 0
            over = (along + grid.left * grid.across * piece.size * (align == "left")) * size * width
            up = piece.up * size + grid.base * grid.up * tall
            over += up * math.tan(lean)
            return Text(
                (corner[0] + over * cos - up * sin, corner[1] + over * sin + up * cos),
                text,
                name,
                grid.height * grid.up * tall,
                grid.step * grid.across * tall * width,
                angle,
                lean,
                align,
                proportional=bool(grid.gap),
                underlined=bool(piece.look & raw.UNDERLINED),
                length=length * size * width,
                pen=pen,
            )

        def visible(piece):
            """How long its letters are, without what's before the first and after the last."""
            return letters.far(piece.text, name) * piece.size - (2 * grid.left + grid.gap) * grid.across * piece.size

        def drawn(text, piece):
            """A text with the line under it, which goes from the start of its first place to the end of the last."""
            if not text.underlined:
                return [text]
            up = (piece.up - letters.UNDER * piece.size) * size
            ends = [
                (start + piece.start + far) * size * width for far in (0, letters.far(piece.text, name) * piece.size)
            ]
            line = [(corner[0] + end * cos - up * sin, corner[1] + end * sin + up * cos) for end in ends]
            return [replace(text, underlined=False), Line(line, pen)]

        if not found:
            return [made("", 0, letters.Piece("", 0))], []
        align = {raw.CENTRE: "centre", raw.RIGHT: "right"}.get(one.kind, "left")
        extra = {"left": 0, "centre": -grid.gap / 2, "right": -grid.gap - grid.left}[align] * grid.across
        first = replace(found[0], size=1, up=0)
        whole = made(letters.said(found), extra, first, align, long - (2 * grid.left + grid.gap) * grid.across)
        if len(found) == 1 and found[0].size == 1:
            return [whole], drawn(whole, first) if whole.underlined else None
        parts = [(made(piece.text, start + piece.start, piece, length=visible(piece)), piece) for piece in found]
        return [whole], [shape for part in parts for shape in drawn(*part)]


def _beside(points, tips):
    """Whether a line doesn't go from one of two points to the other."""
    pairs = list(zip(points, (tips[:2], tips[2:]), strict=True))
    return any(math.dist(a, b) > JOINED for a, b in pairs) and any(
        math.dist(a, b) > JOINED for (a, _), (_, b) in (pairs, pairs[::-1])
    )


def _turns(start, end):
    """Two angles with the second after the first, as an arc always goes anticlockwise."""
    if not (math.isfinite(start) and math.isfinite(end)):
        return 0, math.tau
    return start, start + ((end - start) % math.tau or math.tau)


def _chain(numbers, lines, pen):
    """One line for some that each go on from the one before, or None if they don't."""
    points = list(lines[0])
    order = [numbers[0]]
    if len(numbers) > 1:
        ends = [(one[:2], one[2:]) for one in numbers]
        near = [[math.dist(a, b) <= JOINED for b in ends[1]] for a in ends[0]]
        if not any(near[1]) and any(near[0]):
            points.reverse()
            order = [(*numbers[0][2:], *numbers[0][:2])]
    for one, line in zip(numbers[1:], lines[1:], strict=True):
        last = order[-1][2:]
        if math.dist(last, one[:2]) <= JOINED:
            points.append(line[1])
            order.append(one)
        elif math.dist(last, one[2:]) <= JOINED:
            points.append(line[0])
            order.append((*one[2:], *one[:2]))
        else:
            return None
    closed = len(points) > 3 and math.dist(order[0][:2], order[-1][2:]) <= JOINED
    return Line(points[:-1] if closed else points, pen, closed)
