"""Turns a general drawing into a SuperCAD file.

SuperCAD only fills rectangles, circles, ellipses and slices of them. Any other area is an outline and flood fills in
it, which depend on what's on the screen already, so everything is also drawn on a screen of our own here.
"""

import itertools
import math
from dataclasses import replace

from oldcad import curves, drawing, geometry, parts
from oldcad.extent import around, points_of
from oldcad.gem.ends import ARROW, ROUND, arrow_size
from oldcad.gem.ink import INK, PALETTE, PAPER, in_black_and_white, is_plain
from oldcad.gem.tables import BOLD, ITALIC, LIGHT, OUTLINED, SHADOWED, UNDERLINED, WHITE, encode
from oldcad.shapes import Arc, Area, Ellipse, Line, Marker, Outline, Pen, Place, Reference, Text
from oldcad.simplify import Limits, at_real_size, simplify
from oldcad.supercad import document as raw
from oldcad.supercad import letters, tables
from oldcad.supercad.convert import (
    ENDED,
    PROGRAM,
    Converter,
    convert,
    place_of,
    reach_of,
)
from oldcad.supercad.document import Document, Layer, Library, Record, Symbol
from oldcad.supercad.screen import Screen, TooMuch
from oldcad.supercad.tables import DOT, UNIT

MOST = 32767  # bytes in a file. The program said that it couldn't load a bigger one
MOST_LETTERS = 60  # that a text had when the program showed it. Nobody knows if it can have more
WIDTHS = 1, 3, 5, 7  # dots
LEAST_SCALE, MOST_SCALE = 3, 40  # tenths, where the program's buttons stop
SMALL = 20  # times bigger than what isn't filled of an area, if that doesn't matter
SAFE = 2  # dots from the edge of an area, for where a fill starts
MOST_FLOODS = 40  # in one area
FEW_FLOODS = 8  # any more in a black area are lines instead
FURTHEST = 8000  # units from the corner of the sheet. Anything that goes further is cut off
LARGEST = 4000  # units, for a radius
MARGIN = 0.95  # how much of the sheet a drawing takes up, at most
CLOSE = 1.04  # how much bigger than the part to draw on a sheet can be, as that leaves out the edges of the paper
EDGE = 0.5  # millimetres that have to be free at the edge of a sheet
TINY = 0.02  # of the sheet, for a drawing that's made bigger
LONGER = 1.1  # how much longer a text can be than it was
NAME = raw.NAME - 1  # letters
PAGE = 640, 356  # dots that a page of symbols has, for their cells
CELL = 104  # dots, which is the narrowest one, as the name goes in it
PAGES = 11  # that a file of symbols has been seen with
_STYLES = {dots: number for number, dots in reversed(tables.DASHES.items())}
_PATTERNS = {
    tables.dots_of(number): number for number in reversed(range(tables.PATTERNS)) if tables.dots_of(number) is not None
}
HIDES = "Some areas don't hide what's behind them"
EFFECTS = LIGHT | OUTLINED | SHADOWED  # of a text, which a drawing doesn't have a place for


def _is_kept(thing):
    """Whether a curve can stay one."""
    if isinstance(thing, Outline):
        arc = parts.arc_of(thing)
        return bool(arc) and _is_kept(arc)
    return isinstance(thing, Arc) or isinstance(thing, Ellipse) and not parts.untilted(thing).angle


