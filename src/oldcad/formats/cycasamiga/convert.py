"""Turns what's in a drawing from CYCAS for the Amiga into the general model, as the one for CYCAS 2 does."""

from dataclasses import replace

from oldcad.formats.cycas import labels
from oldcad.formats.cycas.convert import CROSSED, DOTTED, RULED
from oldcad.formats.cycas.convert import Converter as Cycas2
from oldcad.formats.cycas.document import GUIDE, Chunk
from oldcad.formats.cycasamiga.document import GUIDE_PEN, PENS
from oldcad.model.shapes import Line

POINT = 25.4 / 72  # millimetres
PAPER, GUIDES = (136, 152, 168), (153, 17, 153)
# The program always has the same pens, whose widths are in points in its EPS files. The colours are the screen's.
LOOKS = (
    ("Pen 1", 0.35 * POINT, (0, 0, 0)),
    ("Pen 2", 0.7 * POINT, (255, 221, 51)),
    ("Pen 3", 1 * POINT, (136, 17, 17)),
    ("Pen 4", 1.5 * POINT, (17, 17, 170)),
)
LINES = (), (5, 4), (8, 4), (8, 4, 0.1, 4)  # points
DOTTED_LINE = 100  # the type of line that a pattern of points has
FONTS = ("Simpel", "Freihand", "Rund", "SimpelProp", "RundProp", "Outline")


def convert(document):
    """The drawing in a file."""
    return Converter(_As2(document)).run()


class _As2:
    """A document that looks like one from CYCAS 2."""

    def __init__(self, document):
        self.document, self.problem = document, document.problem
        self.settings = {
            "LAYR": [layer.values for layer in document.layers],
            "PMSC": [{"scale": document.scale}],
            "PVIW": [document.views],
            "PCOL": [{name: _parts(colour) for name, colour in (("background", PAPER), ("guide", GUIDES))}],
            "PROD": [{"area": "m2", "volume": "m3"}],
            "PPEN": [
                {"number": number, "name": name, "width": width, "colour": _parts(colour)}
                for number, (name, width, colour) in enumerate(LOOKS)
            ],
            "PLIN": [
                {"number": number, "count": len(dashes) // 2, "dashes": _pairs(dashes)}
                for number, dashes in enumerate(LINES)
            ],
        }
        self.elements = [Chunk(element.tag, as_2(element), element.data) for element in document.elements]

    def of(self, tag):
        return self.settings.get(tag, [])


class Label(labels.Label):
    tick = labels.TICK * 0.625
    altered = ""

    def said(self, length, altered=0):
        # It has no feet and inches, and writes nothing where a file asks for them.
        return super().said(length, altered) if self.values["style"] <= labels.FEET else ("", "")


class Converter(Cycas2):
    label = Label

    def run(self):
        new = super().run()
        document = self.document.document
        for item, element in zip(new.objects, document.elements, strict=True):
            item.source = element
        new.source = document
        return new

    def room(self, item, values, pen):
        super().room(item, values, pen)
        # The program always has its outline in the colour of guide lines.
        guide = self.pen(GUIDE)
        item.shapes = [replace(shape, pen=guide) if isinstance(shape, Line) else shape for shape in item.shapes]


def as_2(element):
    """What's in a record, with the numbers that CYCAS 2 has for the pens and the names of its fonts."""
    values = dict(element.values)
    for name in ("pen", "second_pen", "figure_pen"):
        if name in values:
            values[name] = pen_number(values[name])
    if "font" in values:
        values["font"] = FONTS[values["font"] if values["font"] < len(FONTS) else 3]
    if element.tag == "DIM3":
        values["kind"] = labels.CHAIN
        if values["mark"] > labels.ARROW:
            values["mark"] = None
    if element.tag == "PATT":
        values["kind"] = CROSSED if values["second_spacing"] else RULED
        if values["line"] == DOTTED_LINE:
            values["kind"], values["line"] = DOTTED, 0
    return values


def pen_number(pen):
    """The number of a pen, counted from 0, or the one for guide lines."""
    if pen == GUIDE_PEN:
        return GUIDE
    return PENS.index(pen) if pen in PENS else 0


def _parts(colour):
    return tuple(part / 255 for part in colour)


def _pairs(dashes):
    return [(dashes[at] * POINT, dashes[at + 1] * POINT) for at in range(0, len(dashes), 2)]
