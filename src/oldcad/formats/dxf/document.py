"""DXF files as pairs of a code and a value, and the sections and entities that they make up."""

import math
import re
import struct
from dataclasses import dataclass, field
from functools import cached_property

from oldcad.errors import FormatError, UnknownFormat
from oldcad.formats.dxf import tables
from oldcad.shared.beside import nothing

BINARY = b"AutoCAD Binary DXF\r\n\x1a\x00"
MOST_ENTITIES = 500000
MOST_ODD_LINES = 100  # that aren't where they should be
_LINE = re.compile(rb"[^\r\n]*(?:\r\n|\r|\n|$)")
_START = re.compile(rb"(?:\xef\xbb\xbf)?\s*(?:0[ \t]*(?:\r\n|\r|\n)[ \t]*(.*)|999[ \t]*(?:\r|\n))", re.DOTALL)


def accepts(data):
    """Whether it looks like a DXF, which only needs the first 16 bytes."""
    if data[:16] == BINARY[:16]:
        return True
    match = _START.match(data[:64])
    if not match:
        return False
    word = match[1]
    return word is None or bool(word) and (word.startswith(b"SECTION") or b"SECTION".startswith(word))


@dataclass
class Entity:
    """Something that starts with a code of 0, and the pairs that follow it."""

    kind: str
    tags: list = field(default_factory=list)
    parts: list = field(default_factory=list)  # the ones that belong to it, such as a polyline's corners

    def get(self, code, default=None):
        """The first value with a code."""
        for found, value in self.tags:
            if found == code:
                return value
        return default

    def text(self, code, default=""):
        value = self.get(code)
        return default if value is None else str(value).strip()

    def number(self, code, default=0.0):
        value = self.get(code)
        return default if value is None else real(value, default)

    def whole(self, code, default=0):
        return whole(self.get(code), default)

    def point(self, code, default=(0.0, 0.0, 0.0)):
        """The x, y and z that start with a code. The height is 0 if there isn't one."""
        return tuple(self.number(code + 10 * axis, default[axis]) for axis in range(3))

    def points(self, code):
        """Every point that starts with a code, for something with several."""
        found = []
        for tag, value in self.tags:
            if tag == code:
                found.append([real(value), 0.0, 0.0])
            elif found and tag in (code + 10, code + 20):
                found[-1][(tag - code) // 10] = real(value)
        return [tuple(point) for point in found]

    def has(self, code):
        return any(found == code for found, _ in self.tags)


def real(value, default=0.0):
    try:
        value = float(value)
    except ValueError:
        try:
            value = float(str(value).strip().replace(",", ".").replace("D", "E"))
        except ValueError:
            return default
    return value if math.isfinite(value) else default


def whole(value, default=0):
    if value is None:
        return default
    try:
        return int(value)
    except ValueError:
        return int(real(value, default))


@dataclass
class Document:
    data: bytes = field(repr=False)
    header: dict = field(default_factory=dict)  # the pairs after the name of each setting
    tables: dict = field(default_factory=dict)  # lists of entities, by the name of the table
    blocks: list = field(default_factory=list)  # the start of each, whose parts are what's in it
    entities: list = field(default_factory=list)
    unit: str = ""  # from a comment that oldcad writes
    problem: str = ""
    odd_lines: int = 0
    pictures: dict = field(default_factory=dict)  # the files that are linked to, by the numbers that say which
    layouts: list = field(default_factory=list)  # what the file says about each sheet
    beside: object = field(default=nothing, repr=False, compare=False)  # finds those

    @classmethod
    def parse(cls, data, tolerant=False):
        data = bytes(data)
        if not accepts(data):
            raise UnknownFormat("Not a DXF file")
        found = cls(data)
        try:
            found._read(_binary(data) if data.startswith(BINARY) else found._pairs(found._codec()))
        except FormatError as error:
            found.problem = str(error)
        if found.problem and not tolerant:
            raise FormatError(found.problem)
        return found

    def setting(self, name, code=None, default=""):
        """One value of a setting in the header."""
        for found, value in self.header.get(name, ()):
            if code is None or found == code:
                return value
        return default

    @cached_property
    def records(self):
        """The names of the blocks, by the numbers that layouts know them by."""
        return {entity.text(5).upper(): entity.text(2) for entity in self.tables.get("BLOCK_RECORD", ())}

    @cached_property
    def from_qcad(self):
        """Whether the first QCad wrote it, whose files have a few things that no other program's do."""
        end = self.data.find(b"ENDSEC", 0, 200000)
        names = re.findall(rb"\$\w+", self.data[: max(end, 0)])
        return b"$GRIDUNIT" in names and b"$PSVPSCALE" in names and b"$ACADVER" not in names

    def _codec(self):
        """What the file's letters are in."""
        if self.from_qcad:
            return "latin-1"
        start = self.data[:200000]
        version = re.search(rb"\$ACADVER\s+1\s+AC(\d{4})\b", start)
        if self.data.startswith(b"\xef\xbb\xbf") or version and int(version[1]) >= 1021:
            return "utf-8"
        page = re.search(rb"\$DWGCODEPAGE\s+3\s+([\w-]+)", start)
        if page and (name := tables.codec(page[1].decode("ascii"))):
            return name
        if self.data.isascii():
            return "ascii"
        for name in ("utf-8", "cp932"):
            # Few other texts happen to be right for these.
            try:
                self.data.decode(name)
            except UnicodeDecodeError:
                continue
            if name == "utf-8" or _is_japanese(self.data):
                return name
        return "cp1252"

    def _pairs(self, codec):
        data, place = self.data, 3 if self.data.startswith(b"\xef\xbb\xbf") else 0
        size = len(data)
        while place < size:
            match = _LINE.match(data, place)
            line, place = match[0].strip(), match.end()
            if not line or line == b"\x1a":
                # A gap where a code should be. The end of the file is often padded.
                if not data[place : place + 4096].strip(b"\0\x1a \t\r\n"):
                    return
                self.odd_lines += 1
                continue
            try:
                code = int(line)
            except ValueError:
                # Usually the rest of a text that was broken over two lines.
                self.odd_lines += 1
                if self.odd_lines > MOST_ODD_LINES:
                    raise FormatError("Too many lines are out of place") from None
                continue
            if place >= size:
                raise FormatError("The file ends in the middle of something")
            match = _LINE.match(data, place)
            place = match.end()
            yield code, match[0].rstrip(b"\r\n").decode(codec, "replace")

    def _read(self, pairs):
        section, table, name, block, owner = None, None, None, None, None
        current = None
        count, ended, files = 0, False, []
        for code, value in pairs:
            if code == 999:
                if value.startswith("oldcad unit: "):
                    self.unit = value.removeprefix("oldcad unit: ").strip()
                continue
            if code != 0:
                if current is not None:
                    if current.kind == "SECTION" and code == 2 and not section:
                        section = value.strip().upper()
                    elif current.kind == "TABLE" and code == 2 and table is None:
                        table = self.tables.setdefault(value.strip().upper(), [])
                    current.tags.append((code, value))
                if section == "HEADER":
                    if code == 9:
                        name = value.strip().upper()
                        self.header[name] = []
                    elif name:
                        self.header[name].append((code, value))
                continue
            kind = value.strip().upper()
            if kind == "EOF":
                ended = True
                break
            count += 1
            if count > MOST_ENTITIES * 4:
                raise FormatError("There's too much in the file to read all of it")
            current = Entity(kind)
            if kind == "SECTION":
                section, table, block, owner = "", None, None, None
            elif kind == "ENDSEC":
                section, block, owner = None, None, None
            elif kind == "TABLE" or kind == "ENDTAB":
                table = None
            elif section == "TABLES":
                if table is not None:
                    table.append(current)
            elif section in ("ENTITIES", "BLOCKS", None, ""):
                if kind == "BLOCK":
                    block, owner = current, None
                    self.blocks.append(block)
                elif kind == "ENDBLK":
                    block, owner = None, None
                elif kind == "SEQEND":
                    owner = None
                elif kind in ("VERTEX", "ATTRIB") and owner is not None:
                    owner.parts.append(current)
                elif section != "BLOCKS" or block is not None:
                    owner = current if kind in ("POLYLINE", "INSERT") else None
                    (block.parts if block is not None else self.entities).append(current)
            elif section == "OBJECTS" and kind == "IMAGEDEF":
                files.append(current)
            elif section == "OBJECTS" and kind == "LAYOUT":
                self.layouts.append(current)
        self.pictures = {entity.text(5).strip().upper(): entity for entity in files}
        if not ended and section is not None:
            raise FormatError("The file ends before the drawing does")


def _is_japanese(data):
    """Whether most of the odd letters are kana or common kanji, which aren't likely by accident."""
    odd = [letter for letter in data.decode("cp932", "replace") if letter > "\x7f"]
    return sum("\u3040" <= letter <= "\u30ff" or "\u4e00" <= letter <= "\u9fff" for letter in odd) > 0.7 * len(odd)


_KINDS = (
    (0, 9, "s"), (10, 59, "d"), (60, 79, "h"), (90, 99, "i"), (100, 109, "s"), (110, 149, "d"), (160, 169, "q"),
    (170, 179, "h"), (210, 239, "d"), (270, 289, "h"), (290, 299, "b"), (300, 309, "s"), (310, 319, "c"),
    (320, 369, "s"), (370, 389, "h"), (390, 399, "s"), (400, 409, "h"), (410, 419, "s"), (420, 429, "i"),
    (430, 439, "s"), (440, 459, "i"), (460, 469, "d"), (470, 489, "s"), (999, 1003, "s"), (1004, 1004, "c"),
    (1005, 1009, "s"), (1010, 1059, "d"), (1060, 1070, "h"), (1071, 1071, "i"),
)  # fmt: skip


def _binary(data):
    """The pairs of a binary file, where the kind of value depends on the code."""
    place, size = len(BINARY), len(data)
    kinds = {code: kind for first, last, kind in _KINDS for code in range(first, last + 1)}
    long = data[place : place + 2] == b"\0\0"  # later versions have two bytes for each code
    codec = "cp1252"
    version = ""
    while place < size:
        try:
            if long:
                code = struct.unpack_from("<H", data, place)[0]
                place += 2
            else:
                code = data[place]
                place += 1
                if code == 255:
                    code = struct.unpack_from("<H", data, place)[0]
                    place += 2
            kind = kinds.get(code)
            if kind is None:
                raise FormatError("The file is damaged")
            if kind == "s":
                end = data.index(b"\0", place)
                value = data[place:end].decode(codec, "replace")
                place = end + 1
                if version == "$ACADVER" and value[2:].isdigit() and int(value[2:]) >= 1021:
                    codec = "utf-8"
                version = value if code == 9 else ""
            elif kind == "c":
                end = place + 1 + data[place]
                value, place = data[place + 1 : end].hex(), end
            else:
                value = struct.unpack_from("<" + kind, data, place)[0]
                place += struct.calcsize("<" + kind)
        except (IndexError, ValueError, struct.error):
            raise FormatError("The file ends in the middle of something") from None
        yield code, value
