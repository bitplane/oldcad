"""Turns a general drawing into a PC-Draft-CAD file."""

import itertools
import math
import struct
from dataclasses import replace

from oldcad.formats.pcdraftcad import document as raw
from oldcad.formats.pcdraftcad import letters, own, tables
from oldcad.formats.pcdraftcad.convert import convert
from oldcad.formats.pcdraftcad.curves import ROUND
from oldcad.formats.pcdraftcad.dimensions import ARROW, figure
from oldcad.formats.pcdraftcad.document import Document, Element, Layer, Object, Placement
from oldcad.model.shapes import Arc, Area, Conic, Dimension, Ellipse, Line, Lines, Reference, Text
from oldcad.shared import curves, native
from oldcad.shared.black_and_white import PALETTE, PAPER, in_black_and_white
from oldcad.shared.simplify import DOT, Limits, at_real_size, simplify

BIGGEST = 15000  # units that a new drawing is across or up, so that there's room around it
FEWEST = 1000  # the same, if something has to be at the nearest unit
MIDDLE = 16000  # where the middle of a new drawing goes
LEAST_SCALE = 1e-8  # as a smaller one doesn't look like a scale
WIDEST = 3000  # units for a line. Far wider ones keep the program busy for ever
LARGEST_TEXT = 65.535
LONGER = 1.02  # how much longer a text can be than it was
WHOLE = 1e-4  # how far from a whole number of degrees something can be, as there's nothing smaller
SCREEN = 4 / 3  # how much wider than high a view is
SMALLEST = 48  # units that a view is high
SEEN = 0.8  # how much of a view a new drawing takes up, as the program's panel covers some of the rest
_STYLES = {dots: number for number, dots in tables.DASHES.items() if number}


def _full(shape):
    return abs(shape.end - shape.start) >= math.tau * (1 - 1e-9)


def _keeps(thing):
    if isinstance(thing, Ellipse):
        return _full(thing) and abs(math.sin(2 * thing.angle)) < 1e-9
    if isinstance(thing, Dimension):
        return isinstance(thing.style, own.Ours)
    return isinstance(thing, Arc) or isinstance(thing, Conic) and math.isclose(thing.weight, ROUND, rel_tol=1e-6)


def _keeps_copy(symbol, place):
    """Whether a copy can be one here too. It's turned by whole degrees, and its lines stay as wide as they were."""
    turn = math.degrees(place.angle)
    if place.mirrored or abs(turn - round(turn)) > WHOLE:
        return False
    if math.isclose(place.scale[0], 1, rel_tol=1e-6):
        return True
    items = [symbol, *symbol.children]
    if any(isinstance(shape, Dimension) for item in items for shape in item.shapes):
        return False  # as it would say another size
    return not any(getattr(getattr(shape, "pen", None), "width", 0) for item in items for shape in item.picture)


LIMITS = Limits(
    program="PC-Draft-CAD",
    unit="in",
    shapes=(Line, Arc, Text, Reference),
    styles=tuple(dict.fromkeys(tables.DASHES.values())),
    in_dots=True,
    palette=PALETTE,
    paper=PAPER.rgb,
    layer_name=raw.NAME,
    text=raw.MOST_LETTERS,
    aligns=("left",),
    length_of=lambda text: letters.length_of(text) / letters.WIDTH,
    points=raw.MOST_POINTS,
    turned_arcs=False,
    wide_lines=True,
    even=True,
    nested=False,
    keeps=_keeps,
    keeps_copy=_keeps_copy,
)


class _TooFar(Exception):
    pass


