"""The lines of an XTrkCad plan, which is a text.

Every object starts with a line that says what it is. What it's made of comes after that, each on a line that starts
with a tab, up to an END. Each record keeps its own lines, so what hasn't changed is written as it was.
"""

import re
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

MAGIC = b"#XTrkCad Version:"
NEWEST = 4  # version of the file, which 1.1.2 writes. It opens older ones
DAMAGED = "The file is damaged, so some of it is missing"
LETTERS = "cp1252"
LAYERS = 32  # that there's a bit for
FURTHEST = 1e7  # inches that something can be from 0
MOST = 1 << 31  # that a whole number can be

STRAIGHT, CURVE, JOINT, TURNTABLE, TURNOUT = "STRAIGHT", "CURVE", "JOINT", "TURNTABLE", "TURNOUT"
STRUCTURE, DRAW, TEXT, NOTE, EDGE = "STRUCTURE", "DRAW", "TEXT", "NOTE", "TABLEEDGE"
TRACKS = STRAIGHT, CURVE, JOINT, TURNTABLE, TURNOUT
HEADER = "VERSION", "TITLE1", "TITLE2", "ROOMSIZE", "SCALE", "LAYERS"

# What's in the first line of each object: i is a whole number, f is any number and s is some text. "-" is always 0.
_TRACK = "i:id i:layer i:- i:- i:- s:scale i:visible"
RECORDS = {
    STRAIGHT: _TRACK,
    CURVE: f"{_TRACK} f:x f:y f:radius",
    TURNTABLE: f"{_TRACK} f:x f:y f:radius",
    JOINT: f"{_TRACK} f:first f:last f:radius f:length i:flip i:negate i:s_curve f:x f:y f:angle",
    TURNOUT: f"{_TRACK} f:x f:y f:angle s:name",
    STRUCTURE: "i:id i:layer i:- i:- i:- i:visible f:x f:y f:angle s:name",
    DRAW: "i:id i:layer i:- i:- i:- f:x f:y f:angle",
    TEXT: "i:id i:layer i:- i:- i:- f:x f:y s:text i:size",
    EDGE: "i:id i:layer i:- i:- i:- f:x f:y f:x2 f:y2",
    NOTE: "i:id i:layer i:- i:- f:x f:y i:length",
}
# And in the lines below it.
END, JOINED, PATH = "E", "T", "P"
LINE, ARC, TRACK_LINE, TRACK_ARC = "L", "A", "S", "C"
STROKES = LINE, ARC, TRACK_LINE, TRACK_ARC
_STROKE, _ROUND = "i:colour i:width f:x f:y f:x2 f:y2", "i:colour i:width f:radius f:x f:y f:start f:sweep"
PARTS = {
    END: "f:x f:y f:angle",
    JOINED: "i:other f:x f:y f:angle",
    LINE: _STROKE,
    TRACK_LINE: _STROKE,
    ARC: _ROUND,
    TRACK_ARC: _ROUND,
}
# A library has tracks and structures to put in plans, which have a scale and a name, and are all at 0.
CONTENTS = "CONTENTS"  # what the name of a library comes after
PIECE = "s:scale s:name"
_LIBRARY = re.compile(
    rb'(?:(?:#[^\n]*|CONTENTS [^\n]*|\s*)\n)*(?:TURNOUT|STRUCTURE) +[^\s"]+ +"[^\n]*"[ \r]*\n[\t ]+[A-Z] '
)
_TOKEN = re.compile(r'"(?:[^"]|"")*"|[^\s"]+')
_LINE = re.compile(rb"[^\n]*\n|[^\n]+")


def accepts(data):
    return is_plan(data) or is_library(data)


def is_library(data):
    return _LIBRARY.match(data) is not None


def is_plan(data):
    return data[: len(MAGIC)] == MAGIC and re.search(rb"^VERSION +\d", data[:1000], re.MULTILINE) is not None


def tokens(text):
    return _TOKEN.findall(text)


