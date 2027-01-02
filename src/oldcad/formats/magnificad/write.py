"""Turns a general drawing into a MagnifiCAD 1.2 file."""

import math
from dataclasses import replace

from oldcad.formats.magnificad import document as raw
from oldcad.formats.magnificad import tables
from oldcad.formats.magnificad.convert import FILLED_CORNERS, convert
from oldcad.formats.magnificad.document import Document, Element, Layer
from oldcad.model.shapes import BY_LAYER, Arc, Area, BSpline, Ellipse, Line, Marker, Reference, Text
from oldcad.shared import curves, geometry, lettering
from oldcad.shared.fonts.risccad import FONT
from oldcad.shared.lettering import nearest
from oldcad.shared.simplify import DOT, Limits
from oldcad.shared.writer import Writer

LAYERS = 10000  # that there's room for on the screen
CREATED = 567993600  # the start of 1996, in seconds since that of 1978
SETTINGS = [b"0", b"0", b"10.000000", b"1", b"3", b"100", b"0", b"0", b"0", b"0", b"1"]
MOST = 100  # elements that a copy of the program that isn't registered can open
BORDER = 0.05  # around a new drawing, as a part of its size
ROUND = 1e-4  # how far something can be from a place and still be at it, as a part of its size

LIMITS = Limits(
    program="MagnifiCAD 1.2",
    unit="mm",
    shapes=(Arc, Area, Line, Marker, Text),
    styles=tables.DASHES,
    in_dots=True,
    weights=tables.WEIGHTS,
    fills=tables.FILLS,
    palette=tables.COLOURS,
    paper=tables.COLOURS[tables.WHITE],
    layers=LAYERS,
    first_layer=0,
    layer_name=99,
    letters="latin-1",
    length_of=lambda text: _length(text),
    points=5000,
    slants=True,
    mirrored_text=True,
    underlines=True,
    wide_pens=True,
    several=True,
    groups=True,
    furthest=1e9,
    keeps=lambda shape: _is_level(shape) or _is_curve(shape),
    keeps_fill=lambda fill: replace(fill, colour=BY_LAYER) in tables.FILLS,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was. A symbol
    file stays one, and anything else becomes a drawing.
    """
    return _Writer(original).run()


def _without_files(original):
    """The drawing with only the names of the symbols that came from other files, like in its own file."""
    files = {symbol.id for symbol in original.symbols if isinstance(symbol.source, Document)}
    if not files:
        return original

    def plain(item):
        shapes = [
            replace(shape, target=None) if isinstance(shape, Reference) and shape.target in files else shape
            for shape in item.shapes
        ]
        return replace(item, shapes=shapes, children=[plain(child) for child in item.children])

    symbols = [plain(symbol) for symbol in original.symbols if symbol.id not in files]
    return replace(original, objects=[plain(item) for item in original.objects], symbols=symbols)


def _codes():
    return {name: code for code, (name, size) in tables.UNITS.items() if size == 1}


def _is_ours(shape, symbols):
    """Whether it's a symbol that the drawing had, which is in a file of its own."""
    return isinstance(shape, Reference) and shape.target is None and shape.name in symbols


def _is_level(shape):
    """Whether it's a whole ellipse that isn't turned, or is turned by a right angle."""
    whole = isinstance(shape, Ellipse) and abs(shape.end - shape.start) >= math.tau * (1 - 1e-9)
    return whole and abs(math.sin(2 * shape.angle)) < 1e-6


def _is_curve(shape):
    """Whether it's a curve that starts and ends the way that the program's do."""
    if not isinstance(shape, BSpline) or shape.degree != 3 or shape.knots or shape.weights or len(shape.places) < 4:
        return False
    points = shape.places
    size = max(math.dist(points[0], point) for point in points)
    ends = points[:3], points[:-4:-1]
    return all(math.dist(a, (2 * b[0] - c[0], 2 * b[1] - c[1])) <= ROUND * size for a, b, c in ends)


def _length(text):
    """How long a text is in the letters that are used for it, in widths of one."""
    font = lettering.KNOWN[FONT]
    return max(0, (len(text) - 1) * font.step + font.width) / font.width


class _Writer(Writer):
    """Each thing that it puts in the file goes with the number of its layer."""

    document = Document

    def __init__(self, original):
        super().__init__(original)
        if isinstance(self.original.source, Document):
            self.original = _without_files(self.original)

    def convert(self, source):
        # What there is to say about it depends on which files were found.
        return replace(convert(source, tolerant=True), notes=self.original.notes)

    def begin(self):
        unit, source = self.original.unit, self.source
        self.limits = replace(LIMITS, unit=unit if unit in _codes() else "mm")
        if source:
            items = self.before.everything()
            symbols = {shape.name for item in items for shape in item.shapes if isinstance(shape, Reference)}
            self.limits.keeps = lambda shape: _is_ours(shape, symbols) or LIMITS.keeps(shape)
            if source.is_symbol and not unit:
                self.limits.unit = ""

    def unchanged(self):
        if self.before.unit != self.original.unit:
            return {}
        known = {item.id for item in self.original.objects if item.layer in range(LAYERS)}
        return {number: element for number, element in super().unchanged().items() if number in known}

    def file(self):
        new, source = self.new, self.source
        name, size = tables.UNITS.get(source.unit, ("", 1)) if source else ("", 1)
        keeps_unit = name == new.unit
        self.size = 1 / size if keeps_unit else 1
        layers = {number: Layer(number, _coded(layer.name)) for number, layer in sorted(new.layers.items())}
        for number, layer in new.layers.items():
            layers[number].state = int(layer.visible)
        for old in source.layers if source else []:
            mine = layers.get(old.number)
            if mine and mine.name == old.name and bool(mine.state) == bool(old.state):
                mine.state, mine.lines = old.state, old.lines
        for number, element in self.made(new.objects):
            layers[number].elements.append(element)
        if any(_has_text(layer.elements) for layer in layers.values()):
            new.note("file-info: MagnifiCAD 1.2 can't open its own drawings again if they have a text in them")
        count = sum(len(layer.elements) for layer in layers.values())
        if source and source.is_symbol:
            end = source.end or [raw.END, b""]
            return Document(source.start, layers=list(layers.values()), end=end, is_symbol=True).to_bytes()
        if count > MOST:
            new.note(
                f"file-info: There are {count} elements, and MagnifiCAD 1.2 only opens {MOST} if it isn't registered"
            )
        if source:
            settings = list(source.settings)
            if not keeps_unit and len(settings) > raw.UNIT:
                settings[raw.UNIT] = b"%d" % _codes()[new.unit]
            end = source.end or [raw.END, b""]
            return Document(source.start, settings, source.views, list(layers.values()), end).to_bytes()
        settings = list(SETTINGS)
        settings[raw.UNIT] = b"%d" % _codes()[new.unit]
        edges = [b"%.6f" % edge for edge in _area(layers.values())]
        start = [*raw.DRAWING, b"%d" % CREATED, b"None", *edges, b"PREFS"]
        return Document(start, settings, [], list(layers.values())).to_bytes()

    def keep(self, item, layer):
        self.found.append((item.layer, self.same[item.id]))

    def put(self, item, layer=None):
        super().put(item, min(self.new.layers) if layer is None else layer)

    def whole(self, item, made):
        """A group, if it's more than one thing."""
        if len(made) < 2:
            return made
        if len({number for number, _ in made}) > 1:
            self.new.note("group-changed: A group with things on several layers came apart")
            return made
        return [(made[0][0], _group([element for _, element in made]))]

    def add(self, layer, *elements):
        """Puts elements on a layer, in a group if they're more than one."""
        if elements:
            self.found.append((layer, _group(list(elements)) if len(elements) > 1 else elements[0]))

    def reference(self, shape, layer):
        if shape.place.x != (1, 0, 0) or shape.place.y != (0, 1, 0):
            self.new.note(
                "symbol-changed: A symbol is level and at its own size, as MagnifiCAD 1.2 can't turn or scale one"
            )
        looks = {"colour": self.colour(shape.colour, layer), "text": _coded(shape.name)}
        self.add(layer, Element(raw.INSERT, (1, 0), points=self.points([shape.place.origin]), **looks))

    def marker(self, shape, layer):
        colour = self.colour(self.new.layers[layer].colour, layer)
        for point in shape.places:
            self.add(layer, Element(raw.POINT, colour=colour, points=self.points([point])))

    def path(self, shape, layer):
        self.add(layer, self.drawn(shape, layer))

    round = path

    def drawn(self, shape, layer):
        """The element for a line or a curve."""
        look = self.look(shape.pen, layer)
        if isinstance(shape, Ellipse):
            radii = shape.radii[::-1] if abs(math.sin(shape.angle)) > 0.5 else shape.radii
            x, y = shape.centre[:2]
            corner = x + radii[0], y + radii[1]
            sizes = tuple(abs(radius) * self.size for radius in radii)
            return Element(raw.ELLIPSE, sizes, points=self.points([(x, y), corner]), **look)
        if isinstance(shape, Arc):
            return self.part(shape, look)
        if isinstance(shape, BSpline):
            return Element(raw.CURVE, points=self.points(shape.places[1:-1]), **look)
        if len(shape.places) == 2:
            return Element(raw.LINE, points=self.points(shape.places), **look)
        return Element(raw.POLYLINE, (int(shape.closed), 0), points=self.points(shape.places), **look)

    def part(self, shape, look):
        """A circle, or a part of one."""
        start, end = sorted((shape.start, shape.end))
        x, y = shape.centre[:2]
        first, last = (
            (x + shape.radius * math.cos(angle), y + shape.radius * math.sin(angle)) for angle in (start, end)
        )
        if end - start >= math.tau * (1 - 1e-9):
            return Element(raw.CIRCLE, (shape.radius * self.size, 0), points=self.points([(x, y), first]), **look)
        points = self.points([(x, y), first, last])
        return Element(raw.ARC, (math.degrees(end - start), 0), points=points, **look)

    def area(self, shape, layer):
        """A filled polygon, and its edge if that's anything else."""
        edge = shape.boundaries[0]
        corners = edge if isinstance(edge, list) else _corners(edge)
        if corners is not edge:
            self.new.note(
                "fill-changed: A filled curve has corners, as MagnifiCAD 1.2 only fills between straight lines"
            )
        fill = self.number(shape.fill)
        colour = self.colour(shape.fill.colour, layer)
        inside = {"colour": colour, "fill": fill, "dashes": tables.BARE}
        look = self.look(shape.pen, layer) if shape.pen else None
        if look and look["colour"] == colour and corners is edge and len(corners) <= FILLED_CORNERS and not shape.open:
            self.add(layer, self.polygon(corners, **{**look, "fill": fill}))
            return
        pieces = [corners]
        if len(corners) > FILLED_CORNERS:
            self.new.note(
                f"fill-changed: An area with more than {FILLED_CORNERS} corners was cut up, as it would be empty"
            )
            pieces = [piece for piece in geometry.cut_up(corners, FILLED_CORNERS) if len(piece) > 2]
        found = [self.polygon(piece, **inside) for piece in pieces]
        if look:
            line = Line(edge, shape.pen, not shape.open) if isinstance(edge, list) else replace(edge, pen=shape.pen)
            found.append(self.drawn(line, layer))
        self.add(layer, *found)

    def polygon(self, corners, **look):
        return Element(raw.POLYLINE, (1, 0), points=self.points(corners), **look)

    def text(self, shape, layer):
        """A text as lines, since the program stops when it opens a drawing that has a real one."""
        self.new.note("text-changed: A text became lines, as MagnifiCAD 1.2 can't open a drawing with a text in it")
        letters = lettering.KNOWN[FONT].letters
        text = "".join(nearest(letter, letters) for letter in shape.text)
        if text != shape.text:
            self.new.note("text-changed: Some of the letters became the nearest ones that there are lines for")
        lines = lettering.lines(replace(shape, text=text, font=FONT)).lines
        look = self.look(replace(shape.pen, weight=1, width=0, dots=()), layer)
        kinds = (raw.LINE if len(points) == 2 else raw.POLYLINE for points in lines)
        self.add(
            layer,
            *(Element(kind, points=self.points(points), **look) for kind, points in zip(kinds, lines, strict=True)),
        )

    def points(self, points):
        return [(point[0] * self.size, point[1] * self.size) for point in points]

    def look(self, pen, layer):
        near = {found: bits for bits, found in zip(tables.STYLES, tables.DASHES, strict=True)}
        weight = pen.weight
        if pen.width:
            self.new.note("width-changed: The widths of its lines became dots of the screen, from 1 to 4")
            weight = pen.width / DOT
        weight = min(max(round(weight), tables.WEIGHTS[0]), tables.WEIGHTS[-1])
        return {"colour": self.colour(pen.colour, layer), "dashes": near[tuple(pen.dots)], "weight": weight}

    def colour(self, colour, layer):
        if colour.number is None:
            colour = self.new.layers[layer].colour
        return colour.number % len(tables.COLOURS)

    def number(self, fill):
        plain = [replace(one, colour=fill.colour) for one in tables.FILLS]
        return plain.index(replace(fill, back=None)) + 1


def _group(members):
    return Element(raw.GROUP, dashes=tables.SOLID, colour=members[0].colour, members=members)


def _corners(edge):
    """Enough corners around a circle to look round, and no more than can be filled."""
    if isinstance(edge, BSpline):
        size = max(math.dist(edge.points[0], point) for point in edge.points)
    else:
        size = edge.radius if isinstance(edge, Arc) else max(edge.radii)
    points = curves.flatten(edge, size * (1 - math.cos(math.pi / (FILLED_CORNERS - 7))))
    return points[:-1] if math.dist(points[0], points[-1]) < 1e-6 * size else points


def _coded(text):
    return text.replace("\n", " ").encode("latin-1", "replace")


def _has_text(elements):
    left = list(elements)
    while left:
        element = left.pop()
        if element.kind == raw.TEXT:
            return True
        left += element.members
    return False


def _area(layers):
    """The left, right, bottom and top of a work area with room for everything."""
    points, left = [], [element for layer in layers for element in layer.elements]
    while left:
        element = left.pop()
        left += element.members
        points += element.points
        if element.kind in (raw.CIRCLE, raw.ELLIPSE, raw.ARC):
            (x, y), across, up = element.points[0], *element.sizes
            if element.kind == raw.ARC:
                across = up = math.dist(*element.points[:2])
            elif element.kind == raw.CIRCLE:
                up = across
            points += [(x - across, y - up), (x + across, y + up)]
    if not points:
        return 0, 572, 0, 350
    xs, ys = zip(*points, strict=True)
    more = max(max(xs) - min(xs), max(ys) - min(ys)) * BORDER or 1
    return min(xs) - more, max(xs) + more, min(ys) - more, max(ys) + more
