"""Puts changes to a drawing into a copy of the MiniCAD+ file that it came from.

A lot of the settings at the start of these files is still a mystery, so there's no way to
make a file from nothing.
"""

import math
import struct
from dataclasses import replace

from oldcad.drawing import UNITS
from oldcad.errors import FormatError
from oldcad.minicad import document as raw
from oldcad.minicad import tables
from oldcad.minicad.convert import convert
from oldcad.minicad.document import Document, Record
from oldcad.shapes import Area, Ellipse, Fill, Line, Pen, Place, Text
from oldcad.simplify import Limits, simplify

GENEVA = 3
MOST_STEPS = (1 << 31) - 1
PATTERNS = {number: tables.fill(number, 255, 0) for number in (tables.BLACK, *tables.DOTS)}


def _is_oval(shape):
    return isinstance(shape, Ellipse) and not shape.angle and abs(shape.end - shape.start) >= math.tau * (1 - 1e-12)


LIMITS = Limits(
    program="MiniCAD+",
    unit="",  # it's whatever the file has
    shapes=(Line, Area, Text),
    fills=tuple(PATTERNS.values()),
    palette=tables.COLOURS,
    layers=65535,
    layer_name=19,
    letters="mac_roman",
    aligns=("left",),
    length_of=len,
    turned_text=False,
    wide_pens=True,
    ends=True,
    keeps=_is_oval,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    New objects can be lines, areas, ovals and text, on the layers that it has. Whatever
    hasn't changed is written just as it was.
    """
    source = original.source
    if not isinstance(source, Document):
        raise FormatError(
            "Only a drawing that came from MiniCAD+ can be saved for it, as nobody knows all of its settings"
        )
    before = convert(source, tolerant=True)
    if before == original:
        return source.to_bytes(), []
    if source.problem:
        raise FormatError("The file that it came from was damaged, so the rest of it can't be written")
    layers = {
        number: replace(layer, visible=before.layers[number].visible)
        for number, layer in original.layers.items()
        if number in before.layers
    }
    if layers != before.layers or len(original.layers) != len(layers):
        raise FormatError("Only which layers are visible can be changed in a MiniCAD+ file, and what's on them")
    if original.symbols != before.symbols or original.unit != before.unit:
        raise FormatError("The symbols and the unit of a MiniCAD+ file can't be changed yet")
    were = {item.id: item for item in before.objects}
    same = {item.id for item in original.objects if were.get(item.id) == item}
    limits = replace(LIMITS, unit=original.unit, furthest=MOST_STEPS / source.steps)
    new = simplify(original, limits, same=same, facing=Place())
    lists = {number: [] for number in original.layers}
    classes = source.classes
    known = {item.id: item for item in original.objects}
    for item in new.objects:
        if item.id in same:
            lists[item.layer].append(item.source)
            continue
        about = known.get(item.id)
        name = about and about.attributes.get("class")
        number = classes.index(name.value) if name and name.value in classes else 0
        scale = original.layers[item.layer].scale or 1
        make = _Maker(source.steps, number, scale / UNITS.get(original.unit, 1))
        lists[item.layer] += [record for shape in item.shapes for record in make.shape(shape)]
    records = [source.layers[0]]
    for number, record in enumerate(source.layers[1:], 1):
        data = bytearray(record.data)
        if original.layers[number].visible != before.layers[number].visible:
            data[76:78] = b"\0\0" if original.layers[number].visible else b"\xff\xff"
        records.append(replace(record, data=bytes(data), children=lists[number]))
    return replace(source, layers=records).to_bytes(), new.notes


class _Maker:
    def __init__(self, steps, number, real):
        self.steps = steps
        self.number = number  # of the class
        self.real = real  # how long a millimetre on paper is

    def count(self, value):
        return round(value * self.steps)

    def record(self, kind, box, pen=None, fill=None, rest=b"", text=b""):
        left, bottom, right, top = map(self.count, box)
        pattern, weight, front = tables.NOTHING, 1, 255
        if pen:
            pattern, front = tables.BLACK, pen.colour.number
            weight = min(255, max(tables.THIN + 1, round(pen.width / tables.MIL))) if pen.width else 1
        number, over, under = self.fill(fill)
        head = struct.pack(">BBBBBBBB", self.number, 0, pattern, weight, over, under, _number(front), 0)
        body = struct.pack(">IHH", 0, kind, 0) + head + struct.pack(">H4i", number, top, left, bottom, right) + rest
        return Record(struct.pack(">I", len(body) + 8) + raw.MAGIC + body, text)

    def fill(self, fill):
        if fill is None:
            return tables.NOTHING, 255, 0
        plain = replace(fill, colour=tables.colour(255), back=fill.back and tables.colour(0))
        if plain == Fill(tables.colour(255)):
            # What's all one colour is the front of one pattern or the back of another. White is always the back.
            if fill.colour.rgb == (255, 255, 255):
                return tables.WHITE, 255, _number(fill.colour.number)
            return tables.BLACK, _number(fill.colour.number), 0
        number = next(number for number, known in PATTERNS.items() if known == plain)
        return number, _number(fill.colour.number), _number(fill.back.number)

    def shape(self, shape):
        """The records for a shape that's been cut down to the ones that can be made."""
        pen, fill, edge, closed = getattr(shape, "pen", None), None, shape, True
        if isinstance(shape, Area):
            fill, edge, closed = shape.fill, shape.boundaries[0], not shape.open
        if isinstance(edge, Text):
            return self.text(edge)
        if isinstance(edge, Ellipse):
            (x, y), (across, up) = edge.centre, edge.radii
            return [self.record(raw.OVAL, (x - across, y - up, x + across, y + up), pen, fill)]
        if isinstance(edge, Line):
            edge, closed = edge.points, edge.closed
        if len(edge) == 2 and not fill:
            (left, top), (right, bottom) = edge
            ends = isinstance(shape, Line) and shape.ends or ("", "")
            rest = bytes([12, bool(ends[0]) + 2 * bool(ends[1])])
            return [self.record(raw.LINE, (left, bottom, right, top), pen, None, rest)]
        if len(edge) > 65535:
            raise FormatError("A line has too many points for MiniCAD+")
        xs, ys = zip(*edge, strict=True)
        rest = struct.pack(">HH", closed, len(edge))
        rest += b"".join(struct.pack(">2i", self.count(y), self.count(x)) for x, y in edge)
        return [self.record(raw.POLYGON, (min(xs), min(ys), max(xs), max(ys)), pen, fill, rest)]

    def text(self, shape):
        text = shape.text.encode("mac_roman", "replace")
        if not text.strip():
            return []
        point = tables.POINT * self.real
        size = min(127, max(1, round(shape.height / tables.CAPITALS / point)))
        high = 1.25 * size * point
        left, base = shape.position
        top = base + 0.8 * high
        font = next((number for number, name in tables.FONTS.items() if shape.font.startswith(name)), GENEVA)
        rest = struct.pack(">BBHHHHHIHH", size, font, 0, len(text), 0x100, 0, 0x200, 0, 1, 0)[:20]
        box = left, top - high, left + shape.width * len(text), top
        pen = Pen(colour=shape.pen.colour)
        return [self.record(raw.TEXT, box, pen, None, rest, text + bytes(len(text) % 2))]


def _number(number):
    return 255 if number is None else number
