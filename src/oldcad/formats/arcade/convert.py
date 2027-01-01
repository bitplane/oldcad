"""Turns what's in an ARCADE file into a general drawing."""

import itertools
import math

from oldcad.formats.arcade import document as raw
from oldcad.formats.arcade import letters, tables
from oldcad.formats.arcade.tables import DOT, UNIT
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Area, Ellipse, Line, Pen, Place, Reference, Text
from oldcad.shared import parts
from oldcad.shared.atari import WHITE, decode
from oldcad.shared.black_and_white import INK, PALETTE

PROGRAM = "ARCADE"
FILLED, OUTLINED = 1, 2  # bits for what of a shape is drawn
KINDS = {
    raw.LINE: "line",
    raw.BOX: "rectangle",
    raw.ARC: "arc",
    raw.POLYGON: "polygon",
    raw.TEXT: "text",
    raw.GROUP: "group",
}
DEEPEST = 50  # groups inside groups
TOP = 20  # dots from the top of the screen to the first row of symbols
PAGE = 400  # dots from one page of symbols to the next
ABOVE = 1  # dots that a little picture is lower than its file says


def convert(document):
    return Converter(document).run()


def is_whole(start, end):
    """Whether some angles go all the way round."""
    return abs(end - start) >= 3600


class Converter:
    def __init__(self, document):
        self.document = document
        self.numbers = itertools.count(1)

    def run(self):
        document = self.document
        self.new = drawing.Drawing(PROGRAM, [], "mm", paper=WHITE, palette=PALETTE, source=document)
        self.new.problem = document.problem
        if document.kind == raw.LIBRARY:
            self.symbols(document.library)
            return self.new
        settings = document.settings
        name, size = self.sheet(settings) if settings else tables.SHEETS[tables.USUAL]
        self.high = size[1]
        self.new.sheets = [drawing.Sheet(name, tuple(length * UNIT for length in size), "mm")]
        self.new.views[1] = drawing.View()
        if document.kind == raw.LAYER:
            self.new.layers[1] = drawing.Layer(1, INK)
        for number, link in enumerate(document.links[: raw.LAYERS], 1):
            if not link.title:
                continue
            shown = number in settings.shown
            self.new.layers[number] = drawing.Layer(number, INK, link.title, shown, shown)
            self.look_at(number, link, settings)
        for number, layer in sorted(document.layers.items()):
            self.new.objects += self.objects(layer.records, number, 1)
        return self.new

    def sheet(self, settings):
        found = tables.SHEETS.get(settings.sheet)
        if found:
            return found
        wide, high = settings.own_sheet
        if settings.sheet in tables.OWN and wide and high:
            return "", (wide, high) if settings.sheet == tables.OWN[1] else (high, wide)
        self.new.note("place-lost: The sheet has a number that oldcad doesn't know")
        return tables.SHEETS[tables.USUAL]

    def look_at(self, number, link, settings):
        """Say if a layer is missing, or if it's another one than the drawing was saved with."""
        layer = self.document.layers.get(number)
        if not layer:
            self.new.note(f"layer-lost: The layer {link.title} is in another file, which wasn't found")
        elif len(layer.to_bytes()) // 2 != settings.lengths[number - 1]:
            self.new.note(
                f"file-info: The layer {link.title} isn't as long as the drawing says, so ARCADE won't open it"
            )
        if layer and layer.problem:
            self.new.problem = self.new.problem or f"{link.title}: {layer.problem}"

    # Symbols.

    def symbols(self, library):
        """A file of symbols as the program shows it, though all its pages are below each other."""
        self.high = 0
        self.new.layers[1] = drawing.Layer(1, INK)
        for symbol in library.symbols:
            name = decode(symbol.title)
            made = drawing.Object(next(self.numbers), "symbol", name=name, source=symbol)
            self.new.symbols.append(made)
            made.children = self.objects(symbol.records, None, None)
            if len(made.children) == 1 and made.children[0].children:
                made.children = made.children[0].children
            size = symbol.scale * DOT
            if not symbol.records or not 1e-6 < size < 1e6:
                continue
            left, top, *_ = symbol.cell
            x = (left + symbol.corner[0]) * DOT
            y = (top + symbol.corner[1] - TOP + ABOVE + PAGE * symbol.page) * DOT
            place = Place.at(self.at((x, y)), (size, size))
            shapes = [Reference(name, place, made.id)]
            self.new.objects.append(drawing.Object(next(self.numbers), "symbol", 1, shapes=shapes))

    # Records.

    def objects(self, records, layer, view):
        """The objects for some records, with what's in a group inside that."""
        found = []
        groups = []  # the ones that are open, with how many words are left in each
        for record in records:
            made = drawing.Object(next(self.numbers), KINDS.get(record.kind, "unknown"), layer, view, source=record)
            while groups and groups[-1][1] < record.words:
                groups.pop()
            (groups[-1][0].children if groups else found).append(made)
            for group in groups:
                group[1] -= record.words
            if not record.known:
                self.new.note("object-lost: There's a kind of object that oldcad doesn't know")
            elif record.kind == raw.GROUP:
                if len(groups) < DEEPEST:
                    groups.append([made, record.inside - record.words])
            else:
                made.shapes, drawn = self.look(record)
                if drawn is not None:
                    made.drawn, made.worked_out = drawn, True
        return found

    def at(self, point):
        return point[0] * UNIT, (self.high - point[1]) * UNIT

    def look(self, record):
        """The shapes for a record, and what there is to see if that's something else."""
        if record.kind == raw.TEXT:
            return self.text(record)
        _, pattern, style, weight, _, paint, mode, *_ = record.values
        places = record.values[raw.LOOK :]
        if mode not in range(tables.NORMAL, tables.REVERSED + 1):
            self.new.note("fill-info: Something goes over what's behind it in a way that oldcad doesn't know")
            mode = tables.NORMAL
        if mode == tables.FLIPPED:
            self.new.note(
                "fill-info: Something that turns black and white round where it is only lets that show through"
            )
        fill = None
        if paint & FILLED and record.kind != raw.LINE:
            if tables.is_pattern(pattern):
                fill = tables.fill(pattern, mode)
            else:
                self.new.note("fill-lost: A pattern has a number that oldcad doesn't know")
        pen, seen = self.pen(style, weight, mode), bool(paint & OUTLINED)
        if not pen:
            pen, seen = Pen(max(1, weight), colour=INK), False
        if record.kind == raw.LINE:
            line = Line([self.at(places[start : start + 2]) for start in range(0, len(places) - 1, 2)], pen)
            # The program draws one even if its outline is switched off.
            return [line], None if seen or mode != tables.REVERSED else []
        if record.kind == raw.ARC:
            return self.round(places, fill, pen, seen)
        if record.kind == raw.BOX:
            x, y, right, low = places[:4]
            edge = [self.at(corner) for corner in ((x, y), (right, y), (right, low), (x, low))]
        else:
            edge = [self.at(places[start : start + 2]) for start in range(0, len(places) - 1, 2)]
            if len(edge) > 2 and edge[0] == edge[-1]:
                edge.pop()
        return self.closed(edge, fill, pen, seen)

    def pen(self, style, weight, mode):
        """How a line looks, or None if there's nothing of it. Only the thinnest has dashes."""
        if style not in tables.STYLES:
            self.new.note("dash-changed: A type of line has a number that oldcad doesn't know")
        dots = tables.STYLES.get(style, ()) if weight <= 1 else ()
        if mode == tables.REVERSED:
            if not dots:
                return None
            dots = tables.GAPS[style]
        return Pen(max(1, weight), dots, colour=INK)

    def closed(self, edge, fill, pen, seen):
        if fill:
            return [Area([edge], fill, pen if seen else None)], None
        return [Line(edge, pen, True) if isinstance(edge, list) else edge], None if seen else []

    def round(self, places, fill, pen, seen):
        """A circle, an ellipse or a part of one. What's filled of a part is a slice, with thin lines to its middle."""
        x, y, across, up, first, last = places[:6]
        whole = is_whole(first, last)
        turn = math.tau if whole else math.radians((last - first) % 3600 / 10)
        start = 0 if whole else math.radians(first % 3600 / 10)
        radii = abs(across) * UNIT, abs(up) * UNIT
        if radii[0] == radii[1]:
            edge = Arc(self.at((x, y)), radii[0], start, start + turn, pen)
        else:
            edge = Ellipse(self.at((x, y)), radii, 0, start, start + turn, pen)
        if whole or not fill:
            return self.closed(edge, fill, pen, seen)
        slice_ = parts.wedge(Ellipse(edge.centre, radii, 0, start, start + turn, pen))
        shapes = [Area([slice_], fill, Pen(colour=INK) if seen else None)]
        return shapes + ([edge] if seen and pen.weight > 1 else []), None

    def text(self, record):
        _, x, y, angle, slant, height, _, weight, *_ = record.values
        said = decode(record.text)
        if not said.strip() or height <= 0:
            return [], None
        if not all(map(letters.is_shown, said)):
            self.new.note("text-changed: ARCADE doesn't show some of the letters")
        step = height / letters.TALL * UNIT
        shape = Text(
            self.at((x, y)),
            said,
            letters.FONT,
            letters.KNOWN[letters.FONT].height * step,
            letters.KNOWN[letters.FONT].width * step,
            math.radians(angle % 360),
            math.radians(slant),
            pen=Pen(max(1, weight), colour=INK),
            length=letters.reach_of(said) * step * self.spread(record, said),
        )
        return [shape], None

    @staticmethod
    def spread(record, said):
        """How much closer together the letters are than they should be, as the program only has whole dots for them.

        Its box says how long a text was on the screen, for one that's level or upright.
        """
        angle, height = record.values[3] % 180, record.values[5]
        left, top, right, low = record.box
        long = {0: right - left, 90: low - top}.get(angle, 0)
        share = long / (letters.length_of(said) * height / letters.TALL)
        return share if 0.7 < share < 1.3 else 1
