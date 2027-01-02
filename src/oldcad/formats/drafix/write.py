"""Turns a general drawing into a Drafix 1 file."""

import base64
import itertools
import math
import re
import struct
import zlib
from collections import Counter
from dataclasses import replace

from oldcad.formats.drafix import document as raw
from oldcad.formats.drafix import tables
from oldcad.formats.drafix.convert import CLOSED, FILLED, GROUP, convert
from oldcad.formats.drafix.document import Document, Item, Symbol
from oldcad.model import drawing
from oldcad.model.shapes import BY_LAYER, Arc, Area, Fill, Line, Reference, Text
from oldcad.shared import curves
from oldcad.shared.simplify import Limits, at_real_size, simplify, with_a_view

LETTERS = 60  # in a line of a note. The program crashes at about twice that
NOTE = 250  # letters in the whole of one, as it also crashes at about 300
CORNERS = 256  # of a poly. It crashes with 500
POLY = 22, 171  # what the Poly command puts in one
ALWAYS = 8  # a bit that's set in every poly
FLAGS = 6  # what most items have
NAME = 8  # letters of a symbol's name
LAST_PEN = 15
MOST_USES = 0xFFFFFFFF  # that there's room for
ROUND = 1e-3  # how far a filled circle's corners can be from it, in radii
SHEETS = (17, 11), (22, 17), (34, 22), (44, 34)  # B to E, in inches
MARGIN = 0.75, 0.5  # inches at the left, and at the other three sides
# Settings that are lengths in the drawing, and grow when it's to a smaller scale.
LENGTHS = 0x202, 0x21A, 0x21E, 0x222, 0x226, 0x23A, 0x246
SCALE_AGAIN = 0x22A
# The header of a new drawing, without the title that the program starts with.
_HEADER = """
c-
nI*N=(bF(Dn3GNG~YP)XzyTP_Q&K*0nG()HO6TGGt&#acE#*@Hlk*vQq~GgOdRRgM$MQGa%sx2nK<JKY(}vP#uu%xPW2E1NMUq+z
gBi9O!ID5aGiEVK`gG`1`mxJG$tll&24XBN>^PSy<WF8DTWov0!(yLopjf9Ro814@?gjgO%C?BhenoI1t-
@=FFKO+HU{<{~&CC01?Mv`36iq4(Mher45)~bYOP|49?m^<sCfvuRn=kM)0BP96kAOEmF)lXx~6wkT^69j`RZnN838C
"""