def unquoted(token):
    return token[1:-1].replace('""', '"') if token.startswith('"') else token


def quoted(text):
    return '"' + text.replace('"', '""') + '"'


def _fields(spec, text):
    found, names = tokens(text), spec.split()
    if len(found) != len(names):
        raise FormatError(DAMAGED)
    values = {}
    for name, token in zip(names, found, strict=True):
        kind, _, name = name.partition(":")
        values[name] = unquoted(token) if kind == "s" else _number(token, kind)
    return values


def _number(token, kind):
    try:
        value = int(token) if kind == "i" else float(token)
    except ValueError:
        raise FormatError(DAMAGED) from None
    if not (abs(value) <= (MOST if kind == "i" else FURTHEST)):
        raise FormatError(DAMAGED)
    return value


@dataclass
class Part:
    """A line below the first one of an object: one end of a track, a stroke, or a way through a turnout."""

    kind: str
    values: dict

    def __getitem__(self, name):
        return self.values[name]


@dataclass
class Record:
    kind: str
    lines: list  # of bytes, as they are in the file
    values: dict = field(default_factory=dict)
    parts: list = field(default_factory=list)
    text: str = ""  # of a note
    known: bool = True

    def __getitem__(self, name):
        return self.values[name]

    def of(self, *kinds):
        return [part for part in self.parts if part.kind in kinds]

    @property
    def ends(self):
        return [(part["x"], part["y"]) for part in self.of(END, JOINED)]


@dataclass
class Document:
    data: bytes = field(default=b"", repr=False)
    head: list = field(default_factory=list)  # lines of bytes, before the objects
    records: list = field(default_factory=list)
    version: int = NEWEST
    titles: tuple = ("", "")
    room: tuple | None = None  # inches, or None for some objects that were exported on their own
    scale: str = ""
    mask: int = -1  # with a bit for each layer that shows
    current: int = 0
    library: bool = False  # of pieces for plans
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not an XTrkCad 1 plan, or a library for them")
        found = (_Parser if is_plan(data) else _LibraryParser)(data).run()
        if found.problem and not tolerant:
            raise FormatError(found.problem)
        return found

    def shows(self, layer):
        return bool(self.mask >> layer & 1)

    def to_bytes(self):
        lines = [*self.head, *(line for record in self.records for line in record.lines), b"END\r\n"]
        return b"".join(line if line.endswith(b"\n") else line + b"\r\n" for line in lines)


