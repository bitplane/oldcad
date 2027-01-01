"""Turns what's in a Jw_cad file into a general drawing."""

import math

from oldcad.errors import FormatError
from oldcad.formats.jwcad import tables
from oldcad.formats.jwcad.document import ANGLE, GROUPS, LARGEST_SCALE, LAYERS, LETTERS, Arc, Line, Point, Text
from oldcad.model import drawing
from oldcad.model.shapes import Arc as RoundArc
from oldcad.model.shapes import Area, Colour, Ellipse, Fill, Marker, Pen
from oldcad.model.shapes import Line as Polyline
from oldcad.model.shapes import Text as Lettering

DOT = 0.25  # the radius of a printed point, in millimetres
# The bits that say what something is part of.
PARTS = {
    Line: ((0, 0x20, "hatch"), (1, 0x08, "figure"), (1, 0x20, "dimension"), (1, 0x80, "door or window")),
    Arc: ((0, 0x20, "hatch"), (0, 0x10, "figure"), (0, 0x40, "dimension"), (0, 0x80, "door or window")),
    Text: (
        (1, 0x08, "figure"),
        (1, 0x40, "dimension"),
        (1, 0x20, "door or window"),
        (1, 0x80, "height"),
        (0, 0x80, "height"),
        (0, 0x40, "north"),
    ),
}
PARTS[Point] = PARTS[Arc]
UPRIGHT = 0x20  # a bit of a text that's written downwards
CURVE, FIRST, MIDDLE, LAST = 0xC0, 0x40, 0x80, 0xC0  # bits of the lines that a curve is made of


def convert(document, tolerant=False):
    return _Converter(document, tolerant).run()


def decode(letters):
    return letters.decode(LETTERS, "replace").rstrip()


