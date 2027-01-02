"""The parts of a MaxonCAD file, as they're stored.

Version 2 of the program has blocks, each with four letters, its length, and what's in it, which can be more blocks.
Version 1 has the same things with a number for each kind, which `old` reads. High bytes are first. Lengths are in
thousandths of a millimetre at their real size, with y going up, and angles in radians.
"""

import contextlib
import math
import struct
from dataclasses import dataclass, field, replace

from oldcad.errors import FormatError, UnknownFormat

DRAWING, LIBRARY = b"MXCDDRAW", b"MXCDLIBY"
OLD_DRAWING, OLD_LIBRARY = (b"\0\0\0\2" + bytes([255, 255, 255, mark]) for mark in (1, 7))
VERSION = 1  # of the blocks, in the files of version 2 of the program
NEWER = 0x02000200  # from the program for another computer, which this one doesn't open
# How many numbers there are in each kind of object, which are all floats.
NUMBERS = {"LINE": 4, "CIRC": 3, "CARC": 5, "ELLP": 4, "EARC": 6, "RELL": 5, "REAC": 7, "MLIN": 8, "MARC": 7}
USER, BOX, CHAIN, HATCH, POLYGON, LEVEL, RADIUS, ANGLE, DIAMETER = 0, 1, 2, 3, 4, 6, 7, 8, 9  # kinds of group
DIMENSIONS = LEVEL, RADIUS, ANGLE, DIAMETER
LEFT, CENTRE, RIGHT = 1, 2, 4  # where a text is from its place
PLAIN, UNDERLINED, ITALIC, RAISED, LOWERED = 1, 2, 4, 8, 16  # a letter
USUAL_FONT = b"standard.mcfont"
SHOWN, ACTIVE, OWN_COLOUR, CAN_CHANGE = 1, 2, 4, 0x50  # a layer. The third is for using its colour and not the pens'
DEEPEST = 50  # groups in groups
TEXT = struct.Struct(">2fIfd2fI")
GROUP = struct.Struct(">4IH2f")
VIEW = struct.Struct(">I2fd")
MEASURE = struct.Struct(">4f2I2Hd")


@dataclass(frozen=True)
class Measure:
    """What a dimension has besides its lines."""

    first: tuple
    second: tuple
    unit: int = 3  # as a power of ten of the file's own, or 1000 for an angle
    step: int = 3  # the last place that it's rounded to, in the same way
    sides: int = 3  # 1 if there's a line from the first point, and 2 from the second
    look: int = 4  # 2 leaves out noughts at the end, and 8 raises the millimetres of something in metres
    factor: float = 1


@dataclass(frozen=True)
class Element:
    """An object of the drawing."""

    tag: str
    layer: int = 0
    pen: tuple = (0, 0, 1)  # its width, its type of line and its colour
    numbers: tuple = ()
    kind: int = 0  # the shape of a point, the alignment of a text, the sort of group, or the ends of a dimension line
    size: int = 0  # of those ends
    text: bytes = b""  # or the name of a symbol
    looks: bytes = b""  # one for each letter
    font: bytes = b""
    library: int = 0  # the place of the one that a symbol is from
    fixed: tuple | None = None  # the point that a group is picked up at, from the bottom left corner of it
    measure: Measure | None = None
    members: tuple = ()
    data: bytes = b""  # of something that isn't known


@dataclass(frozen=True)
class Layer:
    number: int
    flags: int
    colour: int
    name: bytes


@dataclass(frozen=True)
class Library:
    """Another file, whose symbols are in the drawing."""

    path: bytes
    name: bytes
    symbols: tuple = ()


@dataclass(frozen=True)
class Symbol:
    """One in a library."""

    name: bytes
    box: tuple
    elements: tuple


