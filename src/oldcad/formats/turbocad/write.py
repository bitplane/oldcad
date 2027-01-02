"""Turns a general drawing into a TurboCAD 4 file.

A drawing that came from one keeps everything that oldcad doesn't know about, and whatever hasn't changed
stays as it was in the file.
"""

import itertools
import math
import struct
from collections import Counter
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.turbocad import dimensions, tables
from oldcad.formats.turbocad import document as raw
from oldcad.formats.turbocad.convert import FRAMES, MAIN, convert
from oldcad.formats.turbocad.document import Document, Item, Section
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import (
    Arc,
    Area,
    Bezier,
    BSpline,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Lines,
    Marker,
    Outline,
    Pen,
    Place,
    Reference,
    Text,
)
from oldcad.shared import compound, curves, hatching, native, ruling
from oldcad.shared.dimensions import places_of, remade
from oldcad.shared.extent import millimetre
from oldcad.shared.simplify import DOT, Limits, simplify
from oldcad.shared.typefaces import length_of

CLOSE = 1e-6  # of the size of something, for numbers that are the same
SMOOTH = 2000  # how many times smaller than a curve the errors of its short lines are
MOST_LETTERS = 60000
SHORT_TEXT = 255  # letters, and longer ones have a property of their own
SOLID_SPOTS = 1, 2, 4  # a star, a square and a disc
MARK = 2  # millimetres on paper, for a point
# What the class of its files is.
CLASS = bytes.fromhex("0210486a31e5cf11a11500a024158daf")
VERSION = b"00|TURBOCAD\r\n00|FILTER\r\n"
# Bits of an object that say what sort it is. The rest are the same for all of them.
MEASURED = 0x70000843  # a dimension
ROOT, PLAIN, ROUND, STORED, DRAWN, SYMBOL = 0x70020103, 0x70000003, 0x70000043, 0x70000213, 0x70000083, 0x70002203
# Kinds of point: where a line starts and goes on, and what holds a curve.
START, NEXT, HELD, PULLED = 0xF2, 0xF3, 0x82, 0x1892
# What each property is until a file says something else.
DEFAULTS = {
    raw.LAYER: (raw.STRING, tables.FIRST_LAYER),
    raw.COLOUR: (raw.LONG, tables.BY_LAYER),
    raw.WIDTH: (raw.FLOAT, 0.0),
    raw.STYLE: (raw.STRING, tables.STYLE_BY_LAYER),
    raw.DASHES: (raw.FLOAT, 1.0),
    raw.FILL_COLOUR: (raw.LONG, 0),
    raw.FILL_ANGLE: (raw.FLOAT, 0.0),
    raw.FILL: (raw.STRING, tables.NO_FILL),
    raw.FILL_SCALE: (raw.FLOAT, 1.0),
    raw.FILL_BITS: (raw.WORD, 0),
    raw.FILL_X: (raw.FLOAT, 0.0),
    raw.FILL_Y: (raw.FLOAT, 0.0),
    raw.CLOSED: (raw.BYTE, 0),
    raw.SPACE: (raw.BYTE, 0),
    raw.TEXT: (raw.STRING, b""),
    raw.TEXT_BITS: (raw.WORD, 0),
    raw.ALIGN: (raw.WORD, 0),
    raw.FONT: (raw.STRING, b"Times New Roman"),
    raw.MODE: (raw.WORD, 0),
    raw.SLANT: (raw.REAL, 0.0),
}
DASHED = {
    b"BORDER": (0.5, -0.25, 0.5, -0.25, 0.0, -0.25),
    b"CENTER": (1.25, -0.25, 0.25, -0.25),
    b"DASHDOT": (0.5, -0.25, 0.0, -0.25),
    b"DASHED": (0.5, -0.25),
    b"DIVIDE": (0.5, -0.25, 0.0, -0.25, 0.0, -0.25),
    b"DOT": (0.0, -0.25),
    b"HIDDEN": (0.25, -0.125),
    b"PHANTOM": (1.25, -0.25, 0.25, -0.25, 0.25, -0.25),
    tables.INVISIBLE: (-100.0, -100.0),
}


def keeps(thing):
    """Whether something odd can stay: a wide line or arc, or a curve or dimension like the program's own."""
    if isinstance(thing, Dimension):
        return isinstance(thing.style, dimensions.Style)
    if isinstance(thing, Outline):
        return thing.closed and len(thing.parts) == 1 and held(thing.parts[0], True) is not None
    if isinstance(thing, (Bezier, BSpline)):
        return held(thing) is not None
    return isinstance(thing, (Line, Lines, Arc, Ellipse)) and bool(thing.pen and thing.pen.width)


def mixed(fill):
    """Whether something is filled with dots of one colour on another, which look like a colour between the two."""
    return (
        bool(fill.cover < 1 and fill.back and fill.back.rgb and fill.colour.rgb)
        and not fill.shade
        and not ruling.is_ruled(fill)
    )


def held(curve, closed=False):
    """The kind of a curve, and the points that hold it in TurboCAD. Or None if it can't have one like it."""
    points = [tuple(point[:2]) for point in getattr(curve, "points", ())]
    size = max((math.dist(points[0], point) for point in points), default=0)

    def same(a, b):
        return math.dist(a, b) <= CLOSE * size

    if isinstance(curve, Bezier) and curve.degree == 3 and len(points) > 3 and len(points) % 3 == 1:
        return (tables.BEZIER, points) if not closed or same(points[0], points[-1]) else None
    if not isinstance(curve, BSpline) or curve.degree != 3 or curve.weights or curve.knots or len(points) < 5:
        return None
    if closed:
        loop = points[1:-1]
        fits = same(points[0], loop[-2]) and same(loop[-1], loop[0]) and same(points[-1], loop[1])
        return (tables.B_SPLINE, loop) if fits else None
    inside = points[1:-1]
    ends = (points[0], *inside[:2]), (points[-1], *inside[:-3:-1])
    fits = all(same(end, tuple(2 * p - q for p, q in zip(a, b, strict=True))) for end, a, b in ends)
    return (tables.B_SPLINE, inside) if fits else None