class _OtherSize(Exception):
    """A dimension that would say something else, as places are only at whole units."""


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was. Anything else
    becomes a drawing, and so does a library or a text form that has changed.
    """
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    original = native.given_back(original, Document)
    if before and before == original:
        return source.to_bytes(), []
    if before and source.header and before.unit == original.unit and not original.front and not original.views:
        same = _unchanged(before, original)
        try:
            return _written(original, same, before)
        except _TooFar:
            pass  # so everything gets another scale
    try:
        return _written(original, set(), None)
    except _TooFar:
        return _written(original, set(), None, True)


def _unchanged(before, original):
    """The numbers of the objects that are as they were. A copy only is if its symbol is too."""
    were = {item.id: item for item in before.everything()}
    same = {item.id for item in original.everything() if item.id in were and were[item.id] == item}
    symbols = {symbol.id for symbol in original.symbols}
    for item in original.objects:
        if any(isinstance(shape, Reference) and shape.target not in same & symbols for shape in item.shapes):
            same.discard(item.id)
    return same


def _written(original, same, before, hidden=False, dimensions=True):
    """What's hidden only has room made for it if it's far from the rest."""
    real = at_real_size(original)
    plain, coloured = in_black_and_white(_with_widths(own.remade(real, same) if dimensions else real, same), same)
    new = simplify(plain, LIMITS, same=same)
    if coloured:
        new.note("colour-changed: Its colours are black and white, as PC-Draft-CAD's prints are")
    try:
        document = _Writer(new, same, before, hidden).run()
    except _OtherSize:
        return _written(original, same, before, hidden, False)
    return document.to_bytes(), new.notes


def _with_widths(original, same):
    """The drawing with real widths for the lines that are more than one dot across, as there's nothing else."""

    def wider(shape):
        pen = getattr(shape, "pen", None)
        if not pen or pen.width or pen.weight < 2 or isinstance(shape, (Area, Text)):
            return shape
        return replace(shape, pen=replace(pen, weight=1, width=pen.weight * DOT, on_paper=True, inside=False))

    def inside(item):
        if item.id in same:
            return item
        shapes, drawn = [wider(shape) for shape in item.shapes], item.drawn and [wider(shape) for shape in item.drawn]
        return replace(item, shapes=shapes, drawn=drawn, children=[inside(child) for child in item.children])

    objects, symbols = ([inside(item) for item in items] for items in (original.objects, original.symbols))
    return replace(original, objects=objects, symbols=symbols)


class _Grid:
    """Turns places in inches into whole units, which are all that a file has."""

    def __init__(self, scale, middle=(0, 0), corner=(0, 0)):
        self.scale, self.middle, self.corner = scale, middle, corner

    def exact(self, point):
        x, y = ((value - middle) / self.scale for value, middle in zip(point[:2], self.middle, strict=True))
        return x + self.corner[0], self.corner[1] - y

    def at(self, point):
        return tuple(map(_whole, self.exact(point)))


def _whole(value):
    if not abs(value) <= raw.FURTHEST:
        raise _TooFar
    return round(value)


