"""Turns a general drawing into a Key CAD Complete file."""

import math
import struct

from oldcad.formats.draftchoice import dimensions
from oldcad.formats.draftchoice.tables import CAPITALS, STEP
from oldcad.formats.draftchoice.write import Shapes as DraftChoiceShapes
from oldcad.formats.draftchoice.write import around, is_spline
from oldcad.formats.keycad import document as raw
from oldcad.formats.keycad import letters, tables
from oldcad.formats.keycad.convert import FRAME, convert, fill_of, size_of
from oldcad.formats.keycad.document import Document, Record, Symbol, pack
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Area, Bezier, Colour, Dimension, Ellipse, Line, Pen, Reference, Text
from oldcad.shared import extent, native, ruling
from oldcad.shared.simplify import Limits, at_real_size, simplify

LAYERS = 16  # which there always are, and there can be more
MOST_LAYERS = 250
COLOURS = 10, 9, 11, 12, 13, 14, 15  # of the first layers, and then from 8 again
VIEWS = 8
SCREEN = 519, 440  # dots
MARGIN = 4  # dots
SQUAT = 0.9086  # how much fewer dots there are in a length up the screen than across it
INCH = 0.0254
# The kinds of paper: their number, and what can be drawn on of them, in inches.
PAPERS = (3, 10, 7.5), (5, 16, 10)
STEPS = 1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10  # that a scale goes up in
# The hatches for other see-through patterns, by how much of the area those cover at most.
INSTEAD = (0.15, 76), (0.35, 75), (0.6, 74), (1, 69)
# What the program starts with. Some are changed below.
CHOICES = (2, 0, 1, 7, 6, 3, 6, 1, 0, 3, 1, 1, 1, 10, 1, 1, 1, 0, 0, 0, 0, 0, 1, 255, 0, 2, 2, 1, 1, 3, 2, 0, 0)
DECIMALS, UNIT, PAPER = 5, 6, 9  # where those are in it
SWITCHES = bytes.fromhex("0001010101000001010100000001010100000000010001")
FILLS = [(fill_of(number), number) for number in (tables.BLANK, tables.SOLID, *tables.DOTS, *tables.HATCHES)]
# These are only used for what came from a file like this, as they're white whatever colour their layer has.
CLEAR = [(fill_of(number | tables.SEE_THROUGH), number | tables.SEE_THROUGH) for number in tables.DOTS]


def _keeps(thing):
    if isinstance(thing, Pen):
        return thing.name in tables.STYLE_NAMES.values()
    if isinstance(thing, Dimension):
        return isinstance(thing.style, dimensions.Ours)
    return is_spline(thing)


def _is_clear(fill):
    """Whether it's a pattern with something else behind it than black, which is all that this has."""
    black = fill.back and fill.back.rgb == tables.COLOURS[0]
    return 0 < fill.cover < 1 and not (black or ruling.spacing(fill) or fill.pattern)