LIMITS = Limits(
    program=PROGRAM,
    unit="mm",
    shapes=(Line, Arc, Ellipse, Area, Text, Reference),
    styles=((), *(dots for dots in tables.DASHES.values() if dots)),
    in_dots=True,
    weights=WIDTHS,
    fills=tuple(tables.fill(number, back) for number in range(tables.PATTERNS) for back in (True, False)),
    palette=PALETTE,
    paper=WHITE,
    layers=raw.LAYERS,
    layer_name=0,
    hides_layers=False,
    text=MOST_LETTERS,
    letters="utf-8",
    aligns=("left",),
    length_of=len,
    turned_arcs=False,
    turned_text=(0, 90, 180, 270),
    slants=(0, letters.LEAN),
    underlines=True,
    bold=True,
    wide_lines=True,
    even=True,
    nested=False,
    ends=True,
    holes=True,
    keeps=_is_kept,
    keeps_fill=lambda fill: (fill.dots in _PATTERNS or is_plain(fill)) and not fill.lines and not fill.marks,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was. A layer stays one if
    it can, and so does a file of symbols. Anything else becomes a drawing.
    """
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    if before and before == original:
        return source.to_bytes(), []
    data, notes = _Writer(original, source, before).run()
    if len(data) > MOST:
        notes.append(drawing.Note(f"It takes up {len(data)} bytes, and SuperCAD can't open more than {MOST}"))
    return data, notes


class _Writer:
    def __init__(self, original, source, before):
        self.original, self.source = original, source
        self.same, self.same_symbols = set(), set()
        self.refused = set()  # symbols that there's no room for
        self.only_symbols = False  # it's a file of those, and nothing has been drawn
        self.paper = _Paper(original)
        if before and source.kind == raw.LIBRARY and before.objects == original.objects:
            # The page isn't in the file, so it doesn't matter how big that is.
            self.only_symbols, self.paper = True, _Paper(replace(original, objects=[]))
        if not before or (before.unit, before.sheet, before.views) != (original.unit, original.sheet, original.views):
            return
        if self.paper.scale != 1 or not all(1 <= number <= raw.LAYERS for number in original.layers):
            return
        were = {item.id: item for item in before.everything()}
        self.same_symbols = {item.id for item in original.symbols if were.get(item.id) == item}
        if source.kind != raw.LIBRARY:
            self.same = {item.id for item in original.objects if were.get(item.id) == item}

    def run(self):
        same = self.same | self.same_symbols
        plain, coloured = in_black_and_white(self.paper.scaled(at_real_size(self.original)), same)
        if self.only_symbols:
            plain = replace(plain, objects=[])
        self.sources = {item.id: item.source for item in self.original.everything()}
        limits = replace(LIMITS, keeps_copy=self.can_copy)
        while True:
            self.new = simplify(plain, limits, same=same)
            for text in self.paper.notes:
                self.new.note(text)
            if coloured:
                self.new.note("Its colours are black and white, as the Atari's screen was")
            self.symbols = _Symbols(self)
            homeless = self.symbols.run()
            if not homeless - self.refused:
                break
            self.refused |= homeless
        libraries = self.symbols.libraries
        if self.only_symbols:
            for library in libraries.values():
                library.length = len(library.to_bytes()) // 2
            return Document(raw.LIBRARY, {}, libraries).to_bytes(), self.new.notes
        return self.document(self.layers(), libraries).to_bytes(), self.new.notes

    def can_copy(self, symbol, place):
        """Whether a copy of a symbol can be one here, given what's in that and where it goes."""
        tenths = place.scale[0] * 10
        quarters = place.angle / (math.pi / 2)
        if abs(tenths - round(tenths)) > 0.02 or not LEAST_SCALE <= round(tenths) <= MOST_SCALE:
            return False
        if abs(quarters - round(quarters)) > 1e-6 or symbol.id in self.refused:
            return False
        if symbol.id in self.same_symbols:
            return True
        # Words and flood fills aren't bigger in a bigger copy, and words are never the wrong way round.
        return round(tenths) == 10 and not place.mirrored or not _is_fussy(symbol)

    def layers(self):
        """The layers of the drawing, which are drawn in their order."""
        old = self.source.layers if self.source and self.source.kind != raw.LIBRARY else {}
        items = {number: [] for number in sorted(old) if number in self.new.layers}
        last = 0
        filled = any(isinstance(shape, Area) for item in self.new.objects for shape in item.picture)
        for item in self.new.objects:
            number = item.layer or min(self.new.layers)
            if number < last and filled:
                self.new.note("SuperCAD draws one layer after another, so other things can be in front now")
            last = max(last, number)
            items.setdefault(number, []).append(item)
        items = items or {1: []}
        items = {number: items[number] for number in sorted(items)}
        size = tables.SHEETS[self.paper.number][1]
        screen = Screen(*(math.ceil(length / DOT) for length in size))
        sight = _Sight(self.symbols.libraries, size[1], screen)
        found = {}
        for number, some in items.items():
            pencil = _Pencil(self, sight, self.paper.at)
            for item in some:
                if item.id in self.same:
                    pencil.add(item.source)
                else:
                    pencil.item(item)
            layer = old.get(number)
            found[number] = Layer(sheet=self.paper.number, records=pencil.records)
            if layer:
                kept = layer.records == pencil.records
                more = {"length": layer.length, "counts": layer.counts, "rest": layer.rest} if kept else {}
                found[number] = Layer(layer.names, layer.sheet, layer.spare, pencil.records, **more)
        return found

    def document(self, layers, libraries):
        if self.source and self.source.kind == raw.LAYER and list(layers) == [1] and not libraries:
            layers[1].length = len(layers[1].to_bytes()) // 2
            return Document(raw.LAYER, layers)
        names = [(raw.LAYER, number) for number in layers] + [(raw.LIBRARY, number) for number in libraries]
        order = [name for name in (self.source.order if self.source else []) if name in names]
        order += [name for name in names if name not in order]
        if len(libraries) > 1:
            self.new.note("SuperCAD can show a drawing with several files of symbols, but not save it")
        return Document(raw.DRAWING, layers, libraries, order)


def _is_mark(item):
    return bool(item.picture) and all(isinstance(shape, Marker) for shape in item.picture)


def _is_fussy(item, deep=0):
    """Whether something in a symbol only looks right in a copy that has its own size."""
    if deep > drawing.DEEPEST:
        return True
    for shape in item.picture:
        if isinstance(shape, Text) or getattr(shape, "pen", None) and shape.pen.width:
            return True
        if isinstance(shape, Area) and (len(shape.boundaries) != 1 or not _has_shape(shape.boundaries[0])):
            return True
    return any(_is_fussy(child, deep + 1) for child in item.children)


def _has_shape(edge):
    """Whether an area with this edge is one of the shapes that the program fills by itself."""
    return parts.is_box(edge) if isinstance(edge, list) else _is_kept(edge) and _is_solid(edge)


def _is_solid(edge):
    """Whether a curve goes all the way round, or is the outline of a slice."""
    return isinstance(edge, Outline) or abs(edge.end - edge.start) >= math.tau * (1 - 1e-6)


class _Paper:
    """The sheet, and where things go on it."""

    def __init__(self, original):
        self.notes = []
        self.scale, self.offset = 1, (0, 0)  # millimetres in the drawing for each on the sheet, and then on that
        scales = {layer.scale for layer in original.layers.values() if layer.scale}
        if original.sheet and (original.views or len(scales) == 1):
            self.scale = 1 if original.views else scales.pop()
            self.for_sheet(original)
        else:
            self.choose(original)
        self.high = tables.SHEETS[self.number][1][1]

    def for_sheet(self, original):
        """The sheet that's most like one that the drawing has."""
        if at_real_size(original) is not original:
            ((_, view),) = original.views.items()
            size, inch = drawing.UNITS.get(original.unit, 1) / view.scale, drawing.UNITS[original.sheet.unit]
            self.scale = view.scale
            self.offset = tuple(
                start * size + place * inch for start, place in zip(view.origin, view.corner, strict=True)
            )
        wanted = original.millimetres
        for number in tables.SHEETS:
            if all(abs(a - b) < 0.1 for a, b in zip(_size(number), wanted, strict=True)):
                self.number = number
                return
        shares = {number: min(a / b for a, b in zip(_size(number), wanted, strict=True)) for number in tables.SHEETS}
        fits = [number for number, share in shares.items() if share * CLOSE >= 1]
        self.number = min(fits, key=lambda number: math.prod(_size(number))) if fits else max(shares, key=shares.get)
        if not fits:
            share = shares[self.number]
            self.notes.append("The sheet is smaller, as SuperCAD doesn't have paper that big")
            self.scale /= share
            self.offset = tuple(value * share for value in self.offset)
            wanted = [length * share for length in wanted]
        self.offset = tuple(
            value + (a - b) / 2 for value, a, b in zip(self.offset, _size(self.number), wanted, strict=True)
        )

    def choose(self, original):
        """Find a sheet and a scale for a drawing that doesn't have one."""
        # Marks aren't written, so they don't need any room.
        seen = [item for item in original.objects if item.children or not _is_mark(item)]
        left, bottom, right, top = around(replace(original, objects=seen))
        needed = right - left, top - bottom
        known = {layer.scale for layer in original.layers.values() if layer.scale}
        known |= {item.scale for item in original.everything() if item.scale}
        self.scale = known.pop() if len(known) == 1 else 0
        if self.scale:
            self.number = self.least(needed, self.scale)
            if not self.number:
                self.notes.append(f"It's too big for SuperCAD's paper at 1:{self.scale:g}, so it's smaller")
                self.scale = 0
        if not self.scale:
            self.number = raw.A4 if needed[1] >= needed[0] else raw.A4_SIDEWAYS
            share = max(need / (length * MARGIN) for need, length in zip(needed, _size(self.number), strict=True))
            self.scale = 1
            if share > 1:
                steps = (step * 10**power for power in range(300) for step in (1, 2, 5))
                self.scale = next(step for step in steps if step >= share)
            elif 0 < share < TINY:
                self.scale = max(1e-6, 10.0 ** math.ceil(math.log10(share)))
        if self.scale != 1:
            self.notes.append(f"It's at 1:{self.scale:g} on the sheet")
        middle = (left + right) / 2, (bottom + top) / 2
        size = _size(self.number)
        edge = EDGE * self.scale
        far = [length * self.scale - edge for length in size]
        if seen and (left < edge or bottom < edge or right > far[0] or top > far[1]):
            self.notes.append("It was moved to the middle of the sheet")
            self.offset = tuple(length / 2 - place / self.scale for length, place in zip(size, middle, strict=True))

    @staticmethod
    def least(needed, scale):
        """The smallest sheet with room for something, or None."""
        fits = [
            number
            for number in tables.SHEETS
            if all(need <= (length - 2 * EDGE) * scale for need, length in zip(needed, _size(number), strict=True))
        ]
        return min(fits, key=lambda number: math.prod(_size(number)), default=None)

    def scaled(self, original):
        """The drawing with the scale on its layers, for what has a size on paper."""
        layers = {number: replace(layer, scale=layer.scale or self.scale) for number, layer in original.layers.items()}
        return original if original.sheet else replace(original, layers=layers)

    def at(self, point):
        """A place on the sheet in units, from one in the drawing in millimetres."""
        x, y = (value / self.scale + away for value, away in zip(point[:2], self.offset, strict=True))
        return x / UNIT, self.high - y / UNIT

    def long(self, length):
        return length / self.scale / UNIT


def _size(number):
    """How big the part of a sheet is that can be drawn on, in millimetres."""
    return tuple(length * UNIT for length in tables.SHEETS[number][1])


class _Sight:
    """What's on the screen so far."""

    def __init__(self, libraries, high, screen):
        self.screen = screen
        self.hand = Converter(Document(raw.DRAWING))
        self.hand.new = drawing.Drawing(PROGRAM, [], "mm")
        self.hand.high = high
        for slot, library in libraries.items():
            self.hand.records |= {(slot, symbol.number): symbol.records for symbol in library.symbols}

    def add(self, record):
        for part in self.hand.loose([record]):
            if part.known:
                self.hand.look(part, self.screen)


class _Pencil:
    """Makes the records for some shapes."""

    def __init__(self, writer, sight, at):
        self.writer, self.new, self.sight, self.place = writer, writer.new, sight, at
        self.long = writer.paper.long
        self.records = []
        self.was = None

    def add(self, record):
        self.records.append(record)
        self.sight.add(record)

    def item(self, item):
        was = self.writer.sources.get(item.id)
        self.was = was if isinstance(was, Record) else None
        for shape in item.shapes:
            if isinstance(shape, Area):
                self.area(shape)
            elif isinstance(shape, Text):
                self.text(shape)
            elif isinstance(shape, Reference):
                self.copy(shape)
            else:
                self.line(shape)

    def at(self, point):
        """A place in whole units."""
        return tuple(_whole(value) for value in self.place(point))

    def flat(self, shape):
        """The points on a curve, or a list of them, in units."""
        points = shape if isinstance(shape, list) else curves.flatten(shape, DOT * UNIT * self.writer.paper.scale / 4)
        return [self.place(point) for point in points]

    # Lines.

    def line(self, shape):
        pen = shape.pen
        if pen.colour == PAPER:
            self.new.note("White lines were left out")
            return
        if pen.width:
            weight = self.long(pen.width) / DOT
            if weight > WIDTHS[-1] + 1:
                self.wide(shape)
                return
            pen = replace(pen, width=0, weight=min(WIDTHS, key=lambda dots: abs(dots - weight)))
            shape = replace(shape, pen=pen)
        if pen.weight > 1 and any(pen.dots):
            self.new.note("A wide line lost its dashes")
            pen = replace(pen, dots=())
            shape = replace(shape, pen=pen)
        ends = self.ends(shape)
        if ends is None:
            self.line(replace(shape, ends=("", ""), end_sizes=(0, 0)))
            for part in parts.line_ends(shape, self.writer.paper.scale):
                self.area(part)
            return
        look = _STYLES.get(pen.dots, 1), round(pen.weight)
        if isinstance(shape, Outline):
            for part in shape.parts:
                self.line(replace(part, pen=pen))
            return
        if isinstance(shape, (Arc, Ellipse)):
            if self.arc(shape, ends, look):
                return
            self.new.note("A curve became short lines")
        points = self.flat(shape)
        if getattr(shape, "closed", False):
            corners = [tuple(map(_whole, point)) for point in points[:-1]]
            if parts.is_box(corners) and _is_near(points):
                self.add(Record(raw.BOX, (*map(min, *corners), *map(max, *corners), *look)))
                return
        self.lines(points, ends, look)

    def lines(self, points, ends, look):
        """Straight lines from point to point, which are in units."""
        runs = [points] if _is_near(points) else geometry.clip_line(points, (-FURTHEST, -FURTHEST, *[FURTHEST] * 2))
        if runs != [points]:
            self.new.note("Lines that go far beyond the sheet were cut off")
            ends = 0, 0
        for run in runs:
            dashes = [DOT * length for length in tables.DASHES.get(look[0], ())]
            if dashes and len(run) > 2 and min(itertools.starmap(math.dist, itertools.pairwise(run))) < sum(dashes):
                # Each line starts its dashes again, so short ones wouldn't have any gaps.
                for dash in geometry.split_dashes([run], dashes, geometry.MOST_CORNERS):
                    self.run(dash, (0, 0), (1, look[1]))
                self.new.note("The dashes of a curve became single lines")
                continue
            self.run(run, ends, look)

    def run(self, points, ends, look):
        whole = [tuple(map(_whole, point)) for point in points]
        kept = [point for point, before in zip(whole, [None, *whole], strict=False) if point != before]
        kept = kept if len(kept) > 1 else kept * 2
        last = len(kept) - 2
        for place, (a, b) in enumerate(itertools.pairwise(kept)):
            here = ends[0] if place == 0 else 0, ends[1] if place == last else 0
            self.add(Record(raw.LINE, (*a, *b, *here, *look)))

    def ends(self, shape):
        """What's on the ends of a line as the file has them, or None if it can't."""
        named, sizes = getattr(shape, "ends", ("", "")), getattr(shape, "end_sizes", (0, 0))
        usual, _ = arrow_size(shape.pen.weight, DOT)
        found = [ARROW if name == "arrow" else 0 for name in named]
        for name, size in zip(named, sizes, strict=True):
            if name and (name != "arrow" or size and not 0.5 < self.long(size) / usual < 2):
                return None
        if self.was and self.was.kind in ENDED:
            were = self.was.values[ENDED[self.was.kind]]
            found = [ROUND if old == ROUND and not new else new for old, new in zip(were, found, strict=True)]
        return tuple(found)

    def wide(self, shape):
        """A line that's wider than the program's are, as an area."""
        pen = shape.pen
        if any(pen.dots):
            self.new.note("A wide line lost its dashes")
        for points in curves.strokes(replace(shape, pen=Pen(colour=pen.colour)), self.writer.paper.scale * UNIT):
            if edge := geometry.widen(points, pen.width):
                self.area(Area([edge[:-1]], tables.fill(tables.SOLID), Pen(colour=INK)))

    def arc(self, shape, ends, look):
        """Write an arc if the file can have it."""
        found = self.round(shape)
        if not found:
            return False
        numbers, swapped = found
        kind = raw.ARC if len(numbers) == 5 else raw.ELLIPSE
        self.add(Record(kind, (*numbers, *(ends[::-1] if swapped else ends), *look)))
        return True

    def round(self, shape):
        """The numbers of an arc or part of an ellipse, and if it goes the other way, or None if it can't be one."""
        shape = parts.untilted(shape)
        single = isinstance(shape, Arc)
        if not single and shape.angle:
            return None
        radii = [_whole(self.long(radius)) for radius in ((shape.radius,) if single else shape.radii)]
        middle = self.place(shape.centre)
        if not _is_near([middle]) or max(radii) > LARGEST or min(radii) < 1:
            return None
        turn = shape.end - shape.start
        angles = 0, 3600
        if abs(turn) < math.tau * (1 - 1e-6):
            first, last = sorted((shape.start, shape.end))
            first, last = (round(math.degrees(angle) * 10) % 3600 for angle in (first, last))
            if first == last:
                return None
            angles = first, last or 3600
        return (*map(_whole, middle), *radii, *angles), turn < 0

    # Areas.

    def area(self, shape):
        number, pen = _pattern(shape.fill), shape.pen
        pen = None if pen and pen.colour == PAPER else pen
        if number == tables.EMPTY and not (pen and len(shape.boundaries) == 1 and self.shaped(shape.boundaries[0], 0)):
            if self.is_over_something(shape):
                self.new.note(HIDES)
            self.edges(shape, pen)
            return
        record = self.shaped(shape.boundaries[0], number) if len(shape.boundaries) == 1 else None
        see_through = shape.fill.dots and not shape.fill.back
        if record and not (see_through and self.is_over_something(shape)):
            self.add(record)
            plain = pen and pen.weight == 1 and not pen.width and not any(pen.dots)
            if not pen and number != tables.SOLID:
                self.new.note("An area has a thin line round it, as it can't be without one")
            elif pen and not plain:
                if any(pen.dots):
                    self.new.note("The dashes round an area have a thin line behind them")
                self.edges(shape, pen)
            return
        if shape.fill.dots and not see_through and self.is_over_something(shape):
            self.new.note(HIDES)
        self.flood(shape, number, pen)

    def edges(self, shape, pen):
        """The lines round an area."""
        for edge in shape.boundaries if pen else []:
            self.line(Line(edge, pen, not shape.open) if isinstance(edge, list) else replace(edge, pen=pen))

    def shaped(self, edge, number):
        """The record for an area that's one of the program's own shapes, or None."""
        if isinstance(edge, list):
            points = [self.place(point) for point in edge]
            corners = [tuple(map(_whole, point)) for point in points]
            if not parts.is_box(corners) or not _is_near(points):
                return None
            return Record(raw.FILLED_BOX, (*map(min, *corners), *map(max, *corners), number))
        if not _is_kept(edge) or not _is_solid(edge):
            return None
        if isinstance(edge, Outline):
            edge = parts.arc_of(edge)
            if edge.radii[0] == edge.radii[1]:
                edge = Arc(edge.centre, edge.radii[0], edge.start + edge.angle, edge.end + edge.angle, edge.pen)
        found = self.round(edge)
        return found and Record(raw.SLICE if len(found[0]) == 5 else raw.ELLIPSE_SLICE, (*found[0], number))

    def inside(self, edges):
        """The dots of the screen in an area, whose edges are in units, as a screen that's just big enough for it."""
        whole = self.sight.screen
        points = [[tuple(math.floor(value / DOT) for value in point) for point in edge] for edge in edges]
        xs, ys = zip(*itertools.chain(*points), strict=True)
        left, top = max(whole.left, min(xs)), max(whole.top, min(ys))
        wide = min(whole.left + whole.wide, max(xs) + 1) - left
        high = min(whole.top + whole.high, max(ys) + 1) - top
        if wide < 1 or high < 1:
            return None
        found = Screen(wide, high, left, top)
        found.area(points)
        return found

    def is_over_something(self, shape):
        """Whether there's something behind an area already."""
        try:
            found = self.inside([self.flat(edge) for edge in shape.boundaries])
        except TooMuch:
            return False
        return bool(found) and any(self.sight.screen.black(y, found.left, row) for y, row in _rows(found))

    def flood(self, shape, number, pen):
        """An area that's an outline and some flood fills. It doesn't need the outline if there are lines already."""
        edges = [self.flat(edge) for edge in shape.boundaries]
        if not all(map(_is_near, edges)):
            box = -FURTHEST, -FURTHEST, FURTHEST, FURTHEST
            edges = [geometry.clip_area(edge, box) for edge in edges]
        edges = [edge for edge in edges if len(edge) > 2]
        if not edges:
            return
        try:
            area = self.inside(edges)
            closed = not pen and area and self.is_closed(area)
            if not closed:
                thin = Pen(colour=INK)
                if not pen and number != tables.SOLID:
                    self.new.note("An area has a thin line round it, as it can't be without one")
                for edge, points in zip(shape.boundaries, edges, strict=False):
                    # Lines that meet leave no gap for the fill to get out, and an arc might.
                    if len(shape.boundaries) == 1 and not isinstance(edge, (list, Outline)) and _is_solid(edge):
                        self.line(replace(edge, pen=thin))
                    else:
                        self.run([*points, points[0]], (0, 0), (1, 1))
            if area:
                self.fill(area, number)
        except TooMuch:
            self.new.note("It has too much in it for some of its areas to be filled")
        if pen and (pen.weight > 1 or pen.width):
            self.edges(shape, pen)

    def is_closed(self, area):
        """Whether what's on the screen already keeps a fill in an area."""
        start = self.widest(self.white(area))
        kept = list(self.sight.screen.rows)
        found = start and self.sight.screen.flood(*start, bytes(8))
        self.sight.screen.rows = kept
        return bool(found) and self.is_in(found, area)

    def is_in(self, rows, area):
        """Whether the dots of a fill are all in an area, or beside it, as its edge is on the lines round it."""
        for y, bits in rows.items():
            room = 0
            for row in (y - 1, y, y + 1):
                if area.top <= row < area.top + area.high:
                    room |= area.rows[row - area.top]
            room <<= area.left - self.sight.screen.left
            if bits & ~(room | room << 1 | room >> 1):
                return False
        return True

    def white(self, area):
        """The rows of an area that nothing has been drawn on, by their numbers."""
        found = {}
        for y, row in _rows(area):
            row &= ~self.sight.screen.black(y, area.left, row)
            if row:
                found[y] = row << area.left - self.sight.screen.left
        return found

    def widest(self, rows):
        """The best place to start a fill in some rows of dots, which is in the longest run of them.

        If it can, it stays away from the edges, as those can be a dot further on in another size or in a copy of a
        symbol. In a symbol there has to be room for that.
        """
        inner = rows
        for _ in range(SAFE):
            inner = {
                y: left
                for y, row in inner.items()
                if (left := row & row << 1 & row >> 1 & inner.get(y - 1, 0) & inner.get(y + 1, 0))
            }
        if not inner and self.sight.screen.endless:
            return None
        found = ((end - start, start, y) for y, row in (inner or rows).items() for start, end in letters.runs(row))
        long, start, y = max(found, default=(0, 0, 0))
        return (self.sight.screen.left + start + long // 2, y) if long else None

    def fill(self, area, number):
        """Flood all the white places in an area."""
        screen = self.sight.screen
        white = self.white(area)
        records, kept = [], list(screen.rows)
        dots = tables.dots_of(number) or bytes([255] * 8)
        most = FEW_FLOODS if number == tables.SOLID else MOST_FLOODS
        while white and len(records) < most:
            start = self.widest(white)
            if not start:
                break
            x, y = start
            before = list(screen.rows)
            found = screen.flood(x, y, dots)
            if self.is_in(found, area):
                records.append(Record(raw.SEED, (x * DOT + DOT // 2, y * DOT + DOT // 2, number)))
            else:
                screen.rows = before  # it's outside the lines that go round the rest
            white = {row: left for row, bits in white.items() if (left := bits & ~found.get(row, 0))}
            if not found:
                break
        if not white:
            self.records += records
            return
        if number != tables.SOLID:
            self.records += records
            if SMALL * sum(map(int.bit_count, white.values())) > sum(map(int.bit_count, area.rows)):
                self.new.note("A pattern is missing in some small parts of an area, as there are too many of them")
            return
        screen.rows = kept
        for y, row in _rows(area):
            for start, end in letters.runs(row):
                level = y * DOT + DOT // 2
                ends = (area.left + start) * DOT + DOT // 2, level, (area.left + end - 1) * DOT + DOT // 2, level
                self.add(Record(raw.LINE, (*ends, 0, 0, 1, 1)))

    # Texts and copies.

    def text(self, shape):
        if not shape.text.strip() or shape.height <= 0:
            return
        said = bytes(encode(shape.text))
        style = self.was.values[2] & EFFECTS if self.was and self.was.kind == raw.TEXT else 0
        style |= (ITALIC if shape.slant else 0) | (UNDERLINED if shape.underlined else 0)
        style |= BOLD if shape.bold else 0
        if "?" in said.decode("latin-1") and said.count(b"?") > shape.text.count("?"):
            self.new.note("SuperCAD doesn't have some of the letters")
        dots, room = self.long(shape.height) / DOT, self.long(shape.length) / DOT * LONGER if shape.length else math.inf
        capitals = {height: size.font.capital * size.zoom for height, size in letters.SIZES.items()}
        fits = [height for height in capitals if len(said) * letters.spacing(height, style) <= room]
        height = min(fits or [min(capitals)], key=lambda height: abs(math.log(capitals[height] / dots)))
        if abs(capitals[height] / dots - 1) > 0.02:
            self.new.note("A text has the nearest size there is, as SuperCAD only has six")
        x, y = self.place(shape.position)
        if not _is_near([(x, y)]):
            self.new.note("Something too far from the sheet was left out")
            return
        turn = round(shape.angle / (math.pi / 2)) % 4 * 900
        record = Record(raw.TEXT, (_whole(x), _whole(y), style, height, turn), said + bytes(2 - len(said) % 2))
        if shape.pen.colour == PAPER and not self.is_on_black(record):
            self.new.note("White words were left out, as there's nothing black behind them")
            return
        self.add(record)

    def is_on_black(self, record):
        x, y, style, height, turn = record.values
        dots = letters.turned(letters.dots(record.text, height, style), turn)
        x, y = x // DOT, y // DOT
        black = sum(bool(self.sight.screen.black(y - up, x + along, 1)) for along, up in dots)
        return 2 * black > len(dots)

    def copy(self, shape):
        found = self.writer.symbols.places.get(shape.target)
        if not found:
            return
        slot, symbol, middle = found
        x, y = self.place(shape.place.point(middle))
        if not _is_near([(x, y)]):
            self.new.note("Something too far from the sheet was left out")
            return
        scale, quarters = round(shape.place.scale[0] * 10), round(shape.place.angle / (math.pi / 2)) % 4
        turn, mirror = quarters * 900, int(shape.place.mirrored)
        if self.was and self.was.kind == raw.PLACED:
            # The same can be said in two ways.
            old = Place.at((0, 0), *place_of(*self.was.values[6:9]))
            new = Place.at((0, 0), *place_of(turn, mirror, scale))
            if all(math.dist(a, b) < 1e-6 for a, b in ((old.x, new.x), (old.y, new.y))):
                turn, mirror = self.was.values[6:8]
        left, top, right, low = _box(symbol.records)
        size = (right - left, low - top)[:: -1 if quarters % 2 else 1]
        self.add(Record(raw.PLACED, (slot, symbol.number, _whole(x), _whole(y), *size, turn, mirror, scale)))


class _Symbols:
    """Makes the files of symbols."""

    def __init__(self, writer):
        self.writer, self.new = writer, writer.new
        self.places = {}  # the file and the symbol for the number of an object, and where its middle was
        self.old = old = writer.source.libraries if writer.source else {}
        self.libraries = {slot: replace(library, symbols=[]) for slot, library in old.items()}
        self.slots = {id(symbol): slot for slot, library in old.items() for symbol in library.symbols}
        self.cell = None  # where the next one goes

    def run(self):
        """Make them all, and give the numbers of the ones that there's no room for."""
        homeless = set()
        shapes = [shape for item in self.new.everything() for shape in item.shapes]
        used = {shape.target for shape in shapes if isinstance(shape, Reference)}
        for item in self.new.symbols:
            if item.id in self.writer.same_symbols:
                slot = self.slots[id(item.source)]
                self.libraries[slot].symbols.append(item.source)
                self.places[item.id] = slot, item.source, (0, 0)
        for item in self.new.symbols:
            if item.id in self.writer.same_symbols:
                continue
            was = self.writer.sources.get(item.id)
            was = was if isinstance(was, Symbol) and id(was) in self.slots else None
            if not was and item.id not in used and not self.writer.only_symbols:
                self.new.note("A symbol that isn't used was left out")
                continue
            if not self.make(item, was):
                homeless.add(item.id)
        for slot, library in list(self.libraries.items()):
            if slot in self.old and self.old[slot].symbols != library.symbols:
                library.count, library.rest = None, b""
            if not library.symbols and not library.highest:
                del self.libraries[slot]
        return homeless

    def make(self, item, was):
        """Add a new symbol, whose places are from its middle, or say that it can't be one."""
        long, size = self.writer.paper.long, UNIT * self.writer.paper.scale
        points = [point for part in item.children for shape in part.shapes for point in points_of(shape)] or [(0, 0)]
        xs, ys = ([round(long(value)) for value in values] for values in zip(*(p[:2] for p in points), strict=True))
        x, y = (0, 0) if was else ((min(values) + max(values)) // 2 for values in (xs, ys))
        reach = [min(LARGEST, max(abs(value - at) for value in values)) for values, at in ((xs, x), (ys, y))]
        across, down = (value // DOT + 40 for value in reach)
        screen = Screen(2 * across, 2 * down, -across, -down, endless=True)
        pencil = _Pencil(self.writer, _Sight({}, 0, screen), lambda point: (long(point[0]) - x, y - long(point[1])))
        for part in item.children:
            pencil.item(part)
        records, middle = pencil.records, (x * size, y * size)
        cell = self.room(_box(records))
        if not cell:
            return False
        slot = self.slots[id(was)] if was else min(self.libraries, default=1)
        library = self.libraries.setdefault(slot, Library())
        number = was.number if was else library.highest + 1
        library.highest = max(library.highest, number)
        name = was.name if was and was.title == bytes(encode(item.name)) else b""
        if not name:
            name = bytes(encode(item.name))[:NAME].ljust(raw.NAME, b"\0")
        page, *cell = cell
        symbol = Symbol(number, name, records, page, *cell)
        library.symbols.append(symbol)
        self.places[item.id] = slot, symbol, middle
        return True

    def room(self, box):
        """A cell for a symbol on one of the pages, after the ones that are there."""
        wide, high = box[2] - box[0], box[3] - box[1]
        size = max(CELL, 2 * math.ceil(wide / DOT / 2) + 4), 2 * math.ceil(high / DOT / 2) + 14
        if size[0] > PAGE[0] or size[1] > PAGE[1]:
            return None
        if not self.cell:
            pages = [symbol.page for library in self.libraries.values() for symbol in library.symbols]
            self.cell = max(pages, default=-1) + 1, 0, 0, 0
        page, left, top, low = self.cell
        if left + size[0] > PAGE[0]:
            left, top = 0, low
        if top + size[1] > PAGE[1]:
            page, left, top, low = page + 1, 0, 0, 0
        if page >= PAGES:
            return None
        self.cell = page, left + size[0], top, max(low, top + size[1])
        down = top + TOP
        # Its own middle is where 0 is, which can be anywhere in one that was read.
        middle = size[0] // 2 - (box[0] + box[2]) // 2 // DOT, (size[1] - 10) // 2 - (box[1] + box[3]) // 2 // DOT
        return page, (left, down, left + size[0], down + size[1]), size, middle


TOP = 20  # dots from the top of the screen to the first cell


def _pattern(fill):
    """The number of a fill."""
    if is_plain(fill):
        return tables.EMPTY if fill.colour == PAPER else tables.SOLID
    number = _PATTERNS[fill.dots]
    if fill.colour != PAPER:
        return number
    # White dots are on black, or on nothing that anybody can see.
    if fill.back != INK:
        return tables.EMPTY
    return min(range(1, 8), key=lambda other: abs(tables.fill(other).cover - (1 - tables.fill(number).cover)))


def _whole(value):
    return math.floor(value + 0.5)


def _is_near(points):
    """Whether some places in units are near enough to the sheet for the numbers in a file."""
    return all(abs(value) <= FURTHEST for point in points for value in point)


def _box(records):
    """The left, top, right and bottom of some records."""
    points = [point for record in records if record.kind != raw.TEXT for point in reach_of(record)]
    for record in records:
        if record.kind == raw.TEXT:
            x, y, style, height, turn = record.values
            dots = letters.turned(letters.dots(record.text, height, style), turn)
            points += [(x + along * DOT, y - up * DOT) for along, up in dots]
    if not points:
        return 0, 0, 0, 0
    xs, ys = zip(*points, strict=True)
    return min(xs), min(ys), max(xs), max(ys)


def _rows(screen):
    """The rows of a screen that have something on them, with their numbers."""
    return ((y, row) for y, row in enumerate(screen.rows, screen.top) if row)
