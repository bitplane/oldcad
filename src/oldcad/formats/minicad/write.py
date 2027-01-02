"""Turns a general drawing into a MiniCAD+ file.

A drawing that came from one keeps its settings, and whatever hasn't changed keeps its records.
"""

import itertools
import math
import struct
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.minicad import document as raw
from oldcad.formats.minicad import settings, tables
from oldcad.formats.minicad.convert import convert, pulled, through
from oldcad.formats.minicad.document import Document, Record
from oldcad.model import drawing
from oldcad.model.shapes import (
    Arc,
    Area,
    Bezier,
    Dimension,
    Ellipse,
    Line,
    Marker,
    Outline,
    Pen,
    Place,
    Reference,
    Table,
    Text,
)
from oldcad.model.solids import SOLIDS, Mesh
from oldcad.shared import curves, parts
from oldcad.shared.facing import has_depth, way_to_face
from oldcad.shared.macfile import MacFile
from oldcad.shared.simplify import Limits, simplify

GENEVA = 3
MOST_STEPS = (1 << 31) - 1
ROOM = 50000000  # steps across a drawing that was in a big unit, before it gets one too
MOST_ROOM = 1 << 30  # and across any other
MOST_POINTS = 4000  # in a polygon
MOST_CORNERS = 2000  # in a mesh
MOST_LINES = 200  # with arrows at the ends of them all
MOST_PAGES = 10  # across or down, for a drawing at its own scale
MARGIN = 36  # points around a drawing whose scale isn't known
SCALES = [step * 10**power for power in range(-6, 9) for step in (1, 2, 2.5, 5)]
FEET = (1 / 8, 1 / 4, 1 / 2, 1, 2, 4, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 384, 600, 1200, 2400, 4800, 12000)
ENGLISH = ("in", "ft", "yd", "mi")
HIDDEN = "Hidden"  # the class for what's hidden on its own
BLACK, WHITE = tables.colour(255), tables.colour(0)
PATTERNS = {number: tables.fill(number, 255, 0) for number in (tables.BLACK, *range(3, tables.LAST + 1))}


def keeps(thing):
    """Whether something odd can stay as it is: an oval, an arc of whole degrees, a rounded box or a smooth polygon."""
    if isinstance(thing, (Arc, Ellipse)):
        if isinstance(thing, Ellipse) and thing.angle:
            return False
        turn = math.degrees(thing.end - thing.start)
        whole = all(abs(value - round(value)) < 1e-6 for value in (math.degrees(thing.start), turn))
        return abs(turn) >= 360 * (1 - 1e-9) or whole and round(turn) != 0
    if isinstance(thing, Outline):
        return _rounded_box(thing) is not None or _wedge(thing) is not None
    if isinstance(thing, Pen):
        return _pattern_of(thing.name) > 0
    return isinstance(thing, Bezier) and _smooth(thing) is not None


def _pieces(item, known, deep=0):
    """Every shape that's in an object, and in the symbols that it has."""
    for shape in item.picture:
        yield shape
        if isinstance(shape, Reference) and shape.target in known and deep < drawing.DEEPEST:
            yield from _pieces(known[shape.target], known, deep + 1)
    for child in item.children:
        yield from _pieces(child, known, deep + 1)


def _keeps_copy(known):
    """A test for whether the program shows a copy of a symbol as it should be.

    It ignores what size the copy is. It leaves text out if the copy is turned, gets arcs wrong
    if it's mirrored, and doesn't mirror one at all that's only upside down.
    """

    seen = {}

    def holds(item):
        if item.id not in seen:
            found = list(itertools.islice(_pieces(item, known), drawing.MOST_SEEN))
            text = any(isinstance(shape, (Dimension, Table, Text)) for shape in found)
            seen[item.id] = text, any(map(_has_arc, found))
        return seen[item.id]

    def keeps_copy(item, place):
        if not place.level or any(abs(size - 1) > 1e-6 for size in place.scale):
            return False
        if not place.mirrored and abs(place.angle) < 1e-6:
            return True
        text, arcs = holds(item)
        return not text and (not place.mirrored or abs(place.angle) > 1e-6 and not arcs)

    return keeps_copy


def _has_arc(shape):
    edges = shape.boundaries if isinstance(shape, Area) else [shape]
    pieces = [part for edge in edges for part in (edge.parts if isinstance(edge, Outline) else [edge])]
    return any(isinstance(part, (Arc, Ellipse)) and abs(part.end - part.start) < math.tau - 1e-9 for part in pieces)


LIMITS = Limits(
    program="MiniCAD+",
    unit="",
    shapes=(Area, Line, Marker, Reference, Text),
    styles=tables.STYLES,
    weights=tuple(range(1, 19)),
    fills=tuple(PATTERNS.values()),
    palette=tables.COLOURS,
    paper=(255, 255, 255),
    layers=1000,
    layer_name=settings.LAYER_LETTERS,
    letters="mac_roman",
    length_of=len,
    points=MOST_POINTS,
    slants=(0, tables.SLANT),
    mirrored_text=True,
    turned_text=(0, 90, 180, 270),
    underlines=True,
    bold=True,
    wide_pens=True,
    ends=True,
    in_dots=True,
    several=True,
    groups=True,
    keeps=keeps,
)


