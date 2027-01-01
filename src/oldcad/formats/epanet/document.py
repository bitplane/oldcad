"""The bytes of an EPANET 2 project, and which of its three kinds of file some bytes are.

A `.net` is a row of values, each with a byte in front that says what it is, as Delphi writes them. Nothing says where
one part ends and the next starts, so it has to be read in order.
"""

import math
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat
from oldcad.formats.epanet import network, text
from oldcad.formats.epanet.network import Curve, Label, Link, Network, Node, Pattern
from oldcad.shared.beside import nothing

MAGIC = b"\x06\x09<EPANET2>"
VERSION = 20008
NET, INP, MAP = "net", "inp", "map"
END, LIST, INT8, INT16, INT32, REAL, STRING, FALSE, TRUE, LONG, WIDE, UTF8 = 0, 1, 2, 3, 4, 5, 6, 8, 9, 12, 18, 20
DAMAGED = "The file is damaged, so some of it is missing"
SWITCHES = 16  # settings for the map that are on or off
NODE_NAMES, LINK_NAMES = 0, 4  # which of those show the names
SIZES = 5  # the numbers after those: how big nodes, links and arrows are, and the background


class Real(float):
    """A number that remembers the ten bytes it came from, as those say more than Python's can."""

    data: bytes


def real(data):
    mantissa, exponent = struct.unpack("<QH", data)
    try:
        size = math.ldexp(mantissa, (exponent & 0x7FFF) - 16383 - 63) if exponent & 0x7FFF != 0x7FFF else math.inf
    except OverflowError:
        size = math.inf
    found = Real(-size if exponent & 0x8000 else size)
    found.data = data
    return found


def real_bytes(value):
    if isinstance(value, Real):
        return value.data
    part, exponent = math.frexp(abs(value))
    if not math.isfinite(value):
        raise FormatError("A number is too big for EPANET")
    sign = 0x8000 if math.copysign(1, value) < 0 else 0
    return struct.pack("<QH", int(part * (1 << 53)) << 11, sign | (exponent + 16382 if part else 0))


def kind_of(data):
    """Which of the three it is, or None."""
    if data.startswith(MAGIC):
        return NET
    return text.kind_of(data)


def accepts(data):
    return kind_of(data) is not None


@dataclass
class Document:
    data: bytes
    kind: str
    network: Network
    problem: str = ""
    beside: object = field(default=nothing, repr=False, compare=False)  # finds the picture behind the map

    @classmethod
    def parse(cls, data, tolerant=False):
        kind = kind_of(data)
        if kind is None:
            raise UnknownFormat("Not an EPANET 2 file")
        if kind != NET:
            found, problem = text.parse(data)
            if problem and not tolerant:
                raise FormatError(problem)
            return cls(data, kind, found, problem)
        reader, problem = _Reader(data), ""
        try:
            reader.run()
        except FormatError:
            if not tolerant:
                raise
            problem = DAMAGED
        return cls(data, kind, reader.found, problem)

    @property
    def names(self):
        """Whether the names of nodes and of links are on the map."""
        shown = self.network.display[:SWITCHES]
        if len(shown) < SWITCHES:
            return False, False
        return shown[NODE_NAMES] == TRUE, shown[LINK_NAMES] == TRUE

    @property
    def sizes(self):
        """How big the signs of nodes are, how wide links are, and the number of the background."""
        reader = _Reader(self.network.display, SWITCHES)
        try:
            node, link, _, _, back = (reader.int() for _ in range(SIZES))
        except FormatError:
            return 3, 1, 1
        return node, link, back