class _Writer:
    def __init__(self, new, same, before, hidden=False):
        self.new, self.same = new, same
        self.source = before and before.source
        self.objects = {}  # by number
        self.symbols = {}  # the number of each, and what its places are measured with
        self.box = _box_of(new, hidden)
        self.header = self.source.header if self.source else self.new_header()
        self.grid = _Grid(self.header.scale) if self.source else _Grid(self.header.scale, self.middle, (MIDDLE, MIDDLE))

    def new_header(self):
        left, bottom, right, top = self.box
        self.middle = (left + right) / 2, (bottom + top) / 2
        size = max(right - left, top - bottom)
        if not size > 0:
            return raw.new_header()
        scale = self.scale_for(size)
        # So what's at a whole number of units stays there.
        self.middle = tuple(round(value / scale) * scale for value in self.middle)
        across, up = ((b - a) / scale / 2 for a, b in ((left, right), (bottom, top)))
        extents = MIDDLE - across, MIDDLE - up, MIDDLE + across, MIDDLE + up
        high = max(SMALLEST, 2 * up / SEEN, 2 * across / SEEN / SCREEN)
        wide = high * SCREEN
        # The panel is on the right.
        left, top = min(MIDDLE - across - wide * 0.05, raw.FURTHEST - wide), MIDDLE - high / 2
        window = left, top, left + wide, top + high
        header = raw.new_header(scale=scale, window=tuple(_whole(value) for value in window))
        header.extents = tuple(map(_whole, extents))
        return header

    def scale_for(self, size):
        """Inches in a unit. The arrows of dimensions are always as many units long, so it's one that's good for them, if
        that isn't too coarse for the rest."""
        finest = _nice_scale(size, self.new.unit)
        shapes = [shape for item in self.new.everything() for shape in item.shapes]
        heads = sorted(math.dist(shape.places[2], shape.places[4]) for shape in shapes if isinstance(shape, Dimension))
        if not heads:
            return finest
        wanted = _nice_scale(heads[len(heads) // 2] / ARROW * BIGGEST / math.sqrt(2), self.new.unit)
        places = [point for shape in shapes if not isinstance(shape, (Text, Reference)) for point in _points(shape)]
        if all(abs(value - round(value / wanted) * wanted) < 1e-3 * wanted for point in places for value in point):
            return max(finest, wanted)
        return max(finest, min(wanted, _nice_scale(size / FEWEST * BIGGEST / 2, self.new.unit)))

    def run(self):
        new = self.new
        symbols = {symbol.id: symbol for symbol in new.symbols}
        copies = {}
        for item in new.objects:
            for shape in item.shapes:
                if isinstance(shape, Reference):
                    copies.setdefault(shape.target, []).append(shape.place)
        self.kept(symbols, copies)
        for number, symbol in symbols.items():
            if number in copies and number not in self.symbols:
                self.symbol(symbol, copies[number])
        layers = {number: self.layer(layer) for number, layer in sorted(new.layers.items())}
        loose = {}
        for item in new.objects:
            number = item.layer if item.layer in layers else next(iter(layers))
            if item.id in self.same and isinstance(item.source, Placement):
                layers[number].placements.append(item.source)
                continue
            for shape in item.shapes:
                if isinstance(shape, Reference):
                    layers[number].placements.append(self.placement(shape))
                else:
                    loose.setdefault(number, []).append(shape)
        for number, shapes in loose.items():
            elements = [element for shape in shapes for element in self.elements(shape, self.grid)]
            if elements:
                self.loose(layers[number], elements)
        objects = [self.objects[number] for number in sorted(self.objects)]
        # The program fills a layer that has nothing on it with things that aren't in the drawing.
        filled = [layer for layer in layers.values() if layer.placements]
        if any(layer.name.strip(b"\0") for layer in layers.values() if not layer.placements):
            new.note("layer-lost: Layers with nothing on them were left out")
        return Document(self.header, filled, objects)

    def kept(self, symbols, copies):
        """The objects that are as they were, and the ones that their patterns need."""
        if not self.source:
            return
        numbers = {id(item): item.number or place for place, item in enumerate(self.source.objects, 1)}
        by_number = {numbers[id(item)]: item for item in reversed(self.source.objects)}
        known = {numbers[id(item)]: item.to_bytes() for item in self.source.objects}
        left = []
        for symbol in symbols.values():
            if symbol.id in self.same and isinstance(symbol.source, Object):
                data = symbol.source.to_bytes()
                number = next((number for number, other in known.items() if other == data), None)
                if number is not None:
                    self.symbols[symbol.id] = number, self.plain_grid()
                    left.append(number)
        for symbol in symbols.values():
            left += [
                child.source.pair[0]
                for child in symbol.children
                if child.id in self.same and isinstance(child.source, Element) and child.source.kind == raw.PATTERN
            ]
        while left:
            number = left.pop()
            if number in by_number and number not in self.objects:
                self.objects[number] = by_number[number]
                left += [part.pair[0] for part in by_number[number].elements if part.kind == raw.PATTERN]

    def plain_grid(self):
        return _Grid(self.header.scale)

    def free(self):
        used = max(self.objects, default=0)
        old = len(self.source.objects) if self.source else 0
        return max(used, old) + 1

    def layer(self, layer):
        name = tables.encode(layer.name)[: raw.NAME].ljust(raw.NAME + 1, b"\0")
        return Layer(name, int(layer.visible))

    def symbol(self, symbol, places):
        """A new object for a symbol, in finer units if its copies are bigger than it is."""
        grid = self.plain_grid()
        if not any(child.id in self.same for child in symbol.children):
            points = [point for child in symbol.children for shape in child.shapes for point in _points(shape)]
            left, bottom, right, top = _around(points)
            size = max(right - left, top - bottom)
            scale = self.header.scale / (max(max(place.scale) for place in places) or 1)
            scale = max(scale, size / (2 * BIGGEST))
            far = max(map(abs, (left, bottom, right, top))) / scale > 2 * BIGGEST
            origins = [self.grid.exact(place.origin) for place in places]
            far |= any(abs(value) > raw.FURTHEST for origin in origins for value in origin)
            grid = _Grid(scale, ((left + right) / 2, (bottom + top) / 2) if far else (0, 0))
        name = tables.encode(symbol.name)[: raw.NAME]
        elements = [Element(raw.POINT, (0, 0, 0, 0))] if name else []
        for child in symbol.children:
            if child.id in self.same and isinstance(child.source, Element):
                elements.append(child.source)
                continue
            for shape in child.shapes:
                elements += self.elements(shape, grid)
        number = self.free()
        self.objects[number] = Object(name.ljust(raw.NAME + 1, b"\0"), number, raw.box_of(elements), elements)
        self.symbols[symbol.id] = number, grid

    def placement(self, shape):
        number, grid = self.symbols[shape.target]
        x, y = self.grid.at(shape.place.point(grid.middle))
        size = shape.place.scale[0] * grid.scale / self.header.scale
        return Placement(x, y, size, round(math.degrees(shape.place.angle)) % 360, number)

    def loose(self, layer, elements):
        """An object without a name for what isn't in any, from its top left corner."""
        left, top, _, _ = raw.box_of(elements)
        moved = [_moved(element, -left, -top) for element in elements]
        number = self.free()
        self.objects[number] = Object(number=number, box=raw.box_of(moved), elements=moved)
        layer.placements.append(Placement(left, top, 1.0, 0, number))

    # Shapes.

    def elements(self, shape, grid):
        """What a shape is in the file. What had the colour of the paper isn't in it, as nobody saw it."""
        if isinstance(shape, Text):
            return self.text(shape, grid) if shape.pen.colour != PAPER else []
        pen = shape.pen
        if pen.colour == PAPER:
            return []
        width = max(1, round(min(WIDEST + 1, pen.width / self.header.scale)))
        if width > WIDEST:
            self.new.note("width-changed: A line is narrower, as it was too wide for PC-Draft-CAD")
            width = WIDEST
        style = _STYLES.get(pen.dots, 1), width
        if isinstance(shape, Lines):
            return [part for points in shape.lines for part in self.line(Line(points, pen), grid, style)]
        if isinstance(shape, Line):
            return self.line(shape, grid, style)
        if isinstance(shape, Conic):
            a, corner, b = (grid.at(point) for point in (shape.start, shape.corner, shape.end))
            return [Element(raw.CURVE, (*a, *b), struct.pack("<2h", *corner), *style)]
        if isinstance(shape, Dimension):
            return [self.dimension(shape, grid)]
        x, y = grid.exact(shape.centre)
        if isinstance(shape, Ellipse):
            across, up = (abs(radius) / grid.scale for radius in shape.radii)
            across, up = (across, up) if abs(math.sin(shape.angle)) < 0.5 else (up, across)
            corners = x - across, y - up, x + across, y + up
            return [Element(raw.ELLIPSE, tuple(map(_whole, corners)), style=style[0], width=style[1])]
        radius = shape.radius / grid.scale
        if _full(shape):
            numbers = tuple(map(_whole, (x, y))), max(1, _whole(radius))
            (x, y), radius = numbers
            return [Element(raw.CIRCLE, (x, y, _whole(x + radius), y), style=style[0], width=style[1])]
        least = 0 if grid is self.grid else -raw.FURTHEST
        if not all(least <= value <= raw.FURTHEST for value in (x, y, x - radius, x + radius, y - radius, y + radius)):
            # It's a small part of a circle that's too big.
            self.new.note("curve-changed: A shallow arc became short lines")
            points = curves.flatten(shape, grid.scale / 2)
            pieces = [points[at : at + raw.MOST_POINTS] for at in range(0, len(points) - 1, raw.MOST_POINTS - 1)]
            return [part for piece in pieces for part in self.line(Line(piece, pen), grid, style)]
        return self.arc(shape, (x, y), radius, style)

    def arc(self, shape, centre, radius, style):
        """It goes clockwise, so it starts where one of ours that goes the other way ends."""
        first, last = max(shape.start, shape.end), min(shape.start, shape.end)
        x, y = map(_whole, centre)
        edge = _whole(x + radius * math.cos(first)), _whole(y - radius * math.sin(first))
        if edge == (x, y):
            return []
        return [Element(raw.ARC, (x, y, *edge), struct.pack("<f", first - last), *style)]

    def line(self, shape, grid, style):
        points = [grid.at(point) for point in curves.flatten(shape, 0)]
        points = points[:1] + [b for a, b in itertools.pairwise(points) if a != b]
        if len(points) == 1:
            points.append((points[0][0] + 1, points[0][1]))  # as the program doesn't show a line without a length
        if len(points) == 2:
            return [Element(raw.LINE, (*points[0], *points[1]), style=style[0], width=style[1])]
        if len(points) == 5 and points[0] == points[-1] and _is_box(points):
            return [Element(raw.BOX, (*points[0], *points[2]), style=style[0], width=style[1])]
        return [Element.along(raw.JOINED, points, *style)] if points else []

    def dimension(self, shape, grid):
        first, second, line, high, _ = shape.places
        upright = shape.kind == "vertical"
        size = round(math.dist(line, high) / letters.HEIGHT / grid.scale * raw.UNITS_OF_TEXT)
        size = max(1, min(round(LARGEST_TEXT * raw.UNITS_OF_TEXT), size))
        a, b = grid.at(first), grid.at(second)
        if figure((b[upright] - a[upright]) * grid.scale, upright) != shape.style.said:
            raise _OtherSize
        return Element(raw.UP if upright else raw.ACROSS, (*a, *b), style=size, width=grid.at(line)[not upright])

    def text(self, shape, grid):
        said = shape.text.rstrip()
        if not said.strip() or shape.height <= 0:
            return []
        size = shape.height / letters.HEIGHT
        usual = letters.length_of(said) * size
        if shape.length and usual > shape.length * LONGER:
            size *= shape.length * LONGER / usual
            self.new.note("text-changed: Some texts are smaller, as PC-Draft-CAD's letters are wider")
        thousandths = round(size / grid.scale * raw.UNITS_OF_TEXT)
        if not 1 <= thousandths <= LARGEST_TEXT * raw.UNITS_OF_TEXT:
            self.new.note("text-changed: A text has the nearest size there is")
            thousandths = max(1, min(round(LARGEST_TEXT * raw.UNITS_OF_TEXT), thousandths))
        turn = math.degrees(shape.angle)
        if abs(turn - round(turn)) > 0.01:
            self.new.note("text-changed: A text is turned by whole degrees")
        on = letters.MIDDLE * thousandths / raw.UNITS_OF_TEXT * grid.scale
        x, y = shape.position[:2]
        x, y = grid.at((x + on * math.cos(shape.angle), y + on * math.sin(shape.angle)))
        return [Element.lettering(x, y, said.encode("ascii", "replace"), thousandths, round(turn) % 360)]


def _is_box(points):
    (ax, ay), (bx, by), (cx, cy), (dx, dy), _ = points
    return (ay == by and bx == cx and cy == dy and dx == ax) or (ax == bx and by == cy and cx == dx and dy == ay)


def _moved(element, across, up):
    """An element somewhere else."""

    def there(x, y):
        return _whole(x + across), _whole(y + up)

    if element.path:
        path = [there(*point) for point in element.path]
        return replace(element, numbers=(*path[0], *element.numbers[2:]), path=path)
    first, second = element.points
    second = second if element.kind == raw.TEXT else there(*second)
    if element.kind in raw.DIMENSIONS:
        element = replace(element, width=_whole(element.width + (up if element.kind == raw.ACROSS else across)))
    extra = struct.pack("<2h", *there(*element.pair)) if element.kind == raw.CURVE else element.extra
    return replace(element, numbers=(*there(*first), *second), extra=extra)


def _nice_scale(size, unit):
    """Inches in a unit, so that something this big fits."""
    least = max(size / BIGGEST, LEAST_SCALE)
    steps = [raw.USUAL_SCALE * 2.0**power for power in range(-40, 60)]
    if unit != "in":
        steps = [step * 10.0**power / 25.4 for power in range(-12, 12) for step in (1, 2, 5)]
    return next((step for step in steps if step >= least), steps[-1])


def _points(shape):
    if isinstance(shape, Text):
        (x, y), angle = shape.position[:2], shape.angle
        along = shape.length or letters.length_of(shape.text) * shape.height / letters.HEIGHT
        ends = [(x, y), (x + along * math.cos(angle), y + along * math.sin(angle))]
        return ends + [(a - shape.height * math.sin(angle), b + shape.height * math.cos(angle)) for a, b in ends]
    if isinstance(shape, Arc) and not _full(shape):
        return [point[:2] for point in curves.flatten(shape, shape.radius / 1000)]
    if isinstance(shape, (Arc, Ellipse)):
        (x, y), reach = shape.centre[:2], shape.radius if isinstance(shape, Arc) else max(shape.radii)
        return [(x - reach, y - reach), (x + reach, y + reach)]
    if isinstance(shape, Conic):
        return [shape.start, shape.corner, shape.end]
    if isinstance(shape, Dimension):
        return shape.places[:3]
    return [point[:2] for points in (shape.lines if isinstance(shape, Lines) else [shape.places]) for point in points]


def _around(points):
    if not points:
        return 0, 0, 0, 0
    xs, ys = zip(*points, strict=True)
    return min(xs), min(ys), max(xs), max(ys)


def _box_of(new, hidden):
    """The left, bottom, right and top of all that's seen, or of all there is, in inches."""
    points = []
    for found in new.walk(hidden):
        if not isinstance(found.shape, Reference):
            some = _points(found.shape)
            points += [found.place.point(point)[:2] for point in some] if found.place else some
    return _around(points)