LIMITS = Limits(
    program="Key CAD Complete",
    unit="m",
    shapes=(Arc, Area, Bezier, Ellipse, Line, Reference, Text),
    styles=tables.STYLES,
    weights=tables.WEIGHTS,
    symbol_colours=False,
    fills=tuple(fill for fill, _ in FILLS),
    palette=tables.COLOURS,
    paper=tables.PAPER,
    own_colours=False,
    layers=MOST_LAYERS,
    layer_name=raw.NAME,
    points=200,  # it counts them in a byte
    spacing=True,
    text=255,
    letters=raw.LETTERS,
    aligns=("left",),
    length_of=letters.length_of,
    degree=2,
    turned_arcs=False,
    furthest=raw.FURTHEST,
    keeps=_keeps,
    keeps_fill=_is_clear,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was.
    """
    original = native.given_back(original, Document)
    source, same = original.source, []
    if isinstance(source, Document):
        before = convert(source)
        if before == original:
            return source.to_bytes(), []
        if before.symbols == original.symbols and not source.is_library:
            were = {item.id: item for item in before.everything()}
            same = [item.id for item in original.everything() if were.get(item.id) == item]
    original, angles = at_real_size(original), None
    size = drawing.UNITS.get(original.unit, 1) / 1000 / CAPITALS
    if same:
        angles = source.unit[1], source.text_size[1] / size
    usual = extent.millimetre(original)
    original, angles = dimensions.remade(original, same, usual, angles, tables.UNITS, rounds=False)
    new = simplify(original, LIMITS, same=same)
    left, bottom, right, top = around(new)
    framed = bool(new.objects) and new.objects[0].word == FRAME
    scales = [layer.scale for layer in new.layers.values() if layer.scale]
    edge = right, top
    if framed and new.objects[0].shapes:
        edge = [max(way) for way in zip(*(point[:2] for point in new.objects[0].shapes[0].points), strict=True)]
    paper, scale = _sheet(*edge, min(scales, default=None))
    if framed and same:
        paper, scale = None, scales[0] if scales else scale
    steps = {number: (layer.scale or scale) * STEP / 1000 for number, layer in new.layers.items()}
    shapes = Shapes(same, {symbol.id: number for number, symbol in enumerate(new.symbols, 1)}, steps, note=new.note)
    document = Document(source.settings if same else [], version=source.version if same else raw.VERSION)
    for symbol in new.symbols:
        parts = [record for item in symbol.children for record in shapes.records(item)]
        name = symbol.name.encode(raw.LETTERS, "replace")[: raw.NAME]
        document.symbols.append(Symbol(Record(raw.SYMBOL, bytes((0, 0, len(name))) + name), parts))
    document.objects = [record for item in new.objects for record in shapes.records(item)]
    if same:
        others = [record for record in source.settings if record.kind != raw.LAYER]
        place = next(place for place, record in enumerate(source.settings) if record.kind == raw.LAYER)
        document.settings = [*others[:place], *_layers(new), *others[place:]]
    else:
        # The sheet starts at 0,0, and a drawing can do without one if it doesn't.
        slack = 1e-9 * max(right - left, top - bottom)
        if not framed and left >= -slack and bottom >= -slack:
            left, bottom, right, top = 0, 0, paper[1] * scale * INCH, paper[2] * scale * INCH
            document.objects.insert(0, _frame(right, top))
        document.settings = _settings(new, paper, scale, (left, bottom, right, top), (angles[0], angles[1] * size))
    if any(_too_small(record) for record in document.records()):
        new.note(
            "dash-changed: The program shows dashes and hatches this small as plain lines, and lines close together"
        )
    return document.to_bytes(), new.notes


def _too_small(record):
    look = Document.look(record) if record.kind in raw.OBJECTS else None
    hatched = look and look.fill & ~tables.SEE_THROUGH in tables.HATCHES
    return bool(look and (look.style or hatched) and not size_of(look) and look.spacing)


def _sheet(right, top, scale):
    """The paper to put a drawing on, and how many times smaller than it is it goes there."""
    for paper in PAPERS:
        if scale and right <= paper[1] * INCH * scale * 1.001 and top <= paper[2] * INCH * scale * 1.001:
            return paper, scale
    paper = PAPERS[0]
    least = max(right / (paper[1] * INCH), top / (paper[2] * INCH), 1e-9)
    size = 10 ** math.floor(math.log10(least))
    return paper, next(step * size for step in STEPS if step * size >= least * 0.999)


def _frame(right, top):
    look = struct.pack("<4H", 0, 4 << 8, 0, 1) + pack(0)
    return Record(raw.PATH, look + pack(0, 0) + struct.pack("<2H", 0, 4) + pack(right, 0, 0, top, -right, 0, 0, -top))


def _layers(new):
    for number in range(1, max(LAYERS, *new.layers) + 1):
        colour = COLOURS[number - 1] if number <= len(COLOURS) else 8 + (number - 8) % 8
        layer = new.layers.get(number) or drawing.Layer(number, Colour(colour))
        name = (layer.name or f"{number}-Layer").encode(raw.LETTERS, "replace")[: raw.NAME].ljust(raw.NAME)
        yield Record(raw.LAYER, bytes([raw.NAME]) + name + struct.pack("<BBH", layer.visible, 0, layer.colour.number))


def _settings(new, paper, scale, edges, angles):
    (decimals, height), (left, bottom, right, top) = angles, edges
    dots = min(SCREEN[0] / (right - left or 1), SCREEN[1] / SQUAT / (top - bottom or 1))
    corner = left - MARGIN / dots, bottom - MARGIN / SQUAT / dots
    inch = scale * INCH
    window = pack(*corner, raw.VERSION[2], dots, inch, inch, inch / 4, inch / 4)
    views = [b"\x08" + f"View-{number} ".ljust(8).encode() for number in range(1, VIEWS + 1)]
    # The program swaps the height and the width of the text for angles.
    high = height or inch / 5
    wide = high * 1.25
    sizes = pack(1, 0, 1.57, inch, inch, inch / 4, inch / 4, high, 1.2, inch / 8, inch / 8, inch / 40, math.pi / 2, 1)
    more = pack(0, wide, inch / 2, 0, 0, inch / 8, 0.125, inch / 8, paper[2], 1.016)
    choices = list(CHOICES)
    choices[UNIT] = next((number for number, (name, *_) in tables.UNITS.items() if name == new.unit), raw.FEET)
    choices[PAPER] = paper[0]
    choices[DECIMALS] = decimals if height else choices[DECIMALS]
    return [
        Record(raw.VIEW, window),
        Record(raw.SAVED, struct.pack("<H", 1)),
        *_layers(new),
        *(Record(raw.NAMED_VIEW, view + pack(*corner, dots, dots * SQUAT)) for view in views),
        Record(raw.DEFAULTS, sizes + struct.pack("<H", 1) + more + struct.pack("<HH", 1, 129)),
        Record(raw.CHOICES, struct.pack("<33H", *choices)),
        Record(raw.SWITCHES, SWITCHES),
    ]


class Shapes(DraftChoiceShapes):
    """The same as DraftChoice's, but for what's in the tables. `note` is for what gets lost."""

    record_class = Record
    fills = FILLS + CLEAR
    tables = tables

    def __init__(self, *others, note):
        super().__init__(*others)
        self.note = note

    def shape(self, shape, layer, step):
        self.font = int(isinstance(shape, Text) and shape.font == letters.SECOND)
        return super().shape(shape, layer, step)

    def spacing(self, fill, known, step):
        """What a hatch's size is, from the distance on paper between its lines."""
        if ruling.spacing(fill) == ruling.spacing(known):
            return step  # it was something else, so it can have the usual one
        return ruling.spacing(fill) / ruling.spacing(known) * step / STEP

    def look(self, layer, step, pen=None, fill=None):
        if fill and _is_clear(fill) and fill not in [known for known, _ in CLEAR]:
            number = next(number for most, number in INSTEAD if fill.cover <= most)
            fill = fill_of(number)
            self.note("fill-changed: A pattern became a hatch, as they can only have black behind them")
        look = super().look(layer, step, pen, fill)
        if fill and not pen and ruling.spacing(fill):
            self.note("fill-changed: A hatched area got a line around it, because the hatch is drawn with the same pen")
        elif fill and not pen:
            look.width = look.font = raw.NOTHING
        return look

    def record(self, kind, look, *values, after=b""):
        if kind in raw.POINTS or kind == raw.COPY:
            look.font = struct.unpack("<H", after[2:4] or after)[0] & 255  # the number of lines or the symbol
        elif kind == raw.TEXT:
            look.font = self.font
        return super().record(kind, look, *values, after=after)
