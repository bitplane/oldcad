"""Turns what's in a SunsetCAD file into a general drawing."""

import math
from dataclasses import dataclass, replace
from itertools import pairwise

from oldcad.formats.sunsetcad import document as raw
from oldcad.formats.sunsetcad import tables
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Area, Colour, Fill, Line, Lines, Pen, Text
from oldcad.shared.typefaces import GREEK

PROGRAM = "SunsetCAD"
KINDS = {raw.LINE: "line", raw.CIRCLE: "circle", raw.ARC: "arc", raw.TEXT: "text", raw.POINT: "point"}
FURTHEST = 1e9  # that a number can sensibly be from 0
VIEW = 1
ALIGNS = {raw.LEFT: "left", raw.CENTRE: "centre", raw.RIGHT: "right", raw.MIDDLE: "centre"}


@dataclass(frozen=True)
class Source:
    """The records that an object is made of, and the string of a text."""

    records: tuple
    string: bytes | None = None


def convert(document):
    return _Converter(document).run()


def unit_of(page):
    return "in" if page.unit == raw.INCHES else "mm"


def paper_of(page):
    """The name of the paper, and its width and height in the drawing's unit."""
    if page.paper >= len(tables.PAPERS):
        return None
    name, wide, high, unit = tables.PAPERS[page.paper]
    size = drawing.UNITS[unit] / drawing.UNITS[unit_of(page)]
    wide, high = wide * size, high * size
    return name, ((high, wide) if page.turned == raw.PORTRAIT else (wide, high))


def is_sound(page):
    """Whether the scale and the origin could be right."""
    return 1 / FURTHEST < page.scale < FURTHEST and all(abs(value) < FURTHEST for value in page.origin)


