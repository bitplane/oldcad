"""Turns a general drawing into a SunsetCAD file.

Whatever came from one and hasn't changed keeps its records. The program has lines, circles, arcs, text and round dots,
so an area is many lines side by side. Colours and line styles belong to its layers, so there's another layer for each.
"""

import math
import struct
from dataclasses import dataclass, field, replace
from itertools import pairwise

from oldcad import drawing
from oldcad.cadvantage.tables import BOLD_NAME
from oldcad.errors import FormatError
from oldcad.extent import around, millimetre
from oldcad.shapes import Arc, Area, Line, Lines, Marker, Pen, Text
from oldcad.simplify import DOT, Limits, at_real_size, simplify
from oldcad.sunsetcad import document as raw
from oldcad.sunsetcad import tables
from oldcad.sunsetcad.convert import FURTHEST, PROGRAM, along, convert, is_sound, unit_of
from oldcad.sunsetcad.document import Block, Document, Fonts, Header, Listed, Page, Record

LETTERS = 250  # in a text. The program copies one into 256 bytes before it shows it
MOST_RECORDS = 60000
MEMBERS = 512  # of groups, in a block
SOME_GROUPS, SOME_STRINGS = 48, 64  # how many more there's room for each time
UPRIGHT = struct.unpack("<f", struct.pack("<f", 3.1e38))[0]  # the slope of a line that goes straight up
STEEPEST = 3e38
DISC = "disc"  # what a circle is called while it stands for a round dot
CLOSE = 1e-9
EVEN = 0.01  # how much the spacing of a text's lines can differ from the program's
SAME_PAPER = 0.01  # how much bigger a sheet can be than a paper, in parts of it
NEAT = 1, 2, 2.5, 5  # times a power of ten, for a scale that nobody chose
MARGIN = 0.9  # of the paper, that a drawing without a scale can take up
# Fonts that come with Windows 3.1, with the family and the character set of each.
FONTS = {
    "Arial": (0x22, 0),
    "Times New Roman": (0x12, 0),
    "Courier New": (0x31, 0),
    "Modern": (0x32, 255),
    "Roman": (0x12, 255),
    "Script": (0x42, 255),
    "Symbol": (0x12, 2),
    "Wingdings": (0x02, 2),
}
OTHERS = {  # that a drawing can have when it was made with the program on a later system
    "Liberation Sans": (0x22, 0),
    "Liberation Serif": (0x12, 0),
    "Liberation Mono": (0x31, 0),
    "Liberation Sans Narrow": (0x22, 0),
}
ALIGNS = {"left": raw.LEFT, "centre": raw.CENTRE, "right": raw.RIGHT}
ARIAL = tables.letters_of("Arial")


def _is_disc(pen):
    return isinstance(pen, Pen) and pen.name == DISC


