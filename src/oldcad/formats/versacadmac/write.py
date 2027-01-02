"""Turns a general drawing into a file for VersaCAD on the Macintosh."""

import itertools
import math
import re
import struct
from collections import Counter
from dataclasses import replace

from oldcad.formats.versacadmac import document as raw
from oldcad.formats.versacadmac import own, tables
from oldcad.formats.versacadmac.convert import MOST_SIDES, USUAL_GROUPS, convert
from oldcad.formats.versacadmac.document import Document, Record, Symbol
from oldcad.model import drawing
from oldcad.model.shapes import (
    BY_LAYER,
    Arc,
    Area,
    Bezier,
    Dimension,
    Ellipse,
    Line,
    Lines,
    Marker,
    Outline,
    Place,
    Reference,
    Table,
    Text,
)
from oldcad.shared import curves, extent, native, parts
from oldcad.shared.simplify import Limits, at_real_size, nearest_style, simplify

LETTERS = 124  # in a text
SHORT = 29  # of those that fit without another record
NAME, GROUP_NAME = 8, 7  # letters
MOST_WIDTH = 31
MARGIN = 1.1  # how much bigger the window is than what's in it
SHELF = "drawing"  # the library that new symbols are in, by name
ARROW_END = 4
HEIGHTS = "top", "bottom"
MOST_HEIGHT = 1e30  # as they're in fewer bytes
GRIDS = 0x102, 0x114, 0x126  # lengths that go with the size of the window


def _keeps(shape):
    if isinstance(shape, Dimension):
        return isinstance(shape.style, own.Ours)
    return isinstance(shape, (Arc, Ellipse, Line)) or isinstance(shape, Bezier) and len(shape.places) == 4


LIMITS = Limits(
    program="VersaCAD",
    unit="",
    shapes=(Arc, Bezier, Ellipse, Line, Marker, Reference, Text),
    styles=tables.STYLES,
    palette=tables.COLOURS,
    layers=250,
    layer_name=0,
    text=raw.MOST_OBJECTS,
    letters=tables.CODEC,
    paper=(255, 255, 255),
    aligns=("left",),
    length_of=tables.width,
    degree=3,
    wide_lines=True,
    keeps=_keeps,
    mirrored_text=True,
    nested=False,
    ends=True,
    furthest=1e30,
)


