"""Turns a FastCAD file into a general drawing."""

import itertools
import math
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.fastcad import assembly, labels, strokes, tables
from oldcad.formats.fastcad import document as raw
from oldcad.model import drawing
from oldcad.model.shapes import (
    BY_SYMBOL,
    Arc,
    Area,
    Colour,
    Ellipse,
    Fill,
    Line,
    Lines,
    Marker,
    Outline,
    Pen,
    Place,
    Reference,
    Rule,
    Text,
    Texture,
)
from oldcad.shared import curves, looking, ruling
from oldcad.shared.beside import linked
from oldcad.shared.textures import WHITE

INCH = 25.4  # in millimetres
KINDS = {
    raw.POINT: "point",
    raw.LINE: "line",
    raw.PATH: "path",
    raw.TEXT: "text",
    raw.CIRCLE: "circle",
    raw.ARC: "arc",
    raw.ELLIPSE: "ellipse",
    raw.ELLIPTIC: "elliptical arc",
    raw.ACTION: "action",
    raw.LINE_3D: "3D line",
    raw.PATH_3D: "3D path",
    raw.SHAPE: "shape",
    raw.GROUP: "group",
    raw.LENGTH: "dimension",
    raw.ANGLE: "dimension",
    raw.RADIUS: "dimension",
    raw.ORDINATE: "dimension",
    raw.SYMBOL: "symbol",
    raw.COPY: "copy",
    raw.ATTRIBUTE: "attribute",
    raw.ASSEMBLY: "print assembly",
    raw.NOTE: "note",
}
STROKED = raw.LINE, raw.PATH, raw.CIRCLE, raw.ARC, raw.ELLIPSE, raw.ELLIPTIC, raw.LINE_3D, raw.PATH_3D
ARROWED = raw.LINE, raw.PATH, raw.ARC, raw.ELLIPTIC
DIMENSIONS = raw.LENGTH, raw.ANGLE, raw.RADIUS, raw.ORDINATE
MOST_COPIES = 5000  # of a symbol that fills an area
MOST_DRAWN = 200000  # shapes in the copies that need their own dashes or hatches


def convert(document, tolerant=False):
    return Converter(document, tolerant).run()


def unit_of(inches):
    """The name of a unit from how many inches long it is, or nothing."""
    names = (name for name, size in drawing.UNITS.items() if math.isclose(size / INCH, inches, rel_tol=1e-3))
    return next(names, "")


def place_of(entity):
    """Where a copy of a symbol goes."""
    a, b, c, x, d, e, f, y, g, h, i, z = raw.numbers("12f", entity.body, 60)
    return Place((x, y, z), (a, d, g), (b, e, h), (c, f, i))


def _is_moved(place):
    """Whether a place only moves things."""
    return all(
        math.isclose(value, wanted, abs_tol=1e-6)
        for value, wanted in zip((*place.x[:2], *place.y[:2]), (1, 0, 0, 1), strict=True)
    )


