"""Turns a general drawing into a DeltaCad 2.4 file.

A drawing that came from one keeps its settings, and whatever hasn't changed keeps its records.
"""

import itertools
import math
from collections import Counter
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.deltacad import dimensions, labels, tables
from oldcad.formats.deltacad import document as raw
from oldcad.formats.deltacad.convert import (
    BASELINE,
    CENTRED,
    FALLING,
    FIRST_ARROW,
    LAST_ARROW,
    LEVEL,
    MIRRORED,
    RIGHT,
    RISING,
    SEVERAL,
    UPRIGHT,
    convert,
    font_name,
    is_bold,
    measures,
    unit_of,
)
from oldcad.formats.deltacad.document import Document, Font, Group, Library, Record, Settings, Symbol
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import (
    BY_LAYER,
    Arc,
    Area,
    Bezier,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Marker,
    Outline,
    Pen,
    Reference,
    Text,
)
from oldcad.shared import arial, curves, native, parts
from oldcad.shared.extent import around, millimetre
from oldcad.shared.simplify import Limits, at_real_size, simplify

INCH = UNITS["in"]
FURTHEST = raw.FURTHEST / raw.STEPS * 0.99  # units
MOST_CORNERS = 20000
MOST_LETTERS = 2500
CLOSE = 1e-6  # of the size of something, for numbers that are the same
CORNERS = 16  # that an open line can have before it's put in one curve, and not a line for each side
SMOOTH = 2000  # how many times smaller than a curve the errors of its short lines are
SQUEEZED = 0.8  # how much narrower a text can get by having its letters closer together
LOOSE = 1.02  # how much wider or narrower one can be without that
ROOM = 1.5  # how much more than its longest line a text gets, so that it isn't cut into more lines
MARGIN = 0.02  # round a symbol in a library
THINNEST = 0.001  # inches
SLOPES = 8  # that the way of a line is counted in
STEEP = 0x20
CLOSED = 1  # a bit of a curve


def keeps(thing):
    """Whether something odd can stay: a line with a break, a slice of a circle, a curve or its own dimensions."""
    if isinstance(thing, Pen):
        return thing.name == tables.BROKEN
    if isinstance(thing, Outline):
        return slice_of(thing) is not None
    if isinstance(thing, Dimension):
        return isinstance(thing.style, labels.Style)
    return isinstance(thing, Bezier) and thing.degree == 3


def slice_of(outline):
    """The arc of a slice, if that's what it is."""
    kinds = [type(part) for part in outline.parts]
    if not outline.closed or len(kinds) != 3 or kinds[0] is not Line or kinds[2] is not Line:
        return None
    first, arc, last = outline.parts
    if not isinstance(arc, (Arc, Ellipse)) or len(first.points) != 2 or len(last.points) != 2:
        return None
    size = arc.radius if isinstance(arc, Arc) else max(arc.radii)
    near = (math.dist(point[:2], arc.centre[:2]) <= CLOSE * size for point in (first.points[0], last.points[1]))
    return arc if all(near) else None


