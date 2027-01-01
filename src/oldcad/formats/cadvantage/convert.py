"""Turns what's in a CAD Vantage file into a general drawing."""

import math
from dataclasses import replace

from oldcad.formats.cadvantage import document as raw
from oldcad.formats.cadvantage import tables
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Colour, Line, Lines, Pen, Text
from oldcad.shared import typefaces

PROGRAM = "CAD Vantage"
KINDS = {raw.LINE: "line", raw.ARC: "arc", raw.CIRCLE: "circle", raw.POINT: "point", raw.TEXT: "text"}
LAYER = 1
FURTHEST = 1e15  # that a number can sensibly be from 0
ALIGNS = {raw.LEFT: "left", raw.RIGHT: "right", raw.CENTRE: "centre"}
USUAL_SCALE = 100


def convert(document):
    return _Converter(document).run()


def scale_of(header):
    """How many drawing units there are to an inch of paper, or None if that can't be right."""
    return header.scale if 1 / FURTHEST < header.scale < FURTHEST else None


def along(point, angle, across, up=0):
    """A place that's so far along a line at an angle, and over it."""
    cos, sin = math.cos(angle), math.sin(angle)
    return point[0] + across * cos - up * sin, point[1] + across * sin + up * cos


def round_up(value):
    """The nearest whole number, where a half goes up."""
    return math.floor(value + 0.5)