def _rounded_box(shape):
    """The box of a rounded rectangle, and how far its corners go across and up."""
    corners = [part for part in shape.parts if isinstance(part, (Arc, Ellipse))]
    if len(corners) != 4 or len(shape.parts) != 8:
        return None
    radii = [(part.radius,) * 2 if isinstance(part, Arc) else part.radii for part in corners]
    xs, ys = zip(*(part.centre[:2] for part in corners), strict=True)
    across, up = radii[0]
    box = min(xs) - across, min(ys) - up, max(xs) + across, max(ys) + up
    size = max(box[2] - box[0], box[3] - box[1])
    known = parts.rounded(box, across, up, shape.pen).parts
    ours, theirs = (
        [curves.flatten(part, size)[0] for part in found if not isinstance(part, Line)] for found in (known, corners)
    )
    if not all(any(math.dist(a, b[:2]) < size * 1e-6 for b in theirs) for a in ours):
        return None
    return box, across, up


def _wedge(shape):
    """The arc of an outline that goes from the middle of an arc to its ends."""
    arcs = [part for part in shape.parts if isinstance(part, (Arc, Ellipse))]
    lines = [part for part in shape.parts if isinstance(part, Line)]
    if len(arcs) != 1 or len(shape.parts) != 3 or len(lines) != 2 or not keeps(arcs[0]):
        return None
    ends = [line.points for line in lines]
    middle = arcs[0].centre[:2]
    size = arcs[0].radius if isinstance(arcs[0], Arc) else max(arcs[0].radii)
    near = [min(math.dist(point[:2], middle) for point in points) < size * 1e-6 for points in ends]
    return arcs[0] if all(near) and all(len(points) == 2 for points in ends) else None


def _smooth(shape):
    """The corners of the polygon that gives a curve, its kind, and whether it's closed."""
    points = shape.places
    if shape.degree != 2 or len(points) < 5 or len(points) % 2 == 0:
        return None
    size = max(max(axis) - min(axis) for axis in zip(*points, strict=True))
    closed = math.dist(points[0], points[-1]) < size * 1e-6
    choices = [(points[: -1 if closed else None : 4], raw.SMOOTH, through)] if len(points) % 4 == 1 else []
    choices.append((points[1::2] if closed else [points[0], *points[1::2], points[-1]], raw.SMOOTH & 0x80, pulled))
    for corners, kind, curve in choices:
        made = curve(corners, closed) if len(corners) > 2 else []
        if len(made) == len(points) and all(math.dist(a, b) < size * 1e-6 for a, b in zip(made, points, strict=True)):
            return corners, kind, closed
    return None


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    A drawing that came from MiniCAD+ keeps the records of whatever hasn't changed. If something about
    all of it has, such as its unit, it's made again from nothing.
    """
    source = original.source if isinstance(original.source, Document) else None
    if source:
        before = convert(source, tolerant=True)
        if before == original:
            return source.to_bytes(), []
        if source.problem:
            raise FormatError("The file that it came from was damaged, so the rest of it can't be written")
        if _only_objects_changed(before, original):
            return _Changed(original, before).run()
    return _New(original).run()


def _only_objects_changed(before, after):
    layers = {number: replace(layer, visible=True) for number, layer in after.layers.items()}
    same = layers == {number: replace(layer, visible=True) for number, layer in before.layers.items()}
    return same and all(getattr(before, name) == getattr(after, name) for name in ("symbols", "unit", "views"))


class _Writer:
    """What a new file and a changed one have in common."""

    def __init__(self, original):
        self.original = original
        self.known = {item.id: item for item in original.everything()}
        self.classes, self.names = list(settings.CLASSES), list(settings.NAMES)
        self.hidden = {HIDDEN}  # the names of the classes that are
        self.dots = dict(tables.DOTS)
        self.fills = {}  # the number of each pattern, by its dots
        self.notes = []

    def class_of(self, item):
        """The number of the class that an object is in. What's hidden has one of its own if it wasn't in any."""
        about = item.attributes.get("class")
        name = str(about.value) if about else ""
        if not item.visible and name not in self.hidden:
            name = HIDDEN
        if not name:
            return 0
        short = _plain(name)[: settings.CLASS_LETTERS]
        if short not in self.classes:
            if len(self.classes) >= settings.MOST_CLASSES:
                self.note("group-changed: There are too many classes, so some things have none")
                return 0
            self.classes.append(short)
        return self.classes.index(short)

    def name_of(self, name):
        """The number of a name for an object."""
        if not name:
            return 0
        short = _plain(name)[: settings.NAME_LETTERS]
        if short != name:
            self.note(f"name-lost: A name was cut to {settings.NAME_LETTERS} letters")
        number = 1
        while short in self.names:
            number += 1
            short = f"{name[: settings.NAME_LETTERS - 1 - len(str(number))]}-{number}"
        self.names.append(short)
        return len(self.names) - 1

    def note(self, text):
        if text not in self.notes:
            self.notes.append(text)

    def patterns(self, used=()):
        """Finds a number for each pattern of dots, and puts the new ones in place of some that aren't used."""
        self.fills = {rows: number for number, rows in reversed(self.dots.items()) if number > tables.BLACK}
        wanted = {}
        for item in self.known.values():
            for shape in item.picture:
                fill = getattr(shape, "fill", None)
                if fill and any(fill.dots) and fill.dots not in self.fills:
                    wanted[tuple(fill.dots)] = None
        used = {*used, *(self.fills[rows] for rows in self._dots_in_use() if rows in self.fills)}
        free = [number for number in range(tables.LAST, tables.FIRST - 1, -1) if number not in used]
        for rows, number in zip(wanted, free, strict=False):
            self.fills.pop(self.dots[number], None)
            self.fills[rows], self.dots[number] = number, rows

    def _dots_in_use(self):
        fills = [getattr(shape, "fill", None) for item in self.known.values() for shape in item.picture]
        return {tuple(fill.dots) for fill in fills if fill and fill.dots}

    def limits(self, **more):
        fills = {number: tables.fill(number, 255, 0, self.dots) for number in PATTERNS}
        return replace(LIMITS, fills=tuple(fills.values()), keeps_copy=_keeps_copy(self.known), **more)

    def on_one_layer(self, item):
        """An object, or what's in it if that's on several layers, as a group is only on one."""
        layers = {inside.layer for inside in _all_in(item)} - {None}
        if not item.children or len(layers) < 2:
            yield replace(item, layer=min(layers, default=item.layer))
            return
        self.note("group-changed: A group or part came apart")
        for child in item.children:
            yield from self.on_one_layer(replace(child, layer=item.layer if child.layer is None else child.layer))

    def make(self, item, maker):
        """The records for an object that has been cut down, with its name and its class."""
        about = self.known.get(item.id)
        # The program puts dashed lines right across the window through every point, so only a point of its own is one.
        shapes = [shape for shape in item.shapes if not isinstance(shape, Marker)]
        if shapes and len(shapes) < len(item.shapes):
            self.note("marker-lost: A mark for the screen was left out")
        records = [record for shape in maker.together(shapes or item.shapes) for record in maker.shape(shape, item)]
        inner = [record for child in item.children for record in self.make(child, maker)]
        if not records and not inner:
            return []
        number = self.class_of(about) if about else 0
        records = [_in_class(record, number) for record in records] + inner
        name = about.name if about and about.word != "symbol" else ""
        if len(records) > 1:
            records = [_in_class(maker.group(records), number)]
        return [_named(records[0], self.name_of(name)) if name or not inner else records[0]]


