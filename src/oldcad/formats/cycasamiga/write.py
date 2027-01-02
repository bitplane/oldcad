"""Turns a general drawing into one for CYCAS 1.78 on the Amiga, as the writer for CYCAS 2 does.

The program has four pens and four types of line that never change, no colour fillings, and no dimensions of round
things, so those are close patterns, and lines and texts.
"""

import struct
from collections import Counter
from dataclasses import replace

from oldcad.formats.cycas import labels, solids
from oldcad.formats.cycas.convert import PAINTED, RULED
from oldcad.formats.cycas.document import END, GUIDE, Chunk
from oldcad.formats.cycas.write import LIMITS, CycasWriter
from oldcad.formats.cycasamiga.convert import FONTS, LINES, LOOKS, PAPER, POINT, convert
from oldcad.formats.cycasamiga.document import GUIDE_PEN, PENS, Document, layer, made, settings
from oldcad.model.shapes import Colour, Pen
from oldcad.shared.colours import distance
from oldcad.shared.dimensions import ALIGNED, ROTATED

NAME = 51
FILLED = 400  # the most lines across something that's filled
MATERIALS = {
    "Default": (255, 255, 255),
    "Wall": solids.PLAIN,
    "Concrete": (164, 164, 164),
    "Wood": (168, 119, 84),
    "Plastic_black": (0, 0, 0),
    "Plastic_blue": (14, 0, 255),
    "Plastic_green": (40, 140, 50),
    "Plastic_red": (255, 0, 19),
    "Plastic_yellow": (240, 210, 60),
}
TAGS = {"PAT2": "PATT"}


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    return AmigaWriter(original).run()


class AmigaWriter(CycasWriter):
    document = Document
    limits = replace(LIMITS, program="CYCAS 1.78", layers=255, layer_name=NAME)
    measures = ROTATED, ALIGNED
    fonts = FONTS
    no_letters = "°"
    materials = MATERIALS
    wall_material = "Wall"
    most_points = 3600
    point_size = 26
    pens_change = False
    rooms_have_pens = False
    few = "four"
    given_pens = tuple((colour, round(width, 4)) for _, width, colour in LOOKS)
    given_lines = tuple(tuple(round(length * POINT, 4) for length in dashes) for dashes in LINES)

    def convert(self, source):
        return convert(source)

    def regrouped(self, chunk, group):
        data = chunk.data[:8] + struct.pack(">H", group) + chunk.data[10:]
        return Chunk(chunk.tag, chunk.values | {"group": group}, data)

    def packed(self, elements):
        old = {one.values["number"]: one for one in self.source.layers} if self.source else {}
        layers = [
            old[number]
            if number in old and old[number].values["name"] == one.name
            else layer(number, one.name or f"Layer {number}")
            for number, one in self.new.layers.items()
        ]
        if self.source:
            return replace(self.source, layers=layers, elements=elements)
        # It only shows the layer that somebody draws on, until they turn others on behind it.
        used = Counter(element.values["layer"] for element in elements)
        active = used.most_common(1)[0][0] if used else 0
        return Document(layers=layers, elements=elements, tail=settings(self.scale, active))

    def pattern(self, kind, points, pen, layer, sets=(), colour=(0, 0, 0)):
        if kind != PAINTED:
            super().pattern(kind, points, pen, layer, sets)
            return
        colour = tuple(round(part * 255) for part in colour)
        if distance(colour, self.new.paper or PAPER) < 1:
            self.new.note("fill-lost: CYCAS doesn't fill areas, so the ones in the colour of the paper are left out")
            return
        self.new.note("fill-changed: CYCAS doesn't fill areas, so they have a very close pattern")
        ys = [point[1] for point in points if point != END]
        width = min(self.given_pens, key=lambda one: distance(one[0], colour))[1]
        spacing = max(width * self.millimetre, (max(ys) - min(ys)) / FILLED)
        pen = Pen(colour=Colour(rgb=colour), width=width, on_paper=True)
        super().pattern(RULED, points, pen, layer, [(0, spacing, points[0])])

    def chunk(self, part, layer, group):
        values, (pen, line) = part.values, self.numbers_of(part.look)
        for name, look in part.others.items():
            pens, lines = f"{name}_pen", f"{name}_line"
            values[pens], values[lines] = self.numbers_of(look)
            values[pens] = _pen(values[pens])
        if "font" in values:
            values["font"] = FONTS.index(values["font"])
        if part.tag == "DIM3":
            values["count"] = len(values["points"])
            values["style"] = min(values["style"], labels.FEET)
            values["mark"] = labels.ARROW + 1 if values["mark"] is None else values["mark"]
        layer = layer if layer in self.new.layers else min(self.new.layers)
        values.pop("kind", None)
        return made(TAGS.get(part.tag, part.tag), layer=layer, group=group, pen=_pen(pen), line=line, **values)


def _pen(number):
    return GUIDE_PEN if number == GUIDE else PENS[number]
