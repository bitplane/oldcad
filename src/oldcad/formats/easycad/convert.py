"""Turns an EasyCAD file into a general drawing.

It's nearly the same as for FastCAD, so each object is first put the way that one has it.
"""

import struct
from dataclasses import dataclass, replace
from types import SimpleNamespace

from oldcad.formats.easycad import document as raw
from oldcad.formats.easycad import labels, tables
from oldcad.formats.fastcad import document as other
from oldcad.formats.fastcad import strokes
from oldcad.formats.fastcad.convert import Converter, edges_of
from oldcad.model import drawing
from oldcad.model.shapes import Area, Colour, Fill, Line, Pen
from oldcad.shared import geometry

UNKNOWN = 255  # a kind that nobody has
AS_FASTCAD = {raw.LENGTH: other.LENGTH, raw.ANGLE: other.ANGLE, raw.RADIUS: other.RADIUS}
SHOWN = raw.POINT, raw.LINE, raw.PATH, raw.CIRCLE, raw.ARC, raw.ELLIPSE, raw.ELLIPTIC
SCREENFUL = 1  # inches that a pattern which stays the same on the screen is long, if the screen has 10


def convert(document, tolerant=False):
    return _Converter(document, tolerant).run()


@dataclass
class _Like(other.Entity):
    """An object as it would be in a FastCAD file."""

    colour: int = 0
    layer: int = 0
    style: int = 0
    fill: int = 0
    width: float = 0
    flags: int = 0
    was: raw.Entity | None = None


def _like(entity, look=None):
    """The parts of a shape look the same as it does."""
    kind, body, width, items = entity.kind, entity.body, 0, []
    if kind in AS_FASTCAD:
        kind = AS_FASTCAD[kind]
    elif kind == raw.SYMBOL:
        items = [_like(item) for item in entity.items]
        kind = raw.SYMBOL if entity.is_definition else other.COPY
        name = raw.string(body[raw.PLACE + 1 :]).encode("cp1252", "replace")[: raw.NAME].ljust(raw.NAME, b"\0")
        whole = len(body) > raw.PLACE
        body = bytes(28) + name if entity.is_definition else bytes(24) + name + bytes(4) + body[: raw.PLACE] * whole
    elif kind == raw.SHAPE:
        kinds = [raw.KINDS_OF_PART.get(part.head[0], UNKNOWN) for part in entity.items]
        items = [_like(replace(part, kind=as_kind), entity) for as_kind, part in zip(kinds, entity.items, strict=True)]
    elif kind == raw.WIDE and len(body) >= 8:
        width, count, flags = struct.unpack_from("<fHB", body)
        kind, end = raw.PATH, count - (not flags & other.CLOSED)
        body = struct.pack("<BBffHBB", other.STRAIGHT, 8, 0, end, count, flags, 0)[:14] + body[8:]
        width = width if abs(width) < other.FURTHEST else 0
    elif kind not in (*SHOWN, raw.TEXT, raw.WIDE):
        kind = UNKNOWN
    look = look or entity
    colour = min(look.colour, len(tables.PALETTE) - 1)
    looks = colour, look.layer, look.style, look.style, width, look.flags, entity
    return _Like(kind, entity.head, body, items, b"", entity.place, *looks)


def _styles(document):
    """The line styles and the fills, which are the same thing here."""
    lines, fills = [], []
    for style in document.styles:
        parts, on_paper = tables.dashes(style.line), bool(style.flags & raw.ON_PAPER)
        flags = other.DRAWN_FIRST | (other.ON_PAPER if on_paper else 0)
        length = SCREENFUL if on_paper else abs(style.length)
        lines.append(other.Style(style.number, length, flags, style.name, parts if length else ()))
        filled = bool(style.flags & raw.FILLED)
        outlined = bool(style.flags & raw.OUTLINED) or not filled
        dots = tables.dots(style.fill) if filled else bytes(8)
        fills.append(other.Fill(style.number, other.DOTS, outlined, style.name, dots))
    return lines, fills