class _Parser:
    def __init__(self, data):
        self.found = Document(data)
        self.lines = _LINE.findall(data)
        self.at = 0

    def run(self):
        self.header()
        found = self.found
        if found.version > NEWEST:
            raise UnknownFormat(f"It's from a newer XTrkCad, with version {found.version} of its files")
        while self.at < len(self.lines):
            text = self.line()
            if text.rstrip() == "END":
                return found
            if not text.strip():
                self.at += 1
                continue
            try:
                found.records.append(self.record())
            except FormatError:
                found.problem = DAMAGED
                self.skip()
        found.problem = DAMAGED  # as it hasn't got an end
        return found

    def line(self):
        return self.lines[self.at].rstrip(b"\r\n").decode(LETTERS, "replace")

    def header(self):
        found = self.found
        while self.at < len(self.lines):
            word, _, rest = self.line().partition(" ")
            if self.at > 1 and word and word not in HEADER:
                break
            try:
                self.setting(word, rest)
            except FormatError:
                found.problem = DAMAGED
            found.head.append(self.lines[self.at])
            self.at += 1

    def setting(self, word, rest):
        found = self.found
        if word == "VERSION":
            found.version = _fields("i:version", " ".join(tokens(rest)[:1]))["version"]
        elif word in ("TITLE1", "TITLE2"):
            found.titles = (rest, found.titles[1]) if word == "TITLE1" else (found.titles[0], rest)
        elif word == "ROOMSIZE":
            values = _fields("f:wide s:x f:high", rest)
            found.room = values["wide"], values["high"]
        elif word == "SCALE":
            found.scale = rest.strip()
        elif word == "LAYERS":
            values = _fields("i:mask i:current", rest)
            found.mask, found.current = values["mask"], values["current"]

    def skip(self):
        """Go on to the next object after a damaged one."""
        while self.at < len(self.lines) and not re.match(rb"[A-Z]", self.lines[self.at]):
            self.at += 1

    def record(self):
        first, text = self.at, self.line()
        self.at += 1
        kind, _, rest = text.partition(" ")
        found = Record(kind.strip(), [])
        kind = found.kind
        if not re.fullmatch("[A-Z][A-Z0-9]*", kind):
            raise FormatError(DAMAGED)
        try:
            if kind not in RECORDS:
                raise FormatError(DAMAGED)
            found.values = self.values(kind, rest)
            if not 0 <= found["layer"] < LAYERS:
                raise FormatError(DAMAGED)
        except FormatError:
            # Older versions have other things in some of them, and the registered program has more kinds.
            if kind in RECORDS and self.found.version == NEWEST and not (kind == NOTE and rest.startswith("MAIN")):
                raise
            found.known, found.values = False, {}
        if kind == NOTE:
            self.note(found, rest)
        elif kind not in (TEXT, EDGE):
            self.parts(found)
        found.lines = self.lines[first : self.at]
        return found

    def values(self, kind, rest):
        return _fields(RECORDS[kind], rest)

    def note(self, found, rest):
        """The words of a note, whose length counts one letter for the end of each line."""
        last = tokens(rest)[-1:]
        left, words = _number(last[0], "i") if last else 0, []
        while left > 0 and self.at < len(self.lines):
            words.append(self.line())
            left -= len(words[-1]) + 1
            self.at += 1
        if self.at >= len(self.lines) or self.line().strip() != "END" or self.line() == "END":
            raise FormatError(DAMAGED)
        self.at += 1
        found.text = "\n".join(words)

    def parts(self, found):
        below = False
        while self.at < len(self.lines) and self.lines[self.at][:1] in (b"\t", b" "):
            below = True
            text = self.line().strip()
            self.at += 1
            if text == "END":
                break
            kind, _, rest = text.partition(" ")
            if not found.known:
                continue
            if kind == PATH:
                name, *numbers = tokens(rest) or [""]
                found.parts.append(Part(kind, {"name": unquoted(name), "way": [_number(one, "i") for one in numbers]}))
            elif kind in PARTS:
                found.parts.append(Part(kind, _fields(PARTS[kind], rest)))
            elif self.found.version == NEWEST:
                raise FormatError(DAMAGED)
            else:
                found.known = False
        else:
            if below or found.known:
                raise FormatError(DAMAGED)
        if found.known and found.kind in (STRAIGHT, CURVE, JOINT) and len(found.ends) != 2:
            raise FormatError(DAMAGED)
        if found.kind == JOINT and found.known and not found["radius"] * found["length"]:
            raise FormatError(DAMAGED)


class _LibraryParser(_Parser):
    """Goes through a library, which has nothing but pieces and remarks."""

    def run(self):
        found = self.found
        found.library = True
        while self.at < len(self.lines):
            first, text = self.at, self.line()
            word, _, rest = text.partition(" ")
            if word == CONTENTS and not found.titles[0]:
                found.titles = rest.strip(), ""
            if word == CONTENTS or not text.strip() or text.startswith("#"):
                self.at += 1
                continue
            try:
                found.records.append(self.record())
            except FormatError:
                found.problem = DAMAGED
                self.at = max(self.at, first + 1)
                self.skip()
        return found

    def values(self, kind, rest):
        if kind not in (TURNOUT, STRUCTURE):
            raise FormatError(DAMAGED)
        rest = re.sub(r'^(\S+ +)""(?=[^"\s])', r'\1"', rest)  # as two of the names that came with it start that way
        return {"layer": 0, "visible": 1, "x": 0, "y": 0, "angle": 0} | _fields(PIECE, rest)