class _Converter:
    def __init__(self, document):
        self.document = document
        self.header, self.page = document.header, document.page
        self.scale, self.origin = 1, (0, 0)

    def run(self):
        document, page = self.document, self.page
        self.new = drawing.Drawing(
            PROGRAM, [], paper=tables.WHITE, palette=tables.PALETTE, source=document, problem=document.problem
        )
        if document.complete > 4:
            self.new.unit = unit_of(page)
            if is_sound(page):
                self.scale, self.origin = page.scale, page.origin
            else:
                self.new.note(
                    "scale-changed: The drawing's scale can't be right, so it's at the size that it is on paper"
                )
            if paper := paper_of(page):
                self.new.sheets = [drawing.Sheet(*paper, self.new.unit)]
            self.new.views[VIEW] = drawing.View(scale=self.scale, corner=self.origin)
        self.objects()
        self.layers()
        return self.new

    def layers(self):
        """The ones that are used, or that somebody has changed."""
        used = {item.layer for item in self.new.objects} | {self.header.current}
        for number in range(raw.LAYERS):
            header = self.header
            look = header.shown[number], header.protected[number], header.colours[number], header.styles[number]
            name = header.names[number]
            if number in used or look != (1, 0, 0, 0) or name != raw.usual_name(number):
                colour = Colour(look[2], tables.PALETTE[look[2]])
                text = name.partition(b"\0")[0].decode("cp1252", "replace").rstrip()
                self.new.layers[number] = drawing.Layer(number, colour, text, bool(look[0]), bool(look[0]))

    def objects(self):
        groups = {}
        for block in self.document.blocks:
            for record, following in pairwise([*block.items, None]):
                if record.kind == raw.WORDS:
                    continue  # which is shown by the text before it, and not at all if that has gone
                if record.kind not in KINDS or record.layer >= raw.LAYERS:
                    self.new.note("object-lost: Something that oldcad doesn't know was left out")
                elif record.kind == raw.TEXT:
                    words = following if following and following.kind == raw.WORDS else None
                    self.text(record, words)
                elif record.group and record.kind == raw.LINE:
                    item = groups.get((record.group, record.layer))
                    if item is None:
                        item = groups[record.group, record.layer] = self.add("line", record.layer, None)
                        item.source = []
                    item.source.append(record)
                else:
                    shapes = [shape] if (shape := self.shape(record)) else []
                    self.add(KINDS[record.kind], record.layer, Source((record,))).shapes = shapes
        for item in groups.values():
            self.joined(item)

    def add(self, kind, layer, source):
        item = drawing.Object(len(self.new.objects) + 1, kind, layer, VIEW if self.new.views else None, source=source)
        self.new.objects.append(item)
        return item

    def at(self, x, y):
        """Where a place on the paper is in the drawing."""
        return (x - self.origin[0]) * self.scale, (y - self.origin[1]) * self.scale

    def pen(self, layer):
        return Pen(dots=tables.DASHES[self.header.styles[layer]])

    def sound(self, *numbers):
        if all(abs(number) <= FURTHEST for number in numbers):
            return True
        self.new.note("object-lost: Something has a number that can't be right, so it isn't shown")
        return False

    def joined(self, item):
        """Lines in a group, which are one line if each starts where another ended. That's how it has boxes and curves."""
        records, item.source = item.source, Source(tuple(item.source))
        ends = [record.numbers[:4] for record in records]
        if not self.sound(*(number for numbers in ends for number in numbers)):
            return
        lines, pen = [(self.at(*numbers[:2]), self.at(*numbers[2:])) for numbers in ends], self.pen(item.layer)
        if any(one[2:] != other[:2] for one, other in pairwise(ends)):
            item.word = "lines"
            item.shapes = [Lines([list(line) for line in lines], pen)]
            return
        points = [lines[0][0], *(line[1] for line in lines)]
        closed = len(points) > 3 and ends[0][:2] == ends[-1][2:]
        item.word = "polyline" if len(lines) > 1 else "line"
        item.shapes = [Line(points[:-1] if closed else points, pen, closed)]
        if pen.dots and len(lines) > 1:
            # The dashes start again at each corner.
            item.drawn, item.worked_out = [Lines([list(line) for line in lines], pen)], True

    def shape(self, record):
        numbers = record.numbers
        used = {raw.LINE: numbers[:4], raw.ARC: numbers[:8]}.get(record.kind, numbers[:4])
        if not self.sound(*used):
            return None
        pen = self.pen(record.layer)
        if record.kind == raw.LINE:
            return Line([self.at(*numbers[:2]), self.at(*numbers[2:4])], pen)
        left, bottom, right, top = numbers[:4]
        middle = (left + right) / 2, (bottom + top) / 2
        centre, radius = self.at(*middle), abs(right - left) / 2 * self.scale
        if not radius:
            return None
        if record.kind == raw.ARC:
            start, end = (math.atan2(y - middle[1], x - middle[0]) % math.tau for x, y in (numbers[4:6], numbers[6:8]))
            # The same place twice is a whole circle.
            return Arc(centre, radius, start, end if end > start else end + math.tau, pen)
        whole = Arc(centre, radius, 0, math.tau, pen)
        return whole if record.kind == raw.CIRCLE else Area([replace(whole, pen=Pen())], Fill())

    def text(self, record, words):
        x, y, width, height, angle, number, font, _ = record.numbers
        found = Source((record, words) if words else (record,))
        item = self.add("text", record.layer, found)
        if not self.sound(x, y, width, height, angle, number, font):
            return
        string = self.document.string(int(number))
        if string is None:
            self.new.note("text-changed: A text's letters aren't in the file")
            return
        item.source = replace(found, string=string)
        lines = string.decode("cp1252", "replace").replace("\r\n", "\n").split("\n")
        if not any(map(str.strip, lines)) or height <= 0 or width <= 0:
            return
        style, fonts = words.style if words else 0, self.document.fonts
        name, family = fonts.face(int(font)), fonts.families[int(font)] if 0 <= font < raw.FONTS else 0
        face, bold = tables.letters_of(name, family), bool(style & raw.BOLD)
        # The first line stands on its place, and the others are under it. In the middle, all of them are around it.
        up = 1 - face.rise + (len(lines) / 2 - 1 if record.align == raw.MIDDLE else 0)
        place = along((x, y), angle, 0, up * height)
        wide = [tables.length_of(line, width, name, family, bold) * self.scale for line in lines]
        size = height * self.scale
        shape = Text(
            self.at(*place),
            "\n".join(lines),
            name,
            face.capital * size,
            tables.length_of("0", width, name, family, bold) * self.scale,
            angle,
            tables.SLANT if style & raw.ITALIC else 0,
            ALIGNS.get(record.align, "left"),
            line_spacing=1 / face.capital,
            proportional=not face.fixed,
            underlined=bool(style & raw.UNDERLINED),
            bold=bold,
            length=max(wide),
        )
        texts = [shape]
        if style & raw.REVERSED:
            # Each line is upside down, over where it was, and its first letter's width further back.
            texts = []
            for row, (line, length) in enumerate(zip(lines, wide, strict=True)):
                back = tables.length_of(line[:1], width, name, family, bold) * self.scale
                place = along(shape.position, angle, -back, (2 * face.rise - row) * size)
                texts.append(replace(shape, text=line, position=place, angle=angle + math.pi, length=length))
        item.shapes = list(texts)
        if style & raw.STRUCK:
            for text in texts:
                item.shapes += self.struck(text, size, [wide[lines.index(line)] for line in text.text.split("\n")])
        if name.lower() == "symbol":
            greek = [replace(text, text="".join(GREEK.get(one, one) for one in text.text)) for text in texts]
            item.drawn, item.worked_out = [*greek, *item.shapes[len(texts) :]], True

    def struck(self, text, size, lengths):
        """The lines through a text, whose own lines are this long."""
        start = {"left": 0, "centre": -0.5, "right": -1}[text.align]
        for down, length in enumerate(lengths):
            over = tables.STRUCK * text.height - down * size
            yield Line([along(text.position, text.angle, (start + end) * length, over) for end in (0, 1)], Pen())


def along(point, angle, across, up=0):
    """A place that's so far along a line at an angle, and over it."""
    cos, sin = math.cos(angle), math.sin(angle)
    return point[0] + across * cos - up * sin, point[1] + across * sin + up * cos