LIMITS = Limits(
    program="Drafix 1",
    about=("title", "author"),
    unit="in",
    shapes=(Arc, Area, Line, Reference, Text),
    styles=tables.DASHES,
    fills=(Fill(BY_LAYER),),
    first_layer=0,
    layer_name=31,
    text=LETTERS,
    letters="cp437",
    length_of=lambda text: tables.width(text) / tables.LETTER,
    line_spacing=tables.LINE_SPACING,
    points=CORNERS,
    slants=(0, tables.SLANT),
    even=True,
    keeps_copy=lambda target, place: not place.mirrored,
    furthest=raw.FURTHEST / 100,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was. A symbol
    file stays one, and anything else becomes a drawing.
    """
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source, tolerant=True) if source else None
    if before and before == original:
        return source.to_bytes(), []
    original = original if source else with_a_view(original)
    limits = LIMITS
    if source and not source.header:
        limits = replace(limits, shapes=tuple(kind for kind in limits.shapes if kind is not Reference))
    same = _unchanged(before, original) if before and before.unit == original.unit else []
    unit = original.unit if original.unit in tables.UNITS else "in"
    groups = [group for group in original.groups if group.name == GROUP]
    others = [group for group in original.groups if group.name != GROUP]
    new = simplify(at_real_size(replace(original, groups=others)), replace(limits, unit=unit), same=same)
    return _Writer(original, new, before, source, same, groups).run(), new.notes


def _unchanged(before, original):
    """The numbers of the objects and symbols that are as they were in the file."""
    were = {item.id: item for item in (*before.objects, *before.symbols)}
    symbols = [item.id for item in original.symbols if were.get(item.id) == item]
    known = {item.id for item in original.symbols}
    return symbols + [
        item.id
        for item in original.objects
        if were.get(item.id) == item
        and all(shape.target in known for shape in item.shapes if isinstance(shape, Reference))
    ]


class _Writer:
    def __init__(self, original, new, before, source, same, groups):
        self.original = original
        self.new = new
        self.before = before
        self.source = source
        self.same = set(same)
        self.group = {number for group in groups for number in group.members}
        self.size = drawing.UNITS[new.unit] / drawing.UNITS["in"] * raw.UNITS
        self.angle = raw.UNITS
        if source:
            self.angle = source.unit
            self.size *= source.unit / raw.UNITS
        views = [view.scale for view in original.views.values()] if at_real_size(original) is not original else []
        scales = views or [layer.scale for layer in original.layers.values() if layer.scale] or [1]
        self.on_paper = drawing.UNITS[new.unit] / scales[0]  # how many millimetres each unit is there
        self.pens = {}  # for the colours
        self.names = {}  # of the symbols, by their numbers

    def run(self):
        names = {item.id: item.source.name for item in self.before.symbols} if self.before else {}
        were = {item.id: item.name for item in self.before.symbols} if self.before else {}
        for symbol in self.new.symbols:
            if were.get(symbol.id) == symbol.name and names[symbol.id] not in self.names.values():
                self.names[symbol.id] = names[symbol.id]
        for symbol in self.new.symbols:
            if symbol.id not in self.names:
                self.names[symbol.id] = self.name(symbol.name)
        self.boxes = {}
        symbols = [self.symbol(symbol) for symbol in self.symbols()]
        lists = {name: [] for name in raw.LISTS}
        for item in self.new.objects:
            hidden = not item.visible or item.layer in self.new.layers and not self.new.layers[item.layer].visible
            name = "hidden" if hidden else "group" if item.id in self.group else "items"
            lists[name] += self.items(item)
        for found in lists.values():
            found.reverse()
        if self.source and not self.source.header:
            items = [*lists["items"], *lists["hidden"]]
            old = self.source.symbols[0]
            return Document(symbols=[replace(old, items=items, box=self.box(items))]).to_bytes()
        document = Document(symbols=symbols, **lists)
        # One inside another symbol counts for each copy of that, which comes after it in the file.
        uses = Counter(item.text for name in raw.LISTS for item in lists[name] if item.kind == raw.INSERT)
        for symbol in reversed(symbols):
            symbol.uses = min(uses[symbol.name], MOST_USES)
            inside = Counter(item.text for item in symbol.items if item.kind == raw.INSERT)
            for name, count in inside.items():
                uses[name] += count * symbol.uses
        document.names = {
            number: layer.name.encode("cp437", "replace") + b"\0"
            for number, layer in self.new.layers.items()
            if layer.name
        }
        document.ranges = self.ranges()
        if self.source:
            # A name can have the end of an older one after it.
            for mine, old in ((document.names, self.source.names), (document.ranges, self.source.ranges)):
                for number, name in mine.items():
                    if old.get(number, b"").split(b"\0")[0] == name[:-1]:
                        mine[number] = old[number]
        document.header = self.header(document)
        return document.to_bytes()

    def ranges(self):
        found = {}
        for name, numbers in self.original.layer_lists.items():
            first = min(numbers, default=0)
            if first % 16 or sorted(numbers) != list(range(first, first + 16)) or not 0 <= first < 256:
                self.new.note("layer-lost: A list of layers was left out, as it isn't 16 in a row")
                continue
            found[first // 16] = name.encode("cp437", "replace")[:31] + b"\0"
        return found

    def name(self, name):
        """A name for a symbol that a file could have, as it can be saved as one."""
        plain = re.sub(r"[^A-Za-z0-9_-]", "", name.encode("ascii", "ignore").decode())[:NAME] or "symbol"
        for number in itertools.count(2):
            found = plain.encode() + b".sym"
            if found.lower() not in (other.lower() for other in self.names.values()):
                return found
            plain = f"{plain[: NAME - len(str(number))]}{number}"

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
                shapes = (shape for item in symbol.children for shape in item.shapes)
                inside = {shape.target for shape in shapes if isinstance(shape, Reference)}
                left += [(known[number], False) for number in sorted(inside) if number in known]
        return order

    def symbol(self, symbol):
        name = self.names[symbol.id]
        if symbol.id in self.same:
            made = replace(symbol.source)
        else:
            items = [found for item in symbol.children for found in self.items(item)][::-1]
            made = Symbol(name, self.box(items), items)
        self.boxes[name] = made.box
        return made

    def box(self, items):
        """The left, bottom, right and top of some items."""
        points = []
        for item in items:
            values = item.numbers
            if item.kind in (raw.LINE, raw.POLY):
                points += item.points
                continue
            x, y, size = values[:3]
            turn = values[-1] / self.angle
            if item.kind == raw.ARC:
                start = values[3] / self.angle
                quarters = [start + turn * step / 64 for step in range(65)]
                points += [(x + size * math.cos(angle), y + size * math.sin(angle)) for angle in quarters]
                continue
            box = -size, -size, 2 * size, size
            if item.kind == raw.INSERT:
                box = tuple(value * size / self.angle for value in self.boxes.get(item.text, (0, 0, 0, 0)))
            elif item.kind == raw.NOTE:
                lines = item.text[2:].decode("cp437").rstrip("\n").split("\n")
                font = item.style if item.style < len(tables.FONTS) else 0
                wide = max(tables.width(line, font) for line in lines)
                box = 0, -(len(lines) - 1) * tables.LINE_SPACING * size, wide * size, size
            cos, sin = math.cos(turn), math.sin(turn)
            points += [
                (x + across * cos - up * sin, y + across * sin + up * cos) for across in box[::2] for up in box[1::2]
            ]
        if not points:
            return 0.0, 0.0, 0.0, 0.0
        xs, ys = zip(*points, strict=True)
        return min(xs), min(ys), max(xs), max(ys)

    def items(self, item):
        """The items for an object that's been cut down to the shapes that there are."""
        if item.id in self.same:
            return [item.source]
        found = []
        for shape in item.shapes:
            layer = item.layer if shape.layer is None else shape.layer
            layer = layer if layer is not None else min(self.new.layers)
            if isinstance(shape, Text):
                found += self.note(shape, layer)
            elif isinstance(shape, Reference):
                found.append(self.insert(shape, layer))
            elif isinstance(shape, Arc):
                numbers = *self.point(shape.centre), shape.radius * self.size
                angles = shape.start * self.angle, (shape.end - shape.start) * self.angle
                found.append(self.item(raw.ARC, layer, shape.pen, (*numbers, *angles)))
            elif isinstance(shape, Area):
                edge = self.edge(shape.boundaries[0])
                fill = replace(shape.pen, colour=shape.fill.colour) if shape.pen else None
                if fill != shape.pen:
                    found.append(self.poly(edge, layer, fill, FILLED | CLOSED))
                    found.append(self.line(edge, layer, shape.pen, not shape.open))
                else:
                    closed = 0 if shape.open else CLOSED
                    found.append(self.poly(edge, layer, shape.pen or shape.fill, FILLED | closed))
            else:
                found.append(self.line(shape.places, layer, shape.pen, shape.closed))
        return found

    def edge(self, edge):
        """The corners around an area, which can be a circle."""
        if isinstance(edge, list):
            return edge
        self.new.note("curve-changed: A curve became short lines", edge.radius * ROUND)
        points = curves.flatten(edge, edge.radius * ROUND)
        return points[:-1] if math.dist(points[0], points[-1]) < edge.radius * ROUND else points

    def line(self, points, layer, pen, closed):
        if len(points) == 2:
            return self.item(raw.LINE, layer, pen, (*self.point(points[1]), *self.point(points[0])))
        return self.poly(points, layer, pen, CLOSED if closed else 0)

    def poly(self, points, layer, pen, bits):
        item = self.item(raw.POLY, layer, pen, tuple(value for point in points for value in self.point(point)))
        item.codes, item.memory = (*POLY, ALWAYS | bits), bytes(4)
        return item

    def point(self, point):
        return point[0] * self.size, point[1] * self.size

    def item(self, kind, layer, look, numbers, style=None):
        """An item with the pen, and unless it's something else, the line style of a pen or fill."""
        if style is None:
            style = self.style(getattr(look, "dashes", ()))
        return Item(kind, layer, self.pen(look.colour, layer), style, FLAGS, tuple(map(float, numbers)))

    def style(self, dashes):
        """The number of the style with these dashes, however long they are."""
        if not any(dashes):
            return 0
        shares = [length / sum(dashes) for length in dashes]

        def apart(number):
            style = tables.STYLES[number]
            if len(style) != len(shares):
                return 1 + abs(len(style) - len(shares))
            size = abs(math.log(sum(dashes) * self.on_paper / sum(tables.DASHES[number])))
            # Two of them only differ in size.
            return (
                sum(abs(length / sum(style) - share) for length, share in zip(style, shares, strict=True)) + 0.01 * size
            )

        return min(range(1, len(tables.STYLES)), key=apart)

    def pen(self, colour, layer):
        """A pen for each colour, as they're all black on the Atari."""
        if colour.by:
            colour = self.new.layers[layer].colour
        ours = self.original.palette == tables.PENS and colour.number in range(256)
        if ours and colour.rgb in (None, tables.PENS[min(colour.number, LAST_PEN)]):
            return colour.number
        rgb = self.new.rgb(colour)
        if rgb is None or tuple(rgb) == tables.BLACK != self.original.paper:
            return 1
        if tuple(rgb) == tuple(self.original.paper):
            return 0
        rgb = tuple(rgb)
        if rgb not in self.pens:
            self.new.note("colour-changed: Its colours became numbers of pens, which are all black on the Atari")
            if len(self.pens) >= LAST_PEN - 1:
                self.new.note(f"colour-changed: There are only {LAST_PEN} pens, so some colours have the same one")
                return min(self.pens.items(), key=lambda pair: math.dist(pair[0], rgb))[1]
            self.pens[rgb] = len(self.pens) + 2
        return self.pens[rgb]

    def insert(self, shape, layer):
        name = self.names[shape.target]
        numbers = *self.point(shape.place.origin), shape.place.scale[0] * self.angle, shape.place.angle * self.angle
        item = Item(raw.INSERT, layer, self.pen(shape.colour, layer), 2, FLAGS, tuple(map(float, numbers)))
        item.text, item.memory = name, bytes(12) + name + b"\0"
        return item

    def note(self, shape, layer):
        """A note, or several if it has too many letters for one."""
        if not shape.text.strip() or not shape.height:
            return []
        font = tables.FONTS.index(shape.font) if shape.font in tables.FONTS else int(shape.slant > 0)
        # Any other letter draws a black block, and can stop the program.
        text = re.sub("[^ -~\n°]", "?", shape.text)
        if text != shape.text:
            self.new.note("text-lost: Drafix 1 doesn't have some of the letters")
        lines = text.split("\n")
        usual = max(tables.width(line, font) for line in lines) * shape.height
        height = shape.height
        if shape.length and usual > shape.length * (1 + 1e-6):
            # The letters can't be squeezed, so a narrower text has to be smaller to fit.
            self.new.note("text-changed: A text is smaller, as the letters are wider")
            height *= shape.length / usual
        spacing = tables.LINE_SPACING * shape.height
        parts = [lines]
        if len(lines) > 1 and (len(text) > NOTE or height != shape.height):
            self.new.note("text-changed: A text with several lines became several texts")
            parts = [[line] for line in lines]
        found = []
        cos, sin = math.cos(shape.angle), math.sin(shape.angle)
        for number, part in enumerate(parts):
            if not any(line.strip() for line in part):
                continue
            along = max(tables.width(line, font) for line in part) * height
            along *= {"left": 0, "centre": 0.5, "right": 1}[shape.align]
            down = number * spacing
            x, y = shape.position[:2]
            point = self.point((x - along * cos + down * sin, y - along * sin - down * cos))
            item = self.item(
                raw.NOTE, layer, shape.pen, (*point, height * self.size, shape.angle * self.angle), style=font
            )
            code = {"left": b"LM", "centre": b"CM", "right": b"RM"}[shape.align]
            item.text = code + "\n".join(part).encode("cp437", "replace") + b"\n"
            item.memory = bytes(4)
            found.append(item)
        return found

    def header(self, document):
        """The settings, which stay as they were if the sheet has."""
        new, original = self.new, self.original
        header = bytearray(self.source.header if self.source else _header())
        for name, field in (("title", "title"), ("author", "draftsman")):
            place, text = raw.FIELDS + raw.PROJECT.index(field) * raw.FIELD, getattr(new, name)
            if text != (getattr(self.before, name) if self.source else ""):
                said = text.encode("latin-1", "replace")[: raw.FIELD - 1].ljust(raw.FIELD, b"\0")
                header[place : place + raw.FIELD] = said
        if not self.source or self.before.unit != original.unit:
            struct.pack_into(">H", header, raw.MEASURE, tables.UNITS.index(new.unit))
        kept = self.source and self.before.front == original.front and self.before.views == original.views
        if kept:
            return bytes(header)
        unit = self.angle
        size, scale, (left, bottom) = self.paper(document)
        margins = tuple(length * unit for length in (MARGIN[0], *[MARGIN[1]] * 3))
        old = unit / struct.unpack_from(">f", header, raw.SCALE)[0]
        struct.pack_into(">2f4ff", header, raw.SHEET, *(length * unit for length in size), *margins, unit / scale)
        area = left + margins[0] * scale, bottom + margins[1] * scale
        far = left + (size[0] * unit - margins[1]) * scale, bottom + (size[1] * unit - margins[1]) * scale
        struct.pack_into(">4f", header, raw.AREA, *area, *far)
        struct.pack_into(">2f", header, raw.CORNER, left, bottom)
        for place in LENGTHS:
            value = struct.unpack_from(">f", header, place)[0]
            struct.pack_into(">f", header, place, value * scale / old)
        struct.pack_into(">f", header, SCALE_AGAIN, unit / scale)
        return bytes(header)

    def paper(self, document):
        """The size of the sheet in inches, how many times smaller things are on it, and where its corner is."""
        original, unit = self.original, self.angle
        real = at_real_size(original)
        if original.front:
            inch = drawing.UNITS[original.front.unit] / drawing.UNITS["in"]
            size, scale, corner = tuple(length * inch for length in original.front.size), 1, (0, 0)
            if real is not original:
                (view,) = original.views.values()
                scale = view.scale
                # The corner of the sheet is where the view's is, and that's where its own bottom left is.
                size_of_unit = drawing.UNITS.get(original.unit, 1) / drawing.UNITS["in"] * unit
                corner = tuple(
                    -start * size_of_unit - place * inch * scale * unit
                    for start, place in zip(view.origin, view.corner, strict=True)
                )
            return size, scale, corner
        left, bottom, right, top = self.box([item for name in raw.LISTS for item in getattr(document, name)])
        wide, high = (right - left) / unit, (top - bottom) / unit
        scales = {layer.scale for layer in original.layers.values() if layer.scale}

        def fits(size, scale):
            room = size[0] - MARGIN[0] - MARGIN[1], size[1] - 2 * MARGIN[1]
            return wide <= room[0] * scale and high <= room[1] * scale

        if len(scales) == 1:
            (scale,) = scales
            size = next((size for size in SHEETS if fits(size, scale)), None)
            size = size or (math.ceil(wide / scale) + 2, math.ceil(high / scale) + 2)
        else:
            size, scale = SHEETS[0], 1
            if not fits(size, 1):
                steps = (step * 10**power for power in range(30) for step in (1, 2, 5))
                scale = next(step for step in steps if fits(size, step))
            while 0 < max(wide, high) < scale and scale > 1e-6:
                scale /= 10
        middle = (left + right) / 2, (bottom + top) / 2
        half = [length * scale * unit / 2 for length in size]
        corner = tuple(place - length for place, length in zip(middle, half, strict=True))
        return size, scale, corner


def _header():
    return zlib.decompress(base64.b85decode("".join(_HEADER.split())))