class Converter:
    """Other programs by the same makers only change some of this."""

    program = "FastCAD"
    palette = tables.PALETTE

    def __init__(self, document, tolerant):
        self.document = document
        self.tolerant = tolerant
        self.numbers = itertools.count(1)
        self.styles = {style.number: style for style in document.styles}
        self.fills = {fill.number: fill for fill in document.fills}
        self.hidden = {layer.number for layer in document.layers if layer.flags & raw.HIDDEN}
        self.fonts = document.fonts
        self.settings = document.settings
        self.definitions = {}
        for entity in document.entities:
            if entity.kind == raw.SYMBOL:
                self.definitions.setdefault(raw.name_of(entity), entity)
        self.symbols = {name: next(self.numbers) for name in self.definitions}
        self.last = Colour(1, self.palette[1])  # the colour of what was drawn last
        self.lasts = {}  # the same at the end of each symbol
        self.special = {}  # what's in each symbol that doesn't grow or turn with it
        self.drawn = 0

    def run(self):
        document, settings = self.document, self.settings
        unit = unit_of(settings.inches)
        self.new = drawing.Drawing(
            self.program,
            [],
            unit,
            paper=self.palette[settings.paper],
            palette=self.palette,
            source=document,
            problem=document.problem,
        )
        if not unit:
            self.new.note(f"unit-changed: Its unit is {settings.inches:g} inches, which has no name here")
        for name, entity in self.definitions.items():
            self.definition(name, entity)
        for entity in document.entities:
            if entity.kind != raw.SYMBOL:
                self.new.objects.append(self.object(entity))
        self.layers()
        for name, box, last in document.views:
            looking.add(self.new, name, box, last)
        self.sheets()
        return self.new

    def sheets(self):
        """The sheets for printing, which are never open beside the drawing."""
        files = {}

        def read(name):
            if name not in files:
                data = linked(self.document.beside, name)
                try:
                    files[name] = data and convert(raw.Document.parse(data))
                except FormatError:
                    files[name] = None
            return files[name]

        for entity in self.document.entities:
            if entity.kind == raw.ASSEMBLY:
                try:
                    assembly.add(self.new, entity, self.numbers, read)
                except FormatError as error:
                    self.new.note("sheet-lost: A sheet for printing with something wrong in it was left out")
                    if not self.tolerant:
                        raise FormatError(f"{error}, at {entity.place}") from None
        if self.new.sheets:
            self.new.in_front = None

    def layers(self):
        ink = 0 if sum(self.new.paper) > 382 else 15
        used = {item.layer for item in self.new.everything() if item.layer is not None}
        known = {layer.number: layer for layer in self.document.layers}
        for number in [*known, *sorted(used - {*known})]:
            layer = known.get(number, raw.Layer(number, 0, ""))
            shown = not layer.flags & raw.HIDDEN
            colour = Colour(ink, self.palette[ink])
            self.new.layers[number] = drawing.Layer(number, colour, layer.name, shown, shown)

    def definition(self, name, entity, deep=0):
        """Make a symbol, after the ones that are in it, as the colours can depend on those."""
        if name in self.lasts:
            return
        self.lasts[name] = BY_SYMBOL
        for item in _inside(entity):
            inner = raw.name_of(item) if item.kind == raw.COPY else None
            if inner in self.definitions and deep < raw.DEEPEST:
                self.definition(inner, self.definitions[inner], deep + 1)
        before, self.last = self.last, BY_SYMBOL
        children = [self.object(item, in_symbol=True) for item in entity.items if isinstance(item, raw.Entity)]
        self.lasts[name], self.last = self.last, before
        self.new.symbols.append(
            drawing.Object(self.symbols[name], "symbol", name=name, children=children, source=entity)
        )

    def colour(self, entity):
        """The colour of an object, which the next one can have too if this one is really drawn."""
        if entity.colour != tables.SAME and (entity.layer in self.hidden or entity.kind in (raw.LINE_3D, raw.PATH_3D)):
            return Colour(entity.colour, self.palette[entity.colour])
        if entity.colour != tables.SAME:
            self.last = Colour(entity.colour, self.palette[entity.colour])
        return self.last

    def object(self, entity, in_symbol=False):
        kind = KINDS.get(entity.kind, "")
        item = drawing.Object(next(self.numbers), kind, entity.layer, source=entity)
        if entity.kind == raw.GROUP:
            item.children = [self.object(part, in_symbol) for part in entity.items if isinstance(part, raw.Entity)]
            return item
        try:
            self.fill_in(item, entity, in_symbol)
        except FormatError as error:
            if not self.tolerant:
                raise FormatError(f"{error}, at {entity.place}") from None
            self.new.problem = self.new.problem or f"{error}, at {entity.place}"
        return item

    def fill_in(self, item, entity, in_symbol):
        """What an object is and how it's drawn."""
        kind = entity.kind
        if kind == raw.NOTE:
            item.name = raw.string(entity.body[2:34])
            item.attributes["note"] = drawing.Attribute(raw.string(entity.body[34:]).replace("\r", ""), "text")
            return
        if kind == raw.ASSEMBLY:
            item.name = raw.string(entity.body[2:34])
            return
        if kind == raw.ACTION:
            self.action(item, entity)
            return
        if kind not in KINDS:
            self.new.note("object-lost: There's a kind of object that oldcad doesn't know")
            return
        colour = self.colour(entity)
        if kind == raw.COPY:
            self.copy(item, entity, colour)
            return
        if kind == raw.POINT:
            item.shapes = [Marker("point", [raw.numbers("2f", entity.body)])]
        elif kind == raw.TEXT:
            self.text(item, raw.letters(entity.body), colour)
        elif kind == raw.ATTRIBUTE:
            tag, question, value, letters = raw.attribute(entity)
            item.name = tag
            item.attributes = {"question": drawing.Attribute(question), "value": drawing.Attribute(value)}
            self.text(item, replace(letters, text=tag), colour)
            item.visible = not in_symbol  # as each copy has the value in its place
        elif kind in DIMENSIONS:
            shape, item.drawn = self.dimension(entity, Pen(colour=colour))
            item.shapes, item.worked_out = [shape], True
        else:
            item.shapes, item.drawn = self.dress(entity, self.outline(entity), colour)
            item.worked_out = item.drawn is not None
            if kind in (raw.LINE_3D, raw.PATH_3D):
                self.new.note(f"solid-lost: {self.program} keeps its 3D lines, but never shows them")

    def dimension(self, entity, pen):
        return labels.dimension(entity, self.fonts, pen)

    def weight(self, entity):
        """How many dots across the lines of an object are."""
        return 1

    def arrow(self, entity):
        """The kind of arrowhead that an object has, and how long and how high it is."""
        settings = self.settings
        return settings.arrow, settings.arrow_length, settings.arrow_height

    def back(self, fill):
        """The colour behind the dots of a fill, if it has one."""

    def action(self, item, entity):
        """A box that runs a command when it's clicked. The program only shows it while it's being drawn."""
        left, bottom, right, top = raw.numbers("4f", entity.body)
        item.shapes = [Marker("action", [(left, bottom), (right, top)])]
        item.attributes["command"] = drawing.Attribute(raw.string(entity.body[48:]))

    def text(self, item, letters, colour):
        pen = Pen(colour=colour)
        if font := labels.text(letters, self.fonts, pen):
            item.shapes = [font, *(_struck(font) if letters.style & raw.STRUCK else [])]

    def outline(self, entity):
        """The lines and curves that something is made of, without how they look."""
        kind, body, pen = entity.kind, entity.body, Pen()
        if kind == raw.SHAPE:
            return [part for item in entity.items if isinstance(item, raw.Entity) for part in self.outline(item)]
        if kind not in STROKED:
            return []
        if kind == raw.LINE:
            values = raw.numbers("4f", body)
            return [Line([values[:2], values[2:]], pen)]
        if kind == raw.LINE_3D:
            values = raw.numbers("6f", body)
            return [Line([values[:3], values[3:]], pen)]
        if kind in (raw.PATH, raw.PATH_3D):
            path = raw.path(body, 2 if kind == raw.PATH else 3)
            if path.type > raw.BEZIER:
                self.new.note("curve-lost: There's a kind of curve that oldcad doesn't know")
            return strokes.curve(path, pen)
        if kind in (raw.CIRCLE, raw.ARC):
            x, y, radius = raw.numbers("3f", body)
            start, turn = raw.numbers("2f", body, 12) if kind == raw.ARC else (0, math.tau)
            return [Arc((x, y), abs(radius), start, start + turn, pen)] if radius and turn else []
        x, y, radius, share, angle = raw.numbers("5f", body)
        radii = abs(radius), abs(radius * share)
        if not all(radii):
            return []
        start, end = 0, math.tau
        if kind == raw.ELLIPTIC:
            start, turn = raw.numbers("2f", body, 20)
            start, end = _along(radii, start - angle, turn)
        return [Ellipse((x, y), radii, angle, start, end, pen)]

    def dress(self, entity, outline, colour):
        """The shapes for some lines and curves with the look of an object, and what to draw if that's not the same."""
        if not outline:
            return [], None
        fill = self.fills.get(entity.fill)
        if entity.fill and not fill:
            self.new.note("fill-lost: A fill isn't in the file")
        width = abs(entity.width)
        whole = entity.kind == raw.SHAPE or len(outline) == 1 and strokes.is_closed(outline[0])
        deep = entity.kind in (raw.LINE_3D, raw.PATH_3D)
        filled = bool(fill) and fill.type == raw.DOTS and all(byte == 0xFF for byte in fill.data[:8])
        hollow = not fill or fill.type == raw.DOTS and not any(fill.data[:8])
        style = self.styles.get(entity.style)
        dashes = strokes.in_turn(style) if style else ()
        if entity.style and not style:
            self.new.note("dash-changed: A line style isn't in the file")
        on_paper = bool(dashes and style.flags & raw.ON_PAPER)
        dashes = tuple(dash * INCH for dash in dashes) if on_paper else dashes
        pen = Pen(self.weight(entity), colour=colour, dashes=dashes, on_paper=on_paper)
        if width and on_paper:
            # A pen has its width and its dashes on the same scale.
            pen = replace(pen, dashes=(), on_paper=False)
            self.new.note("dash-lost: A wide line lost its dashes")
        if width:
            pen = replace(pen, width=width, filled=filled)
            if not filled and not hollow:
                self.new.note("width-lost: A wide line has a pattern that isn't shown")
        if width or not whole or hollow or deep:
            shapes, heads = [replace(shape, pen=pen) for shape in outline], self.heads(entity, outline, pen)
            drawn = self.stroke(outline, pen, style)
            return [*shapes, *heads], drawn and [*drawn, *heads]
        return self.area(entity, outline, fill, filled, pen, style)

    def stroke(self, outline, pen, style):
        """The dashes and edges that the shapes alone don't have, or None if they have it all."""
        drawn, same = [], True
        for shape in outline:
            parts = [replace(shape, pen=pen)]
            if pen.dashes and not pen.on_paper:
                lines = strokes.dashed(strokes.flat([shape])[0], style)
                if lines is not None:
                    parts, same = [Lines(lines, replace(pen, dashes=()))], False
            elif pen.width and strokes.is_closed(shape) and (edges := strokes.band(shape, pen.width)):
                thin = Pen(colour=pen.colour)
                parts = [replace(edge, pen=thin) for edge in edges]
                parts = [Area(parts, Fill(pen.colour))] if pen.filled else parts
                same = False
            drawn += parts
        return None if same else drawn

    def heads(self, entity, outline, pen):
        """The arrowheads of a line or a curve."""
        ends = [bool(entity.flags & flag) for flag in (raw.AT_START, raw.AT_END)]
        if not any(ends) or entity.kind not in ARROWED or strokes.is_closed(outline[0]):
            return []
        kind, length, height = self.arrow(entity)
        thin, tips = labels.plain(pen), _ends(outline[0], ends, length)
        return [part for tip, way in tips for part in labels.head(kind, tip, way, length, height, thin)]

    def area(self, entity, outline, fill, filled, pen, style):
        """Something that goes all the way round, and what's in it."""
        edges = edges_of(strokes.loops(outline))
        around = pen if fill.outlined else None
        dashes = around and self.stroke(outline, pen, style)
        border = dashes or ([replace(shape, pen=pen) for shape in outline] if around else [])
        thin = Pen(colour=pen.colour)
        if filled:
            area = Area(edges, Fill(pen.colour), around)
            return [area], [Area(edges, Fill(pen.colour)), *border] if dashes else None
        if fill.type == raw.DOTS:
            area = Area(edges, Fill(pen.colour, back=self.back(fill), dots=tuple(fill.data[:8])), around)
            return [area], [replace(area, pen=None), *border] if dashes else None
        corners = curves.boundaries(Area(edges, Fill()), (strokes.size_of(outline) or 1) / strokes.FINE)
        corners = [[point[:2] for point in points] for points in corners]
        shapes = [replace(shape, pen=pen) for shape in outline] if around else []
        if fill.type == raw.HATCH:
            rules, lines = [], []
            for place in range(min(4, len(fill.data) // 18)):
                number, spacing, angle, x, y = raw.numbers("H4f", fill.data, place * 18)
                if not spacing:
                    continue
                inner = self.hatch_pen(number, thin)
                turn = strokes.corner_of(angle, (0, 0, 0, 0))[0]
                rules.append(Rule(math.radians(turn), abs(spacing), inner))
                found = strokes.hatch(corners, angle, abs(spacing), (x, y))
                if found is None:
                    self.new.note("fill-lost: A hatch has too many lines to draw")
                elif found:
                    lines.append(Lines(found, inner))
            hatches = [ruling.hatched(edges, *rules)] if rules else []
            return [*hatches, *shapes], [*lines, *border]
        if fill.type == raw.SYMBOLS:
            pattern = self.pattern(fill, corners, pen.colour)
            return [*pattern, *shapes], [*pattern, *border] if dashes else None
        if fill.type == raw.PICTURE:
            name = raw.string(fill.data[2:])
            texture = Texture(linked(self.document.beside, name) or b"", name)
            if texture.data:
                area = Area(edges, Fill(WHITE, texture=texture), around)
                return [area], [replace(area, pen=None), *border] if dashes else None
            self.new.note("picture-lost: A picture that fills an area isn't shown, as its file isn't here")
        else:
            self.new.note("fill-lost: There's a kind of fill that oldcad doesn't know")
        return shapes, border if border != shapes else None

    def hatch_pen(self, number, pen):
        style = self.styles.get(number)
        dashes = strokes.in_turn(style) if style else ()
        on_paper = bool(dashes and style.flags & raw.ON_PAPER)
        return replace(pen, dashes=tuple(dash * INCH for dash in dashes) if on_paper else dashes, on_paper=on_paper)

    def pattern(self, fill, corners, colour):
        """The parts of the copies of a symbol that are in an area. The first is half a step from its corner."""
        *steps, across, up, angle = raw.numbers("5f", fill.data)
        name = raw.string(fill.data[20:])
        symbol, box = self.definitions.get(name), raw.corners([point for points in corners for point in points])
        if not symbol or not all(steps) or not box:
            self.new.note("symbol-lost: A symbol that fills an area isn't in the file")
            return []
        steps = [abs(step) for step in steps]
        parts = self.expanded(symbol, Place.at((0, 0), (across, up), angle), colour)
        lines = [(points, part.pen) for part in parts if isinstance(part, curves.STROKES)
                 for points in curves.strokes(part, (strokes.size_of([part]) or 1) / 100)]  # fmt: skip
        reach = raw.corners([point for points, _ in lines for point in points])
        if len(parts) > len([part for part in parts if isinstance(part, curves.STROKES)]):
            self.new.note("fill-lost: Only the lines of a symbol that fills an area are shown")
        if not reach:
            return []
        counts = [(box[axis + 2] - reach[axis] - box[axis]) / steps[axis] + 0.5 for axis in (0, 1)]
        counts = [max(0, math.ceil(count)) for count in counts]
        if math.prod(counts) * len(lines) > MOST_COPIES:
            self.new.note("fill-lost: A fill has too many copies of a symbol to draw")
            return []
        edges = [pair for points in corners for pair in zip(points, [*points[1:], points[0]], strict=True)]
        found = {}
        for x, y in itertools.product(*map(range, counts)):
            x, y = box[0] + (x + 0.5) * steps[0], box[1] + (y + 0.5) * steps[1]
            for points, pen in lines:
                moved = [(a + x, b + y) for a, b, *_ in points]
                found.setdefault(id(pen), ([], pen))[0].extend(strokes.inside(moved, edges))
        return [Lines(points, pen) for points, pen in found.values() if points]

    def copy(self, item, entity, colour):
        name, place = raw.name_of(entity), place_of(entity)
        item.name = name
        item.shapes = [Reference(name, place, self.symbols.get(name), colour)]
        symbol = self.definitions.get(name)
        if not symbol:
            self.new.note(f"symbol-lost: The symbol {name} isn't in the file")
        after = self.lasts.get(name, BY_SYMBOL)
        self.last = colour if after.by else after
        if symbol and not _is_moved(place) and self.stays(name) and not (colour.by or place.x[2] or place.y[2]):
            # Its widths, hatches and dashes don't turn or grow with it, so it's drawn from scratch.
            before = self.last
            item.drawn, item.worked_out = self.expanded(symbol, place, colour), True
            self.last = before
        for part in entity.items:
            if isinstance(part, raw.Entity) and part.kind == raw.ATTRIBUTE:
                tag, _, value, letters = raw.attribute(part)
                item.attributes[tag] = drawing.Attribute(value)
                own = Colour(part.colour, self.palette[part.colour]) if part.colour != tables.SAME else colour
                child = drawing.Object(next(self.numbers), "value", part.layer, name=tag, place=place, source=part)
                self.text(child, letters, own)
                item.children.append(child)

    def stays(self, name, deep=0):
        """Whether anything in a symbol has a width, dashes or a hatch, which stay as they are when it grows or turns."""
        if name not in self.special:
            self.special[name] = False
            for part in _inside(self.definitions[name]):
                fill, style = self.fills.get(part.fill), self.styles.get(part.style)
                found = bool(
                    part.width or part.fill and fill and fill.type != raw.DOTS or part.style and style and style.parts
                )
                inner = raw.name_of(part) if part.kind == raw.COPY else None
                if found or inner in self.definitions and deep < raw.DEEPEST and self.stays(inner, deep + 1):
                    self.special[name] = True
        return self.special[name]

    def expanded(self, entity, place, colour, deep=0):
        """What's drawn for a copy of a symbol, all of it where it goes."""
        self.last, found = colour, []
        size = math.sqrt(math.prod(place.scale)) or 1
        for part in _inside(entity, groups=False):
            if part.kind == raw.COPY:
                inner, name, own = place_of(part).inside(place), raw.name_of(part), self.colour(part)
                if name in self.definitions and deep < raw.DEEPEST:
                    found += self.expanded(self.definitions[name], inner, own, deep + 1)
                continue
            self.drawn += 1
            if self.drawn > MOST_DRAWN:
                raise FormatError("The drawing has too many copies of its symbols")
            if part.kind in STROKED or part.kind == raw.SHAPE:
                own = self.colour(part)
                outline = self.outline(part)
                error = (strokes.size_of(outline) or 1) / strokes.FINE * size
                moved = [curves.moved(shape, place, error) for shape in outline]
                shapes, drawn = self.dress(part, moved, own)
            elif part.kind == raw.ATTRIBUTE:
                self.colour(part)
                continue
            else:
                before = self.new.notes[:]
                item = self.object(part)
                self.new.notes = before
                shapes, drawn = [curves.moved(shape, place, 1e-3) for shape in item.picture], None
            layer = None if part.layer == entity.layer else part.layer
            found += [replace(shape, layer=layer) for shape in (shapes if drawn is None else drawn)]
        return found


def _inside(entity, groups=True):
    """Every object in another one, and what's in the groups of those."""
    left = [item for item in reversed(entity.items) if isinstance(item, raw.Entity)]
    while left:
        item = left.pop()
        if item.kind == raw.GROUP:
            left += [part for part in reversed(item.items) if isinstance(part, raw.Entity)]
            if not groups:
                continue
        yield item


def _along(radii, start, turn):
    """The start and end of a part of an ellipse, from directions to angles on the circle that it's a squashed one of."""
    if abs(turn) >= math.tau * (1 - 1e-6):
        return 0, math.copysign(math.tau, turn)
    ends = [math.atan2(math.sin(way) * radii[0], math.cos(way) * radii[1]) for way in (start, start + turn)]
    around = (ends[1] - ends[0]) % math.tau
    return ends[0], ends[0] + (around if turn > 0 else around - math.tau)


def _ends(shape, wanted, length):
    """The tip of each arrowhead, and which way it is from there to the rest of the line."""
    points = strokes.flat([shape])[0]
    for end, line in zip(wanted, (points, points[::-1]), strict=True):
        if not end:
            continue
        # On a curve the head reaches to where it is that far away.
        past = next((point for point in line if math.dist(point, line[0]) >= length), line[-1])
        past = past if not isinstance(shape, Line) else next((p for p in line if p != line[0]), line[-1])
        if past != line[0]:
            yield line[0][:2], math.atan2(past[1] - line[0][1], past[0] - line[0][0])


def edges_of(loops):
    """The boundaries for an area, from lists of the shapes that make each of them."""
    found = []
    for loop in loops:
        if len(loop) > 1:
            found.append(Outline(loop, Pen(), True))
        elif isinstance(loop[0], Line):
            found.append(loop[0].points)
        elif strokes.is_closed(loop[0]):
            found.append(loop[0])
        else:
            found.append(Outline(loop, Pen(), True))
    return found


def _struck(text: Text):
    """The line through each row of a text."""
    cos, sin = math.cos(text.angle), math.sin(text.angle)
    start = {"left": 0, "centre": -text.length / 2, "right": -text.length}[text.align]
    lines = []
    for number, row in enumerate(text.text.split("\n")):
        up = text.height * (0.36 - number * text.line_spacing)
        share = tables.length_of(row) / (max(map(tables.length_of, text.text.split("\n"))) or 1)
        begin = start if text.align == "left" else start * share
        ends = begin, begin + (text.length or len(row) * text.width) * share
        lines.append([(text.position[0] + x * cos - up * sin, text.position[1] + x * sin + up * cos) for x in ends])
    return [Lines(lines, replace(text.pen, weight=1))]