class _Reader:
    def __init__(self, data, at=0):
        self.data, self.at = data, at
        self.found = Network()

    def take(self, size):
        end = self.at + size
        if size < 0 or end > len(self.data):
            raise FormatError(DAMAGED)
        found, self.at = self.data[self.at : end], end
        return found

    def tag(self, *wanted):
        found = self.take(1)[0]
        if found not in wanted:
            raise FormatError(DAMAGED)
        return found

    def int(self):
        size = {INT8: 1, INT16: 2, INT32: 4}[self.tag(INT8, INT16, INT32)]
        return int.from_bytes(self.take(size), "little", signed=True)

    def real(self):
        self.tag(REAL)
        return real(self.take(10))

    def bool(self):
        return self.tag(TRUE, FALSE) == TRUE

    def string(self):
        kind = self.tag(STRING, LONG, WIDE, UTF8)
        size = self.take(1)[0] if kind == STRING else int.from_bytes(self.take(4), "little", signed=True)
        if kind == WIDE:
            return self.take(size * 2).decode("utf-16-le", "replace")
        return self.take(size).decode("utf-8" if kind == UTF8 else "cp1252", "replace")

    def list(self):
        self.tag(LIST)
        found = []
        while self.data[self.at : self.at + 1] != bytes([END]):
            found.append(self.string())
        self.at += 1
        return found

    def strings(self):
        return [self.string() for _ in range(self.int())]

    def values(self):
        found = self.strings()
        if len(found) < network.VALUES:
            raise FormatError(DAMAGED)
        return found

    def each(self):
        """Once for each of a number of things. Every one needs some bytes, so a wrong number ends with the file."""
        return range(self.int())

    def run(self):
        found = self.found
        self.at = len(MAGIC)
        if self.int() != VERSION:
            raise UnknownFormat("This version of EPANET isn't one that oldcad knows")
        for _ in range(10):
            self.int()
        found.title, found.remarks = self.string(), self.list()
        options = self.strings()
        if len(options) < network.OPTIONS:
            raise FormatError(DAMAGED)
        found.options, found.odd = options, self.bool()
        for _ in self.each():
            found.patterns.append(Pattern(self.string(), self.string(), self.list()))
        for _ in self.each():
            found.curves.append(Curve(self.string(), self.string(), self.string(), self.list(), self.list()))
        for kind in network.NODES:
            for _ in self.each():
                node = Node(kind, self.string(), self.real(), self.real(), self.values())
                if kind == network.JUNCTION:
                    node.demands = self.list()
                found.nodes.append(node)
        for kind in network.LINKS:
            for _ in self.each():
                link = Link(kind, self.string(), self.string(), self.string())
                link.bends = [(self.real(), self.real()) for _ in self.each()]
                link.values = self.values()
                found.links.append(link)
        found.controls, found.rules = self.list(), self.list()
        for _ in self.each():
            place = self.string(), self.real(), self.real()
            font = self.string(), self.string(), self.int(), self.bool(), self.bool()
            found.labels.append(Label(*place, *font, self.int(), self.string()))
        found.size = tuple(self.real() for _ in range(4))
        found.map_units, found.backdrop = self.int(), self.string()
        found.offset = self.real(), self.real()
        found.display = self.data[self.at :]


class Builder:
    """Puts the values of a `.net` in a row."""

    def __init__(self):
        self.data = bytearray()

    def int(self, *values):
        for value in values:
            for tag, size in ((INT8, 1), (INT16, 2), (INT32, 4)):
                if -(1 << 8 * size - 1) <= value < 1 << 8 * size - 1:
                    self.data += bytes([tag]) + value.to_bytes(size, "little", signed=True)
                    break
            else:
                raise FormatError("A number is too big for EPANET")

    def real(self, *values):
        for value in values:
            self.data += bytes([REAL]) + real_bytes(value)

    def bool(self, *values):
        self.data += bytes(TRUE if value else FALSE for value in values)

    def string(self, *values):
        for value in values:
            plain = value.isascii()
            data = value.encode("ascii" if plain else "utf-8", "replace")
            if plain and len(data) < 256:
                self.data += bytes([STRING, len(data)]) + data
            else:
                self.data += struct.pack("<Bi", LONG if plain else UTF8, len(data)) + data

    def list(self, values):
        self.data.append(LIST)
        self.string(*values)
        self.data.append(END)

    def strings(self, values):
        self.int(len(values))
        self.string(*values)