LIMITS = Limits(
    program="DeltaCad 2.4",
    unit="in",
    shapes=(Arc, Area, Bezier, Ellipse, Line, Marker, Reference, Text),
    styles=None,
    fills=(Fill(),),
    palette=tables.COLOURS,
    paper=tables.WHITE,
    first_layer=0,
    layers=raw.MOST_LAYERS,
    layer_name=15,
    text=MOST_LETTERS,
    letters="cp1252",
    length_of=lambda text: arial.width(text) / arial.LETTER,
    line_spacing=True,
    points=MOST_CORNERS,
    degree=3,
    slants=(0, arial.SLANT),
    bold=True,
    wide_pens=True,
    even=True,
    ends=True,
    groups=True,
    furthest=FURTHEST,
    keeps=keeps,
    dashes=6,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was. A symbol
    library stays one, and anything else becomes a drawing.
    """
    source = original.source if isinstance(original.source, (Document, Library)) else None
    before = convert(source, tolerant=True) if source else None
    original = native.given_back(original, (Document, Library))
    if before and before == original:
        return source.to_bytes(), []
    if isinstance(source, Library):
        if _still_library(original):
            return _library(original, before)
        source = before = None
    document, notes = _document(original, before, source)
    return document.to_bytes(), notes


def _unchanged(before, original):
    """The numbers of the objects and symbols that are as they were in the file."""
    were = {item.id: item for item in (*before.objects, *before.symbols)}
    known = {item.id for item in original.symbols}
    return {
        item.id
        for item in (*original.objects, *original.symbols)
        if were.get(item.id) == item and _targets(item) <= known
    }


def _targets(item):
    """The numbers of the symbols that are used in something."""
    found = {shape.target for shape in item.shapes if isinstance(shape, Reference)}
    return found.union(*map(_targets, item.children))


def _still_library(original):
    known = {symbol.id for symbol in original.symbols}
    shapes = [shape for item in original.objects for shape in item.shapes]
    whole = all(isinstance(shape, Reference) and shape.target in known for shape in shapes)
    return bool(shapes) and whole and not any(item.children for item in original.objects)


def _library(original, before):
    """A library with a drawing for each symbol that the general one uses."""
    same, notes = _unchanged(before, original), []
    known = {symbol.id: symbol for symbol in original.symbols}
    entries = dict.fromkeys(shape.target for item in original.objects for shape in item.shapes)
    made = []
    for number in entries:
        symbol = known[number]
        old = symbol.source if isinstance(symbol.source, Symbol) else None
        inside, left = set(), _targets(symbol)
        while left:
            inside |= left
            left = set().union(*(_targets(known[target]) for target in left if target in known)) - inside
        if old and inside | {number} <= same:
            made.append(old)
            continue
        part = replace(original, objects=symbol.children, symbols=[known[one] for one in sorted(inside & set(known))])
        part.source, part.notes = None, []
        settings = None
        if old:
            own = old.document.settings
            settings = replace(own, scale=own.scale * UNITS[unit_of(own.scale)[0]] / UNITS[before.unit])
        document, more = _document(part, before, None, settings)
        notes += [note for note in more if note not in notes]
        section, _, name = symbol.name.rpartition(": ")
        labelled = [
            text.replace("\t", " ").replace("\0", "").encode("cp1252", "replace")
            for text in (section or "Symbols", name)
        ]
        margin = round(MARGIN * document.settings.scale * raw.STEPS)
        left, top, right, bottom = _box([record.box for record in document.records])
        base = left, bottom
        if old and original.unit == before.unit:
            size = document.settings.scale / own.scale
            base = tuple(round(value * size) for value in old.base)
        box = left - margin, top + margin, right + margin, bottom - margin
        made.append(Symbol(*labelled, base, box, document))
    order = before.source.order if len(made) == len(before.source.order) else range(len(made))
    return Library(made, list(order)).to_bytes(), notes


def _document(original, before, source, settings=None):
    """The parts of a file for a drawing, and notes. It can have the settings of an older one."""
    unit = _unit(original, before)
    same = _unchanged(before, original) if source and before.unit == original.unit else set()
    real = at_real_size(original)
    scales = {layer.scale for layer in real.layers.values() if layer.scale}
    own = source.settings if source else settings
    if settings or source and unit == before.unit and scales <= {layer.scale for layer in before.layers.values()}:
        scale = own.scale
    elif original.front and original.views and real is original:
        scale = INCH / UNITS[unit]  # as what's written is the sheet
    else:
        paper = millimetre(original) * UNITS.get(original.unit, 1)
        scale = (paper if scales else _round(paper)) * INCH / UNITS[unit]
    if settings or not scales:
        paper = scale * UNITS[unit] / INCH
        real = replace(real, layers={number: replace(layer, scale=paper) for number, layer in real.layers.items()})
    inch = scale * UNITS[unit] / UNITS.get(original.unit, 1)  # on paper, in the original's unit
    fixed = dimensions.lengths_in(own, inch) if own else None
    real, lengths = dimensions.remade(real, same, inch / INCH, fixed)
    weights = {pen.weight for pen in _pens(original) if pen.weight > 0} or {1}
    new = simplify(real, replace(LIMITS, unit=unit, weights=tuple(sorted(weights))), same=same)
    settings = replace(own or Settings(), scale=scale)
    if lengths and not own:
        settings = lengths.put(settings, scale / _shrunk(new))
    return _Writer(new, same, source, settings, not own, bool(lengths)).run(), new.notes


def _unit(original, before):
    """The unit to write it in. The file doesn't say which it is, only how many there are to an inch on paper."""
    if before and before.unit == original.unit:
        return original.unit
    left, bottom, right, top = around(original)
    far = max(map(abs, (left, bottom, right, top)))
    fits = [unit for unit in ("in", "mm", "m") if far < FURTHEST * UNITS[unit]]
    if not fits:
        raise FormatError("Something is too far away for DeltaCad 2.4")
    if original.unit in ("in", "ft") and "in" in fits:
        return "in"
    if original.unit in ("m", "km") and far > 10 * UNITS["m"]:
        return "m"
    return "mm" if "mm" in fits else "m"


def _round(scale):
    """The next scale up that people use."""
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


def _box(boxes):
    """The left, top, right and bottom of them all."""
    if not boxes:
        return 0, 0, 0, 0
    lefts, tops, rights, bottoms = zip(*boxes, strict=True)
    return min(lefts), max(tops), max(rights), min(bottoms)


class _Writer:
    def __init__(self, new, same, source, settings, free, measures):
        self.new, self.same, self.source, self.settings = new, same, source, settings
        self.free = free  # to choose the settings
        self.measures = measures  # whether the arrows are those of dimensions
        self.inch = settings.scale  # on paper, in units
        self.used = set()  # numbers of groups
        self.by = None  # the colours that the copies of a symbol have
        self.fonts = list(source.fonts) if source else []
        self.numbers = {}  # of the groups, by the number of the symbol
        self.groups = []
        self.boxes = {}
        self.colours = {}  # that copies of each symbol have, and a layer that has one

    def run(self):
        new = self.new
        for symbol in new.symbols:
            number = symbol.source.number if isinstance(symbol.source, Group) else None
            if number is not None and number not in self.used:
                self.numbers[symbol.id] = number
                self.used.add(number)
        for symbol in new.symbols:
            if symbol.id not in self.numbers:
                self.numbers[symbol.id] = self.next_number()
        settings = self.choose(self.settings) if self.free else self.settings
        shown = sum(1 << number for number, layer in new.layers.items() if layer.visible)
        layer = settings.layer if settings.layer in new.layers else min(new.layers)
        self.settings = settings = replace(settings, shown=shown.to_bytes(32, "little"), layer=layer)
        for item in new.everything():
            for shape in item.shapes:
                if isinstance(shape, Reference):
                    self.colours.setdefault(shape.target, {})[shape.colour] = item.layer
        for symbol in self.symbols():
            self.group(symbol)
        records = self.objects(new.objects)
        old = dict(self.source.layers) if self.source else {}
        layers = []
        for number, layer in sorted(new.layers.items()):
            name = layer.name.encode("cp1252", "replace")
            # A name can have the end of an older one after it.
            kept = old.get(number, b"").split(b"\0")[0] == name
            layers.append((number, old[number] if kept and number in old else name))
        document = Document(settings.to_bytes(), layers, 0, [], self.fonts, records, self.groups)
        document.region, document.regions = 0, [_region(settings.shown)]
        if self.source:
            document.region, document.regions = self.source.region, self.source.regions
        if not document.fonts:
            document.fonts = [_arial()]
        return document

    def next_number(self):
        number = max(self.used, default=1) + 1
        self.used.add(number)
        return number

    def symbols(self):
        """The symbols, with the ones that are inside others first."""
        known = {symbol.id: symbol for symbol in self.new.symbols}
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
        return order

    # The settings.

    def choose(self, settings):
        """Settings for a new drawing, whose lines can have three widths and five kinds of dashes."""
        shapes = [shape for item in self.new.everything() for shape in item.shapes if not isinstance(shape, Text)]
        pens = [pen for shape in shapes if isinstance(pen := getattr(shape, "pen", None), Pen)]
        widths = Counter(self.width(pen) for pen in pens)
        if widths:
            settings = replace(settings, thickness=_three(widths))
        dashes = Counter(self.dashes(pen) for pen in pens if any(pen.dashes))
        styles = dict(zip(tables.STYLES, settings.styles, strict=True))
        plain = [style for style, _ in dashes.most_common() if len(style) == 2]
        # The nearest of the usual ones each, and what's left for the rest.
        free = [tables.HIDDEN, tables.CUTTING, tables.STITCH]
        for style in plain[: len(free)]:
            near = min(free, key=lambda number: _far(styles[number], style))
            styles[near] = style
            free.remove(near)
        longs = [style[0] for style in dashes if len(style) > 2]
        for count, number in ((4, tables.CENTRE), (6, tables.PHANTOM)):
            found = next((style for style, _ in dashes.most_common() if len(style) == count), None)
            if found:
                styles[number] = found[2], found[1]
        if longs:
            settings = replace(settings, long=(min(0.25, *longs), max(longs) * 1.05))
        settings = replace(settings, styles=tuple(styles[number] for number in tables.STYLES))
        sizes = [
            size / self.inch
            for shape in shapes
            for end, size in zip(getattr(shape, "ends", ()), getattr(shape, "end_sizes", ()), strict=True)
            if end == "arrow"
        ]
        if sizes and not self.measures:
            millimetre = self.inch / INCH
            size = Counter(sizes).most_common(1)[0][0] or parts.ARROW[0] * millimetre / self.inch
            settings = replace(settings, arrow=size, ratio=parts.ARROW[0] / parts.ARROW[1] / 2)
        return settings

    def width(self, pen):
        """How wide a line is on paper, in inches."""
        return max(THINNEST, round(pen.width / INCH if pen.width else pen.weight * tables.DOT, 6))

    def dashes(self, pen):
        size = 1 / INCH if pen.on_paper else 1 / self.inch
        return tuple(round(length * size, 5) for length in pen.dashes)

    # The records.

    def group(self, symbol):
        if symbol.id in self.same:
            self.groups.append(symbol.source)
        else:
            looks = self.colours.get(symbol.id, {})
            layer = next(iter(looks.values()), None)
            name = symbol.name.encode("cp1252", "replace")[:31]
            if len(name) < len(symbol.name):
                self.new.note("symbol-lost: A symbol's name was cut to 31 letters")
            self.by = list(looks)
            records = self.objects(symbol.children, layer)
            self.by = None
            self.groups.append(Group(self.numbers[symbol.id], name, records))
        self.boxes[self.numbers[symbol.id]] = _box([record.box for record in self.groups[-1].records])

    def objects(self, items, layer=None):
        """The records for objects that have been cut down to what there is, or are the same as before."""
        made = []
        for item in items:
            if item.id in self.same:
                made.append(item.source)
                continue
            on = layer if item.layer is None else item.layer
            on = min(self.new.layers) if on is None else on
            if not item.children:
                made += [record for shape in item.shapes for record in self.shape(shape, on)]
                continue
            records = self.objects([replace(item, children=[]), *item.children], on)
            if not records:
                continue
            number = self.next_number()
            name = item.name.encode("cp1252", "replace")[:31]
            self.groups.append(Group(number, name, records))
            self.boxes[number] = _box([record.box for record in records])
            made.append(self.record(raw.GROUP, on, 0, self.boxes[number], (number, 0, 0, 1.0, 0, 0)))
        return made

    def record(self, kind, layer, colour, box, numbers=(), points=(), text=b"", pattern=0, weight=1, subtype=0):
        size = raw.STEPS * 100000 if kind == raw.POINT else max(box[2] - box[0], box[1] - box[3])
        size = min(raw.FURTHEST, size)
        return Record(kind, pattern, weight, subtype, colour, layer, size, tuple(box), numbers, list(points), text)

    def steps(self, *values):
        found = [round(value * raw.STEPS) for value in values]
        if any(abs(value) > raw.FURTHEST for value in found):
            raise FormatError("Something is too far away for DeltaCad 2.4")
        return found

    def places(self, points):
        return [tuple(self.steps(*point[:2])) for point in points]

    def colour(self, colour, layer):
        """The number of a colour in the palette."""
        if colour.by == "symbol":
            if self.by and len(self.by) > 1:
                self.new.note("colour-changed: The copies of a symbol have the same colour now")
            colour = self.by[0] if self.by else BY_LAYER
        if colour.by:
            colour = self.new.layers[layer].colour
        return colour.number if colour.number in range(len(tables.COLOURS)) else 0

    def look(self, pen, layer):
        """What a line's record says about its pen."""
        width = self.width(pen)
        known = [abs(thickness) for thickness in self.settings.thickness]
        weight = min(range(len(known)), key=lambda number: abs(known[number] - width))
        if abs(known[weight] - width) > 0.05 * width:
            self.new.note("width-changed: A line has the nearest width of the three that there are")
        return {"pattern": self.pattern(pen), "weight": weight, "colour": self.colour(pen.colour, layer)}

    def pattern(self, pen):
        if pen.name == tables.BROKEN:
            return tables.BREAK
        if not any(pen.dashes):
            return tables.SOLID
        dashes = self.dashes(pen)
        styles = dict(zip(tables.STYLES, self.settings.styles, strict=True))
        kinds = {2: (tables.HIDDEN, tables.CUTTING, tables.STITCH), 4: (tables.CENTRE,), 6: (tables.PHANTOM,)}
        wanted = dashes if len(dashes) == 2 else (dashes[2], dashes[1]) if len(dashes) in kinds else dashes[:2]
        kinds = kinds.get(len(dashes)) or (tables.CENTRE if len(dashes) < 6 else tables.PHANTOM,)
        number = min(kinds, key=lambda kind: _far(styles[kind], wanted))
        if _far(styles[number], wanted) > 0.02 or len(dashes) not in (2, 4, 6):
            self.new.note("dash-changed: A line has the nearest style there is")
        return number

    def shape(self, shape, layer):
        if isinstance(shape, Text):
            return self.text(shape, layer)
        if isinstance(shape, Dimension):
            return self.dimension(shape, layer)
        if isinstance(shape, Reference):
            return self.reference(shape, layer)
        if isinstance(shape, Marker):
            colour = self.colour(BY_LAYER, layer)
            return [self.record(raw.POINT, layer, colour, (x, y, x, y)) for x, y in self.places(shape.places)]
        if isinstance(shape, Area):
            return self.area(shape, layer)
        return self.edge(shape, layer, self.look(shape.pen, layer))

    def edge(self, shape, layer, look):
        if isinstance(shape, Line):
            return self.line(shape, layer, look)
        if isinstance(shape, Bezier):
            return self.curve(shape.places, layer, look)
        ends = [end for end in getattr(shape, "ends", ()) if end]
        made = self.arc(shape, layer, look)
        if ends:
            pen = replace(shape.pen, dashes=(), name="")
            for part in parts.line_ends(replace(shape, pen=pen), self.inch / INCH):
                made += self.area(part, layer)
        return made

    def line(self, shape, layer, look):
        points = [point[:2] for point in shape.places]
        if shape.closed:
            return self.closed(points, layer, look)
        count = len(points) - 1
        if count >= CORNERS and not any(shape.ends) and look["pattern"] == tables.SOLID:
            self.new.note("line-changed: A line with many corners became a curve with straight sides")
            corners = [points[0]]
            for a, b in itertools.pairwise(points):
                corners += [tuple(p + (q - p) * step / 3 for p, q in zip(a, b, strict=True)) for step in (1, 2)] + [b]
            return self.curve(corners, layer, look)
        if count > 1:
            self.new.note("line-changed: A line with corners became a line for each side")
        made, size = [], self.settings.arrow * self.inch
        # A line with the program's own arrowheads can't have dashes too.
        whole = look["pattern"] == tables.SOLID
        own = tuple(whole and end == "arrow" for end in shape.ends)
        for number, (a, b) in enumerate(itertools.pairwise(points)):
            start, end = self.places((a, b))
            if start == end and count > 1:
                continue
            made.append(self.side(start, end, layer, look, (own[0] and number == 0, own[1] and number == count - 1)))
        if any(
            mine and abs((length or size) - size) > 0.02 * size
            for mine, length in zip(own, shape.end_sizes, strict=True)
        ):
            self.new.note("line-changed: The arrowheads are all the same size")
        rest = tuple("" if mine else end for mine, end in zip(own, shape.ends, strict=True))
        if any(rest):
            pen = replace(shape.pen, dashes=(), name="")
            for part in parts.line_ends(replace(shape, ends=rest, pen=pen), self.inch / INCH):
                made += self.area(part, layer)
        return made

    def side(self, start, end, layer, look, arrows=(False, False)):
        """One straight line, whose record has the box that it goes across and which way it does."""
        # They go from the left, or up if they're upright.
        if start > end:
            start, end, arrows = end, start, arrows[::-1]
        across, up = end[0] - start[0], end[1] - start[1]
        way = LEVEL if not up else UPRIGHT if not across else RISING if up > 0 else FALLING
        if way in (RISING, FALLING):
            low, high = sorted((across, abs(up)))
            way |= min(SLOPES - 1, SLOPES * low // high) << 2 | STEEP * (abs(up) > across)
        way |= FIRST_ARROW * arrows[0] | LAST_ARROW * arrows[1]
        box = start[0], max(start[1], end[1]), end[0], min(start[1], end[1])
        pattern = {0: look["pattern"], 1: tables.ARROW, 2: tables.TWO_ARROWS}[sum(arrows)]
        return self.record(raw.LINE, layer, look["colour"], box, (), (), b"", pattern, look["weight"], way)

    def closed(self, points, layer, look):
        places = self.places(points)
        places = [place for place, before in zip(places, places[-1:] + places[:-1], strict=True) if place != before]
        if len(places) < 3:
            return [self.side(*places, layer, look)] if len(places) == 2 else []
        box = _around(places)
        if len(places) == 4 and _is_box(places):
            return [self.record(raw.RECTANGLE, layer, box=box, **look)]
        return [self.record(raw.POLYGON, layer, box=box, numbers=(len(places),), points=places, **look)]

    def curve(self, points, layer, look):
        places = self.places(points)
        if look["pattern"] != tables.SOLID:
            self.new.note("dash-lost: A curve lost its dashes")
            look = {**look, "pattern": tables.SOLID}
        closed = CLOSED if places[0] == places[-1] else 0
        if len(set(places)) < 2:
            return []
        numbers = ((len(places) - 1) // 3,)
        return [
            self.record(raw.SPLINE, layer, box=_around(places), numbers=numbers, points=places, subtype=closed, **look)
        ]

    def arc(self, arc, layer, look):
        """A circle or an ellipse, or a part of one."""
        round_one = isinstance(arc, Arc)
        radii, angle = ((arc.radius, arc.radius), 0) if round_one else (tuple(map(abs, arc.radii)), arc.angle)
        start, end = min(arc.start, arc.end), max(arc.start, arc.end)
        size = max(radii)
        whole = end - start >= math.tau * (1 - CLOSE)
        (x, y), far = arc.centre[:2], FURTHEST
        if max(abs(x), abs(y)) + size > far or min(self.steps(*radii)) == 0:
            self.new.note("curve-changed: A curve became short lines", size / SMOOTH)
            return self.line(Line(curves.flatten(arc, size / SMOOTH), arc.pen), layer, look)
        near = math.isclose(*radii, rel_tol=CLOSE)
        if whole:
            turn = angle % (math.pi / 2)
            level = near or min(turn, math.pi / 2 - turn) < CLOSE
            across, up = radii
            if not near and level and round(angle / (math.pi / 2)) % 2:
                across, up = up, across
            if level:
                box = self.steps(x - across, y + up, x + across, y - up)
                return [self.record(raw.ELLIPSE, layer, box=box, **look)]
            cos, sin = math.cos(angle), math.sin(angle)
            wide, high = math.hypot(across * cos, up * sin), math.hypot(across * sin, up * cos)
            box = self.steps(x - wide, y + high, x + wide, y - high)
            numbers = *self.steps(up, across), 0, sin, cos
            return [self.record(raw.TURNED_ELLIPSE, layer, box=box, numbers=numbers, **look)]
        points = curves.flatten(replace(arc, start=start, end=end), size / SMOOTH)
        ends = self.places((points[0], points[-1]))
        numbers = *self.steps(x, y), *ends[0], *ends[1], *self.steps(*radii), 0
        box, sweep = _around(self.places(points)), math.degrees(end - start)
        if near:
            return [self.record(raw.ARC, layer, box=box, numbers=(*numbers, sweep), subtype=CLOSED, **look)]
        # The sine is of the way back to level.
        numbers = *numbers, math.cos(angle), -math.sin(angle), sweep
        return [self.record(raw.ELLIPTICAL_ARC, layer, box=box, numbers=numbers, **look)]

    def area(self, area, layer):
        [edge] = area.boundaries
        look = {"pattern": tables.FILLED, "weight": tables.THIN, "colour": self.colour(area.fill.colour, layer)}
        if isinstance(edge, Outline):
            made = self.arc(slice_of(edge), layer, look)
        elif isinstance(edge, list):
            made = self.closed(edge, layer, look)
        elif isinstance(edge, (Arc, Ellipse)) and abs(edge.end - edge.start) >= math.tau * (1 - CLOSE):
            made = self.arc(edge, layer, look)
        else:
            # Only a slice of a circle can be filled, and not a curve.
            left, top, right, bottom = _around([point[:2] for point in curves.flatten(edge, math.inf)])
            size = max(right - left, top - bottom) or 1
            self.new.note("curve-changed: A curve became short lines", size / SMOOTH)
            made = self.closed(curves.flatten(edge, size / SMOOTH), layer, look)
        pen = area.pen
        if pen and (self.colour(pen.colour, layer) != look["colour"] or self.width(pen) > 2 * tables.DOT):
            lines = [Line(edge, pen, not area.open)] if isinstance(edge, list) else [edge]
            lines = edge.parts if isinstance(edge, Outline) else lines
            for part in lines:
                made += self.edge(replace(part, pen=pen), layer, self.look(pen, layer))
        return made

    def reference(self, shape, layer):
        number = self.numbers.get(shape.target)
        if number is None or number not in self.boxes:
            return []
        place = shape.place
        scale = place.scale[0]
        # The program flips it left to right, and a place does that from top to bottom.
        turn = math.degrees(place.angle - math.pi * place.mirrored) % 360
        left, top, right, bottom = self.boxes[number]
        corners = [(x / raw.STEPS, y / raw.STEPS) for x in (left, right) for y in (top, bottom)]
        box = _around(self.places([place.point(corner) for corner in corners]))
        numbers = number, *self.steps(*place.origin[:2]), scale, round(turn * raw.STEPS), MIRRORED * place.mirrored
        return [self.record(raw.GROUP, layer, 0, box, numbers)]

    # Texts.

    def font(self, name, slant, bold):
        """The number of a font, and whether it was in the file. Any other becomes Arial."""
        for number, font in enumerate(self.source.fonts if self.source else []):
            if (font_name(font), bool(font.italic), is_bold(font)) == (name, bool(slant), bold):
                return number, True
        made = _arial(bold, bool(slant))
        if made not in self.fonts:
            self.fonts.append(made)
        return self.fonts.index(made), False

    def text(self, shape, layer):
        lines = shape.text.rstrip().split("\n")
        letters = "\n".join(lines).encode("cp1252", "replace") + b"\0"
        if not any(line.strip() for line in lines) or not shape.height:
            return []
        bold = shape.bold
        number, known = self.font(shape.font, shape.slant, bold)
        size = shape.height / arial.CAPITAL
        usual, longest = max((arial.width(line, bold) * size, len(line)) for line in lines)
        gap = shape.letter_spacing * size * arial.LETTER if known else 0
        wide = usual + gap * max(0, longest - 1)
        if shape.length and (known or longest < 2):
            wide = shape.length
        elif shape.length and not 1 / LOOSE < shape.length / wide < LOOSE:
            if shape.length < SQUEEZED * wide:
                self.new.note("text-changed: A text is smaller, as the letters are wider")
                size *= shape.length / (SQUEEZED * wide)
                usual *= shape.length / (SQUEEZED * wide)
            gap = (shape.length - usual) / (longest - 1)
            wide = shape.length
            if gap > 0 and len(lines) > 1:
                # The program cuts these into more lines, however much room there is.
                self.new.note("text-changed: A text with several lines became several texts")
                made = []
                for place, line in enumerate(lines):
                    down = place * shape.line_spacing * shape.height
                    x, y = (
                        shape.position[0] + down * math.sin(shape.angle),
                        shape.position[1] - down * math.cos(shape.angle),
                    )
                    long = arial.width(line, bold) * size + gap * max(0, len(line) - 1)
                    made += self.text(replace(shape, text=line, position=(x, y), length=long), layer)
                return made
        step = measures(self.fonts[number])[2] * size
        more = shape.line_spacing * shape.height - step if len(lines) > 1 else 0
        if len(lines) > 1:
            wide = wide * ROOM + 2 * max(gap, 0) + size
        points = max(1, round(size / self.inch * tables.POINT * 1000))
        anchor, justified = {"left": (0, 0), "centre": (2, CENTRED), "right": (4, RIGHT)}[shape.align]
        bits = anchor | justified | BASELINE | SEVERAL * (len(lines) > 1)
        tenths = round(math.degrees(shape.angle) * 10) % 3600
        way = tenths // 900 + 4 * bool(tenths % 900)  # it isn't drawn if this doesn't fit
        x, y = self.steps(*shape.position[:2])
        numbers = (
            len(letters),
            number,
            *self.steps(wide),
            len(lines),
            x,
            y,
            *self.steps(gap, more),
            tenths,
            points,
            bits,
        )
        left = -anchor / 4 * wide
        cos, sin = math.cos(shape.angle), math.sin(shape.angle)
        corners = [
            (shape.position[0] + a * cos - b * sin, shape.position[1] + a * sin + b * cos)
            for a in (left, left + wide)
            for b in (size, -0.25 * size - (len(lines) - 1) * (step + more))
        ]
        colour = self.colour(shape.pen.colour, layer)
        box = _around(self.places(corners))
        return [self.record(raw.TEXT, layer, colour, box, numbers, (), letters, way, tables.THIN)]

    # Dimensions, which are from the program itself or made from another's.

    def dimension(self, shape, layer):
        style, points = shape.style, [point[:2] for point in shape.places[:3]]
        turn, flipped = _moved(style.points, points)
        if turn:
            points, style = labels.turned(style, points, turn, flipped)
        elif style.kind in (labels.SLOPING, labels.DIAMETER, labels.RADIUS):
            start = math.degrees(math.atan2(points[1][1] - points[0][1], points[1][0] - points[0][0]))
            style = replace(style, angles=(start, start + 90 if style.kind == labels.SLOPING else style.angles[1]))
        number, _ = self.font(style.font, style.font.endswith("Italic"), style.bold)
        text, wide = style.text, style.width
        if shape.text != labels.plain(text):
            text, wide = shape.text, arial.width(shape.text, style.bold) * style.size
        letters = text.encode("cp1252", "replace") + b"\0"
        places = [value for place in self.places(points) for value in place]
        points = max(1, round(style.size / self.inch * tables.POINT * 1000))
        angles = (round(angle % 360 * raw.STEPS) for angle in style.angles)
        numbers = len(letters), number, *self.steps(wide), 1, *places, points, *angles
        box = _around(list(zip(places[::2], places[1::2], strict=True)))
        colour = self.colour(shape.pen.colour, layer)
        return [
            self.record(raw.DIMENSION, layer, colour, box, numbers, (), letters, style.kind, style.flags, style.subtype)
        ]


def _shrunk(new):
    """How many times smaller most of the new dimensions got, as they're in a view with a scale or have another unit."""
    shapes = (shape for item in new.everything() for shape in item.shapes if isinstance(shape, Dimension))
    sizes = Counter(
        float(f"{abs(turn):.5g}")
        for shape in shapes
        if (turn := _moved(shape.style.points, [point[:2] for point in shape.places[:3]])[0])
    )
    return sizes.most_common(1)[0][0] if sizes else 1


def _moved(old, new):
    """What points were turned and made bigger by, as a complex number, and whether they were turned over before that.

    It's None if they've moved in some other way.
    """
    old, new = ([complex(*point) for point in points] for points in (old, new))
    far = max(range(1, len(old)), key=lambda place: abs(old[place] - old[0]))
    if old[far] == old[0]:
        return None, False
    near = 3 / raw.STEPS + CLOSE * max(map(abs, new))
    for flipped in (False, True):
        ways = [(point - old[0]).conjugate() if flipped else point - old[0] for point in old]
        turn = (new[far] - new[0]) / ways[far]
        if turn and all(abs(new[0] + turn * way - point) < near for way, point in zip(ways, new, strict=True)):
            return turn, flipped
    return None, False


def _three(widths):
    """The widths of thin, normal and thick lines, given how often each is used."""
    found = sorted(widths)
    if len(found) == 1:
        return found[0] / 2, found[0], 2 * found[0]
    if len(found) == 2:
        return found[0] / 2, *found
    middle = max(found[1:-1], key=lambda width: widths[width])
    return found[0], middle, found[-1]


def _far(style, other):
    """How different two pairs of a dash and a gap are."""
    return sum(abs(math.log(max(a, 1e-6) / max(b, 1e-6))) for a, b in zip(style, other, strict=True))


def _around(points):
    """The left, top, right and bottom of some points."""
    xs, ys = zip(*points, strict=True)
    return min(xs), max(ys), max(xs), min(ys)


def _is_box(corners):
    """Whether four corners are those of an upright rectangle, in order."""
    left, top, right, bottom = _around(corners)
    whole = set(corners) == {(left, top), (right, top), (right, bottom), (left, bottom)}
    return whole and all(a[0] == b[0] or a[1] == b[1] for a, b in itertools.pairwise(corners))


def _arial(bold=False, italic=False):
    return Font(*tables.ARIAL, tables.BOLD if bold else tables.PLAIN, int(italic), 134, 1, b"Arial".ljust(32, b"\0"))


def _region(shown):
    """The part to print that every drawing has, which is all of these layers."""
    return bytes(3) + b"default".ljust(16, b"\0") + bytes(24) + shown