def _all_shown(items):
    """The objects without their classes, which are kept in another way, and so is what's hidden."""
    found = []
    for item in items:
        others = {name: value for name, value in item.attributes.items() if name != "class"}
        found.append(replace(item, visible=True, attributes=others))
    return found


def _plain(text):
    return text.encode("mac_roman", "replace").decode("mac_roman")


def _in_class(record, number):
    data = bytearray(record.data)
    data[16] = number
    return replace(record, data=bytes(data))


def _named(record, number):
    data = bytearray(record.data)
    struct.pack_into(">H", data, 14, number)
    return replace(record, data=bytes(data))


class _Changed(_Writer):
    """Puts changes into a copy of the file that a drawing came from."""

    def __init__(self, original, before):
        super().__init__(original)
        self.before, self.source = before, original.source
        self.classes = list(self.source.classes) or self.classes
        self.names = list(self.source.names) or self.names
        self.hidden |= {name for number, name in enumerate(self.classes) if self.source.shown(number) == raw.HIDDEN}
        self.dots |= self.source.patterns
        self.fills = {rows: number for number, rows in reversed(self.dots.items()) if number > tables.BLACK}

    def run(self):
        original, before, source = self.original, self.before, self.source
        were = {item.id: item for item in before.objects}
        same = {item.id for item in original.objects if were.get(item.id) == item}
        limits = self.limits(unit=original.unit, furthest=MOST_STEPS / source.steps, heights=True)
        new = simplify(replace(original, objects=_all_shown(original.objects)), limits, same=same, facing=Place())
        lists = {number: [] for number in original.layers}
        count = len(self.classes)
        for item in new.objects:
            if item.id in same:
                lists[item.layer].append(item.source)
                continue
            for part in self.on_one_layer(item):
                scale = original.layers[part.layer].scale or 1
                maker = _Maker(self, new, source.steps, scale / drawing.UNITS.get(original.unit, 1))
                lists[part.layer] += self.make(part, maker)
        records = [source.layers[0]]
        for number, record in enumerate(source.layers[1:], 1):
            data = bytearray(record.data)
            if original.layers[number].visible != before.layers[number].visible:
                data[76:78] = b"\0\0" if original.layers[number].visible else b"\xff\xff"
            records.append(replace(record, data=bytes(data), children=lists[number]))
        start = bytearray(source.settings)
        for number in range(count, len(self.classes)):
            start[raw.SHOWN + number] = raw.HIDDEN if self.classes[number] == HIDDEN else 0
        others = [
            settings.class_list(self.classes)
            if record.kind == raw.CLASSES and self.classes != source.classes
            else settings.name_list(self.names)
            if record.kind == raw.NAMES and self.names != source.names
            else record
            for record in source.lists
        ]
        for text in self.notes:
            new.note(text)
        return replace(source, settings=bytes(start), lists=others, layers=records).to_bytes(), new.notes


