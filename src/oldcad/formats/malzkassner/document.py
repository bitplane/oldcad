"""Takes a Malz++Kassner CAD file (TVG 4.x) apart, and puts it back together.

It's text: a line that says what it is, then sections such as `=LAYER=;`, each with an `=END=;`. In those,
rows have commas between their fields and end with a semicolon. A number that's 0 is left out. Texts have
quotes around them and the letters of Windows, and can have commas and semicolons in them.

Everything is kept as it was written, so what hasn't changed goes back the same.
"""

import io
import math
import re
import zipfile
import zlib
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

HEADS = ("Malz++Kassner TVG 4.50;", "TommySoftware TVG 4.20;", "TommySoftware TVG 4.00;")
STARTS = tuple(head.encode("ascii") for head in HEADS)
ZIP = b"PK\x03\x04"  # The program can also pack a drawing
MOST = 256 << 20  # bytes in a packed one
ENCODING = "latin-1"  # which has a letter for every byte, so nothing's lost on the way
OBJECTS, BLOCKS = "OBJECT", "BLOCK"
INSERT, BLOCK, END = "INS", "BLK", "END"
MOST_FAR = 1e12  # millimetres
LAST = "999"  # the number of the row that ends an object, or a list of them
NUMBER = re.compile(r"-?(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?")
QUOTED = r'"[^"\\]*(?:\\.[^"\\]*)*"'
ROW = re.compile(rf'\s*(?:\|([^|\r\n]*)\||([^";|]*(?:{QUOTED}[^";|]*)*);)', re.DOTALL)
FIELD = re.compile(rf"\s*({QUOTED}|[^,\"]*)\s*(,|$)", re.DOTALL)
SPACE = re.compile(r"\s*")
NEW_LINE = "\xb6"  # what the program has for one in a text


def accepts(data):
    """Whether it's a drawing or a library of this program, going by its first line."""
    if data.startswith(ZIP):
        try:
            return _unpacked(data, 64).startswith(STARTS)
        except FormatError:
            return False
    return data.startswith(STARTS)


def _unpacked(data, most=MOST):
    """The first bytes of the only file in an archive."""
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            files = archive.infolist()
            if len(files) != 1:
                raise FormatError("An archive that isn't a drawing")
            if files[0].flag_bits & 1:
                raise FormatError("The drawing has a password")
            with archive.open(files[0]) as packed:
                return packed.read(most)
    except (zipfile.BadZipFile, zlib.error, EOFError, NotImplementedError, OSError, ValueError, RuntimeError) as error:
        raise FormatError("The drawing is packed, and that's damaged") from error


def number(text):
    """The number in a field, which is 0 if there's nothing in it."""
    if not text:
        return 0
    if not NUMBER.fullmatch(text):
        raise FormatError(f"There's no number where there should be one: {text[:20]}")
    found = float(text)
    if not math.isfinite(found):
        raise FormatError("A number is far too big")
    return found


def number_or(row, place, usual):
    """The number at a place in a row, or the usual one if there's none."""
    return number(row[place]) if len(row) > place and row[place] else usual


def finite(*fields, most=MOST_FAR):
    """The numbers in fields that say where something is or how big, if they make sense."""
    found = tuple(map(number, fields))
    if any(abs(value) > most for value in found):
        raise FormatError("Something is far too far away or too big")
    return found


def whole(text):
    found = number(text)
    if found != int(found):
        raise FormatError(f"A number should be whole: {text[:20]}")
    return int(found)


def colour(text):
    """The red, green and blue in a field like 1/.5/, from 0 to 255. Nothing at all is black."""
    parts = text.split("/") if text else [""] * 3
    if len(parts) != 3:
        raise FormatError(f"There's no colour where there should be one: {text[:20]}")
    return tuple(round(255 * min(1, max(0, number(part)))) for part in parts)


def colour_of(rgb):
    """The field for a red, green and blue from 0 to 255."""
    return "/".join(written(round(part / 255, 3)) for part in rgb)


