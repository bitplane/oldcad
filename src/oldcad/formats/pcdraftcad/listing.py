"""Reads CAVE, which is a drawing written out as text by PC-Draft-CAD.

Every item starts with a sign that says what it is, and its parts end with semicolons. What's the same as
before is left out. It doesn't have the points of joined lines and smooth curves.
"""

import re
import struct

from oldcad.errors import FormatError
from oldcad.formats.pcdraftcad import document as raw

START = re.compile(rb"~[^;~\r\n]{0,9};([0-9.]+;)?[\r\n]*([!@^]|$)")
SIGNS = b'~!@#"=|$^'
END = re.compile(rb';(?=[!@#"=|$^])')  # of a text, which can have semicolons in it too
EXTRAS = {raw.DOUBLE: 2, raw.ARC: 1, raw.ACROSS: 2, raw.UP: 2, raw.PATTERN: 1}


def accepts(data):
    return bool(START.match(data))


def parse(data, tolerant=False):
    return _Reader(data, tolerant).run()


class _Reader:
    def __init__(self, data, tolerant):
        self.data, self.tolerant = data.translate(None, b"\r\n"), tolerant
        self.place = 0
        self.document = raw.Document(listing=data)
        self.last = 0, 0  # the second point of the element before
        self.kind, self.half, self.style, self.width = 0, 0, 1, 1
        self.size, self.turn = 1.0, 0

    def run(self):
        try:
            while (sign := self.take(1)) != b"^":
                self.item(sign)
        except (FormatError, ValueError, OverflowError, struct.error) as error:
            problem = error if isinstance(error, FormatError) else FormatError("There's a number that can't be right")
            if not self.tolerant or not self.document.header:
                raise problem from error
            self.document.problem = str(problem)
        for number, item in enumerate(self.document.objects, 1):
            item.box = raw.box_of(item.elements)
            item.number = number
            if item.name == str(number).encode():
                item.name = b""  # as those that have no name are called by their numbers
            item.name = item.name.ljust(raw.NAME + 1, b"\0")
        return self.document

    def take(self, count):
        found = self.data[self.place : self.place + count]
        if len(found) < count:
            raise FormatError("The file is cut short")
        self.place += count
        return found

    def field(self, end=None):
        """What there is up to the next semicolon."""
        found = end.search(self.data, self.place) if end else None
        stop = found.start() if found else self.data.find(b";", self.place)
        if stop < 0:
            raise FormatError("The file is cut short")
        text = self.data[self.place : stop]
        self.place = stop + 1
        return text

    def ahead(self):
        return self.data[self.place : self.place + 1]

    def item(self, sign):
        document = self.document
        if sign == b"~":
            name = self.name()
            scale = float(self.field()) if self.ahead() and self.ahead() not in SIGNS else raw.USUAL_SCALE
            if not raw.SCALES[0] < scale < raw.SCALES[1]:
                raise FormatError("The drawing has a scale that can't be right")
            document.header = raw.new_header(name, scale)
        elif sign == b"!":
            document.layers.append(raw.Layer(self.name()))
        elif sign == b"@":
            self.placement()
        elif sign == b"#":
            name = self.field()[: raw.NAME]
            document.objects.append(raw.Object(name))
            if name != str(len(document.objects)).encode():
                # Those with a name start with a point, which isn't in the text.
                document.objects[-1].elements.append(raw.Element(raw.POINT, (0, 0, 0, 0)))
        elif sign == b'"':
            self.half = int(self.field())
        elif sign == b"=":
            self.style = int(self.field())
        elif sign == b"|":
            self.width = int(self.field())
        elif sign == b"$":
            self.element()
        else:
            raise FormatError("There's something in the file that isn't an item")

    def name(self):
        return self.field()[: raw.NAME].ljust(raw.NAME + 1, b"\0")

    def placement(self):
        number, size, turn = int(self.field()), self.field(), self.field()
        self.size, self.turn = float(size or self.size), int(turn or self.turn)
        if not raw.SCALES[0] < abs(self.size) < raw.SCALES[1]:
            raise FormatError("An object has a size that can't be right")
        x, y = (int(value or 0) for value in self.field().split(b","))
        if not self.document.layers:
            self.document.layers.append(raw.Layer())
        placement = raw.Placement(x, y, self.size, self.turn % 0x10000, number)
        placement.to_bytes()  # which says if a number is too big
        self.document.layers[-1].placements.append(placement)

    def element(self):
        self.kind = int(self.field() or self.kind)
        if self.kind not in raw.KINDS:
            raise FormatError("There's a kind of element that oldcad doesn't know")
        values = self.field().split(b",")
        x, y = (int(value or old) for value, old in zip(values, self.last, strict=False))
        if self.kind == raw.TEXT:
            size, turn = int(self.field()), int(self.field())
            element = raw.Element.lettering(x, y, self.field(END)[: raw.MOST_LETTERS], size, turn, self.width)
            self.last = x, y
        elif self.kind in raw.PATHS:
            element = raw.Element.along(self.kind, [(x, y)], self.style, self.width)
            self.last = x, y
        else:
            self.last = tuple(int(value or old) for value, old in zip(values[2:4], (x, y), strict=False))
            element = raw.Element(self.kind, (x, y, *self.last), bytes(4), self.style, self.width)
            self.more(element, values[4:])
        element.to_bytes()
        if not self.document.objects:
            self.document.objects.append(raw.Object(b""))
        self.document.objects[-1].elements.append(element)

    def more(self, element, values):
        """What some kinds have after their two points."""
        extras = [self.field() for _ in range(EXTRAS.get(self.kind, 0))]
        if self.kind == raw.CURVE:
            self.last = tuple(map(int, values))
            element.extra = struct.pack("<2h", *self.last)
        elif self.kind == raw.ARC:
            element.extra = struct.pack("<f", float(extras[0]))
        elif self.kind == raw.DOUBLE:
            first, last = map(int, extras)
            element.extra = struct.pack("<2H", self.half, first | last << 2)
        elif self.kind == raw.PATTERN:
            element.extra = struct.pack("<2H", int(extras[0]), 0)
        elif self.kind in raw.DIMENSIONS:
            element.style, element.width = map(int, extras)