class _New(_Writer):
    """Makes a file from nothing."""

    def run(self):
        original = self.original
        if isinstance(original.source, Document):
            self.dots |= original.source.patterns
        self.patterns()
        seen = list(original.walk())
        self.deep = any(map(has_depth, seen)) and not (original.front and original.views)
        self.turn = Place()
        if self.deep:
            turns = [view.turn for view in original.views.values() if view.turn]
            self.turn = turns[0] if turns else way_to_face(original, seen) or Place()
            if any(turn != self.turn for turn in turns):
                self.note("solid-lost: A file only has one way to look at what's solid, so another view was left out")
        self.solid = self.turn != Place()
        self.flat = set()  # the numbers of what isn't turned with the rest
        if self.solid and any(view.turn for view in original.views.values()):
            for item in original.objects:
                view = original.views.get(item.view)
                if view and not view.turn:
                    self.flat |= {inside.id for inside in _all_in(item)}
        new, unit = self.cut_down()
        box = self.around(new)
        scale, pages = self.paper(new, unit, box)
        maker = _Maker(self, new, settings.UNITS[unit].steps, scale / drawing.UNITS[unit])
        maker.depth, maker.turn, maker.flat = self.deep, self.turn, self.flat
        symbols = [maker.symbol(symbol, self.name_of(symbol.name)) for symbol in _inner_first(new.symbols)]
        half = [length / 2 * maker.point for length in self.lengths(pages)]
        middle = [(box[side] + box[side + 2]) / 2 for side in (0, 1)] if box else (0, 0)
        if box and any(box[side] < -half[side] or box[side + 2] > half[side] for side in (0, 1)):
            new.note("place-changed: Everything was moved to the middle of the page")
            maker.shift = tuple(-value for value in middle)
        lists = {number: [] for number in new.layers}
        items = [part for item in new.objects for part in self.on_one_layer(item)]
        for item in items:
            lists[item.layer if item.layer in lists else min(lists)] += self.make(item, maker)
        if self.solid:
            origin, axes = (*maker.shift, 0), (self.turn.x, self.turn.y, self.turn.z)
        else:
            origin, axes = (0, 0, 0), (Place.x, Place.y, Place.z)
        order = [item.layer for item in items if item.layer in new.layers]
        if order != sorted(order, key=list(new.layers).index) and any(
            isinstance(shape, Area) for item in new.everything() for shape in item.shapes
        ):
            new.note("order-changed: Things are drawn one layer after another, so some may cover others")
        if not next(iter(new.layers.values())).visible:
            new.note("layer-changed: The program always shows the first layer, which was hidden")
        layers = [settings.symbol_layer(symbols)]
        for number, layer in new.layers.items():
            state = 0 if layer.visible else 0xFFFF
            layers.append(settings.layer(layer.name or f"Layer {number}", lists[number], unit, scale, state))
        hidden = {_plain(name)[: settings.CLASS_LETTERS] for name in self.hidden}
        start = settings.block(
            unit,
            pages,
            [maker.count(value) for value in maker.shift],
            axes,
            [maker.count(value) for value in origin],
            [raw.HIDDEN if name in hidden else 0 for name in self.classes],
        )
        records = [settings.class_list(self.classes), settings.name_list(self.names), settings.VIEW]
        document = Document(start, records, layers, settings.END)
        file = MacFile.new("Drawing", raw.MAC_TYPES[0], raw.MAC_CREATOR, b"", tables.resources(self.dots))
        for text in self.notes:
            new.note(text)
        return replace(document, file=file).to_bytes(), new.notes

    def cut_down(self):
        """The drawing with only what there is in a file, in a unit that's big enough for it and fine enough."""
        original = self.original
        used = {found.layer for found in original.walk(hidden=True)}
        layers = {number: layer for number, layer in original.layers.items() if number in used}
        layers = layers or dict(itertools.islice(original.layers.items(), 1))
        whole = replace(original, objects=self.with_hidden(), layers=layers)
        shapes = tuple(shape for shape in LIMITS.shapes if not (self.solid and shape is Reference))
        units = ["in"] if original.unit in ENGLISH else ["mm", "cm", "m"]
        if original.unit == "cm":
            units.remove("mm")
        for unit in units:
            limits = self.limits(unit=unit, heights=self.deep, shapes=shapes)
            new = simplify(whole, limits)
            box = self.around(new)
            across = max(box[2] - box[0], box[3] - box[1]) * settings.UNITS[unit].steps if box else 0
            most = ROOM if original.unit in ("m", "km") else MOST_ROOM
            if across < most or unit == units[-1]:
                break
        if across >= MOST_ROOM:
            raise FormatError("The drawing is too big for MiniCAD+")
        return new, unit

    def with_hidden(self):
        """The objects, with the ones that a class can hide."""
        groups = {}
        for item in self.original.objects:
            if about := item.attributes.get("class"):
                groups.setdefault(str(about.value), []).append(item.visible)
        self.hidden |= {name for name, shown in groups.items() if not any(shown)}
        return _all_shown(self.original.objects)

    @staticmethod
    def lengths(pages):
        return [count * length for count, length in zip(pages, settings.PAGE, strict=True)]

    def paper(self, new, unit, box):
        """How many times smaller it is on the paper, and how many pages that needs across and down."""
        original, size = self.original, drawing.UNITS[unit] / tables.POINT
        across, up = ((box[side + 2] - box[side]) * size for side in (0, 1)) if box else (0, 0)
        known = {layer.scale for number, layer in original.layers.items() if layer.scale}
        scale = 1 if original.front and original.views else known.pop() if len(known) == 1 else None
        if scale:
            pages = [
                max(1, math.ceil(length / scale / page - 1e-6))
                for length, page in zip((across, up), settings.PAGE, strict=True)
            ]
            if max(pages) <= MOST_PAGES:
                return scale, pages
            new.note("scale-changed: It was too big for the paper at its own scale, so it has another")
        least = max(length / (page - 2 * MARGIN) for length, page in zip((across, up), settings.PAGE, strict=True))
        series = FEET if unit == "in" else SCALES
        return 1 if 0.02 < least <= 1 or not least else next((one for one in series if one >= least), least), [1, 1]

    def around(self, new):
        """The left, bottom, right and top of everything as it's seen, near enough for the paper."""
        points = []
        for found in new.walk(hidden=True):
            shape, turn = found.shape, None if found.object.id in self.flat or not self.solid else self.turn
            if isinstance(shape, Text):
                size = shape.length or len(shape.text) * shape.width
                x, y = shape.position[:2]
                along = {"left": 0, "centre": -size / 2, "right": -size}[shape.align]
                cos, sin = math.cos(shape.angle), math.sin(shape.angle)
                more = shape.position[2:]
                corners = [(a, b) for a in (along, along + size) for b in (0, shape.height)]
                some = [(x + a * cos - b * sin, y + a * sin + b * cos, *more) for a, b in corners]
            elif isinstance(shape, (Marker, Mesh)):
                some = shape.places
            else:
                edges = shape.boundaries if isinstance(shape, Area) else [shape]
                some = [point for edge in edges for point in _outer(edge)]
            some = [found.place.point(point) for point in some] if found.place else some
            points += [turn.point((*point, 0)[:3]) for point in some] if turn else some
        if not points:
            return None
        xs, ys = zip(*(point[:2] for point in points), strict=True)
        return min(xs), min(ys), max(xs), max(ys)


