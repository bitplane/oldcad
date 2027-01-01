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
from oldcad.shared.simplify import DOT, Limits, at_real_size, simplify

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
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source, tolerant=True) if source else None
    if source:
        original = _without_files(original)
        # What there is to say about it depends on which files were found.
        if replace(before, notes=original.notes) == original:
            return source.to_bytes(), []
    limits = replace(LIMITS, unit=original.unit if original.unit in _codes() else "mm")
    same = []
    if source:
        symbols = {shape.name for item in before.everything() for shape in item.shapes if isinstance(shape, Reference)}
        limits.keeps = lambda shape: _is_ours(shape, symbols) or LIMITS.keeps(shape)
        if source.is_symbol and not original.unit:
            limits.unit = ""
        if before.unit == original.unit:
            were = {item.id: item for item in before.objects}
            same = [item.id for item in original.objects if were.get(item.id) == item and item.layer in range(LAYERS)]
    new = simplify(at_real_size(original), limits, same=same)
    return _Writer(new, source, before, set(same)).run(), new.notes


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
    if not isinstance(shape, BSpline) or shape.degree != 3 or shape.knots or shape.weights or len(shape.points) < 4:
        return False
    points = shape.points
    size = max(math.dist(points[0], point) for point in points)
    ends = points[:3], points[:-4:-1]
    return all(math.dist(a, (2 * b[0] - c[0], 2 * b[1] - c[1])) <= ROUND * size for a, b, c in ends)


def _length(text):
    """How long a text is in the letters that are used for it, in widths of one."""
    font = lettering.KNOWN[FONT]
    return max(0, (len(text) - 1) * font.step + font.width) / font.width


class _Writer:
    def __init__(self, new, source, before, same):
        self.new, self.source, self.before, self.same = new, source, before, same
        name, self.size = tables.UNITS.get(source.unit, ("", 1)) if source else ("", 1)
        self.keeps_unit = name == new.unit
        self.size = 1 / self.size if self.keeps_unit else 1

    def run(self):
        new, source = self.new, self.source
        layers = {number: Layer(number, _coded(layer.name)) for number, layer in sorted(new.layers.items())}
        for number, layer in new.layers.items():
            layers[number].state = int(layer.visible)
        if source:
            for old in source.layers:
                mine = layers.get(old.number)
                if mine and mine.name == old.name and bool(mine.state) == bool(old.state):
                    mine.state, mine.lines = old.state, old.lines
        for item in new.objects:
            for number, element in self.elements(item):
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
            if not self.keeps_unit and len(settings) > raw.UNIT:
                settings[raw.UNIT] = b"%d" % _codes()[new.unit]
            end = source.end or [raw.END, b""]
            return Document(source.start, settings, source.views, list(layers.values()), end).to_bytes()
        settings = list(SETTINGS)
        settings[raw.UNIT] = b"%d" % _codes()[new.unit]
        edges = [b"%.6f" % edge for edge in _area(layers.values())]
        start = [*raw.DRAWING, b"%d" % CREATED, b"None", *edges, b"PREFS"]
        return Document(start, settings, [], list(layers.values())).to_bytes()

    def elements(self, item):
        """Pairs of a layer and an element, for an object that's been cut down to what there is."""
        if item.id in self.same:
            return [(item.layer, item.source)]
        layer = item.layer if item.layer is not None else min(self.new.layers)
        found = [
            (number, element)
            for shape in item.shapes
            for number in [layer if shape.layer is None else shape.layer]
            for element in self.shape(shape, number)
        ]
        for child in item.children:
            child.layer = layer if child.layer is None else child.layer
            found += self.elements(child)
        if len(found) < 2:
            return found
        if len({number for number, _ in found}) > 1:
            self.new.note("group-changed: A group with things on several layers came apart")
            return found
        return [(found[0][0], _group([element for _, element in found]))]

    def shape(self, shape, layer):
        if isinstance(shape, Text):
            return self.text(shape, layer)
        if isinstance(shape, Reference):
            if shape.place.x != (1, 0, 0) or shape.place.y != (0, 1, 0):
                self.new.note(
                    "symbol-changed: A symbol is level and at its own size, as MagnifiCAD 1.2 can't turn or scale one"
                )
            looks = {"colour": self.colour(shape.colour, layer), "text": _coded(shape.name)}
            return [Element(raw.INSERT, (1, 0), points=self.points([shape.place.origin]), **looks)]
        if isinstance(shape, Marker):
            colour = self.colour(self.new.layers[layer].colour, layer)
            return [Element(raw.POINT, colour=colour, points=self.points([point])) for point in shape.points]
        if isinstance(shape, Area):
            return self.area(shape, layer)
        look = self.look(shape.pen, layer)
        if isinstance(shape, Ellipse):
            radii = shape.radii[::-1] if abs(math.sin(shape.angle)) > 0.5 else shape.radii
            x, y = shape.centre[:2]
            corner = x + radii[0], y + radii[1]
            sizes = tuple(abs(radius) * self.size for radius in radii)
            return [Element(raw.ELLIPSE, sizes, points=self.points([(x, y), corner]), **look)]
        if isinstance(shape, Arc):
            return [self.arc(shape, look)]
        if isinstance(shape, BSpline):
            return [Element(raw.CURVE, points=self.points(shape.points[1:-1]), **look)]
        if len(shape.points) == 2:
            return [Element(raw.LINE, points=self.points(shape.points), **look)]
        return [Element(raw.POLYLINE, (int(shape.closed), 0), points=self.points(shape.points), **look)]

    def arc(self, shape, look):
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
            return [self.polygon(corners, **{**look, "fill": fill})]
        pieces = [corners]
        if len(corners) > FILLED_CORNERS:
            self.new.note(
                f"fill-changed: An area with more than {FILLED_CORNERS} corners was cut up, as it would be empty"
            )
            pieces = [piece for piece in geometry.cut_up(corners, FILLED_CORNERS) if len(piece) > 2]
        found = [self.polygon(piece, **inside) for piece in pieces]
        if look:
            line = Line(edge, shape.pen, not shape.open) if isinstance(edge, list) else replace(edge, pen=shape.pen)
            found += self.shape(line, layer)
        return [_group(found)] if len(found) > 1 else found

    def polygon(self, corners, **look):
        return Element(raw.POLYLINE, (1, 0), points=self.points(corners), **look)

    def text(self, shape, layer):
        """A text as lines, since the program stops when it opens a drawing that has a real one."""
        if not shape.text.strip():
            return []
        self.new.note("text-changed: A text became lines, as MagnifiCAD 1.2 can't open a drawing with a text in it")
        letters = lettering.KNOWN[FONT].letters
        text = "".join(nearest(letter, letters) for letter in shape.text)
        if text != shape.text:
            self.new.note("text-changed: Some of the letters became the nearest ones that there are lines for")
        lines = lettering.lines(replace(shape, text=text, font=FONT)).lines
        look = self.look(replace(shape.pen, weight=1, width=0, dots=()), layer)
        kinds = (raw.LINE if len(points) == 2 else raw.POLYLINE for points in lines)
        found = [Element(kind, points=self.points(points), **look) for kind, points in zip(kinds, lines, strict=True)]
        return [_group(found)] if len(found) > 1 else found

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