class _Converter:
    def __init__(self, document):
        self.document = document
        self.fonts = {font.number: font for font in reversed(document.fonts)}

    def run(self):
        document = self.document
        self.new = drawing.Drawing(PROGRAM, [], paper=tables.WHITE, source=document)
        self.new.problem = document.problem
        self.scale = scale_of(document.header)
        if self.scale is None:
            self.new.note("scale-info: The plot scale can't be right, so the size of the texts is a guess")
            self.scale = USUAL_SCALE
        # The program doesn't have layers, but one can say what scale everything is at. A unit counts as a millimetre.
        black = Colour(rgb=tables.BLACK)
        self.new.layers[LAYER] = drawing.Layer(LAYER, black, scale=self.scale / tables.INCH)
        self.new.objects = [self.object(number, element) for number, element in enumerate(document.elements, 1)]
        return self.new

    def object(self, number, element):
        item = drawing.Object(number, KINDS[element.kind], LAYER, source=element)
        numbers = element.x, element.y, *(value for value in element.values if isinstance(value, float))
        if not all(abs(value) <= FURTHEST for value in numbers):
            self.new.note("object-lost: Something has a number that can't be right, so it isn't shown")
        elif element.kind == raw.TEXT:
            self.text(element, item)
        elif element.kind == raw.POINT:
            item.shapes = self.point(element)
        elif element.values[0] != tables.INVISIBLE and (element.kind == raw.LINE or element.values[-1]):
            item.shapes = [self.shape(element)]
        return item

    def shape(self, element):
        place, (style, width, *numbers) = (element.x, element.y), element.values
        colour = Colour(rgb=tables.rgb(element.colour))
        # Only a solid line can be wide, and any type that there isn't is solid.
        pen = Pen(dots=tables.DASHES[style] if 0 <= style < len(tables.DASHES) else (), colour=colour)
        if not pen.dots and width:
            pen = Pen(width=abs(width), colour=colour, round=True)
        if element.kind == raw.LINE:
            return Line([place, tuple(numbers)], pen)
        if element.kind == raw.CIRCLE:
            return Arc(place, abs(numbers[0]), 0, math.tau, pen)
        start, end, radius = numbers
        turn = math.pi if radius < 0 else 0  # as it goes the other way from the centre
        start, end = (start + turn) % math.tau, (end + turn) % math.tau
        # The same angle twice is a whole circle.
        return Arc(place, abs(radius), start, end if end > start else end + math.tau, pen)

    def point(self, element):
        """The mark that shows where a point is. It's printed, and it's as big as the file says."""
        kind, size = element.values
        x, y, arm, pen = element.x, element.y, abs(size) / 2, Pen(colour=Colour(rgb=tables.rgb(element.colour)))
        if kind == raw.CROSS:
            return [Lines([[(x - arm, y - arm), (x + arm, y + arm)], [(x - arm, y + arm), (x + arm, y - arm)]], pen)]
        if kind == raw.ROUND:
            return [Arc((x, y), arm, 0, math.tau, pen)]
        if kind == raw.BOX:
            corners = [(x - arm, y - arm), (x + arm, y - arm), (x + arm, y + arm), (x - arm, y + arm)]
            return [Line(corners, pen, True)]
        # The program shows any other kind as a plus, and some files have a 0 for one.
        return [Lines([[(x - arm, y), (x + arm, y)], [(x, y - arm), (x, y + arm)]], pen)]

    def text(self, element, item):
        number, height, angle, turned, align, _ = element.values
        text = element.text.partition(b"\0")[0].decode("cp1252", "replace")
        if not text.strip() or height <= 0:
            return
        font = self.fonts.get(number)
        if font is None and number != raw.NO_FONT:
            self.new.note("text-changed: A text has a font that isn't in the file")
        name = font.face if font else tables.SYSTEM
        bold = bool(font) and font.weight >= tables.BOLD
        face = typefaces.face_of(name, font.looks[-1] if font else 0)
        size = height * self.scale
        if name.lower() in tables.IN_DOTS:
            # Windows can't turn them, and some have only one size.
            angle = 0
            if font is None or name.lower() in tables.ONE_SIZE:
                size, bold = self.dots() or size, bold or name == tables.SYSTEM
        up = {raw.TOP: -face.rise, raw.BOTTOM: 1 - face.rise}.get(align & raw.BASELINE, 0)
        if name.lower() in tables.IN_LINES and align & raw.BASELINE == raw.BASELINE:
            up = tables.LIFT * math.sin(angle) ** 2
        shape = Text(
            along((element.x, element.y), angle, 0, up * size),
            text,
            name,
            face.capital * size,
            face.letter * size,
            angle,
            typefaces.SLANT if font and font.italic else 0,
            ALIGNS.get(align & raw.CENTRE, "left"),
            proportional=not face.fixed,
            underlined=bool(font and font.underlined),
            bold=bold and font is not None,
            pen=Pen(colour=Colour(rgb=tables.rgb(element.colour))),
            length=face.width(text, bold) * size,
        )
        item.shapes = [shape]
        if font and font.struck:
            start = {"left": 0, "centre": -0.5, "right": -1}[shape.align] * shape.length
            up = typefaces.STRUCK * shape.height
            ends = [along(shape.position, angle, across, up) for across in (start, start + shape.length)]
            item.shapes.append(Line(ends, shape.pen))
        if name.lower() == "symbol":
            item.drawn, item.worked_out = (
                [replace(shape, text="".join(typefaces.GREEK.get(one, one) for one in text))],
                True,
            )
        elif name.lower() in tables.IN_LINES and (quarters := round_up((angle + turned) / (math.pi / 2)) % 4):
            item.drawn, item.worked_out = self.letters(shape, quarters, face, size), True

    def dots(self):
        """How high the letters of a font that's made of dots are, as they have one size on the screen."""
        self.new.note(
            "text-changed: A text in a font without sizes is as big as it was on the screen, for the view that was saved"
        )
        _, bottom, _, top = self.document.header.view
        high = abs(top - bottom)
        return high * tables.SYSTEM_DOTS / tables.WINDOW_DOTS if high <= FURTHEST else 0

    def letters(self, shape, quarters, face, size):
        """Each letter on its own, turned back by some quarters of a circle from the line that they're on.

        Windows 3.1 does that to its fonts that are made of lines, with the nearest quarter to the angle and the
        orientation together. A letter turns around the top left corner of its place, and one that's on its side
        takes up as much of the line as it's high.
        """
        turn = shape.angle - quarters * math.pi / 2
        at = {"left": 0, "centre": -0.5, "right": -1}[shape.align] * shape.length
        found = []
        for letter in shape.text:
            wide = face.width(letter) * size
            corner = along(shape.position, shape.angle, at, face.rise * size)
            place = along(corner, turn, 0, -face.rise * size)
            found.append(replace(shape, text=letter, position=place, angle=turn, align="left", length=wide))
            at += size if quarters % 2 else wide
        return [one for one in found if one.text.strip()]