def _outer(edge):
    """Points that show how far an edge goes."""
    if isinstance(edge, list):
        return edge
    if isinstance(edge, Line):
        return edge.points
    size = edge.radius if isinstance(edge, Arc) else max(edge.radii) if isinstance(edge, Ellipse) else math.inf
    return curves.flatten(edge, size / 1000)


def _all_in(item):
    yield item
    for child in item.children:
        yield from _all_in(child)


def _inner_first(symbols):
    """The symbols, with each after the ones that are in it."""
    known, done = {symbol.id: symbol for symbol in symbols}, {}

    def add(symbol, deep=0):
        if symbol.id in done or deep > drawing.DEEPEST:
            return
        for item in _all_in(symbol):
            for shape in item.shapes:
                if isinstance(shape, Reference) and shape.target in known:
                    add(known[shape.target], deep + 1)
        done[symbol.id] = symbol

    for symbol in symbols:
        add(symbol)
    return list(done.values())


class _Maker:
    """Makes the records of shapes that have been cut down to the ones that there are."""

    def __init__(self, writer, new, steps, real):
        self.writer, self.new, self.steps = writer, new, steps
        self.point = real * tables.POINT  # how long one on the paper is
        self.fineness = self.point / 10  # how far a curve can be from the lines that stand for it
        self.shift = 0, 0
        self.depth, self.turn, self.flat = False, Place(), set()
        self.symbols = {}  # the number of the name of each, by its own
        self.in_symbol = False

    def count(self, value):
        found = round(value * self.steps)
        if abs(found) > MOST_STEPS:
            raise FormatError("Something is too far away for MiniCAD+")
        return found

    def at(self, point):
        """Where a point on the flat goes, as the file has it: up and then across."""
        x, y = point[0], point[1]
        if not self.in_symbol:
            x, y = x + self.shift[0], y + self.shift[1]
        return self.count(y), self.count(x)

    def colour(self, colour, item):
        if colour.by == "symbol" or colour.by and item.layer is None:
            colour = BLACK
        elif colour.by:
            colour = self.new.layers[item.layer].colour
        return BLACK.number if colour.number is None else colour.number

    def record(self, kind, box, item, pen=None, fill=None, rest=b"", text=b""):
        """A record with how something looks, and its top, left, bottom and right."""
        pattern, weight, front = tables.NOTHING, 1, BLACK.number
        if pen:
            pattern, weight, front = self.pen(pen, item)
        number, over, under = self.fill(fill, item)
        look = struct.pack(">BBbBBBBB", 0, 0, pattern, weight, over, under, front, WHITE.number)
        body = struct.pack(">IHH", 0, kind, 0) + look + struct.pack(">H4i", number, *box) + rest
        return Record(struct.pack(">I", len(body) + 8) + raw.MAGIC + body, text)

    def pen(self, pen, item):
        """The pattern, the weight and the colour of a pen."""
        weight = (
            round(pen.width / tables.MIL) if pen.width else 1 if pen.weight <= 1 else round(pen.weight * tables.THIN)
        )
        if pen.width:
            weight = max(tables.THIN + 1, weight)
        if weight > 255:
            self.writer.note("width-changed: A line has the greatest width there is, which is a quarter of an inch")
        pattern = -tables.STYLES.index(pen.dots) if any(pen.dots) else _pattern_of(pen.name) or tables.BLACK
        return pattern, min(255, weight), self.colour(pen.colour, item)

    def fill(self, fill, item):
        if fill is None:
            return tables.NOTHING, BLACK.number, WHITE.number
        front = self.colour(fill.colour, item)
        if fill.dots:
            return self.writer.fills[tuple(fill.dots)], front, self.colour(fill.back or WHITE, item)
        # What's all one colour is the front of one pattern or the back of another. White is always the back.
        if front == WHITE.number:
            return tables.WHITE, BLACK.number, WHITE.number
        return tables.BLACK, front, WHITE.number

    def together(self, shapes):
        """The shapes of an object, with what's only the fill of the next one put with it."""
        found = []
        for shape in shapes:
            before = found[-1] if found else None
            if isinstance(before, Area) and before.pen is None and len(before.boundaries) == 1:
                edge = before.boundaries[0]
                if isinstance(shape, Text) and isinstance(edge, list) and self.behind(edge, shape):
                    found[-1] = (shape, before.fill)
                    continue
                arc = _wedge(edge) if isinstance(edge, Outline) else None
                if arc and isinstance(shape, (Arc, Ellipse)) and _same_arc(arc, shape):
                    found[-1] = (shape, before.fill)
                    continue
            found.append(shape)
        return found

    def behind(self, edge, shape):
        """Whether an area is the box that the program would fill behind some text."""
        top, left, bottom, right = self.box_of(shape)
        ours = [self.at(point) for point in edge]
        theirs = [(y, x) for y in (top, bottom) for x in (left, right)]
        near = max(top - bottom, right - left) / 10
        return len(ours) == 4 and all(min(math.dist(a, b) for b in ours) < near for a in theirs)

    def shape(self, shape, item):
        """The records for one shape, or for one with a fill of its own."""
        shape, own = shape if isinstance(shape, tuple) else (shape, None)
        if isinstance(shape, Reference):
            return self.placed(shape, item)
        solid = self.turn != Place() and item.id not in self.flat
        if solid or self.depth and _has_height(shape):
            return self.deep_shape(shape, item, own)
        pen, fill, edge, closed = getattr(shape, "pen", None), own, shape, getattr(shape, "closed", False)
        if isinstance(shape, Area):
            fill, edge, closed = shape.fill, shape.boundaries[0], not shape.open
        if isinstance(edge, Text):
            return self.text(edge, item, fill)
        if isinstance(edge, Marker):
            return [self.locus(point, item) for point in edge.points]
        if isinstance(edge, (Arc, Ellipse)):
            return [self.oval(edge, item, pen, fill)]
        if isinstance(edge, Outline):
            return self.outline(edge, item, pen, fill)
        smooth = 0
        if isinstance(edge, Bezier):
            edge, smooth, closed = _smooth(edge)
        points = [self.at(point) for point in (edge if isinstance(edge, list) else edge.points)]
        if len(points) == 2 and not fill:
            return [self.line(points, item, pen, shape)]
        if isinstance(shape, Line) and any(shape.ends) and not closed:
            return self.with_arrows(shape, points, item)
        box = _box_of(points)
        level = len(points) == 4 and closed and not smooth
        if level and not self.in_symbol and _is_level(points):
            return [self.record(raw.RECTANGLE, box, item, pen, fill)]
        rest = struct.pack(">HH", bool(closed) | smooth, len(points)) + _packed(points)
        return [self.record(raw.POLYGON, box, item, pen, fill, rest)]

    def line(self, points, item, pen, shape=None):
        ends = shape.ends if isinstance(shape, Line) else ("", "")
        rest = self.ends(ends, shape.end_sizes if any(ends) else (0, 0))
        return self.record(raw.LINE, [*points[0], *points[1]], item, pen, None, rest)

    def ends(self, ends, sizes):
        """What's on the ends of a line, and how many points long that is."""
        kinds = [end for end in ends if end]
        name = kinds[0] if kinds and kinds[0] in tables.ENDS else "arrow"
        if any(end != name for end in kinds):
            self.writer.note("line-changed: What's on the end of a line became something else")
        size = max(sizes) / self.point or tables.ARROW
        points = min(max(round(size), 1), 255)
        if abs(points - size) > max(0.5, size / 100):
            self.writer.note("line-changed: What's on the end of a line has the nearest size there is")
        return bytes([points, bool(ends[0]) + 2 * bool(ends[1]) + 4 * tables.ENDS.index(name)])

    def with_arrows(self, shape, points, item):
        """A longer line as lines of their own, as only those can have arrows."""
        if len(points) > MOST_LINES:
            self.writer.note("line-lost: A long line lost its arrows")
            return self.shape(replace(shape, ends=("", "")), item)
        last = len(points) - 2
        return [
            self.line(
                [a, b], item, shape.pen, replace(shape, ends=(shape.ends[0] * (n == 0), shape.ends[1] * (n == last)))
            )
            for n, (a, b) in enumerate(itertools.pairwise(points))
        ]

    def locus(self, point, item):
        found = self.record(raw.LOCUS, [*self.at(point), 0, 0], item, Pen(colour=BLACK)).data[:34]
        return Record(struct.pack(">I", len(found)) + found[4:])

    def oval(self, edge, item, pen, fill):
        x, y = edge.centre[:2]
        across, up = (edge.radius, edge.radius) if isinstance(edge, Arc) else edge.radii
        box = [*self.at((x - across, y + up)), *self.at((x + across, y - up))]
        sweep = round(math.degrees(abs(edge.end - edge.start)))
        if sweep >= 360:
            return self.record(raw.OVAL, box, item, pen, fill)
        # It says how far clockwise it goes, from the top.
        start = (90 - round(math.degrees(max(edge.start, edge.end)))) % 360
        ends = getattr(edge, "ends", ("", ""))
        found = self.ends(ends[::-1] if edge.end > edge.start else ends, getattr(edge, "end_sizes", (0, 0)))
        return self.record(raw.ARC, box, item, pen, fill, found + struct.pack(">HH8x", start, sweep))

    def outline(self, edge, item, pen, fill):
        if arc := _wedge(edge):
            found = [self.oval(arc, item, None, fill)] if fill else []
            if pen:
                points = [self.at(point) for line in edge.parts if isinstance(line, Line) for point in line.points]
                found += [
                    self.line(points[:2], item, pen),
                    self.oval(arc, item, pen, None),
                    self.line(points[2:], item, pen),
                ]
            return found
        (left, bottom, right, top), across, up = _rounded_box(edge)
        rest = struct.pack(">2i", self.count(2 * up), self.count(2 * across))
        return [self.record(raw.ROUNDED, [*self.at((left, top)), *self.at((right, bottom))], item, pen, fill, rest)]

    # What has some depth.

    def point_3d(self, point):
        """Where a point in space goes, as the file has it: across, up and towards you."""
        x, y, z = (*point, 0)[:3]
        if self.turn == Place() and not self.in_symbol:
            x, y = x + self.shift[0], y + self.shift[1]
        return self.count(x), self.count(y), self.count(z)

    def deep_shape(self, shape, item, fill=None):
        pen, tolerance = getattr(shape, "pen", None), self.fineness
        if isinstance(shape, Mesh):
            return self.mesh(shape, item)
        if isinstance(shape, (Text, Marker)):
            return self.shape_seen(shape, item, fill)
        if isinstance(shape, Area):
            edges, fill, closed = [curves.flatten(shape.boundaries[0], tolerance)], shape.fill, not shape.open
        else:
            edges, closed = curves.strokes(replace(shape, pen=pen), tolerance), False
            fill = None
        found = []
        for edge in edges:
            points = [self.point_3d(point) for point in edge]
            if len(points) > 2 and points[0] == points[-1]:
                points, closed = points[:-1], True
            if len(points) > 1:
                rest = struct.pack(">HH", closed, len(points)) + bytes(4) + _corners_3d(points)
                rest += b"".join(struct.pack(">3i", *point) for point in points)
                found.append(self.record(raw.POLYGON_3D, _box_3d(points), item, pen, fill, rest))
        return found

    def shape_seen(self, shape, item, fill):
        """Something that can only be flat, where it's seen."""
        self.writer.note("text-changed: A text that was turned in space was put on the flat")
        if isinstance(shape, Marker):
            points = [self.turn.point((*point, 0)[:3])[:2] for point in shape.places]
            return [self.locus(point, item) for point in points]
        where = self.turn.point((*shape.position, 0)[:3])[:2]
        return self.text(replace(shape, position=where), item, fill)

    def mesh(self, shape, item):
        points = [self.point_3d(point) for point in shape.places]
        if len(points) > MOST_CORNERS:
            return self.loose_faces(shape, points, item)
        faces = [
            self.record(
                raw.FACE,
                _box_3d([points[place] for place in face]),
                item,
                shape.pen,
                shape.fill,
                struct.pack(">HH", 1, len(face))
                + bytes(4)
                + _corners_3d([points[place] for place in face])
                + struct.pack(f">{len(face)}H", *(place + 1 for place in face)),
            )
            for face in shape.faces
        ]
        if not faces:
            return []
        rest = bytes(8) + _corners_3d(points) + struct.pack(">H", len(points))
        rest += b"".join(struct.pack(">3iH", *point, 1) for point in points)
        return [
            replace(
                self.record(raw.MESH, _box_3d(points), item, shape.pen, None, rest), children=faces, end=settings.END
            )
        ]

    def loose_faces(self, shape, points, item):
        """The faces as polygons of their own, for a mesh with too many corners."""
        found = []
        for face in shape.faces:
            corners = [points[place] for place in face]
            rest = struct.pack(">HH", 1, len(face)) + bytes(4) + _corners_3d(corners)
            rest += b"".join(struct.pack(">3i", *point) for point in corners)
            found.append(self.record(raw.POLYGON_3D, _box_3d(corners), item, shape.pen, shape.fill, rest))
        return found

    # Text.

    def size_of(self, shape):
        """The size of a text in points, and how far it goes above and below its base in the drawing."""
        font = next((number for number, name in tables.FONTS.items() if shape.font.startswith(name)), GENEVA)
        exact = shape.height / tables.CAPITALS / self.point
        size = min(255, max(1, round(exact)))
        up, down = (share * size * self.point for share in tables.RISES.get(font, tables.RISE))
        return font, size, up, down, exact

    def box_of(self, shape):
        """The box around a text, after it has been turned."""
        _, _, up, down, _ = self.size_of(shape)
        wide = shape.length or shape.width * len(shape.text)
        left = {"left": 0, "centre": -wide / 2, "right": -wide}[shape.align]
        if shape.mirrored:
            up, down = down, up
        cos, sin = math.cos(shape.angle), math.sin(shape.angle)
        x, y = shape.position[:2]
        corners = [
            self.at((x + a * cos - b * sin, y + a * sin + b * cos)) for a in (left, left + wide) for b in (-down, up)
        ]
        return _box_of(corners)

    def text(self, shape, item, fill=None):
        text = shape.text.encode("mac_roman", "replace")
        if not text.strip():
            return []
        font, size, _, _, exact = self.size_of(shape)
        if abs(size - exact) > 0.1 * exact:
            self.writer.note("text-changed: A text has the nearest size there is")
        face = tables.BOLD * shape.bold | tables.ITALIC * bool(shape.slant)
        face |= tables.UNDERLINE * shape.underlined
        align = next(number for number, name in tables.ALIGNS.items() if name == shape.align)
        turn = round(math.degrees(shape.angle)) % 360
        flip = tables.UPSIDE_DOWN * shape.mirrored
        rest = struct.pack(">4BH2BH2BIHH", size, font, face, 0, len(text), align, flip, turn, 2, 0, 0, 1, 0)
        pen = Pen(colour=shape.pen.colour)
        return [self.record(raw.TEXT, self.box_of(shape), item, pen, fill, rest, text + bytes(len(text) % 2))]

    # What has other things in it.

    def group(self, records):
        """One record with others in it."""
        boxes = [_sides(record) for record in records]
        box = _box_of([corner for top, left, bottom, right in boxes for corner in ((top, left), (bottom, right))])
        found = self.record(raw.GROUP, box, None, None, None, bytes(8) + b"\0\xc8\0\xc8")
        return Record(found.data, children=records, end=settings.END)

    def without_points(self, records):
        """The records that aren't points, or groups of nothing else."""
        found = []
        for record in records:
            if record.kind == raw.GROUP:
                inside = self.without_points(record.children)
                record = replace(record, children=inside) if inside else None
            elif record.kind == raw.LOCUS:
                self.writer.note("marker-lost: A mark for the screen was left out")
                record = None
            found += [record] if record else []
        return found

    def symbol(self, symbol, name):
        self.in_symbol = True
        records = [record for item in symbol.children for record in self.writer.make(item, self)]
        self.in_symbol = False
        records = self.without_points(records) or records
        if len(records) == 1 and records[0].kind == raw.GROUP:
            inside = records[0]
        elif records:
            inside = self.group(records)
        else:
            inside = self.record(raw.GROUP, (0,) * 4, None, rest=bytes(8) + b"\0\xc8\0\xc8")
        rest = bytes(8) + b"\0\xc8\0\xc8" + bytes(2) + settings.letters(self.writer.names[name], 22) + b"\x0c\3"
        found = self.record(raw.SYMBOL, _sides(inside), None, rest=rest.ljust(308 - 42, b"\0"))
        self.symbols[symbol.id] = name, _sides(inside)
        return _named(Record(found.data, children=[replace(inside, end=settings.END)], end=settings.END), name)

    def placed(self, shape, item):
        name, (top, left, bottom, right) = self.symbols[shape.target]
        place = shape.place
        corners = [place.direction((x, y)) for x in (left, right) for y in (bottom, top)]
        up, across = self.at(place.origin)
        box = _box_of([(round(y) + up, round(x) + across) for x, y, _ in corners])
        matrix = [round(value * (1 << 30)) for axis in (place.x, place.y, place.z) for value in axis]
        rest = struct.pack(">HH4x9i3i", 0, name, *matrix, across, up, self.count(place.origin[2]))
        return [self.record(raw.PLACED, box, item, rest=rest)]