class _Converter(Converter):
    program = "EasyCAD"
    palette = tables.PALETTE

    def __init__(self, document, tolerant):
        self.original = document
        styles, fills = _styles(document)
        settings = other.Settings(min(document.settings.paper, len(tables.PALETTE) - 1), document.settings.inches)
        as_other = SimpleNamespace(
            styles=styles,
            fills=fills,
            layers=document.layers,
            fonts=document.fonts,
            settings=settings,
            entities=[_like(entity) for entity in document.entities],
            problem=document.problem,
            views=document.views,
        )
        super().__init__(as_other, tolerant)
        self.looks = {style.number: style for style in document.styles}
        self.measures = {style.number: style for style in document.dimension_styles}
        self.paper = Colour(settings.paper, self.palette[settings.paper])

    def run(self):
        new = super().run()
        new.source = self.original
        for item in new.everything():
            item.source = item.source.was
        self.groups()
        return new

    def groups(self):
        """The groups. The ones that are in others come after them."""
        parents, members = self.original.groups, {}
        for item in self.new.objects:
            group, seen = item.source.group, set()
            while group and group not in seen and len(seen) < other.DEEPEST:
                members.setdefault(group, []).append(item.id)
                seen.add(group)
                group = parents.get(group, 0)
        self.new.groups = [drawing.Group("", members[number]) for number in sorted(members)]

    def fill_in(self, item, entity, in_symbol):
        if entity.kind == raw.TEXT:
            letters, elsewhere = raw.letters(entity.body)
            if elsewhere:
                item.attributes["file"] = drawing.Attribute(letters.text)
                self.new.note("text-lost: A text is in another file, and isn't shown")
                return
            self.text(item, letters, self.colour(entity))
            return
        if any(part.kind not in SHOWN for part in entity.items) and entity.kind == raw.SHAPE:
            self.new.note("text-lost: A text that's part of a shape isn't shown")
        super().fill_in(item, entity, in_symbol)

    def dimension(self, entity, pen):
        (number,) = raw.numbers("H", entity.body)
        style = self.measures.get(number)
        if not style:
            self.new.note("dimension-changed: A dimension style isn't in the file")
            style = raw.DimensionStyle(number, 0, 3, 0, "", "", 0.25, 0.18, 0.0625, 0.18, 0.075, 0, False)
        if labels.is_moved(entity.was):
            self.new.note("text-changed: The text of a dimension may be in another place")
        return labels.dimension(entity.was, style, self.fonts, pen)

    def weight(self, entity):
        style = self.looks.get(entity.style)
        return max(1, style.weight) if style else 1

    def arrow(self, entity):
        style = self.looks.get(entity.style)
        return (style.arrow, style.arrow_length, style.arrow_height) if style else super().arrow(entity)

    def back(self, fill):
        """Dots that aren't see-through have the paper behind them."""
        return None if self.looks[fill.number].flags & raw.SEE_THROUGH else self.paper

    def dress(self, entity, outline, colour):
        style = self.looks.get(entity.fill)
        dots = tables.dots(style.fill) if style and style.flags & raw.FILLED else tables.FILLS[0]
        if outline and entity.width and style and tables.dashes(style.line):
            # The dashes are along both its edges, and only show if there's nothing between those.
            if style.flags & raw.FILLED:
                entity = replace(entity, style=0)
            else:
                (shape, *_), _ = super().dress(replace(entity, width=0, fill=0), outline, colour)
                edges = [edge for band in _bands(outline, abs(entity.width)) for edge in band]
                return [Line(edge, shape.pen, True) for edge in edges], None
        if not outline or dots == tables.FILLS[0]:
            return super().dress(entity, outline, colour)
        back = self.back(self.fills[style.number])
        if entity.width:
            # A wide line only has one colour, so one with a pattern becomes an area.
            pen = Pen(self.weight(entity), colour=colour) if style.flags & raw.OUTLINED or not any(dots) else None
            fill = Fill(colour, back=back, dots=tuple(dots))
            return [Area(edges, fill, pen) for edges in _bands(outline, abs(entity.width))], None
        shapes, drawn = super().dress(entity, outline, colour)
        closed = entity.kind == raw.SHAPE or strokes.is_closed(outline[0])
        if closed and back and not any(dots):
            # There are no dots, so it's only what hides things.
            hidden = Area(edges_of(strokes.loops(outline)), Fill(back))
            return [hidden, *shapes], drawn and [hidden, *drawn]
        return shapes, drawn


def _bands(outline, width):
    """The edges of each wide line, which is one around it or two if it's closed."""
    for shape in outline:
        if strokes.is_closed(shape) and (edges := strokes.band(shape, width)):
            yield [edge.points if isinstance(edge, Line) else edge for edge in edges]
        else:
            for points in strokes.flat([shape]):
                if edge := geometry.widen(points, width):
                    yield [edge[:-1]]