def letters(text):
    """What a text in quotes says."""
    if len(text) < 2 or text[0] != '"' or text[-1] != '"':
        raise FormatError(f"There's no text where there should be one: {text[:20]}")
    plain = re.sub(r"\\(.)", r"\1", text[1:-1], flags=re.DOTALL)
    found = []
    for letter in plain:
        try:
            found.append(letter.encode(ENCODING).decode("cp1252"))
        except UnicodeDecodeError:
            found.append(letter)  # one of the five that Windows doesn't have
    return "".join(found)


def quoted(text):
    """A text as it is in a file, with a question mark for any letter that Windows doesn't have."""
    found = []
    for letter in text:
        try:
            found.append(letter.encode("cp1252"))
        except UnicodeEncodeError:
            found.append(letter.encode(ENCODING) if "\x7f" < letter < "\xa0" else b"?")
    plain = b"".join(found).decode(ENCODING)
    return '"' + plain.replace("\\", "\\\\").replace('"', '\\"') + '"'


def written(value):
    """A number as the program writes it, with up to 13 figures and no 0 before the point."""
    text = f"{value:.13g}"
    if float(text) == 0:
        return ""
    text, power, size = text.partition("e")
    if power:
        return f"{text}e{size[0]}{size[1:].rjust(3, '0')}"
    return text[1:] if text.startswith("0.") else text


def fields(row):
    """The parts of a row between its commas."""
    found, place = [], 0
    while True:
        part = FIELD.match(row, place)
        if not part:
            raise FormatError(f"A row can't be read: {row[:20]}")
        found.append(part[1].rstrip())
        place = part.end()
        if not part[2]:
            return found


def tag(row):
    """The number that says what a row of an object is, or 0."""
    return int(row[1]) if len(row) > 2 and not row[0] and row[1].isdecimal() and len(row[1]) < 9 else 0


def rows_of(text):
    """The rows in part of a file, each as a list of its fields."""
    found, place = [], 0
    while part := ROW.match(text, place):
        if part[2] is not None:
            found.append(fields(part[2]))
        place = part.end()
    if text[place:].strip():
        raise FormatError(f"A row can't be read: {text[place:].strip()[:20]}")
    return found


@dataclass
class Record:
    """An object, a copy of a block, or a block with the objects that are in it."""

    kind: str  # such as Line
    text: str
    members: list = field(default_factory=list)
    end: str = ""  # what comes after those

    @property
    def rows(self):
        return rows_of(self.text)

    def written(self):
        return self.text + "".join(member.written() for member in self.members) + self.end


class Parts:
    """What's in the rows of an object: how it looks, its points, and what else there is."""

    def __init__(self, rows):
        first = (*rows[0], *[""] * 12)
        self.look = first[2:9]
        self.layer = whole(first[10])
        self.tagged = []  # the points, each with its number
        self.ways = []  # 1 if an arc goes anticlockwise, and -1 if it's clockwise
        self.bends = []  # the same for an arc between two points, with how far its middle is from the line between them
        self.texts = []
        self.font = ()
        self.style = ()  # what comes after the font: how the text looks, and then its sizes and settings
        self.others = {}
        for row in rows[1:]:
            number = tag(row)
            if row[2:4] == ["3", "1"]:
                self.tagged.append((number, finite(row[4], row[5])))
            elif number == 101:
                self.ways.append(number_or(row, 4, 1))
            elif number == 102:
                self.bends.append((number_or(row, 4, 1), number_or(row, 5, 0)))
            elif number == 110:
                self.texts.append(letters(row[4]))
            elif number in (225, 235, 236):
                self.font, self.style = row[4:8], row[8:]
            else:
                self.others[number] = row

    @property
    def points(self):
        return [point for _, point in self.tagged]

    def row(self, number):
        if number not in self.others:
            raise FormatError("Part of an object is missing")
        return self.others[number]


@dataclass
class Section:
    name: str
    text: str
    records: list = field(default_factory=list)
    end: str = ""

    @property
    def rows(self):
        """What's in a section that doesn't have objects."""
        return rows_of(self.text)[1:-1]

    def written(self):
        return self.text + "".join(record.written() for record in self.records) + self.end