@dataclass
class Document:
    is_library: bool = False
    is_old: bool = False
    origin: tuple = (0, 0)
    scale: float = 1  # such as 0.01 for 1:100
    views: list = field(default_factory=list)  # the number, the bottom left corner and the size of each
    settings: bytes = b""  # the blocks for everything that's set, just as they are
    pens: dict = field(default_factory=dict)
    fonts: dict = field(default_factory=dict)
    libraries: list = field(default_factory=list)
    references: dict = field(default_factory=dict)  # the library and the name for each number of a symbol
    layers: list = field(default_factory=list)  # the newest first
    elements: list = field(default_factory=list)  # in the same order
    symbols: list = field(default_factory=list)
    others: list = field(default_factory=list, compare=False)  # the symbols that it uses from each of its libraries
    data: bytes = field(default=b"", repr=False, compare=False)  # the whole file that it was
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        from oldcad.formats.maxoncad import old

        data = bytes(data)
        if not accepts(data):
            raise UnknownFormat("Not a MaxonCAD drawing")
        new = cls(data=data)
        if data.startswith((OLD_DRAWING, OLD_LIBRARY)):
            new.is_old, new.is_library = True, data.startswith(OLD_LIBRARY)
            old.read(new, data)
        else:
            if len(data) < 16:
                raise FormatError("The file is cut short")
            version, length = struct.unpack_from(">2I", data, 8)
            if version == NEWER:
                raise FormatError("It's from a newer MaxonCAD for another computer, which the Amiga's doesn't open")
            new.is_library = data.startswith(LIBRARY)
            _Reader(new).read(data[16 : 16 + length])
            if len(data) < 16 + length:
                new.problem = new.problem or "The file is cut short"
        if new.problem and (not tolerant or not new.layers and not new.symbols):
            raise FormatError(new.problem)
        return new

    def to_bytes(self):
        """The file, in the way of version 2."""
        pens = {number: number for number in self.pens}
        known = {look: number for number, look in reversed(self.pens.items())}
        if self.is_library:
            symbols = [
                block("SYDF", name(one.name), struct.pack(">4f", *one.box), *self.packed(one.elements, known))
                for one in self.symbols
            ]
            parts = [self.font_block(), self.pen_block(pens), *symbols]
        else:
            layers = [
                block("LAYR", struct.pack(">I2H", one.number, one.flags, one.colour), name(one.name))
                for one in self.layers
            ]
            numbers = {reference: number for number, reference in self.references.items()}
            libraries = [
                block(
                    "LBRF",
                    name(one.path),
                    name(one.name),
                    *(
                        block("SYRF", struct.pack(">I", numbers[place, symbol]), name(symbol))
                        for place, symbol in ((place, symbol) for symbol in one.symbols)
                    ),
                )
                for place, one in enumerate(self.libraries)
            ]
            parts = [
                block("VARS", *self.packed_settings()),
                self.pen_block(pens),
                block("LIBS", *libraries),
                self.font_block(),
                block("LYRS", *layers),
                block("GO2D", *self.packed(self.elements, known)),
            ]
        body = b"".join(parts)
        return (LIBRARY if self.is_library else DRAWING) + struct.pack(">2I", VERSION, len(body)) + body

    def packed_settings(self):
        """Everything that's set, just as it was apart from the views."""
        parts = self.settings or settings(self.origin, self.scale)
        place, kept = 0, []
        while place + 8 <= len(parts):
            end = place + 8 + int.from_bytes(parts[place + 4 : place + 8], "big")
            if parts[place : place + 4] != b"STVW":
                kept.append(parts[place:end])
            place = end
        return *kept, *([block("STVW", *(VIEW.pack(*view) for view in self.views))] if self.views else [])

    def pen_block(self, pens):
        return block("PENS", *(block("PEN ", struct.pack(">I3H", number, *self.pens[number])) for number in pens))

    def font_block(self):
        return block("FONS", *(block("FONT", struct.pack(">I", key), name(one)) for key, one in self.fonts.items()))

    def packed(self, elements, pens):
        fonts = {one: number for number, one in reversed(self.fonts.items())}
        symbols = {reference: number for number, reference in reversed(self.references.items())}
        return [_packed(one, pens, fonts, symbols) for one in elements]


def accepts(data):
    return data[:8] in (DRAWING, LIBRARY, OLD_DRAWING, OLD_LIBRARY)


def block(tag, *parts):
    """A block, whose length has to be even for the program."""
    body = b"".join(parts)
    body += bytes(len(body) % 2)
    return tag.encode("latin-1") + struct.pack(">I", len(body) - 4 * (tag == "POLY")) + body


