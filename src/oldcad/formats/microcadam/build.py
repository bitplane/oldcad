"""Puts elements into a Micro CADAM file, and takes them out."""

import struct

from oldcad.errors import FormatError
from oldcad.formats.microcadam import document as raw
from oldcad.formats.microcadam.document import Document, Element
from oldcad.formats.microcadam.looks import CHOICES

VERSION = b"MICRO CADAM 1.3C EDU ( 06-01-90 )".ljust(72)
# The first few elements of every drawing.
FIRST = PROGRAM, VIEWS, DETAILS, SYMBOLS, VIEW, ORIGIN, MATRIX, SETTINGS = range(1, 49, raw.STEP)
GROUP_RING, POINT_RING = 6, 7


class Builder:
    """Changes a document. `finish` has to come last."""

    def __init__(self, document):
        self.document = document
        self.rings = {
            element.number: [[part.number for part in ring] for ring in document.rings(element)]
            for element in document.elements.values()
            if element.kind in raw.OWNERS
        }
        self.free = [n for n in range(1, document.size * raw.STEP + 1, raw.STEP) if n not in document.elements][::-1]
        self.next = document.size * raw.STEP + 1

    @classmethod
    def new(cls, per_inch=1):
        """A drawing with nothing in it, not even the point that the program puts at the origin."""
        header = bytearray(raw.HEADER)
        header[:2] = b"\0\x01"
        header[2:0x18] = b"DATA00".ljust(16) + struct.pack("<3H", 692, 0, 0)
        header[0x18:0x3C] = b"DRAWING".ljust(16) + b"1   010001N1\0\0CSC MC"
        header[0x3C:0x76] = b" " * 58
        header[0xA6:0xAA] = b"CT  "
        struct.pack_into("<f", header, 0xC2, 1)
        header[0xD2:0xE6] = b" " * 20
        self = cls(Document(bytes(header)))
        program = struct.pack("<8Hf", VIEWS, DETAILS, SYMBOLS, 0, SETTINGS, 0, 0x201, 0, per_inch) + VERSION
        system = raw.SHOWN | raw.SYSTEM
        for number, kind, data, flags in (
            (PROGRAM, raw.PROGRAM, program, system),
            (VIEWS, raw.VIEWS, struct.pack("<2sH", b"PV", VIEW), system),
            (DETAILS, raw.DETAILS, bytes(4), system),
            (SYMBOLS, raw.SYMBOLS, bytes(8), system),
            (VIEW, raw.VIEW, bytes(56), system),
            (ORIGIN, raw.ORIGIN, struct.pack("<5f", 0, 0, 1, 0, 1), raw.SYSTEM),
            (MATRIX, raw.MATRIX, struct.pack("<12f", 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0), system),
            (SETTINGS, raw.SETTINGS, struct.pack("<16H", *CHOICES).ljust(108, b"\0"), 0),
        ):
            self.document.elements[number] = Element(number, kind, data, flags)
        for number in (ORIGIN, MATRIX):
            self.document.elements[number].owner = VIEW
        self.rings[VIEW] = [[] for _ in range(raw.RINGS)]
        self.rings[VIEW][raw.RING_OF[raw.ORIGIN]] = [ORIGIN]
        self.rings[VIEW][GROUP_RING] = [MATRIX]
        self.next = MATRIX + 2 * raw.STEP
        return self

    def number(self):
        if self.free:
            return self.free.pop()
        self.next += raw.STEP
        if self.next > raw.MOST_WORDS:
            raise FormatError("There's too much in the drawing for Micro CADAM")
        return self.next - raw.STEP

    def add(self, kind, data, owner=VIEW, sort=0, **look):
        """Add an element that can be seen, and give it back."""
        number = self.number()
        flags = look.pop("flags", raw.SHOWN | raw.ON_SCREEN) | sort << 8
        self.document.made = min(self.document.made + 1, raw.MOST_WORDS)
        element = Element(number, kind, data, flags, owner=owner, order=self.document.made, **look)
        self.document.elements[number] = element
        self.rings[owner][raw.RING_OF.get(kind, GROUP_RING)].append(number)
        return element

    def detail(self):
        """Add an empty detail, and give its number."""
        number = self.number()
        self.document.elements[number] = Element(number, raw.DETAIL, bytes(56), raw.SHOWN)
        self.rings[number] = [[] for _ in range(raw.RINGS)]
        known = self.document.one(raw.DETAILS)
        numbers = [*known.listed(), number]
        data = struct.pack(f"<{len(numbers) + 1}H", len(numbers), *numbers)
        known.data = data + bytes(-len(data) % 4)
        return number

    def remove(self, number):
        element = self.document.elements.pop(number)
        for rings in self.rings.values():
            for ring in rings:
                if number in ring:
                    ring.remove(number)
        return element

    def remove_detail(self, number):
        """Take away a detail and all that's in it."""
        for part in {part for ring in self.rings.pop(number) for part in ring}:
            self.document.elements.pop(part, None)
        self.document.elements.pop(number)
        known = self.document.one(raw.DETAILS)
        numbers = [detail for detail in known.listed() if detail != number]
        data = struct.pack(f"<{len(numbers) + 1}H", len(numbers), *numbers)
        known.data = data + bytes(-len(data) % 4)

    def finish(self):
        document = self.document
        uses = {}
        for element in document.kind(raw.DITTO):
            uses[element.words(11, 1)[0]] = uses.get(element.words(11, 1)[0], 0) + 1
        for owner, rings in self.rings.items():
            words = []
            for ring in rings:
                around = [owner, *ring, owner]
                for before, number, after in zip(around, ring, around[2:], strict=False):
                    document.elements[number].before, document.elements[number].after = before, after
                words += [around[1], around[-2], around[-2]]
            element = document.elements[owner]
            tail = list(element.words(24))
            if element.kind == raw.DETAIL:
                tail[2] = uses.get(owner, 0)
            elif element.kind == raw.VIEW and not any(tail[:2]):
                tail[:2] = ORIGIN, MATRIX
            element.data = struct.pack(f"<{len(words) + len(tail)}H", *words, *tail)
        document.lay_out()
        return document