def _sides(record):
    """The top, left, bottom and right of a record."""
    left, bottom, right, top = record.box if len(record.data) >= 42 else (*record.numbers(26, 2)[::-1],) * 2
    return max(top, bottom), min(left, right), min(top, bottom), max(left, right)


def _box_of(points):
    ups, across = zip(*points, strict=True)
    return max(ups), min(across), min(ups), max(across)


def _packed(points):
    return b"".join(struct.pack(">2i", *point) for point in points)


def _box_3d(points):
    return _box_of([(y, x) for x, y, _ in points])


def _corners_3d(points):
    axes = list(zip(*points, strict=True))
    return struct.pack(">6i", *map(max, axes), *map(min, axes))


def _is_level(points):
    """Whether four corners are a box that isn't turned."""
    a, b, c, d = points
    return (
        a[0] == b[0]
        and b[1] == c[1]
        and c[0] == d[0]
        and d[1] == a[1]
        or (a[1] == b[1] and b[0] == c[0] and c[1] == d[1] and d[0] == a[0])
    )


def _has_height(shape):
    if isinstance(shape, SOLIDS):
        return True
    points = shape.boundaries[0] if isinstance(shape, Area) else getattr(shape, "places", None)
    if isinstance(points, list):
        return any(len(point) == 3 and point[2] for point in points)
    edge = points or shape
    middle = getattr(edge, "centre", None) or getattr(edge, "position", None) or ()
    return len(middle) == 3 and middle[2] != 0


def _same_arc(one, other):
    return all(
        math.isclose(a, b, abs_tol=1e-6) for a, b in zip((one.start, one.end), (other.start, other.end), strict=True)
    )


def _pattern_of(name):
    """The number of a pattern that isn't one of the usual ones, for a pen."""
    number = name.removeprefix("number ")
    return int(number) if number != name and number.isdigit() and 0 < int(number) <= tables.LAST else 0