def name(text):
    """Some letters with a nought after them, up to an even length."""
    return text + bytes(2 - len(text) % 2)


def settings(origin=(0, 0), scale=1):
    """What a new drawing has."""
    return b"".join(
        (
            block("ORIG", struct.pack(">2f", *origin)),
            block("RULR", struct.pack(">d", scale)),
            block("GRID", struct.pack(">H4f", 8, *[1000] * 4)),
            block("AXIS", struct.pack(">HI", 0, 0), struct.pack(">I", 0x3FC90FDB)),
        )
    )


def _packed(one, pens, fonts, symbols):
    """The block for an object."""
    if one.data:
        return block(one.tag, one.data)
    if one.tag == "GRP ":
        fixed = one.fixed or (0, 0)
        head = GROUP.pack(0, 0, one.kind, len(one.members), one.fixed is not None, *fixed)
        if one.measure:
            m = one.measure
            head += MEASURE.pack(*m.first, *m.second, m.unit, m.step, m.sides, m.look, m.factor)
        return block(one.tag, head, *(_packed(member, pens, fonts, symbols) for member in one.members))
    head = struct.pack(">2I", one.layer, pens[one.pen])
    if one.tag == "TEXT":
        x, y, height, width, angle, slant = one.numbers
        body = TEXT.pack(x, y, one.kind, height, width, angle, slant, fonts.get(one.font or USUAL_FONT, 0))
        return block(one.tag, head, body, name(one.text), name(one.looks))
    if one.tag == "SYMB":
        body = struct.pack(">2f4dI", *one.numbers, symbols[one.library, one.text])
        return block(one.tag, head, body)
    if one.tag == "POLY":
        steps = one.numbers[2:]
        body = struct.pack(f">2fI{len(steps)}f", *one.numbers[:2], 4 * len(steps), *steps)
        return block(one.tag, head, body)
    body = struct.pack(f">{len(one.numbers)}f", *one.numbers)
    if one.tag == "POIN":
        body += struct.pack(">I", one.kind)
    if one.tag in ("MLIN", "MARC"):
        body += struct.pack(">2I", one.kind, one.size)
    return block(one.tag, head, body)


class _Damaged(Exception):
    pass