@dataclass
class Document:
    head: str = HEADS[0] + "\r\n\r\n"
    sections: list = field(default_factory=list)
    problem: str = ""
    packed: bytes | None = field(default=None, repr=False)  # the file, if it was a packed one

    @classmethod
    def parse(cls, data, tolerant=False):
        """Read a file. What can't be read of it is still kept, for a tolerant one."""
        if not accepts(data):
            raise UnknownFormat("Not a drawing from Malz++Kassner CAD")
        packed = data if data.startswith(ZIP) else None
        if packed:
            data = _unpacked(data, MOST + 1)
            if len(data) > MOST:
                raise FormatError("The drawing is too big to unpack")
        found = _Reader(data.decode(ENCODING)).run()
        if found.problem and not tolerant:
            raise FormatError(found.problem)
        found.packed = packed
        return found

    def section(self, name):
        """The first section with a name, or None."""
        return next((section for section in self.sections if section.name == name), None)

    def rows(self, name):
        section = self.section(name)
        return section.rows if section else []

    def records(self, name):
        section = self.section(name)
        return section.records if section else []

    def to_bytes(self):
        text = self.head + "".join(section.written() for section in self.sections)
        data = text.encode(ENCODING)
        if self.packed and _unpacked(self.packed) == data:
            return self.packed
        return data


class _Reader:
    def __init__(self, text):
        self.text = text
        self.place = 0

    def next(self):
        """The next row or name, and where it starts and ends."""
        found = ROW.match(self.text, self.place)
        if not found:
            left = self.text[self.place :].strip()
            raise FormatError(f"A row can't be read: {left[:20]}" if left else "The drawing is cut short")
        self.place = found.end()
        # The space after it is part of it too.
        self.place = SPACE.match(self.text, self.place).end()
        return found

    def run(self):
        self.next()
        document = Document(self.text[: self.place])
        done = self.place
        try:
            while True:
                name = self.next()[2] or ""
                if not re.fullmatch(r"=\w+=", name):
                    raise FormatError(f"There's no section where there should be one: {name[:20]}")
                name = name.strip("=")
                section = Section(name, "")
                document.sections.append(section)
                if name == "EXIT":
                    break
                if name in (OBJECTS, BLOCKS):
                    section.text = self.text[done : self.place]
                    done = self.place
                    self.objects(section)
                    done = self.place - len(section.end)
                while (self.next()[2] or "") != "=END=":
                    pass
                self.fill(section, done)
                done = self.place
            self.fill(section, done, len(self.text))
        except FormatError as error:
            document.problem = str(error)
            written = document.head + "".join(section.written() for section in document.sections)
            left = self.text[len(written) :]
            if document.sections:
                document.sections[-1].end += left
            else:
                document.head += left
        return document

    def fill(self, section, start, end=None):
        """Give a section the text that's left for it, which comes after its objects if it has some."""
        text = self.text[start : end or self.place]
        if section.text:
            section.end = text
        else:
            section.text = text

    def objects(self, section):
        """The objects of a section, or its blocks."""
        while True:
            start = self.place
            kind = self.next()[1]
            if kind == END:
                section.end = self.text[start : self.place]
                return
            record = self.object(kind, start)
            section.records.append(record)
            if kind != BLOCK:
                continue
            while True:
                start = self.place
                found = self.next()
                if found[1] is None:
                    record.end = self.text[start : self.place]
                    if _is_last(found[2]):
                        break
                    raise FormatError("Something in a block can't be read")
                record.members.append(self.object(found[1], start))

    def object(self, kind, start):
        if kind is None or kind != INSERT and kind != BLOCK and not kind.startswith("OBJ "):
            raise FormatError(f"There's no object where there should be one: {str(kind)[:20]}")
        while True:
            found = self.next()
            if found[2] is None:
                raise FormatError("An object doesn't have an end")
            if _is_last(found[2]):
                return Record(kind.removeprefix("OBJ "), self.text[start : self.place])


def _is_last(row):
    return row.split(",", 2)[1:2] == [LAST]