LIMITS = Limits(
    program="TurboCAD 4",
    unit="",
    shapes=(Arc, Area, Ellipse, Line, Lines, Marker, Reference, Text),
    styles=None,
    fills=(Fill(),),
    paper=(255, 255, 255),
    layers=1000,
    layer_name=255,
    text=MOST_LETTERS,
    letters="cp1252",
    length_of=lambda text: length_of(text) / tables.ARIAL.letter,
    line_spacing=True,
    points=30000,
    degree=3,
    slants=(0, 0.2126),
    underlines=True,
    bold=True,
    wide_lines=True,
    spacing=True,
    groups=True,
    holes=True,
    furthest=1e9,
    keeps=keeps,
    rules=True,
    keeps_fill=lambda fill: ruling.is_ruled(fill) or mixed(fill),
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was.
    """
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source, tolerant=True) if source else None
    original = native.given_back(original, Document)
    if before and before == original:
        return source.data, []
    notes = []
    real, facing = original, None
    if before:
        real, notes = _without_windows(original, before)
        facing = Place()  # the program shows everything from above
    usable = source and source.whole and source.layout == raw.KNOWN and source.wide and before.unit == original.unit
    if source and not usable:
        source = None
    same = _unchanged(before, original) if source else set()
    unit = real.unit if real.unit in tables.UNITS.values() else ""
    if real.front and real.views:
        unit = real.front.unit
    unit = unit if unit in tables.UNITS.values() else "mm"
    scale = _scale(real, unit)
    weights = {pen.weight for pen in _pens(real) if pen.weight > 0} or {1}
    real = remade(real, same, lambda item: dimensions.as_ours(item, unit))
    limits = replace(LIMITS, unit=unit, weights=tuple(sorted(weights)))
    new = simplify(real, limits, same=same, facing=facing)
    for text in notes:
        new.note(text)
    if before and any(
        item.drawn and any(isinstance(shape, Text) for shape in item.shapes)
        for item in real.objects
        if item.word == "text" and item.id not in same
    ):
        new.note("text-changed: Letters that were drawn as outlines are filled")
    windings = (shape for item in real.everything() if item.id not in same for shape in item.shapes)
    if any(isinstance(shape, Area) and shape.rule == "windings" for shape in windings):
        new.note("fill-info: An area with overlaps may have holes where they are")
    sheet = original.front and original.millimetres
    return _Writer(new, same, source, scale, sheet, before).run(), new.notes


def _without_windows(original, before):
    """A drawing at its real size. The windows on it are only objects in a file."""
    if original.views != before.views or original.front != before.front:
        if original.front:
            return original, []
        notes = ["object-lost: Changes to the views were left out"]
    else:
        notes = []
    main = before.views.get(MAIN)
    if not main:
        return original, notes
    layers = {number: replace(layer, scale=main.scale) for number, layer in original.layers.items()}
    left = {number for number, view in original.views.items() if number not in (MAIN, FRAMES)}
    objects = [replace(item, view=None, scale=None) for item in original.objects if item.view not in left]
    return replace(original, sheets=[], views={}, layers=layers, objects=objects), notes


def _unchanged(before, original):
    """The numbers of the objects and symbols that are as they were in the file."""
    were = {item.id: item for item in (*before.objects, *before.symbols)}
    names = {item.id: item.name for item in original.symbols}
    kept = {symbol.id for symbol in before.symbols if names.get(symbol.id) == symbol.name}
    return {
        item.id
        for item in (*original.objects, *original.symbols)
        if item.source is not None and were.get(item.id) == item and _targets(item) <= kept
    }


def _targets(item):
    """The numbers of the symbols that are used in something."""
    found = {shape.target for shape in item.shapes if isinstance(shape, Reference) and shape.target is not None}
    return found.union(*map(_targets, item.children))


def _scale(real, unit):
    """How many times smaller it is on paper."""
    scales = Counter(layer.scale for layer in real.layers.values() if layer.scale)
    if real.front and real.views:
        return 1
    if scales:
        return scales.most_common(1)[0][0]
    scale = millimetre(real) * UNITS.get(real.unit, 1)
    if scale <= 1:
        return 1
    size = 10 ** math.floor(math.log10(scale))
    return next(step * size for step in (1, 2, 5, 10) if step * size >= scale * (1 - CLOSE))


def _pens(original):
    for item in original.everything():
        for shape in (*item.shapes, *(item.drawn or ())):
            pen = getattr(shape, "pen", None)
            if isinstance(pen, Pen):
                yield pen


def _box(points):
    xs, ys = zip(*(point[:2] for point in points), strict=True)
    return min(xs), max(xs), min(ys), max(ys)


def _corners(boxes):
    return [point for box in boxes for point in ((box[0], box[2]), (box[1], box[3]))]


class _Writer:
    def __init__(self, new, same, source, scale, sheet, before):
        self.new, self.same, self.source, self.scale, self.sheet = new, same, source, scale, sheet
        self.before = before
        self.mm = scale / UNITS[new.unit]  # how long one on paper is in the drawing
        self.number = itertools.count(self.free_number())
        self.names = {}  # of the symbols
        self.bases = {}  # and the points that they're held by
        self.boxes = {}  # and how big they are
        self.layers = {}  # their names, by number
        self.renamed = {}
        self.styles, self.patterns = {}, {}
        self.more_styles, self.more_patterns = [], []
        self.decimals = self.find_decimals()

    def free_number(self):
        if not self.source:
            return 2
        found = [1, *(value for key, _, value in self.source.entries(raw.HEAD) if key == raw.NEXT)]
        left = list(self.source.entries(raw.DRAWING))
        while left:
            item = left.pop()
            found.append((item.number or 0) + 1)
            left += item.children
        return max(found)

    def find_decimals(self):
        """How many decimals lengths have, which is the same for a whole drawing."""
        if self.source:
            return int(_number(self.source.settings.get(b"$LUPREC", b"2")))
        styles = [
            shape.style for item in self.new.everything() for shape in item.shapes if isinstance(shape, Dimension)
        ]
        found = [places_of(style.number) for style in styles if style.number and "/" not in style.number]
        return min(max(found, default=2), dimensions.MOST_DECIMALS)

    def run(self):
        new = self.new
        self.tables()
        layers = self.layer_entries()
        blocks = self.blocks()
        children = self.objects(new.objects)
        old = self.source.entries(raw.DRAWING)[0] if self.source and self.source.entries(raw.DRAWING) else None
        if old:
            root = Item(old.look, old.number, [*children, *(part for part in old.inside if not isinstance(part, Item))])
        else:
            look = {raw.KIND: (raw.BYTE, raw.SHEET), raw.FLAGS: (raw.LONG, ROOT), raw.FILL_COLOUR: (raw.LONG, 0)}
            root = Item(look, 1, children)
        written = {
            raw.HEAD: self.head(next(self.number)),
            raw.SETTINGS: self.settings(),
            raw.STYLES: [*(self.source.entries(raw.STYLES) if self.source else ()), *self.more_styles],
            raw.PATTERNS: [*(self.source.entries(raw.PATTERNS) if self.source else ()), *self.more_patterns],
            raw.LAYERS: layers,
            raw.VIEWS: [[(raw.NAME, raw.STRING, b"View_0"), (raw.VALUE, raw.BOX4, (0.0, 11.0, 0.0, 8.5))]],
            raw.BLOCKS: blocks,
            raw.DRAWING: [_even(root)],
        }
        if self.source:
            written[raw.VIEWS] = self.source.entries(raw.VIEWS)
            written[raw.LINKS] = self.links(root)
        sections = []
        for section in self.source.sections if self.source else ():
            entries = written.pop(section.kind, section.entries)
            sections.append(Section(section.kind, self.count(section.kind, entries), entries))
        for kind in list(written):
            place = next((at for at, section in enumerate(sections) if section.kind == raw.DRAWING), len(sections))
            entries = written.pop(kind)
            if entries or not self.source:
                sections.insert(place, Section(kind, self.count(kind, entries), entries))
        entries = dict(self.source.folder.entries) if self.source else {"VersionInfo": VERSION}
        entries[raw.CONTENTS] = raw.Writer(True).sections(sections)
        return compound.pack(compound.Folder(entries, self.source.folder.kind if self.source else CLASS))

    def count(self, kind, entries):
        return len(entries[0].children) if kind == raw.DRAWING else len(entries)

    # The tables

    def head(self, free):
        known = {key: (kind, value) for key, kind, value in self.source.entries(raw.HEAD)} if self.source else {}
        known = {raw.LAYOUT: (raw.WORD, raw.KNOWN), raw.WIDE: (raw.WORD, 7)} | known | {raw.NEXT: (raw.LONG, free)}
        return [(key, *value) for key, value in known.items()]

    def settings(self):
        unit = next(name for name, unit in tables.UNITS.items() if unit == self.new.unit)
        metric = self.new.unit in ("mm", "cm", "m", "km")
        factor = f"{1 / self.scale:.10g}".encode()
        size = self.sheet or (279.4, 215.9)
        wanted = {
            b"$LUNITSYS": b"2" if metric else b"1",
            b"$LUNAME": unit,
            b"$LUPAPER1": b"mm" if metric else b"in",
            b"$LUFACTORS": b",".join([factor] * 3),
            b"$LUPREC": b"%d" % self.decimals,
            b"$PAPERW": f"{size[0] * 10:.0f}".encode(),
            b"$PAPERH": f"{size[1] * 10:.0f}".encode(),
        }
        if not self.source:
            return [[(raw.NAME, raw.STRING, name), (raw.VALUE, raw.STRING, value)] for name, value in wanted.items()]
        known = self.source.settings
        if math.isclose(_number(known.get(b"$LUFACTORS")), 1 / self.scale, rel_tol=1e-6):
            del wanted[b"$LUFACTORS"]
        else:
            wanted[b"$PSCALE"] = b"1 : %g" % self.scale
        for name in (b"$LUPREC", b"$LUNITSYS", b"$LUNAME", b"$LUPAPER1", b"$PAPERW", b"$PAPERH"):
            if name in known:  # the unit is the same, or this wouldn't be the source
                del wanted[name]
        found = []
        for entry in self.source.entries(raw.SETTINGS):
            name = next((part[2] for part in entry if part[0] == raw.NAME), None)
            if name in wanted:
                entry = [(raw.NAME, raw.STRING, name), (raw.VALUE, raw.STRING, wanted.pop(name))]
            found.append(entry)
        return found + [
            [(raw.NAME, raw.STRING, name), (raw.VALUE, raw.STRING, value)] for name, value in wanted.items()
        ]

    def tables(self):
        """The line styles and patterns that there are."""
        if self.source:
            for name, _, lengths in self.source.entries(raw.STYLES):
                self.styles[name[2]] = tuple(value for _, value in lengths)
            self.patterns = {name[2]: None for name, _, _ in self.source.entries(raw.PATTERNS)}
        for name, lengths in {tables.CONTINUOUS: (), **DASHED}.items():
            if name not in self.styles:
                self.add_style(name, lengths)
        if tables.SOLID not in self.patterns:
            self.add_pattern(tables.SOLID, tables.WINDOWS, (raw.WORD, 0))

    def add_style(self, name, lengths):
        self.styles[name] = lengths
        count = raw.VALUE, raw.WORD, len(lengths)
        self.more_styles.append(((raw.NAME, raw.STRING, name), count, [(raw.REAL, length) for length in lengths]))

    def add_pattern(self, name, kind, value):
        self.patterns[name] = None
        self.more_patterns.append(((raw.NAME, raw.STRING, name), (raw.VALUE, raw.WORD, kind), value))

    def layer_entries(self):
        """The table of layers, with everything about each. The first is always there."""
        used, entries, known, state = set(), [], {}, {}
        for entry in self.source.entries(raw.LAYERS) if self.source else ():
            state = {**state, **{part[0]: part for part in entry}}
            known[entry[-1][2]] = state
        ids = {}
        if self.source:
            ids = {number: layer.name.encode("cp1252", "replace") for number, layer in self.before.layers.items()}
        for number, layer in self.new.layers.items():
            name = layer.name.replace("\0", "").encode("cp1252", "replace")[:250] or b"%d" % number
            if not self.source and tables.FIRST_LAYER not in used and len(self.new.layers) == 1 and not layer.name:
                name = tables.FIRST_LAYER
            base, more = name, 1
            while name.upper() in used:
                more += 1
                name = base[:240] + b"-%d" % more
            used.add(name.upper())
            self.layers[number] = name
            if number in ids and ids[number] != name:
                self.renamed[ids[number]] = name
            state = known.get(ids.get(number, name)) or {}
            entries.append(self.layer_entry(name, layer, state))
        if tables.FIRST_LAYER not in used:
            entries.insert(0, self.layer_entry(tables.FIRST_LAYER, None, {}))
        shapes = (shape for item in self.new.everything() for shape in item.shapes)
        if tables.GUIDES not in used and any(isinstance(s, Marker) and s.kind == "guide line" for s in shapes):
            entries.append(self.layer_entry(tables.GUIDES, None, {}))
        return entries

    def layer_entry(self, name, layer, state):
        rgb = layer and layer.colour.rgb or (0, 0, 0)
        frozen = state.get(raw.FROZEN, (raw.FROZEN, raw.BYTE, 0))[2]
        shown = state.get(raw.VISIBLE, (raw.VISIBLE, raw.BYTE, 1))[2]
        if layer and layer.visible != (bool(shown) and not frozen):
            shown, frozen = int(layer.visible), 0
        return [
            state.get(raw.LOCKED, (raw.LOCKED, raw.BYTE, 0)),
            (raw.VISIBLE, raw.BYTE, shown),
            (raw.FROZEN, raw.BYTE, frozen),
            (raw.LAYER_COLOUR, raw.LONG, _number_of(rgb)),
            state.get(raw.ORDER, (raw.ORDER, raw.WORD, 0)),
            state.get(raw.LAYER_STYLE, (raw.LAYER_STYLE, raw.STRING, tables.CONTINUOUS)),
            (raw.NAME, raw.STRING, name),
        ]

    def links(self, root):
        """Which dimensions belong to which objects, if both are still there."""
        there, left = set(), [root]
        while left:
            item = left.pop()
            there.add(item.number)
            left += item.children
        found = []
        for entry in self.source.entries(raw.LINKS):
            try:
                one, other = int(entry[0][2], 16), int(entry[1][2])
            except (ValueError, TypeError):
                continue
            if one in there and other in there:
                found.append(entry)
        return found

    # Objects

    def blocks(self):
        """The symbols. Each one is after the ones that are in it."""
        used, known = set(), {symbol.id: symbol for symbol in self.new.symbols}
        for symbol in self.new.symbols:
            old = isinstance(symbol.source, Item) or symbol.id in self.same
            name = symbol.name.replace("\0", "").encode("cp1252", "replace")[:250] or b"Block %d" % symbol.id
            base, more = name, 1
            while name.upper() in used:
                more += 1
                name = base[:240] + b"-%d" % more
            used.add(name.upper())
            self.names[symbol.id], self.bases[symbol.id] = name, (0.0, 0.0)
            if old and symbol.source.points:
                self.bases[symbol.id] = symbol.source.points[0][1][:2]
        done, order = set(), []
        left = [(symbol, False) for symbol in reversed(self.new.symbols)]
        while left:
            symbol, ready = left.pop()
            if ready:
                order.append(symbol)
            elif symbol.id not in done:
                done.add(symbol.id)
                left.append((symbol, True))
                left += [(known[number], False) for number in sorted(_targets(symbol)) if number in known]
        found = []
        for symbol in order:
            if symbol.id in self.same:
                root = self.relayered(symbol.source)
            else:
                children = self.objects(symbol.children, None, True)
                for child in children:
                    _forget_numbers(child)
                look = {**DEFAULTS, raw.KIND: (raw.BYTE, raw.PATH), raw.FLAGS: (raw.LONG, SYMBOL)}
                del look[raw.LAYER]
                base = self.bases[symbol.id]
                root = Item(look, None, [(raw.POINT, raw.PAIR, base, 2), *children, self.box(children, [base])])
            box = root.own(raw.BOX)
            self.boxes[symbol.id] = box if box and len(box) == 4 else (0, 0, 0, 0)
            found.append(((raw.NAME, raw.STRING, self.names[symbol.id]), [_even(root)]))
        return found

    def box(self, children, more=()):
        boxes = [box for child in children if (box := child.own(raw.BOX))]
        points = [*_corners([box for box in boxes if max(map(abs, box)) < 1e20]), *more] or [(0.0, 0.0)]
        return raw.BOX, raw.BOX4, _box(points)

    def relayered(self, item):
        """The same object, on a layer that has another name now."""
        if not self.renamed:
            return item
        look = item.look
        if raw.LAYER in look and look[raw.LAYER][1] in self.renamed:
            look = {**look, raw.LAYER: (raw.STRING, self.renamed[look[raw.LAYER][1]])}
        inside = [self.relayered(part) if isinstance(part, Item) else part for part in item.inside]
        return Item(look, item.number, inside)

    def objects(self, items, layer=None, in_symbol=False):
        made = []
        for item in items:
            if item.id in self.same and item.source is not None:
                made.append(self.relayered(item.source))
                continue
            on = layer if item.layer is None else item.layer
            if on is None and not in_symbol:
                on = min(self.new.layers)
            if item.shapes and isinstance(item.shapes[0], Dimension):
                shapes = [self.dimension(item.shapes[0], on)]
            else:
                shapes = [part for shape in item.shapes for part in self.shape(shape, on)]
            if not item.children:
                made += shapes
                continue
            number = next(self.number)
            inside = [*shapes, *self.objects(item.children, on, in_symbol)]
            if inside:
                name = item.name.replace("\0", "").encode("cp1252", "replace")[:SHORT_TEXT]
                look = self.look(on, raw.PATH, ROUND, {raw.TEXT: (raw.STRING, name)})
                made.append(Item(look, number, [*inside, self.box(inside)]))
        return made

    def look(self, layer, kind, flags, more):
        found = {**DEFAULTS, raw.KIND: (raw.BYTE, kind), raw.FLAGS: (raw.LONG, flags), **more}
        if layer is None:
            del found[raw.LAYER]
        else:
            found[raw.LAYER] = raw.STRING, self.layers[layer]
        return found

    def item(self, layer, kind, flags, look, points, *more, around=None):
        """An object, from its properties and its points, which have their kinds before them. Its box is around those,
        or around some others."""
        points = [(kind, tuple(float(value) for value in point[:2])) for kind, point in points]
        places = [point for _, point in points]
        if not all(math.isfinite(value) for point in places for value in point):
            raise FormatError("Something is at a place that isn't a number")
        box = raw.BOX, raw.BOX4, _box(around or places)
        inside = [(raw.POINT, raw.PAIR, point, kind) for kind, point in points]
        data = [part for part in more if not isinstance(part, Item)]
        children = [part for part in more if isinstance(part, Item)]
        number = next(self.number)
        return Item(self.look(layer, kind, flags, look), number, [*inside, *children, box, *data])

    def colour(self, colour):
        if colour.by:
            return tables.BY_BLOCK if colour.by == "symbol" else tables.BY_LAYER
        return _number_of(self.new.rgb(colour) or (0, 0, 0))

    def pen(self, pen):
        """What an object says about its pen."""
        if pen is None:
            return {raw.STYLE: (raw.STRING, tables.INVISIBLE), raw.COLOUR: (raw.LONG, 0)}
        width = pen.width or (pen.weight * DOT * self.mm if pen.weight > 1 else 0)
        style, size = self.style(pen.dashes)
        return {
            raw.COLOUR: (raw.LONG, self.colour(pen.colour)),
            raw.WIDTH: (raw.FLOAT, _float(width)),
            raw.STYLE: (raw.STRING, style),
            raw.DASHES: (raw.FLOAT, _float(size)),
        }

    def style(self, dashes):
        """The name of a line style with these dashes, and how many times bigger they are."""
        if not any(dashes[1::2]) and len(dashes) % 2 == 0:
            return tables.CONTINUOUS, 1
        dashes = dashes * 2 if len(dashes) % 2 else dashes
        wanted = tuple(-length if place % 2 else length for place, length in enumerate(dashes))
        whole = sum(dashes)
        for name, lengths in self.styles.items():
            total = sum(map(abs, lengths))
            if len(lengths) != len(wanted) or not total or name in (tables.INVISIBLE, b"$AUXILIARY"):
                continue
            pairs = zip(wanted, lengths, strict=True)
            if all(abs(a / whole - b / total) < 1e-5 and (a < 0) == (b < 0) for a, b in pairs):
                return name, whole / total
        number = next(number for number in itertools.count(1) if b"DASHES %d" % number not in self.styles)
        name = b"DASHES %d" % number
        self.add_style(name, tuple(length / whole for length in wanted))
        return name, whole

    def shape(self, shape, layer):
        layer = layer if shape.layer is None else shape.layer
        if isinstance(shape, Text):
            return self.text(shape, layer)
        if isinstance(shape, Reference):
            return self.reference(shape, layer)
        if isinstance(shape, Marker):
            return self.marker(shape, layer)
        if isinstance(shape, Area):
            return self.area(shape, layer)
        look = self.pen(shape.pen)
        if isinstance(shape, Lines):
            return self.path([line for line in shape.lines if line], layer, look, False)
        if isinstance(shape, Line):
            return self.path([shape.places], layer, look, shape.closed)
        return self.edges([shape], layer, look, False)

    def edges(self, edges, layer, look, closed):
        """An object with these edges, which can be curves."""
        if len(edges) == 1 and not isinstance(edges[0], list):
            [edge] = edges
            if isinstance(edge, (Arc, Ellipse)):
                if not closed or abs(edge.end - edge.start) > math.tau * (1 - CLOSE):
                    return [self.round(edge, layer, look)]
            else:
                inner = edge.parts[0] if isinstance(edge, Outline) and len(edge.parts) == 1 else edge
                shut = isinstance(edge, Outline) and edge.closed
                if found := held(inner, shut):
                    return [self.curve(*found, layer, look, shut or closed, inner)]
        lines = [edge if isinstance(edge, list) else self.flat(edge) for edge in edges]
        return self.path(lines, layer, look, closed)

    def flat(self, edge):
        rough = curves.flatten(edge, math.inf)
        size = max(math.dist(rough[0], point) for point in rough) or 1
        return curves.flatten(edge, size / SMOOTH)

    def path(self, lines, layer, look, closed):
        points = []
        for line in lines:
            line = [*line, line[0]] if closed and line and line[0] != line[-1] else line
            points += [(NEXT if place else START, point) for place, point in enumerate(line)]
        if not points:
            return []
        look = {**look, raw.CLOSED: (raw.BYTE, int(closed))}
        return [self.item(layer, raw.PATH, PLAIN, look, points)]

    def round(self, edge, layer, look):
        """A circle, an ellipse or part of one."""
        radii = (edge.radius, edge.radius) if isinstance(edge, Arc) else edge.radii
        turn = 0 if isinstance(edge, Arc) else edge.angle
        start, end = sorted((edge.start, edge.end))
        whole = end - start > math.tau * (1 - CLOSE)
        start, end = (0.0, 0.0) if whole else (start % math.tau, end % math.tau)
        x, y = edge.centre[:2]
        cos, sin = math.cos(turn), math.sin(turn)

        def at(angle):
            along, up = radii[0] * math.cos(angle), radii[1] * math.sin(angle)
            return x + along * cos - up * sin, y + along * sin + up * cos

        points = [(0xB3, point) for point in ((x, y), at(start), at(end), at(start + math.pi / 2))]
        data = struct.pack("<5dq", *radii, start, end, turn, 0)
        around = curves.flatten(edge, max(*radii, 0) / SMOOTH or 1)
        return self.item(layer, raw.CIRCLE, ROUND, look, points, (raw.DATA, raw.LONG, data), around=around)

    def curve(self, kind, points, layer, look, closed, whole):
        marks = [PULLED if kind == tables.BEZIER and place % 3 else HELD for place in range(len(points))]
        if closed:
            look = {**look, raw.CLOSED: (raw.BYTE, 1)}
        else:
            marks[0] = marks[-1] = HELD | 0x20
        values = [(1, 0x12, 20), (2, 0x12, 0), (3, 0x12, kind), (4, 0x12, 1), (5, 0x12, 1)]
        look = {**look, raw.TOOL: (raw.STRING, tables.CURVE)}
        line = self.flat(whole)
        parts = self.made_by(layer, look, values, [line], closed)
        return self.item(layer, raw.PATH, PLAIN, look, list(zip(marks, points, strict=True)), *parts, around=line)

    def made_by(self, layer, look, values, lines, closed=False, solid=False):
        """What a tool keeps in an object: its settings, and what it has drawn."""
        data = raw.DATA, raw.LONG, raw.tool_data(values)
        stored = Item(self.look(layer, raw.TOOL_DATA, STORED, look), next(self.number), [data])
        look = {**look, raw.TOOL: (raw.STRING, raw.INTERNAL), raw.CLOSED: (raw.BYTE, int(closed))}
        if solid:
            look |= {raw.FILL: (raw.STRING, tables.SOLID), raw.FILL_COLOUR: look[raw.COLOUR]}
        points = [(0x53 if place else 0x52, point) for line in lines for place, point in enumerate(line)]
        return stored, self.item(layer, raw.PATH, DRAWN, look, points)

    def dimension(self, shape, layer):
        """A dimension, with its settings. The program draws it when it opens the file."""
        style = shape.style
        font = tables.font(style.font or "Arial")
        letters = shape.radius or dimensions.USUAL_SIZE * self.mm
        settings = dimensions.settings_for(
            shape, letters, self.decimals, font.cell / font.capital, self.colour(shape.pen.colour)
        )
        says, own = (
            words.replace("\0", "").encode("cp1252", "replace")[:SHORT_TEXT]
            for words in dimensions.says(shape, settings, self.decimals, self.new.unit)
        )
        look = {
            **self.pen(shape.pen),
            raw.FILL_COLOUR: (raw.LONG, tables.LIKE_PEN),
            raw.FONT: (raw.STRING, (style.font or "Arial").encode("cp1252", "replace")[:31]),
            raw.TEXT: (raw.STRING, says),
            raw.TOOL: (raw.STRING, next(tool for tool, word in tables.DIMENSIONS.items() if word == shape.kind)),
        }
        points = list(zip(dimensions.POINTS[shape.kind], shape.places, strict=True))
        made = self.item(layer, raw.PATH, MEASURED, look, points, (raw.DATA, raw.LONG, own + b"\0"))
        values = [(number, kind, settings[number]) for number, kind, _ in dimensions.SETTINGS]
        data = [(raw.DATA, raw.LONG, raw.tool_data(values))]
        stored = Item(self.look(layer, raw.TOOL_DATA, STORED, look), next(self.number), data)
        made.inside.insert(len(points), stored)
        return made

    def area(self, shape, layer):
        fill, made = shape.fill, []
        if not shape.boundaries:
            return []
        solid = {raw.FILL: (raw.STRING, tables.SOLID), raw.FILL_COLOUR: (raw.LONG, self.colour(fill.colour))}
        pen = self.pen(shape.pen)
        if fill.rules:
            if fill.back:
                back = {**solid, raw.FILL_COLOUR: (raw.LONG, self.colour(fill.back))}
                made += self.edges(shape.boundaries, layer, {**self.pen(None), **back}, True)
            first, *others = self.patterns_of(shape)
            for rules, colour in others:
                # A pattern has one colour, so each of them is an object.
                made += self.edges(
                    shape.boundaries, layer, {**self.pen(None), **self.pattern(rules, shape, colour)}, True
                )
            look = self.pattern(first[0], shape, first[1])
        elif mixed(fill):
            pairs = zip(fill.colour.rgb, fill.back.rgb, strict=True)
            rgb = [round(a * fill.cover + b * (1 - fill.cover)) for a, b in pairs]
            look = {**solid, raw.FILL_COLOUR: (raw.LONG, _number_of(rgb))}
            self.new.note("fill-changed: An area with dots has the colour that they look like")
        else:
            look = solid
        wide = fill.rules and shape.pen and pen[raw.WIDTH][1]
        if shape.pen and (shape.open or wide):
            # The line round it doesn't close, or would make the box bigger that the pattern starts from.
            made += self.edges(shape.boundaries, layer, {**self.pen(None), **look}, True)
            return made + [part for edge in shape.boundaries for part in self.edges([edge], layer, pen, not shape.open)]
        return made + self.edges(shape.boundaries, layer, {**pen, **look}, True)

    def patterns_of(self, shape):
        """The rules of an area at their real size, and the colour of each lot."""
        found = {}
        flat = [
            [point[:2] for point in (edge if isinstance(edge, list) else self.flat(edge))] for edge in shape.boundaries
        ]
        for rule in shape.fill.rules:
            pen = ruling.pen_of(rule, shape.fill)
            rule = rule if rule.dashes or pen.on_paper else replace(rule, dashes=pen.dashes)
            if rule.spacing > 0 and any(flat):
                found.setdefault(pen.colour, []).append(ruling.at_real_size(rule, flat, self.mm))
        return [(rules, colour) for colour, rules in found.items()] or [([], shape.fill.colour)]

    def pattern(self, rules, shape, ink):
        """What an object says about lines all over it."""
        corners = [
            point[:2] for edge in shape.boundaries for point in (edge if isinstance(edge, list) else self.flat(edge))
        ]
        if not rules or not corners:
            return {}
        turn, spacing, base = rules[0].angle, rules[0].spacing, rules[0].origin
        others = tuple(_line_of(rule, turn, spacing, base) for rule in rules)
        name = next((name for name, known in self.patterns.items() if known == others), None)
        if name is None:
            number = next(number for number in itertools.count(1) if b"LINES %d" % number not in self.patterns)
            name = b"LINES %d" % number
            families = [
                [(raw.REAL, value) for value in numbers]
                + [(raw.WORD, len(dashes)), *((raw.REAL, length) for length in dashes)]
                + [(raw.WORD, int(place + 1 < len(others)))]
                for place, (*numbers, dashes) in enumerate(others)
            ]
            self.add_pattern(name, tables.FAMILIES, families)
            self.patterns[name] = others
        # They start from the corner of the box, and the turn is about 0,0, so it moves that corner too.
        cos, sin = math.cos(turn), math.sin(turn)
        left, _, bottom, _ = _box(corners)
        return {
            raw.FILL: (raw.STRING, name),
            raw.FILL_COLOUR: (raw.LONG, self.colour(ink)),
            raw.FILL_ANGLE: (raw.FLOAT, _float(turn)),
            raw.FILL_SCALE: (raw.FLOAT, _float(spacing)),
            raw.FILL_BITS: (raw.WORD, tables.FROM_BOX),
            raw.FILL_X: (raw.FLOAT, _float(base[0] * cos + base[1] * sin - left)),
            raw.FILL_Y: (raw.FLOAT, _float(base[1] * cos - base[0] * sin - bottom)),
        }

    def marker(self, shape, layer):
        points = [point[:2] for point in shape.places]
        if shape.kind == "guide line" and len(points) == 2:
            dashes = tuple(abs(length) * tables.INCH * self.mm for length in DASHED[b"DASHDOT"])
            made = self.path([points], layer, self.pen(Pen(dashes=dashes)), False)
            for item in made:
                item.look[raw.LAYER] = raw.STRING, tables.GUIDES
                places = [part for part in item.inside if part[0] != raw.BOX]
                item.inside = [*places, (raw.BOX, raw.BOX4, (-1e30, 1e30, -1e30, 1e30))]
            return made
        kind = tables.SPOTS.index(shape.kind) if shape.kind in tables.SPOTS else 0
        size = MARK * self.mm
        found = []
        for x, y in points:
            look = {**self.pen(Pen()), raw.TOOL: (raw.STRING, tables.SPOT)}
            values = [(2, 5, size), (1, 0x12, kind)]
            parts = self.made_by(
                layer, look, values, _spot(kind, x, y, size / 2), kind in SOLID_SPOTS, kind in SOLID_SPOTS
            )
            found.append(self.item(layer, raw.PATH, ROUND, look, [(START, (x, y))], *parts))
        return found

    def text(self, shape, layer):
        lines = shape.text.split("\n")
        name = shape.font
        italic = " Italic" in name
        name = name.replace(" Italic", "").strip() or "Arial"
        font = tables.font(name)
        size = shape.height / font.capital
        cell = size * font.cell
        apart = shape.line_spacing * shape.height
        if len(lines) > 1 and abs(apart / cell - 1) > 0.02:
            self.new.note("text-changed: A text with several lines became several texts")
            cos, sin, made = math.cos(shape.angle), math.sin(shape.angle), []
            longest = max(length_of(line, name) for line in lines) or 1
            for number, line in enumerate(lines):
                x, y = shape.position[:2]
                place = x + number * apart * sin, y - number * apart * cos
                length = shape.length * length_of(line, name) / longest
                made += self.text(replace(shape, text=line, position=place, length=length), layer)
            return made
        if not shape.text.strip() or not size > 0:
            return []
        longest = max(length_of(line, name) for line in lines) or 1
        wide = shape.length or shape.width * longest / font.letter
        cos, sin = math.cos(shape.angle), math.sin(shape.angle)
        x, y = shape.position[:2]
        along = -tables.ALIGNS.index(shape.align) / 2 * wide
        top = font.above * size
        low = top - cell * len(lines)

        def at(across, up):
            return x + across * cos - up * sin, y + across * sin + up * cos

        corners = [at(along, top), at(along, low), at(along + wide, low), at(along + wide, top), at(along, top)]
        points = [(2, corners[0]), (0x52, corners[0]), *((0x53, corner) for corner in corners[1:])]
        text = shape.text.replace("\0", "").encode("cp1252", "replace").replace(b"\n", b"\r\n")
        bits = (
            tables.BOLD * shape.bold
            + tables.ITALIC * (italic or bool(shape.slant))
            + tables.UNDERLINED * shape.underlined
        )
        look = {
            **self.pen(Pen(colour=shape.pen.colour)),
            raw.TOOL: (raw.STRING, raw.TEXT_TOOL),
            raw.MODE: (raw.WORD, tables.STRETCHED),
            raw.TEXT_BITS: (raw.WORD, bits),
            raw.ALIGN: (raw.WORD, tables.ALIGNS.index(shape.align)),
            raw.FONT: (raw.STRING, name.encode("cp1252", "replace")[:31]),
        }
        look |= {raw.TEXT: (raw.STRING, text)} if len(text) <= SHORT_TEXT else {raw.LONG_TEXT: (raw.LONG_STRING, text)}
        made = self.item(layer, raw.LETTERS, ROUND, look, points)
        if len(text) > SHORT_TEXT:
            made.look.pop(raw.TEXT)
        return [made]

    def reference(self, shape, layer):
        if shape.target not in self.names:
            return []
        place, (x, y) = shape.place, self.bases[shape.target]
        base = place.point((x, y, 0))[:2]
        ends = [tuple(a + b for a, b in zip(base, axis[:2], strict=True)) for axis in (place.x, place.y)]
        look = {raw.COLOUR: (raw.LONG, self.colour(shape.colour))}
        corners = _corners([self.boxes.get(shape.target, (0, 0, 0, 0))])
        corners += [(corners[0][0], corners[1][1]), (corners[1][0], corners[0][1])]
        around = [place.point((*corner, 0))[:2] for corner in corners]
        name = raw.DATA, raw.STRING, (self.names[shape.target], bytes([raw.BYTE, 0]))
        made = self.item(
            layer, raw.INSERT, ROUND, look, [(NEXT, point) for point in (base, *ends)], name, around=around
        )
        made.inside.insert(3, (raw.POINT, raw.TRIPLE, (*map(float, base), 1.0), NEXT))
        return [made]


def _spot(kind, x, y, half):
    """The lines of each kind of point."""
    if kind == 0:
        return [[(x, y), (x, y)]]
    if kind == 3:
        return [[(x - half, y), (x + half, y)], [(x, y - half), (x, y + half)]]
    count, first = {1: (5, 90), 2: (4, 45), 4: (24, 0)}[kind]
    size = half * math.sqrt(2) if kind == 2 else half
    turns = [math.radians(first + 360 * place * (2 if kind == 1 else 1) / count) for place in range(count + 1)]
    return [[(x + size * math.cos(turn), y + size * math.sin(turn)) for turn in turns]]


def _forget_numbers(item):
    """Objects in a symbol don't have any."""
    item.number = None
    for child in item.children:
        _forget_numbers(child)


def _even(root):
    """The same objects, where each says everything that another one does, so that nothing is left over from that."""
    every, left, alone = set(), [root], False
    while left:
        item = left.pop()
        every |= set(item.look)
        left += item.children
        # One that the program hasn't drawn yet only has its settings in it.
        alone = alone or item.get(raw.TOOL) in tables.DIMENSIONS and len(item.children) == 1
    needed = {key: value for key, value in DEFAULTS.items() if key in every}
    if alone:
        needed[raw.TOOL] = raw.STRING, b""  # or what comes after a dimension would be one too

    def even(item):
        look = {**needed, **item.look}
        if raw.LONG_TEXT in item.look and raw.TEXT not in item.look:
            look.pop(raw.TEXT, None)
        inside, first = [], START if item.kind == raw.PATH else NEXT
        for part in item.inside:
            if isinstance(part, Item):
                part = even(part)
            elif part[0] == raw.POINT and part[3] is None:
                # A line that doesn't say so goes through all of its points.
                part, first = (*part[:3], first), NEXT
            inside.append(part)
        return Item(look, item.number, inside)

    return even(root)


def _number(text):
    try:
        return float((text or b"").split(b",")[0])
    except ValueError:
        return 0


def _number_of(rgb):
    red, green, blue = rgb[:3]
    return red | green << 8 | blue << 16


def _float(value):
    """A number as the file keeps it, in 4 bytes."""
    return struct.unpack("<f", struct.pack("<f", value))[0]


def _line_of(rule, turn, size, base):
    """One set of lines in a pattern: its angle, where it starts, the step to the next line, and its dashes."""
    family = hatching.family_of(rule)
    cos, sin = math.cos(turn), math.sin(turn)
    x, y = (there - start for there, start in zip(family.start, base, strict=True))
    numbers = (x * cos + y * sin) / size, (y * cos - x * sin) / size, *(length / size for length in family.step)
    dashes = tuple(round(length / size, 6) + 0.0 for length in family.dashes)
    return round(family.angle - turn, 9) + 0.0, *(round(value, 6) + 0.0 for value in numbers), dashes