def to_net(found):
    """The bytes of a `.net` with a network in it."""
    made = Builder()
    made.data += MAGIC
    counts = [len(found.of(kind)) for kind in (*network.NODES, *network.LINKS)]
    made.int(VERSION, *counts, len(found.labels), len(found.patterns), len(found.curves), 2)
    made.string(found.title)
    made.list(found.remarks)
    made.strings(found.options)
    made.bool(found.odd)
    made.int(len(found.patterns))
    for pattern in found.patterns:
        made.string(pattern.id, pattern.comment)
        made.list(pattern.values)
    made.int(len(found.curves))
    for curve in found.curves:
        made.string(curve.id, curve.comment, curve.kind)
        made.list(curve.x)
        made.list(curve.y)
    for kind in network.NODES:
        nodes = found.of(kind)
        made.int(len(nodes))
        for node in nodes:
            made.string(node.id)
            made.real(node.x, node.y)
            made.strings(node.values)
            if kind == network.JUNCTION:
                made.list(node.demands)
    for kind in network.LINKS:
        links = found.of(kind)
        made.int(len(links))
        for link in links:
            made.string(link.id, link.start, link.end)
            made.int(len(link.bends))
            for bend in link.bends:
                made.real(*bend)
            made.strings(link.values)
    made.list(found.controls)
    made.list(found.rules)
    made.int(len(found.labels))
    for label in found.labels:
        made.string(label.text)
        made.real(label.x, label.y)
        made.string(label.anchor, label.font)
        made.int(label.size)
        made.bool(label.bold, label.italic)
        made.int(label.meter)
        made.string(label.meter_id)
    made.real(*found.size)
    made.int(found.map_units)
    made.string(found.backdrop)
    made.real(*found.offset)
    return bytes(made.data) + (found.display or usual_display())


def usual_display():
    """How a new project has its map, its legends and what new things start with."""
    made = Builder()
    made.bool(*(number in (3, *range(7, 15)) for number in range(SWITCHES)))
    made.int(3, 1, 0, 2, 1, 100, 100, 100, 100)
    for _ in range(2):  # the colours of a legend, for nodes and for links
        made.int(5, 0xFF0000, 0xFFFF00, 0x00FF00, 0x00FFFF, 0x0000FF)
    made.string(*[""] * 7)
    made.int(1)
    made.strings([""] * 10)  # what goes in front of the numbers that new things are called by
    usual = (
        {2: "0", 3: "0", 5: "1", 10: network.UNUSED},
        {2: "0", 7: network.UNUSED},
        {2: "0", 3: "10", 4: "0", 5: "20", 6: "50", 9: "Mixed", 15: network.UNUSED},
        {2: "1000", 3: "12", 4: "100", 5: "0", 6: "Open"},
        {6: "Open"},
        {2: "12", 3: "PRV", 4: "0", 5: "0", 6: "None"},
    )
    for values in usual:
        made.strings([values.get(place, "") for place in range(network.OPTIONS)])
    quarters, hundreds = (0.25, 0.5, 0.75, 1), (25, 50, 75, 100)
    steps = (
        *(hundreds, hundreds, quarters, hundreds, hundreds, hundreds, quarters),
        *((6, 12, 24, 36), (50, 75, 100, 125), quarters, quarters, hundreds),
        *((0.01, 0.1, 1, 2), (0.025, 0.05, 0.075, 0.1), (0.001, 0.01, 0.1, 1), (0.1, 0.5, 1, 5), quarters),
        (1, 1.5, 1, 1),
    )
    for step in steps:  # where each legend goes from one colour to the next, in what a float can hold
        made.real(*struct.unpack("<4f", struct.pack("<4f", *step)))
    made.string("")
    made.int(2)
    made.bool(True)
    made.string("EPANET 2")
    made.int(0)
    made.bool(True)
    made.int(6)
    made.bool(True)
    made.int(0, -1)
    return bytes(made.data)