class _Reader:
    """Reads the blocks of version 2."""

    def __init__(self, document):
        self.document = document

    def problem(self, text):
        self.document.problem = self.document.problem or text

    def blocks(self, data):
        """Each block in some data, with its letters. What's after a damaged one is left out."""
        place = 0
        while place < len(data):
            if place + 8 > len(data):
                self.problem("There's something after the last block")
                return
            tag, length = data[place : place + 4].decode("latin-1"), int.from_bytes(data[place + 4 : place + 8], "big")
            length += 4 * (tag == "POLY")  # as it doesn't count a length that's in there
            place += 8
            if tag == "TEXT":
                with contextlib.suppress(ValueError):
                    length = text_at(data, text_at(data, place + 8 + TEXT.size)[1])[1] - place  # as it can be wrong
            if tag == "\0\0\0\0" and not length:
                continue  # there are some gaps of noughts
            if place + length > len(data):
                self.problem("The file is cut short")
                length = len(data) - place
            yield tag, data[place : place + length]
            place += length + length % 2

    def read(self, data):
        new, later = self.document, []
        for tag, body in self.blocks(data):
            if tag in ("GO2D", "SYDF"):
                later.append((tag, body))
                continue
            try:
                self.part(tag, body)
            except (struct.error, ValueError):
                self.problem(f"The part {tag.strip()} is damaged")
        for tag, body in later:
            if tag == "GO2D":
                new.elements += self.elements(body)
                continue
            try:
                title, place = text_at(body, 0)
                box = struct.unpack_from(">4f", body, place)
            except (struct.error, ValueError):
                self.problem("A symbol is damaged")
                continue
            new.symbols.append(Symbol(title, box, tuple(self.elements(body[place + 16 :]))))
        if not new.is_library and not new.layers:
            self.problem("The drawing has no layers")

    def part(self, tag, body):
        new = self.document
        if tag == "VARS":
            new.settings = body
            found = dict(self.blocks(body))
            if "ORIG" in found:
                new.origin = struct.unpack_from(">2f", found["ORIG"])
            if "RULR" in found:
                new.scale = struct.unpack_from(">d", found["RULR"])[0]
            new.views = list(VIEW.iter_unpack(found.get("STVW", b"")))
        elif tag == "PENS":
            for _, pen in self.blocks(body):
                number, *look = struct.unpack_from(">I3H", pen)
                new.pens[number] = tuple(look)
        elif tag == "FONS":
            for _, font in self.blocks(body):
                new.fonts[int.from_bytes(font[:4], "big")] = text_at(font, 4)[0]
        elif tag == "LYRS":
            for _, layer in self.blocks(body):
                new.layers.append(Layer(*struct.unpack_from(">I2H", layer), text_at(layer, 8)[0]))
        elif tag == "LIBS":
            for _, library in self.blocks(body):
                path, place = text_at(library, 0)
                title, place = text_at(library, place)
                symbols = []
                for _, symbol in self.blocks(library[place:]):
                    symbols.append(text_at(symbol, 4)[0])
                    new.references[int.from_bytes(symbol[:4], "big")] = len(new.libraries), symbols[-1]
                new.libraries.append(Library(path, title, tuple(symbols)))

    def elements(self, data, deep=0):
        found = []
        for tag, body in self.blocks(data):
            try:
                one = self.element(tag, body, deep)
                if not all(map(math.isfinite, one.numbers)):
                    raise ValueError
                found.append(one)
            except (struct.error, ValueError):
                self.problem("An object is damaged")
        return found

    def element(self, tag, body, deep):
        new = self.document
        if tag == "GRP ":
            _, _, kind, count, fixed, *corner = GROUP.unpack_from(body)
            place, measure = GROUP.size, None
            if kind in DIMENSIONS or not body[place : place + 4].strip().isalpha():  # or it's some of the others
                ax, ay, bx, by, *rest = MEASURE.unpack_from(body, place)
                measure = Measure((ax, ay), (bx, by), *rest)
                place += MEASURE.size
            if deep > DEEPEST:
                raise ValueError
            members = tuple(self.elements(body[place:], deep + 1))
            if len(members) != count:
                self.problem("Something is missing in a group")
            return Element(tag, kind=kind, fixed=tuple(corner) if fixed else None, measure=measure, members=members)
        layer, pen = struct.unpack_from(">2I", body)
        made = Element(tag, layer, new.pens.get(pen, (0, 0, 1)))
        if tag in NUMBERS:
            count = NUMBERS[tag]
            made = replace(made, numbers=struct.unpack_from(f">{count}f", body, 8))
            if tag in ("MLIN", "MARC"):
                kind, size = struct.unpack_from(">2I", body, 8 + 4 * count)
                made = replace(made, kind=kind, size=size)
            return made
        if tag == "TEXT":
            x, y, align, height, width, angle, slant, font = TEXT.unpack_from(body, 8)
            text, place = text_at(body, 8 + TEXT.size)
            return replace(
                made,
                numbers=(x, y, height, width, angle, slant),
                kind=align,
                text=text,
                looks=body[place : place + len(text)],
                font=new.fonts.get(font, b""),
            )
        if tag == "POIN":
            x, y, kind = struct.unpack_from(">2fI", body, 8)
            return replace(made, numbers=(x, y), kind=kind)
        if tag == "POLY":
            x, y, length = struct.unpack_from(">2fI", body, 8)
            return replace(made, numbers=(x, y, *struct.unpack_from(f">{length // 8 * 2}f", body, 20)))
        if tag == "SYMB":
            *numbers, symbol = struct.unpack_from(">2f4dI", body, 8)
            library, title = new.references.get(symbol, (0, b""))
            return replace(made, numbers=tuple(numbers), text=title, library=library)
        return replace(made, data=body)


def text_at(data, place, step=2):
    """The letters at some place, and where what's after them starts."""
    end = data.index(b"\0", place)
    return data[place:end], place + (end - place) // step * step + step