LIMITS = Limits(
    program=PROGRAM,
    unit="mm",  # or inches
    shapes=(Line, Lines, Marker, Text),
    styles=tables.DASHES,
    in_dots=True,
    palette=tables.PALETTE,
    paper=tables.WHITE,
    own_colours=False,
    layers=raw.LAYERS,
    first_layer=0,
    layer_name=raw.NAME - 1,
    text=LETTERS,
    letters="cp1252",
    length_of=lambda text: ARIAL.width(text) / ARIAL.letter,
    line_spacing=True,
    slants=(0, tables.SLANT),
    underlines=True,
    furthest=FURTHEST,
    keeps=lambda thing: isinstance(thing, Arc) or _is_disc(thing),
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    if before and before == original:
        return source.to_bytes(), []
    same_paper = before and (original.unit, original.sheet, original.views) == (before.unit, before.sheet, before.views)
    kept = _kept(before, original) if same_paper else {}
    plain = at_real_size(original)
    page, notes = (source.page, []) if same_paper and is_sound(source.page) else _page(original, plain)
    marked = replace(plain, objects=[item if item.id in kept else _with_discs(item) for item in plain.objects])
    new = simplify(marked, replace(LIMITS, unit=unit_of(page)), same=set(kept))
    for note in notes:
        new.note(note)
    if source and source.rest:
        new.note("What couldn't be read in the file was left out")
    return _Writer(new, source, kept, page).run().to_bytes(), new.notes


def _kept(before, original):
    """The sources of the objects that are as they were, by their numbers."""
    were = {item.id: item for item in before.objects}
    return {item.id: item.source for item in original.objects if item.id in were and were[item.id] == item}


def _with_discs(item):
    """The same with a mark on its solid circles, as the program has those."""
    if item.place and not item.place.even:
        return item
    shapes = [_disc(shape) for shape in item.shapes]
    children = [_with_discs(child) for child in item.children]
    return replace(item, shapes=shapes, children=children, drawn=None if shapes != item.shapes else item.drawn)


def _disc(shape):
    if not isinstance(shape, Area) or len(shape.boundaries) != 1 or not isinstance(shape.boundaries[0], Arc):
        return shape
    fill, (edge,) = shape.fill, shape.boundaries
    plain = not (fill.pattern or fill.shade or fill.back or fill.lines or fill.marks or fill.dots) and fill.cover == 1
    if not plain or not _is_whole(edge) or shape.pen and (shape.pen.width or shape.pen.colour != fill.colour):
        return shape
    return replace(edge, pen=Pen(colour=fill.colour, name=DISC), layer=shape.layer)


def _is_whole(arc):
    return abs(arc.end - arc.start) >= math.tau - CLOSE


# The paper.


def _page(original, plain):
    """The paper and the scale, and notes about them."""
    unit = "in" if original.unit in ("in", "ft", "yd", "mi") else "mm"
    number, size = (raw.INCHES, drawing.UNITS["in"]) if unit == "in" else (raw.MILLIMETRES, 1)
    page = Page(unit=number)
    if original.sheet and original.views:
        sheet = drawing.UNITS[original.sheet.unit]
        wide, high = (length * sheet for length in original.sheet.size)
        if plain is not original:
            (view,) = original.views.values()
            zoom = drawing.UNITS.get(original.unit, 1) / view.scale
            page.scale = _single(view.scale)
            places = zip(view.corner, view.origin, strict=True)
            page.origin = tuple((corner * sheet + start * zoom) / size for corner, start in places)
        return _on_paper(page, wide, high), []
    return _fitted(page, plain, size)


def _on_paper(page, wide, high):
    """The page with the smallest paper that something goes on, in millimetres, or the biggest that there is."""
    fits = []
    for number, (_, *sides, unit) in enumerate(tables.PAPERS):
        across, up = (side * drawing.UNITS[unit] for side in sides)
        long, short = max(wide, high), min(wide, high)
        if long <= across * (1 + SAME_PAPER) and short <= up * (1 + SAME_PAPER):
            # One that's measured in the drawing's unit is better than another that's much the same.
            other = (unit == "in") != (page.unit == raw.INCHES)
            fits.append((across * up * (1 + 0.1 * other), number, across, up))
    biggest = len(tables.PAPERS) - 1
    _, page.paper, across, up = min(fits, default=(0, biggest, *tables.PAPERS[biggest][1:3]))
    if high > wide:
        page.turned, across, up = raw.PORTRAIT, up, across
    size = drawing.UNITS[unit_of(page)]
    page.view = 0.0, across / size, 0.0, up / size
    return page


def _fitted(page, plain, size):
    """The page for a drawing without a sheet, with that somewhere on it."""
    left, bottom, right, top = around(plain)
    wide, high = right - left, top - bottom
    scales = [thing.scale for thing in (*plain.layers.values(), *plain.everything()) if thing.scale]
    notes = []
    scale = millimetre(plain) * drawing.UNITS.get(plain.unit, 1) if scales else 0
    _, *biggest, _ = tables.PAPERS[-1]
    if not CLOSE < scale < 1 / CLOSE or max(wide, high) > scale * biggest[0] or min(wide, high) > scale * biggest[1]:
        if scales:
            notes = ["The scale isn't the drawing's, as no paper is big enough for that"]
        a4 = tables.PAPERS[0 if page.unit == raw.INCHES else 5]
        long, short = (side * drawing.UNITS[a4[3]] for side in a4[1:3])
        scale = max(max(wide, high) / long, min(wide, high) / short)
        scale = _neat(scale / MARGIN) if scale > 1 else 1
    _on_paper(page, wide / scale, high / scale)
    page.scale = _single(scale)
    across, up = (length * size for length in page.view[1::2])
    if left < 0 or bottom < 0 or right > across * scale or top > up * scale:
        centre = (left + right) / 2, (bottom + top) / 2
        page.origin = tuple((side / 2 - at / scale) / size for side, at in zip((across, up), centre, strict=True))
    return page, notes


def _neat(scale):
    """The next round scale above one, which is 1 to 1 for anything that fits at its real size."""
    if not 1 < scale < 1 / CLOSE:
        return 1 if not scale > 1 else 1 / CLOSE
    power = 10 ** math.floor(math.log10(scale))
    return next(number * power for number in (*NEAT, 10) if number * power >= scale * (1 - CLOSE))


# The records.


def _single(value):
    """The nearest number that the file can have."""
    return struct.unpack("<f", struct.pack("<f", value))[0]


@dataclass
class _Parts:
    """The blocks of the new file, while they fill up."""

    blocks: list = field(default_factory=lambda: [Block()])
    groups: list = field(default_factory=lambda: [Block()])
    places: list = field(default_factory=list)  # of the groups
    strings: list = field(default_factory=lambda: [b""])
    starts: list = field(default_factory=list)


class _Writer:
    def __init__(self, new, source, kept, page):
        self.new, self.source, self.kept, self.page = new, source, kept, page
        self.millimetre = page.scale / drawing.UNITS[unit_of(page)]  # of the paper, in the drawing
        self.parts = _Parts()
        self.count = 0
        self.fonts = [_font(source.fonts, number) for number in range(source.fonts.count)] if source else []
        self.fonts = self.fonts[: raw.FONTS]
        self.styles = {}  # of the layers that have something on them
        self.others = {}  # the layers that were made for a style, by the one that it was on
        for item in new.objects:
            if item.id in kept:
                self.styles[item.layer] = source.header.styles[item.layer]

    def run(self):
        for item in self.new.objects:
            if item.id in self.kept:
                self.again(self.kept[item.id])
                continue
            for shape in item.shapes:
                self.shape(shape, item.layer if shape.layer is None else shape.layer)
        for block in self.parts.blocks:
            block.entry, block.padding = _entry(len(block.items)), bytes(raw.padding(len(block.items)))
        for block in self.parts.groups:
            block.entry = _entry(len(block.items), MEMBERS)
        strings = [Block(_entry(len(text), raw.STRINGS), text) for text in self.parts.strings]
        return Document(
            self.header(),
            self.parts.blocks,
            [(0,) * 6] * (raw.BLOCKS - len(self.parts.blocks)),
            _listed(self.parts.places, SOME_GROUPS, self.parts.groups, (0, 0, 0)),
            _listed(self.parts.starts, SOME_STRINGS, strings, (0, 0)),
            self.font_list(),
            self.page,
        )

    def header(self):
        header = replace(self.source.header) if self.source else Header()
        for name in ("shown", "protected", "colours", "names", "styles"):
            setattr(header, name, list(getattr(header, name)))
        for number, layer in self.new.layers.items():
            header.shown[number] = int(layer.visible)
            header.colours[number] = layer.colour.number if layer.colour.number in range(raw.COLOURS) else 0
            name = raw.stored_name(layer.name.encode("cp1252", "replace").replace(b"\0", b" "))
            if name.strip(b" \0"):
                header.names[number] = name
            header.styles[number] = self.styles.get(number, header.styles[number])
        if not self.source:
            header.current = min(self.styles, default=0)
        return header

    def add(self, *records, string=None):
        """Put the records of one thing in the file. They're a group if there are several, other than for a text."""
        records = list(records)
        self.count += len(records)
        if self.count > MOST_RECORDS:
            raise FormatError(f"{PROGRAM} can't have more than {MOST_RECORDS} lines, and this drawing needs more")
        if string is not None:
            if (number := self.string(string)) is None:
                self.new.note(f"{PROGRAM} has no room for some of the texts")
                return
            records[0] = records[0].with_string(number)
            if len(self.parts.blocks[-1].items) + len(records) > raw.MOST_RECORDS:
                self.parts.blocks.append(Block())
        group = self.group(len(records)) if len(records) > 1 and string is None else 0
        for record in records:
            if len(self.parts.blocks[-1].items) >= raw.MOST_RECORDS:
                self.parts.blocks.append(Block())
            block = self.parts.blocks[-1]
            if group:
                self.parts.groups[-1].items.append((len(self.parts.blocks) - 1, len(block.items)))
            block.items.append(record if string is not None else record.changed(group))

    def group(self, size):
        """The number of a new group, or 0 if there's no room for it."""
        blocks = self.parts.groups
        if size <= MEMBERS and len(blocks[-1].items) + size > MEMBERS and len(blocks) < raw.FEW_BLOCKS:
            blocks.append(Block())
        if len(blocks[-1].items) + size > MEMBERS:
            self.new.note("Some lines aren't in a group, as there are too many")
            return 0
        self.parts.places.append((len(blocks) - 1, len(blocks[-1].items), size))
        return len(self.parts.places)

    def string(self, text):
        """The number of a new string, or None if there's no room for it."""
        blocks, text = self.parts.strings, text + b"\0"
        if len(blocks[-1]) + len(text) > raw.STRINGS:
            if len(blocks) == raw.FEW_BLOCKS:
                return None
            blocks.append(b"")
        self.parts.starts.append((len(blocks) - 1, len(blocks[-1])))
        blocks[-1] += text
        return len(self.parts.starts) - 1

    def again(self, source):
        """Something that came from the file."""
        first, *others = source.records
        if first.kind == raw.TEXT:
            self.add(first.changed(0), *others, string=source.string or b"")
        else:
            self.add(*source.records)

    def layer(self, number, dots):
        """The layer for a line style, which can be a new one."""
        style = tables.DASHES.index(dots) if dots in tables.DASHES else 0
        if self.styles.setdefault(number, style) == style:
            return number
        if (number, style) in self.others:
            return self.others[number, style]
        free = next((other for other in range(raw.LAYERS) if other not in self.new.layers), None)
        if free is None:
            self.new.note("There's no layer left for some of the line styles")
            return number
        old = self.new.layers[number]
        names = {layer.name for layer in self.new.layers.values()}
        endings = (f"-{text}" for text in (style, *range(raw.STYLES, raw.LAYERS + raw.STYLES + 1)))
        tries = (old.name[: LIMITS.layer_name - len(ending)] + ending for ending in endings)
        name = next(one for one in tries if one not in names) if old.name else ""
        self.new.layers[free] = replace(old, number=free, name=name)
        self.new.note("A layer was split, because each can only have one line style")
        self.styles[free] = style
        self.others[number, style] = free
        return free

    def at(self, point):
        """Where a place in the drawing is on the paper."""
        scale, (x, y) = self.page.scale, self.page.origin
        return _single(point[0] / scale + x), _single(point[1] / scale + y)

    def shape(self, shape, layer):
        if isinstance(shape, Marker):
            if shape.kind != "point":
                self.new.note("A mark for the screen was left out")
                return
            layer = self.layer(layer, self.dots_of(layer))
            for point in shape.points:
                self.add(self.round(raw.POINT, point, DOT * self.millimetre, layer))
        elif isinstance(shape, Text):
            self.text(shape, self.layer(layer, self.dots_of(layer)))
        elif _is_disc(shape.pen):
            self.add(self.round(raw.POINT, shape.centre, shape.radius, self.layer(layer, self.dots_of(layer))))
        elif isinstance(shape, Arc):
            self.arc(shape, self.layer(layer, shape.pen.dots))
        else:
            layer = self.layer(layer, shape.pen.dots)
            lines = shape.lines if isinstance(shape, Lines) else [shape.points]
            if isinstance(shape, Line) and shape.closed and len(shape.points) > 2:
                lines = [[*shape.points, shape.points[0]]]
            self.lines(lines, layer)

    def dots_of(self, layer):
        """The style that a layer already has, for something that looks the same with any."""
        return tables.DASHES[self.styles.get(layer, 0)]

    def lines(self, lines, layer):
        found = []
        for points in lines:
            points = [self.at(point) for point in points]
            ends = [(start, end) for start, end in pairwise(points) if start != end]
            if not ends and points:
                self.add(self.round(raw.POINT, lines[0][0], DOT / 2 * self.millimetre, layer))
            found += [Record.make(raw.LINE, *start, *end, *_slope(start, end), layer=layer) for start, end in ends]
        if found:
            self.add(*found)

    def box(self, centre, radius):
        """The left, bottom, right and top of a circle on the paper, and its centre and radius."""
        (x, y), size = self.at(centre), abs(radius) / self.page.scale
        return (x - size, y - size, x + size, y + size), (x, y), size

    def round(self, kind, centre, radius, layer):
        box, centre, size = self.box(centre, radius)
        return Record.make(kind, *box, *centre, size, layer=layer)

    def arc(self, shape, layer):
        if not shape.radius:
            self.add(self.round(raw.POINT, shape.centre, DOT / 2 * self.millimetre, layer))
        elif _is_whole(shape):
            self.add(self.round(raw.CIRCLE, shape.centre, shape.radius, layer))
        elif shape.start != shape.end:
            # They all go anticlockwise.
            ends = sorted((shape.start, shape.end))
            box, centre, size = self.box(shape.centre, shape.radius)
            places = [value for angle in ends for value in along(centre, angle, size)]
            if places[:2] != places[2:]:
                self.add(Record.make(raw.ARC, *box, *places, layer=layer))

    # Text.

    def text(self, shape, layer):
        words = shape.text.replace("\0", " ").replace("\n", "\r\n").encode("cp1252", "replace")
        if not shape.text.strip() or not shape.height:
            return
        name, bold = self.font_of(shape)
        number = self.font(name)
        _, family, _ = self.fonts[number]
        face, lines = tables.letters_of(name, family), shape.text.split("\n")
        height = abs(shape.height) / face.capital
        if len(lines) > 1 and not math.isclose(shape.line_spacing, 1 / face.capital, rel_tol=EVEN):
            self.new.note("A text with several lines became several texts")
            down = shape.line_spacing * shape.height
            for row, line in enumerate(lines):
                length = shape.length and shape.length * LIMITS.length_of(line) / max(map(LIMITS.length_of, lines))
                place = along(shape.position[:2], shape.angle, 0, -row * down)
                self.text(replace(shape, text=line, position=place, length=length), layer)
            return
        # How long its longest line is when its letters are 1 wide.
        usual = max(tables.length_of(line, 1, name, family, bold) for line in lines)
        length = shape.length or max(map(LIMITS.length_of, lines)) * abs(shape.width)
        width = length / usual if usual and length else height / 2
        place = self.at(along(shape.position[:2], shape.angle, 0, (face.rise - 1) * height))
        height, width, angle = height / self.page.scale, width / self.page.scale, shape.angle % math.tau
        settings = *place, width, height, angle, 0.0, float(number)
        style = raw.BOLD * bold | raw.ITALIC * bool(shape.slant) | raw.UNDERLINED * shape.underlined
        start = {"left": 0, "centre": -0.5, "right": -1}[shape.align] * length / self.page.scale
        corners = [
            along(place, angle, across, up)
            for across in (start, start + length / self.page.scale)
            for up in (height, (1 - len(lines)) * height)
        ]
        xs, ys = zip(*corners, strict=True)
        size = len(lines) * height
        self.add(
            Record.make(raw.TEXT, *settings, layer=layer, middle=ALIGNS[shape.align]),
            Record.make(
                raw.WORDS,
                *(min(xs), min(ys), max(xs), max(ys), math.sin(angle) * size, math.cos(angle) * size),
                layer=layer,
                style=style,
            ),
            string=words,
        )

    def font_of(self, shape):
        """The name of the font to use, and whether it's bold."""
        name, bold = shape.font, False
        for word in (" Italic", BOLD_NAME, " Italic"):
            if name.endswith(word) and name != word:
                name, bold = name[: -len(word)], bold or word == BOLD_NAME
        known = [*(font[0] for font in self.fonts), *FONTS, *OTHERS]
        found = next((one for one in known if one.lower() == name.lower()), None)
        if found is None or found not in [font[0] for font in self.fonts] and len(self.fonts) == raw.FONTS:
            self.new.note("A text has another font")
            found = "Arial" if shape.proportional else "Courier New"
        return found, bold

    def font(self, name):
        """The number of a font, which is a new one if it wasn't there."""
        names = [font[0] for font in self.fonts]
        if name not in names:
            if len(names) == raw.FONTS:
                return 0
            self.fonts.append((name, *(FONTS | OTHERS)[name]))
            return len(names)
        return names.index(name)

    def font_list(self):
        fonts = self.fonts
        if not self.source:
            names = [font[0] for font in fonts]
            fonts = [*fonts, *((name, *look) for name, look in FONTS.items() if name not in names)]
        room = raw.FONTS - len(fonts)
        return Fonts(
            [*(name.encode("cp1252", "replace").ljust(raw.FONT, b"\0") for name, _, _ in fonts)]
            + [bytes(raw.FONT)] * room,
            bytes(family for _, family, _ in fonts) + bytes(room),
            bytes(letters for _, _, letters in fonts) + bytes(room),
            len(fonts),
        )


def _font(fonts, number):
    return fonts.face(number), fonts.families[number], fonts.sets[number]


def _slope(start, end):
    """What the program keeps with a line to work out where others cross it."""
    across = end[0] - start[0]
    slope = (end[1] - start[1]) / across if across else UPRIGHT
    if abs(slope) >= STEEPEST:
        return UPRIGHT, start[0]
    height = start[1] - slope * start[0]
    return (slope, height) if abs(height) < STEEPEST else (UPRIGHT, start[0])


def _entry(used, most=None):
    return 0, 0, 0, used, most - used if used and most else 0, 0


def _listed(places, step, blocks, empty):
    room = -(-len(places) // step) * step
    spare = [(0,) * 6] * (raw.FEW_BLOCKS - len(blocks))
    return Listed(len(places), [*places, *[empty] * (room - len(places))], blocks, spare)
