"""The text of a Metasequoia file, which is blocks of lines in curly brackets.

A model has a scene, materials, objects, and perhaps some blobs. A file of materials only has those.
"""

import math
import re
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat
from oldcad.shared.beside import nothing

MAGIC = b"Metasequoia Document"
VERSION = "Format Text Ver 1.0"
END = "Eof"
ENCODINGS = "cp932", "latin-1"  # of the names, as the program is from Japan
MOST_DEEP = 20
WORDS = re.compile(r'"[^"]*"|[^\s"]+')
PARTS = re.compile(r'(\w+)\(((?:"[^"]*"|[^()"])*)\)')  # such as col(1 0 0 1)


@dataclass
class Block:
    """Some lines in brackets, such as a scene, with what's on the line that they start on."""

    name: str
    words: list = field(default_factory=list)
    values: dict = field(default_factory=dict)  # lists of words, by the one that their line starts with
    rows: list = field(default_factory=list)  # every line that isn't the start of another block
    blocks: list = field(default_factory=list)
    text: str = ""  # all of it, as it is in the file

    def numbers(self, name, usual):
        """The numbers on a line, or the usual ones if it isn't there or has too few."""
        found = self.values.get(name, ())
        return usual if len(found) < len(usual) else tuple(map(_number, found[: len(usual)]))

    def number(self, name, usual=0.0):
        return self.numbers(name, (usual,))[0]

    def find(self, name):
        return next((block for block in self.blocks if block.name == name), None)


@dataclass
class Material:
    name: str
    colour: tuple = (1.0, 1.0, 1.0)
    cover: float = 1.0
    picture: str = ""  # the name of its file
    row: str = ""  # its line in the file


@dataclass
class Face:
    corners: list
    material: int | None = None
    row: str = ""  # its line in the file
    spots: list = field(default_factory=list)  # where its corners are on a picture, from the bottom left of that


@dataclass
class Solid:
    """An object. Its block has the settings."""

    name: str
    points: list
    faces: list
    block: Block


@dataclass
class Document:
    blocks: list = field(default_factory=list)
    materials: list = field(default_factory=list)
    solids: list = field(default_factory=list)
    encoding: str = ENCODINGS[0]
    data: bytes = b""
    problem: str = ""
    beside: object = field(default=nothing, repr=False, compare=False)  # finds the files of its pictures

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("This isn't a Metasequoia file")
        new = cls(data=bytes(data))
        for new.encoding in ENCODINGS:
            try:
                text = new.data.decode(new.encoding)
                break
            except UnicodeDecodeError:
                continue
        try:
            new._read(text)
        except FormatError as error:
            if not tolerant:
                raise
            new.problem = str(error)
        return new

    def find(self, name):
        return next((block for block in self.blocks if block.name == name), None)

    def _read(self, text):
        # Only the ends that the program writes, as a name can have any other letter in it.
        lines = text.split("\n")
        if lines[1].strip() != VERSION if len(lines) > 1 else True:
            raise FormatError(f"Only files that say {VERSION} can be read")
        at = 2
        while at < len(lines):
            line = lines[at].strip()
            if line == END:
                return
            if not line:
                at += 1
                continue
            if not line.endswith("{"):
                raise FormatError(f"Line {at + 1} isn't the start of anything")
            block, after = _block(lines, at)
            block.text = "\n".join(lines[at:after])
            self._add(block)
            at = after
        raise FormatError("The end of the file is missing")

    def _add(self, block):
        if block.name == "Material":
            self.materials += map(_material, block.rows)
        elif block.name == "Object":
            self.solids.append(_solid(block))
        self.blocks.append(block)


def accepts(data):
    return bytes(data[: len(MAGIC) + 1]).rstrip(b"\r\n") == MAGIC


def _block(lines, start, deep=0):
    """A block that starts on a line, and the number of the line after it."""
    if deep > MOST_DEEP:
        raise FormatError("It has too many blocks in each other")
    name, *words = WORDS.findall(lines[start].strip()[:-1]) or [""]
    new = Block(name, words)
    at = start + 1
    while at < len(lines):
        line = lines[at].strip()
        if line == "}":
            return new, at + 1
        if line.endswith("{"):
            inside, at = _block(lines, at, deep + 1)
            new.blocks.append(inside)
            continue
        if line:
            new.rows.append(line)
            first, *rest = WORDS.findall(line) or [""]
            new.values.setdefault(first, rest)
        at += 1
    raise FormatError(f"The end of the {name or 'block'} that starts on line {start + 1} is missing")


def unquoted(word):
    return word[1:-1] if len(word) > 1 and word[0] == word[-1] == '"' else word


def _number(word):
    try:
        value = float(word)
    except ValueError:
        raise FormatError(f"{word[:40]!r} isn't a number") from None
    if not math.isfinite(value):
        raise FormatError("A number isn't finite")
    return value


def _material(row):
    words = WORDS.findall(row) or [""]
    parts = dict(PARTS.findall(row))
    colour = [_number(word) for word in parts.get("col", "1 1 1 1").split()]
    if len(colour) < 4:
        raise FormatError("The colour of a material should have four numbers")
    return Material(unquoted(words[0]), tuple(colour[:3]), colour[3], unquoted(parts.get("tex", "")), row)


def _solid(block):
    points, faces = block.find("vertex"), block.find("face")
    places = []
    for row in points.rows if points else []:
        place = tuple(map(_number, row.split()))
        if len(place) != 3:
            raise FormatError("A corner should have three numbers")
        places.append(place)
    found = []
    for row in faces.rows if faces else []:
        parts = dict(PARTS.findall(row))
        corners = [_whole(word) for word in parts.get("V", "").split()]
        if any(not 0 <= corner < len(places) for corner in corners):
            raise FormatError(f"A face has a corner that isn't one of the {len(places)} there are")
        found.append(Face(corners, _whole(parts["M"]) if "M" in parts else None, row, _spots(parts, corners)))
    return Solid(unquoted(block.words[0]) if block.words else "", places, found, block)


def _spots(parts, corners):
    """The file has them from the top left."""
    values = [_number(word) for word in parts.get("UV", "").split()]
    return (
        [(u, 1 - v) for u, v in zip(values[::2], values[1::2], strict=True)] if len(values) == 2 * len(corners) else []
    )


def _whole(word):
    try:
        return int(word)
    except ValueError:
        raise FormatError(f"{word[:40]!r} isn't a whole number") from None
