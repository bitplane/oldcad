"""Turns what's in a Drafix 1 file into a general drawing."""

import itertools
import math
import re

from oldcad.errors import FormatError
from oldcad.formats.drafix import document as raw
from oldcad.formats.drafix import tables
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Area, Colour, Fill, Line, Pen, Place, Reference, Text

FILLED, CLOSED = 1, 2  # bits of a poly
SHEET = 1  # the number of the one view
GROUP = "working group"
ALIGNS = {b"L": "left", b"C": "centre", b"R": "right"}
KINDS = {raw.LINE: "line", raw.ARC: "arc", raw.MARKER: "marker", raw.NOTE: "note", raw.POLY: "poly"}
LARGEST = 1e5  # inches that a sheet can be
WHOLE = 1e-6  # how far from a whole turn a circle can be, as the file's numbers are short


def convert(document, tolerant=False):
    return _Converter(document, tolerant).run()


def name_of(name):
    """The name of a symbol as it was typed. The program puts some of its own memory after that."""
    text = re.match(r"[ -~]*", name.decode("latin-1")).group()
    return re.sub(r"\.sym$", "", text, flags=re.IGNORECASE)


class _Converter:
    def __init__(self, document, tolerant):
        self.document = document
        self.tolerant = tolerant
        self.numbers = itertools.count(1)
        self.symbols = {}  # their numbers, by the names in the file
        self.problem = document.problem

    def run(self):
        document = self.document
        self.unit = self.checked("unit", raw.UNITS)
        if not self.unit > 0:
            raise FormatError("The drawing's numbers have no size")
        shown = document.header[raw.MEASURE + 1] if document.header else 0
        unit = tables.UNITS[shown] if shown < len(tables.UNITS) else "in"
        self.size = drawing.UNITS["in"] / drawing.UNITS[unit] / self.unit
        self.new = drawing.Drawing("Drafix 1", [], unit, paper=tables.WHITE, palette=tables.PENS, source=document)
        for symbol in document.symbols:
            self.symbols.setdefault(symbol.name, next(self.numbers))
        numbers = iter(self.symbols.values())
        done = set()
        for symbol in document.symbols:
            if symbol.name in done:
                continue
            done.add(symbol.name)
            inside = self.objects(symbol.items)
            if not document.header:
                self.new.objects = inside
                break
            made = drawing.Object(next(numbers), "symbol", name=name_of(symbol.name), children=inside, source=symbol)
            self.new.symbols.append(made)
        hidden = self.objects(document.hidden)
        plain, group = self.objects(document.items), self.objects(document.group)
        if document.header:
            self.new.objects = [*plain, *group, *hidden]
        if group:
            self.new.groups.append(drawing.Group(GROUP, [item.id for item in group]))
        self.layers(hidden)
        if document.header:
            self.sheet()
            project = document.project
            self.new.title, self.new.author = project["title"], project["draftsman"]
        self.new.problem = self.problem
        return self.new

    def checked(self, name, usual):
        """A setting that a damaged file could have wrong."""
        try:
            return getattr(self.document, name)
        except FormatError as error:
            if not self.tolerant:
                raise
            self.problem = self.problem or str(error)
            return usual

    def layers(self, hidden):
        document, new = self.document, self.new
        used = {item.layer for item in new.everything() if item.layer is not None}
        for number in sorted(used | set(document.names)):
            name = document.names.get(number, b"").split(b"\0")[0].decode("cp437")
            new.layers[number] = drawing.Layer(number, Colour(1, tables.PENS[1]), name)
        for number, name in document.ranges.items():
            text = name.split(b"\0")[0].decode("cp437")
            new.layer_lists[text] = list(range(16 * number, 16 * number + 16))
        # The file only has a list of what's hidden, whether that was a layer or some of the things on it.
        away = {item.id for item in hidden}
        shown = {item.layer for item in new.everything() if item.id not in away}
        for item in hidden:
            if item.layer in shown:
                item.visible = False
            else:
                new.layers[item.layer].visible = False

    def sheet(self):
        """The paper, and where the drawing is on it."""
        document = self.document
        try:
            across, up = document.number(raw.SHEET, 2)
            left, bottom, _, _ = document.number(raw.MARGINS, 4)
            scale = document.scale
            x, y = document.number(raw.AREA, 2)
        except FormatError as error:
            if not self.tolerant:
                raise
            self.problem = self.problem or str(error)
            return
        size = across / self.unit, up / self.unit
        if not all(1 / LARGEST < length < LARGEST for length in (*size, scale)):
            return
        self.new.sheets = [drawing.Sheet("", size, "in")]
        origin = (left * scale - x) * self.size, (bottom * scale - y) * self.size
        self.new.views[SHEET] = drawing.View(scale=scale, ratio=scale, origin=origin)

    def objects(self, items):
        """The file has the newest first, and draws them from the last to the first."""
        return [self.object(item) for item in reversed(items)]

    def object(self, item):
        kind = "symbol" if item.kind == raw.INSERT else KINDS[item.kind]
        view = SHEET if self.document.header else None
        return drawing.Object(next(self.numbers), kind, item.layer, view, self.shapes(item), source=item)

    def pen(self, item, style=0):
        dashes = tables.DASHES[style] if style < len(tables.DASHES) else ()
        name = "" if style < len(tables.DASHES) else f"number {style}"
        return Pen(dashes=dashes, on_paper=bool(dashes), colour=self.colour(item), name=name)

    def colour(self, item):
        return Colour(item.pen, tables.PENS[item.pen] if item.pen < len(tables.PENS) else tables.BLACK)

    def shapes(self, item):
        if item.kind == raw.POLY:
            return self.poly(item)
        x, y, *more = item.numbers
        point = x * self.size, y * self.size
        if item.kind == raw.LINE:
            # The end that was drawn to is first.
            return [Line([tuple(value * self.size for value in more), point], self.pen(item, item.style))]
        if item.kind == raw.ARC:
            radius, start, turn = more[0] * self.size, more[1] / self.unit, more[2] / self.unit
            if abs(abs(turn) - math.tau) < WHOLE:
                turn = math.copysign(math.tau, turn)
            return [Arc(point, radius, start, start + turn, self.pen(item, item.style))]
        if item.kind == raw.NOTE:
            return self.note(item, point, more[0] * self.size, more[1] / self.unit)
        if item.kind == raw.MARKER:
            if item.style >= len(tables.MARKERS):
                self.new.note("marker-lost: There's a kind of marker that oldcad doesn't know")
                return []
            return tables.marker(item.style, point, more[0] * self.size, more[1] / self.unit, self.pen(item))
        zoom, angle = more[0] / self.unit, more[1] / self.unit
        place = Place.at(point, (zoom, zoom), angle)
        return [Reference(name_of(item.text), place, self.symbols.get(item.text), self.colour(item))]

    def poly(self, item):
        points = [(x * self.size, y * self.size) for x, y in item.points]
        pen = self.pen(item, item.style)
        filled, closed = item.codes[2] & FILLED, bool(item.codes[2] & CLOSED)
        if len(points) < 2:
            return []
        if filled and len(points) > 2:
            return [Area([points], Fill(pen.colour), pen, open=not closed)]
        return [Line(points, pen, closed)]

    def note(self, item, point, height, angle):
        text = item.text[2:].decode("cp437").rstrip("\n")
        if not text.strip():
            return []
        font = item.style if item.style < len(tables.FONTS) else 0
        length = max(tables.width(line, font) for line in text.split("\n")) * height
        align = ALIGNS.get(item.text[:1], "left")
        # It starts at the left of its longest line, wherever the lines are lined up.
        along = {"left": 0, "centre": length / 2, "right": length}[align]
        where = point[0] + along * math.cos(angle), point[1] + along * math.sin(angle)
        return [
            Text(
                where,
                text,
                tables.FONTS[font],
                height,
                tables.LETTER * height,
                angle,
                tables.SLANT if font == 1 else 0,
                align,
                line_spacing=tables.LINE_SPACING,
                pen=self.pen(item),
                length=length,
            )
        ]