def write(original, form=Document, limits=LIMITS):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was. A library
    stays one, and anything else becomes a drawing.
    """
    source = original.source if type(original.source) is form and original.source.head else None
    before = convert(source, tolerant=True) if source else None
    original = native.given_back(original, Document)
    if before and before == original and not source.problem:
        return source.file.to_bytes(), []
    same = _unchanged(before, original) if before and before.unit == original.unit else []
    unit = original.unit if original.unit in form.tables.CODES else "mm"
    limits = replace(limits, unit=unit)
    if source and source.library:
        # What shows of a library is only its symbols, in rows.
        original = replace(original, objects=[item for item in original.objects if item.id not in same])
    heights = {item.id: item.attributes for item in original.everything() if _has_heights(item)}
    plain = _without_heights(replace(original, groups=[]), {*heights} - {*same})
    plain = at_real_size(plain)
    new = simplify(own.remade(plain, same, extent.millimetre(plain)), limits, same=same)
    return _Writer(original, new, before, source, same, heights, form).run(), new.notes


def _unchanged(before, original):
    """The numbers of the objects and symbols that are as they were in the file."""
    were = {item.id: item for item in (*before.objects, *before.symbols)}
    symbols = {item.id: item for item in original.symbols if were.get(item.id) == item}

    def whole(item):
        """Whether nothing has changed in the symbols that it shows either."""
        inside = (shape for part in (item, *item.children) for shape in part.shapes)
        return all(shape.target in symbols for shape in inside if isinstance(shape, Reference))

    while changed := [number for number, item in symbols.items() if not whole(item)]:
        for number in changed:
            del symbols[number]
    return [*symbols, *(item.id for item in original.objects if were.get(item.id) == item and whole(item))]


class _Writer:
    def __init__(self, original, new, before, source, same, heights, form):
        self.form, self.tables = form, form.tables
        self.heights = heights
        self.original = original
        self.new = new
        self.before = before
        self.source = source
        self.same = set(same)
        self.library = bool(source and source.library)
        self.unit = self.tables.CODES[new.unit]
        if source and before.unit == new.unit:
            self.unit = source.unit or self.unit
        self.known = {symbol.id: symbol for symbol in new.symbols}
        self.numbers = {}  # of the records for the symbols
        self.boxes = {}
        self.kept_symbols = [symbol for symbol in new.symbols if symbol.id in same]
        self.width_unit = self.tables.width_unit(drawing.UNITS["in"] / drawing.UNITS[new.unit])
        self.pattern = self.find_pattern()
        self.step = self.find_step()
        self.groups = self.find_groups()

    def run(self):
        symbols = self.symbols()
        items = [] if self.library else [record for item in self.new.objects for record in self.records(item)]
        placed = [record for symbol in symbols for record in symbol.records] + items
        uses = Counter(record.number(0x7C) for record in placed if record.shown and record.kind == raw.PLACED)
        for symbol in symbols:
            if not self.library:
                symbol.data = _put(symbol.data, 0x3C, "H", min(uses[symbol.number], raw.MOST_OBJECTS))
        room = len(items), len(symbols), sum(len(symbol.records) for symbol in symbols)
        if not self.library and any(count > most for count, most in zip(room, self.tables.ROOM, strict=True)):
            self.new.note("file-info: The program has to be set up for more objects or symbols to open it")
        file = self.source.file if self.source else self.tables.new_file()
        document = self.form(file, self.header(symbols), items, symbols, self.slots)
        return replace(file, data=document.to_bytes()).to_bytes()

    def record(self, data, note=b""):
        return Record(data, note, self.tables.CODEC)

    def find_pattern(self):
        """How long a whole pattern of dashes is, which is the same for every line in a drawing."""
        sizes = Counter()
        for item in self.new.everything():
            for shape in item.shapes:
                dashes = getattr(getattr(shape, "pen", None), "dashes", ())
                if any(dashes) and item.id not in self.same:
                    sizes[float(f"{sum(dashes) / sum(self.tables.STYLES[self.style(dashes) - 1]):.6g}")] += 1
        kept = [item for item in self.new.everything() if item.id in self.same and item.source]
        old = 0
        if kept and self.source and not self.library:
            (old,) = raw.Record(self.source.head).reals(raw.DASHES, 1)
        pattern = old if old > 0 else sizes.most_common(1)[0][0] if sizes and not self.library else 1
        for size, count in sizes.items():
            if not math.isclose(size, pattern, rel_tol=1e-4):
                self.new.note(
                    "dash-changed: Some dashes have another length, as a drawing only has one for each style",
                    count=count,
                )
        return pattern

    def find_step(self):
        """How much wider each step of width is, in inches in the drawing."""
        if self.library:
            return 1 / 64
        old = struct.unpack_from(">d", self.source.head if self.source else self.tables.header(), raw.WIDTH_STEP)[0]
        if self.same and old > 0:
            return old
        shapes = [shape for item in self.new.everything() for shape in item.shapes if not isinstance(shape, Text)]
        widths = [shape.pen.width for shape in shapes if getattr(shape, "pen", None) and shape.pen.width > 0]
        if not widths:
            return old if old > 0 else 1 / 64
        return max(min(widths), max(widths) / (MOST_WIDTH - 1)) / self.width_unit

    def find_groups(self):
        """The name of the group that each object is in."""
        found, used = {}, {*USUAL_GROUPS}
        for group in self.original.groups:
            plain = group.name.encode(self.tables.CODEC, "replace").decode(self.tables.CODEC)[:GROUP_NAME] or "group"
            name = plain
            for number in itertools.count(2):
                if name not in used:
                    break
                name = f"{plain[: GROUP_NAME - len(str(number))]}{number}"
            if name != group.name:
                self.new.note(f"group-changed: A group has another name, as there's only room for {GROUP_NAME} letters")
            used.add(name)
            for number in group.members:
                if number in found:
                    self.new.note("group-changed: An object can only be in one group")
                found.setdefault(number, name)
        return found

    def symbols(self):
        """The symbols, each with a place in a library."""
        old = {item.id: item for item in self.before.symbols} if self.before else {}
        were, first, listed = {}, {}, []
        # One symbol in the file can have several here, for the looks that its copies have.
        for symbol in sorted(self.new.symbols, key=lambda symbol: symbol.id not in self.same):
            source = old[symbol.id].source if symbol.id in old else None
            if source and source.number not in first:
                were[symbol.id] = old[symbol.id]
                first[source.number] = symbol.id
            elif source and symbol.id in self.same:
                continue
            listed.append(symbol)
        order = {symbol.id: place for place, symbol in enumerate(self.new.symbols)}
        listed.sort(key=lambda symbol: order[symbol.id])
        cells = {number: item.source.cell for number, item in were.items()}
        taken, names = {(item.source.library, item.source.cell) for item in were.values()}, set()
        free = (cell for cell in itertools.count() if (self.shelf, cell) not in taken)
        self.slots = 0
        for place, symbol in enumerate(listed):
            if symbol.id not in cells:
                cells[symbol.id] = next(free)
            self.numbers[symbol.id] = raw.LIBRARY_START + cells[symbol.id] if self.library else place + 1
        if self.library:
            self.slots = max(self.source.slots, max(cells.values(), default=0) + 1)
        for symbol in self.new.symbols:
            if symbol.id not in cells:
                kept = first[old[symbol.id].source.number]
                self.numbers[symbol.id], cells[symbol.id] = self.numbers[kept], cells[kept]
        self.cells = cells
        found = []
        for symbol in listed:
            number = self.numbers[symbol.id]
            wide, high = self.box(symbol.id)[2:]
            left, bottom = self.corner(symbol.id)
            wide, high = wide - left, high - bottom
            old = were.get(symbol.id)
            if symbol.id in self.same:
                data = old.source.data
                records = [self.again(record) for record in old.source.records]
            else:
                data = old.source.data if old else self.blank_symbol(cells[symbol.id])
                data = _put(data, 0x1A, "4d", wide, high, -left, -bottom)
                records = [record for item in symbol.children for record in self.records(item, symbol.id)]
                if records:
                    first = records[0]
                    records[0] = self.record(_put(first.data, 0, "H", first.flags | raw.FIRST), first.note)
            if not old or old.name != symbol.name:
                data = data[:11] + self.symbol_name(symbol.name, names) + data[20:]
            names.add(raw.letters(data[11:20], self.tables.CODEC).lower())
            found.append(Symbol(data, number, records, codec=self.tables.CODEC))
        return found

    @property
    def shelf(self):
        """The name of the library that new symbols are in."""
        first = self.source.symbols[0] if self.library and self.source.symbols else None
        return first.library if first else SHELF

    def blank_symbol(self, cell):
        shelf = self.shelf.encode(self.tables.CODEC)[:NAME].ljust(NAME + 1, b"\0")
        data = (bytes((0, raw.SYMBOL)) + shelf).ljust(raw.SIZE, b"\0")
        return _put(_put(data, 0x14, "H", cell), 0x3E, "4Hd", 1, 1, self.unit, 1, 1)

    def symbol_name(self, name, names):
        plain = (
            re.sub(r"[\x00-\x1f]", "", name).encode(self.tables.CODEC, "replace").decode(self.tables.CODEC)[:NAME]
            or "symbol"
        )
        found = plain
        for number in itertools.count(2):
            if found.lower() not in names:
                break
            found = f"{plain[: NAME - len(str(number))]}{number}"
        if found != name:
            self.new.note(f"symbol-changed: A symbol has another name, as there's only room for {NAME} letters")
        return found.encode(self.tables.CODEC).ljust(NAME + 1, b"\0")

    def again(self, record):
        """A record from the file that this was read from, with the new number of any symbol."""
        if record.shown and record.kind == raw.PLACED:
            number = next(
                (self.numbers[one.id] for one in self.kept_symbols if one.source.number == record.number(0x7C)), 0
            )
            return self.record(_put(record.data, 0x7C, "H", number))
        return record

    def box(self, number, deep=0):
        """The left, bottom, right and top of a symbol, as it was in the drawing."""
        if number not in self.boxes:
            self.boxes[number] = 0, 0, 0, 0  # if it's inside itself
            symbol = self.known.get(number)
            points = []
            for item in symbol.children if symbol else []:
                for shape in item.shapes:
                    points += self.points(shape)
            if points:
                xs, ys = zip(*points, strict=True)
                self.boxes[number] = min(xs), min(ys), max(xs), max(ys)
        return self.boxes[number]

    def corner(self, number):
        """What moves to (0, 0) in a symbol, as the program has the bottom left corner of each one there."""
        return (0, 0) if number in self.same else self.box(number)[:2]

    def points(self, shape):
        """Points that show how far a shape goes."""
        if isinstance(shape, Reference):
            left, bottom, right, top = self.box(shape.target)
            corners = [(left, bottom), (right, bottom), (right, top), (left, top)]
            return [shape.place.point(corner)[:2] for corner in corners]
        if isinstance(shape, Text):
            wide = self.tables.width(shape.text) * shape.width
            place = Place.at(shape.position[:2], angle=shape.angle)
            return [place.point(corner) for corner in ((0, 0), (wide, 0), (wide, shape.height), (0, shape.height))]
        if isinstance(shape, (Dimension, Line, Marker)):
            return [point[:2] for point in shape.places]
        size = shape.radius if isinstance(shape, Arc) else max(shape.radii) if isinstance(shape, Ellipse) else 0
        if not size:
            size = max(math.dist(shape.places[0], point) for point in shape.places) if hasattr(shape, "points") else 1
        return [point[:2] for point in curves.flatten(shape, size / 1000 or 1)]

    def records(self, item, symbol=None):
        """The records for an object that's been cut down to the shapes that there are."""
        if item.id in self.same and item.source:
            return [self.again(record) for record in (item.source if isinstance(item.source, tuple) else [item.source])]
        base = bytearray(raw.SIZE)
        inside = raw.IN_SYMBOL if symbol is not None else 0
        struct.pack_into(">H", base, 0, raw.OBJECT | raw.VALID | inside)
        group = self.groups.get(item.id, USUAL_GROUPS[-1]).encode(self.tables.CODEC)
        base[0x44 : 0x44 + len(group)] = group
        base[2] = item.layer or 1
        base[3] = 0x10
        if item.id in self.heights:
            size = drawing.UNITS.get(self.original.unit, 1) / drawing.UNITS[self.new.unit]
            struct.pack_into(">2f", base, 0x14, *(self.heights[item.id][name].value * size for name in HEIGHTS))
        corner = self.corner(symbol) if symbol is not None else (0, 0)
        found = []
        for shape in item.shapes:
            found += self.shape(shape, bytes(base), corner)
        return found

    def shape(self, shape, base, corner):
        def make(kind, place, form="", *values, angle=0, look=None):
            data = _put(base, 0x1C, "2d", place[0] - corner[0], place[1] - corner[1])
            data = _put(data, 0x3C, "d", angle)
            data = _put(data, 0x4E, "H", kind << 12 | (look or colour))
            return _put(data, 0x50, form, *values)

        pen = getattr(shape, "pen", None)
        colour = self.colour(pen.colour if pen else None, base[2])
        width = 1
        if pen and pen.width and not isinstance(shape, Text):
            step = self.step * self.width_unit
            width = 1 + max(1, min(MOST_WIDTH - 1, round(pen.width / step)))
            if abs((width - 1) * step - pen.width) > 0.1 * pen.width:
                self.new.note("width-changed: The width of a line is the nearest one there is, as they're all in steps")
        base = base[:4] + bytes((width, 1, 0, self.style(pen.dashes or pen.dots) if pen else 1)) + base[8:]
        if isinstance(shape, Reference):
            return [self.copy(shape, base, corner)]
        if isinstance(shape, Text):
            return self.text(shape, make)
        if isinstance(shape, Dimension):
            kind, place, angle, form, values = own.values(shape)
            return [self.record(make(kind, place, form, *values, angle=angle))]
        if isinstance(shape, Marker):
            return [self.record(make(raw.POINT, point)) for point in shape.places]
        if isinstance(shape, Bezier):
            (x, y), *points = (point[:2] for point in shape.places)
            moves = [value for across, up in points for value in (across - x, up - y)]
            return [self.record(make(raw.BEZIER, (x, y), "6d", *moves))]
        if isinstance(shape, Line):
            return self.line(shape, make)
        extra = []
        if isinstance(shape, Arc):
            radii, angle = (shape.radius, shape.radius), 0
            for end in parts.line_ends(shape, self.millimetre()) if any(shape.ends) else []:
                self.new.note("line-changed: The arrowhead on an arc became lines")
                for edge in end.boundaries:
                    if isinstance(edge, list):
                        extra += self.line(Line(edge, replace(pen, dashes=(), dots=()), True), make)
                    else:
                        extra += self.shape(edge, base, corner)
        else:
            radii, angle = shape.radii, shape.angle
        turn = shape.end - shape.start
        ends = (0, 0) if abs(turn) >= math.tau - 1e-9 else (shape.start % math.tau, shape.end % math.tau)
        way = raw.CLOCKWISE if turn < 0 or ends == (0, 0) else 0
        return [self.record(make(raw.ROUND, shape.centre, "4d2H", *radii, *ends, 0, way, angle=angle)), *extra]

    def millimetre(self):
        return 1 / drawing.UNITS[self.new.unit]

    def line(self, shape, make):
        points = [point[:2] for point in shape.places]
        if shape.closed and len(points) == 4 and (found := _rectangle(points)):
            place, wide, high, angle = found
            return [self.record(make(raw.RECTANGLE, place, "2d", wide, high, angle=angle))]
        if shape.closed and (found := _polygon(points)):
            place, radius, angle = found
            values = radius, radius, 0, 0, len(points), raw.POLYGON
            return [self.record(make(raw.ROUND, place, "4d2H", *values, angle=angle))]
        if shape.closed:
            points.append(points[0])
        if len(points) > 2:
            self.new.note("line-changed: A line with corners became separate lines")
        pieces = [[*pair] for pair in itertools.pairwise(points)]
        begin, end = shape.ends
        if begin:
            # Only the end of a line can have an arrowhead, so this one goes backwards.
            if end and len(pieces) == 1:
                (start, stop), middle = points, tuple(sum(values) / 2 for values in zip(*points, strict=True))
                pieces = [[start, middle], [middle, stop]]
            pieces[0].reverse()
        found = [make(raw.LINE, start, "2d", stop[0] - start[0], stop[1] - start[1]) for start, stop in pieces]
        for place, name in ((0, begin), (-1, end)):
            if name:
                found[place] = found[place][:3] + bytes((found[place][3] | ARROW_END,)) + found[place][4:]
        if "bullet" in shape.ends:
            self.new.note("line-changed: The bullet on the end of a line became an arrowhead")
        return list(map(self.record, found))

    def text(self, shape, make):
        if not shape.text.strip() or not shape.height or not shape.width:
            return []
        name = shape.font.removeprefix("VersaCAD ")
        font = self.tables.FONTS.index(name) + 1 if name in self.tables.FONTS else 1
        if name not in self.tables.FONTS:
            self.new.note("text-changed: A text has the program's plain font")
        gap = shape.letter_spacing
        wide = shape.width
        if not shape.length:
            # Letters are always as far apart as this.
            wide *= (1 + gap) / (1 + self.tables.LETTER_GAP) if gap else 1
        high = -shape.height if shape.mirrored else shape.height
        form, sizes = "2d", (wide, high)
        if self.source and self.source.small_sizes:
            form, sizes = "4f", (wide, wide, high, 0)
        letters = shape.text.encode(self.tables.CODEC, "replace")
        if len(letters) > LETTERS:
            self.new.note(f"text-changed: A text with more than {LETTERS} letters was cut up")
        place = Place.at(shape.position, angle=shape.angle)
        found = []
        for start in range(0, len(letters), LETTERS):
            part = letters[start : start + LETTERS]
            linked = len(part) > SHORT
            values = font, len(part) << 1 | linked
            corner = place.point((start * wide * (1 + self.tables.LETTER_GAP), 0))[:2]
            data = make(raw.TEXT, corner, form + "2B", *sizes, *values, angle=shape.angle)
            if linked:
                note = struct.pack(">H", raw.NOTE | raw.VALID) + part
                found.append(self.record(data, note.ljust(raw.SIZE, b"\0")))
            else:
                found.append(self.record(data[:0x62] + part + data[0x62 + len(part) :]))
        return found

    def copy(self, shape, base, corner):
        """A copy of a symbol, whose own bottom left corner is what its place is for."""
        place, target = shape.place, shape.target
        right, top = self.box(target)[2:]
        start = self.corner(target)
        x, y = place.point(start)[:2]
        (across, up), angle = place.scale, place.angle
        wide, high = (right - start[0]) * across, (top - start[1]) * up
        if place.mirrored:
            # This way round, the program keeps the texts in it readable.
            across, angle = -across, angle + math.pi
        data = _put(base, 0x1C, "2d", x - corner[0], y - corner[1])
        level, colour, width, style = self.look(shape, base[2])
        if place.mirrored and target not in self.same and self.has_text(target):
            self.new.note("text-changed: The text in a mirrored copy of a symbol is the right way round")
        data = data[:2] + bytes((level, 0, width, 0, 0, style)) + data[8:]
        data = _put(data, 0x3C, "d", angle)
        data = _put(data, 0x4E, "H", raw.PLACED << 12 | colour)
        olds = {symbol.id: symbol.source for symbol in self.before.symbols} if self.before else {}
        name, cell = olds[target].library if target in olds else self.shelf, self.cells[target]
        data = (
            data[:0x50]
            + name.encode(self.tables.CODEC).ljust(9, b"\0")
            + struct.pack(">H", 0x8000 | cell)
            + data[0x5B:]
        )
        return self.record(_put(data, 0x5C, "4dH", wide, high, across, up, self.numbers[target]))

    def look(self, shape, level):
        """The level, colour, width and style that a copy gives to all of its symbol, or 0 for what's there."""
        symbol = self.known[shape.target]
        if symbol.id in self.same:
            own, *look = (*symbol.source.look, 0, 0, 0, 0)[:4]
            return level if own else 0, *look
        looks = {part.pen.colour.by for item in symbol.children for part in item.shapes if hasattr(part, "pen")}
        if len(looks) > 1 and any(looks):
            self.new.note("colour-changed: Some of a symbol doesn't have the colour of its copy")
        colour = 0
        if len(looks) == 1 and any(looks):
            colour = self.colour(BY_LAYER if "layer" in looks else shape.colour, level)
        return 0 if any(item.layer for item in symbol.children) else level, colour, 0, 0

    def has_text(self, number):
        return any(isinstance(shape, Text) for item in self.known[number].children for shape in item.shapes)

    def style(self, dashes):
        """The number of the style with these dashes, however long they are."""
        styles = self.tables.STYLES
        if self.tables.DOTS and any(dashes):
            return styles.index(tuple(length / self.tables.DOTS for length in dashes)) + 1
        return styles.index(nearest_style(dashes, styles)) + 1 if any(dashes) else 1

    def colour(self, colour, layer):
        if colour is None:
            return self.tables.INK
        if colour.by == "layer":
            colour = self.new.layers[layer].colour if layer in self.new.layers else colour
        if colour.number in range(len(self.tables.COLOURS)):
            return colour.number
        return self.tables.INK

    def header(self, symbols):
        """The settings, which stay as they were in the file that this was read from."""
        if self.library:
            return self.source.head
        source = self.source and self.before.unit == self.new.unit
        head = self.source.head if self.source else self.tables.header()
        head = _put(head, raw.UNIT, "H", self.unit)
        head = _put(_put(head, raw.DASHES, "d", self.pattern), raw.WIDTH_STEP, "d", self.step)
        if not source:
            head = self.window(head)
        if self.upside_down():
            (switches,) = struct.unpack_from(">H", head, raw.SWITCHES)
            if not self.same:
                head = _put(head, raw.SWITCHES, "H", switches & ~raw.UPRIGHT)
            elif switches & raw.UPRIGHT:
                self.new.note(
                    "text-changed: A text that was upside down is the other way up, as the drawing keeps them upright"
                )
        levels = list(struct.unpack_from(">16H", head, raw.LEVELS))
        if levels[0] & raw.ALL_LEVELS and not all(layer.visible for layer in self.new.layers.values()):
            levels = [0xFFFF & ~raw.ALL_LEVELS, *[0xFFFF] * 15]
        old = self.before.layers if source else {}
        for number, layer in self.new.layers.items():
            if number in old and old[number].visible == layer.visible or not 0 < number < 256:
                continue
            bit = 1 << number % 16
            levels[number // 16] = levels[number // 16] | bit if layer.visible else levels[number // 16] & ~bit
        return _put(head, raw.LEVELS, "16H", *levels)

    def upside_down(self):
        """Whether there's something new that the program would turn by half, to keep it upright."""
        items = [item for item in self.new.everything() if item.id not in self.same]
        shapes = [shape for item in items for shape in item.shapes]
        return any(isinstance(shape, Text) and self.tables.upside_down(shape.angle) for shape in shapes)

    def window(self, head):
        """A new window with room for everything."""
        points = [point for item in self.new.objects for shape in item.shapes for point in self.points(shape)]
        old = struct.unpack_from(">4d", head, raw.WINDOW_BASE)
        wide, high = old[1] - old[0], old[3] - old[2]
        if points:
            xs, ys = zip(*points, strict=True)
            size = max((max(xs) - min(xs)) / wide, (max(ys) - min(ys)) / high) * MARGIN or 1
            x, y = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
        else:
            size, x, y = 1, wide / 2, high / 2
        window = x - wide * size / 2, x + wide * size / 2, y - high * size / 2, y + high * size / 2
        head = _put(_put(head, raw.WINDOW_NOW, "4d", *window), raw.WINDOW_BASE, "4d", *window)
        for place in GRIDS:
            (length,) = struct.unpack_from(">d", head, place)
            head = _put(head, place, "d", length * 10 ** math.floor(math.log10(size) + 0.5))
        return head


def _has_heights(item):
    """Whether all that's written about an object is how high and low a part made from it goes."""
    values = [found.value for name, found in item.attributes.items() if name in HEIGHTS and found.kind == "height"]
    simple = len(item.shapes) == 1 and not isinstance(item.shapes[0], (Dimension, Table, Lines, Outline, Area))
    return len(values) == len(item.attributes) == 2 and simple and all(abs(value) < MOST_HEIGHT for value in values)


def _without_heights(original, numbers):
    def plain(items):
        return [
            replace(item, attributes={} if item.id in numbers else item.attributes, children=plain(item.children))
            for item in items
        ]

    if not numbers:
        return original
    return replace(original, objects=plain(original.objects), symbols=plain(original.symbols))


def _put(data, place, form, *values):
    """The same bytes with some numbers at a place in them."""
    packed = struct.pack(f">{form}", *values)
    return data[:place] + packed + data[place + len(packed) :]


def _rectangle(points):
    """Its first corner, width, height and angle, if four corners are one."""
    a, b, c, d = points
    wide, high = math.dist(a, b), math.dist(a, d)
    if not wide or not high:
        return None
    along, up = [(b[axis] - a[axis]) / wide for axis in (0, 1)], [d[axis] - a[axis] for axis in (0, 1)]
    slope = along[0] * up[0] + along[1] * up[1]
    if abs(slope) > 1e-9 * high or math.dist(c, (b[0] + up[0], b[1] + up[1])) > 1e-9 * (wide + high):
        return None
    side = along[0] * up[1] - along[1] * up[0]
    return a, wide, math.copysign(high, side), math.atan2(along[1], along[0])


def _polygon(points):
    """The centre, radius and angle of a regular polygon."""
    count = len(points)
    if not 3 <= count <= MOST_SIDES:
        return None
    centre = tuple(math.fsum(values) / count for values in zip(*points, strict=True))
    radius, angle = math.dist(centre, points[0]), math.atan2(points[0][1] - centre[1], points[0][0] - centre[0])
    for turn in (math.tau / count, -math.tau / count):
        corners = (Place.at(centre, angle=angle + side * turn).point((radius, 0)) for side in range(count))
        if all(math.dist(*pair) <= 1e-9 * radius for pair in zip(points, corners, strict=True)):
            return centre, radius, angle
    return None