class _Converter:
    def __init__(self, document, tolerant):
        self.document = document
        self.tolerant = tolerant
        self.next = 1

    def run(self):
        document = self.document
        if not document.head:
            raise FormatError(document.problem or "There's nothing in the file")
        self.new = drawing.Drawing(
            "Jw_cad", [], "mm", paper=tables.BLACK, palette=tables.PENS, problem=document.problem, source=document
        )
        self.dot = self.paper = 1
        self.scales = [1] * GROUPS
        self.sizes, self.pens = tables.SIZES, tables.SIZE_PENS
        self.helpers = []
        self.views = {}  # the first group at each scale
        try:
            self.settings()
        except FormatError as error:
            if not self.tolerant:
                raise
            self.new.problem = self.new.problem or str(error)
        for items in self.curves(document.lines):
            self.add("line" if len(items) == 1 else "curve", items, self.line(items))
        for arc in document.arcs:
            self.add("arc" if arc.angles[0] != arc.angles[1] else "circle", [arc], self.arc(arc))
        for text in document.texts:
            if shapes := self.text(text):
                self.add("text", [text], shapes)
        for point in document.points:
            self.point(point)
        for point in self.helpers:
            self.add("helper point", [point], [Marker("point", [self.at(point, point.place)])])
        self.layers()
        return self.new

    def settings(self):
        document = self.document
        if document.figure:
            self.sizes, self.pens = tables.SIZES, tables.SIZE_PENS
            self.paper = document.figure_scale or 1
            return
        self.sizes, self.pens = document.sizes, document.pens
        self.helpers = document.helpers
        self.scales = [float(f"{scale:.7g}") for scale in document.scales]  # as 0.2 is a bit more in a short float
        for scale in self.scales:
            if not 0 < scale <= LARGEST_SCALE:
                raise FormatError("One of the scales can't be right")
        number = document.sheet
        if number not in tables.SHEETS:
            self.new.note("scale-info: The size of the sheet isn't known, so it's taken to be A3")
            number = tables.USUAL_SHEET
        name, size = tables.SHEETS[number]
        self.dot = size[0] / document.dots
        self.new.sheets = [drawing.Sheet(name, size, "mm")]
        used = {item.layer // LAYERS for items in self.items for item in items}
        for group in sorted(used) or [document.current // LAYERS]:
            self.view(group)

    @property
    def items(self):
        return self.document.lines, self.document.arcs, self.document.texts, self.document.points, self.helpers

    def view(self, group):
        """The number of the view for a group. Those at the same scale share one."""
        scale = self.scales[group]
        if scale not in self.views:
            self.views[scale] = group + 1
            self.new.views[group + 1] = drawing.View(scale=scale, ratio=scale)
        return self.views[scale]

    def layers(self):
        document, new = self.document, self.new
        colour = Colour(tables.USUAL_PEN, tables.PENS[tables.USUAL_PEN])
        names = {number: decode(document.layer_name(number)) for number in range(GROUPS * LAYERS)}
        used = {item.layer for items in self.items for item in items}
        for number, name in names.items():
            if number not in used and not name:
                continue
            scale = self.paper if document.figure else None
            shown = document.figure or document.shown(number)
            new.layers[number] = drawing.Layer(number, colour, name, shown, shown, scale)
            if name.startswith(("#p", "#h", "#i", "#j")) and number in used:
                new.note("fill-changed: What's only filled when it's printed is shown as its outline")
        for group in range(GROUPS):
            if name := decode(document.group_name(group)):
                new.layer_lists.setdefault(name, list(range(LAYERS * group, LAYERS * (group + 1))))

    def add(self, kind, items, shapes, drawn=None):
        first = items[0]
        marks = getattr(first, "marks", None) or (getattr(first, "mark", 0),)
        kind = next((name for place, bit, name in PARTS.get(type(first), ()) if marks[place] & bit), kind)
        view = None if self.document.figure else self.views.get(self.scales[first.layer // LAYERS])
        source = first if len(items) == 1 else tuple(items)
        made = drawing.Object(self.next, kind, first.layer, view, shapes, drawn, source=source)
        made.worked_out = drawn is not None
        self.new.objects.append(made)
        self.next += 1

    def size(self, item):
        """How long one of the file's own units is on a layer."""
        return 1 if self.document.figure else self.dot * self.scales[item.layer // LAYERS]

    def on_paper(self, item):
        """How long a millimetre on the paper is on a layer."""
        return self.paper if self.document.figure else self.scales[item.layer // LAYERS]

    def at(self, item, point):
        size = self.size(item)
        return point[0] * size, point[1] * size

    def colour(self, pen):
        return Colour(pen, tables.PENS[pen] if pen < len(tables.PENS) else tables.PENS[tables.USUAL_PEN])

    def pen(self, item):
        name = "" if item.style in tables.STYLES else f"number {item.style}"
        return Pen(dots=tables.STYLES.get(item.style, ()), colour=self.colour(item.pen), name=name)

    def curves(self, lines):
        """The lines, with the ones that make up a curve together."""
        found = []
        for line in lines:
            part = line.marks[0] & CURVE
            before = found[-1][-1] if found and part in (MIDDLE, LAST) else None
            if (
                before
                and before.marks[0] & CURVE in (FIRST, MIDDLE)
                and before.end == line.start
                and (before.style, before.pen, before.layer) == (line.style, line.pen, line.layer)
            ):
                found[-1].append(line)
            else:
                found.append([line])
        return found

    def line(self, items):
        points = [self.at(items[0], items[0].start), *(self.at(item, item.end) for item in items)]
        return [Polyline(points, self.pen(items[0]))]

    def arc(self, arc):
        start, end, turn = (math.radians(angle / ANGLE) for angle in arc.angles)
        whole = 360 * ANGLE
        long = (arc.angles[1] - arc.angles[0]) % whole or whole
        end = start + math.radians(long / ANGLE)
        centre, radius = self.at(arc, arc.centre), arc.radius * self.size(arc)
        pen = self.pen(arc)
        if arc.flatness == tables.ROUND:
            return [RoundArc(centre, radius, start + turn, end + turn, pen)]
        return [Ellipse(centre, (radius, radius * arc.flatness / tables.ROUND), turn, start, end, pen)]

    def point(self, point):
        place = self.at(point, point.place)
        dot = RoundArc(place, DOT * self.on_paper(point), 0, math.tau, Pen())
        colour = self.colour(point.pen)
        self.add("point", [point], [Marker("point", [place])], [Area([dot], Fill(colour), Pen(colour=colour))])

    def text(self, item):
        """What's written, with small raised or lowered letters as texts of their own."""
        text = item.letters.decode(LETTERS, "replace")
        if not text.strip():
            return []
        paper = self.on_paper(item)
        start, end = self.at(item, item.start), self.at(item, item.end)
        long = math.dist(start, end)
        angle = math.atan2(end[1] - start[1], end[0] - start[0])
        width, height, gap = (tenths / 10 for tenths in (self.sizes[item.size] if item.size < 11 else (0, 0, 0)))
        if not width or not height:
            # The free size can be anything, so the letters are as wide as the text needs them to be.
            width = height = (long / paper or tables.length(text, 1, 0)) / tables.length(text, 1, 0)
            gap = 0
        usual = tables.length(text, width, gap) * paper
        stretch = long / usual if long else 1
        pen = Pen(colour=self.colour(self.pens[item.size] if item.size < len(self.pens) else tables.USUAL_PEN))
        if item.marks[0] & UPRIGHT:
            return self.upright(text, start, angle, (width, height, gap, paper, stretch, pen))
        found, along = [], 0
        cos, sin = math.cos(angle), math.sin(angle)
        for code, letters in tables.pieces(text):
            places = sum(map(tables.halves, letters))
            size = height * paper * (0.5 if code else 1)
            up = tables.UNDER * size + (size if code == tables.RAISED else 0)
            if letters.strip():
                found.append(
                    Lettering(
                        (start[0] + along * cos - up * sin, start[1] + along * sin + up * cos),
                        letters,
                        tables.FONT,
                        tables.CAPITAL * size,
                        width * paper * stretch / 2,
                        angle,
                        letter_spacing=gap / width,
                        proportional=False,
                        pen=pen,
                        length=tables.length(letters, width, gap) * paper * stretch,
                    )
                )
            along += places * (width + gap) / 2 * paper * stretch
        return found

    def upright(self, text, start, angle, look):
        """Letters that stand under each other, as lines of one letter each."""
        width, height, gap, paper, stretch, pen = look
        letters = [letter for _, letters in tables.pieces(text) for letter in letters]
        step = tables.places(text) * (width + gap) / 2 / len(letters) * paper * stretch
        size = width * paper * stretch
        down = size * (1 - tables.UNDER)
        capital = tables.CAPITAL * size
        return [
            Lettering(
                (start[0] + down * math.cos(angle), start[1] + down * math.sin(angle)),
                "\n".join(letters),
                tables.FONT,
                capital,
                height * paper / 2,
                angle + math.pi / 2,
                line_spacing=step / capital,
                proportional=False,
                pen=pen,
                length=max(map(tables.halves, letters)) * height * paper / 2,
            )
        ]
