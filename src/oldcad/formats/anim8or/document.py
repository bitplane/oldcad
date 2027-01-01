"""The text of an Anim8or file, which is chunks inside other chunks.

A chunk is a name with what's in it between curly brackets: numbers, words, lists in round brackets, and more chunks.
"""

import re
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat
from oldcad.shared.beside import nothing

START = re.compile(rb'\s*(?:/\*.{0,1000}?\*/\s*)*header\s*\{\s*version\s*\{\s*"[^"]{0,40}"\s*\}', re.DOTALL)
TOKEN = re.compile(
    r"""\s+ | /\*.*?\*/ | //[^\n]*
    | (?P<word>L?"(?:\\.|[^"\\])*")
    | (?P<mark>[{}()])
    | (?P<plain>[^\s{}()"]+)
    | (?P<wrong>.)""",
    re.DOTALL | re.VERBOSE,
)
NUMBER = re.compile(r"[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d{1,3})?\Z")
ESCAPE = re.compile(r"\\([0-7]{3}|.)", re.DOTALL)
FURTHEST = 1e12
DEEPEST = 100  # chunks inside chunks


@dataclass
class Chunk:
    name: str
    items: list = field(default_factory=list)  # numbers, words, lists and other chunks, in their order
    start: int = field(default=0, compare=False)  # where it is in the text
    end: int = field(default=0, compare=False)

    @property
    def chunks(self):
        return [item for item in self.items if isinstance(item, Chunk)]

    @property
    def values(self):
        """What's in it that isn't another chunk."""
        return [item for item in self.items if not isinstance(item, Chunk)]

    def find(self, name):
        """The first chunk in it with a name, or None."""
        return next((item for item in self.chunks if item.name == name), None)

    def every(self, name):
        return [item for item in self.chunks if item.name == name]

    def value(self, name, default=None):
        """The first thing in one of its chunks, if that's the same kind of thing as the default."""
        found = self.find(name)
        value = found.values[0] if found and found.values else None
        kinds = (int, float) if isinstance(default, (int, float)) else type(default)
        return value if value is not None and isinstance(value, kinds) else default

    def numbers(self, name, count):
        """The numbers in one of its chunks, or None if there aren't that many. They can be in a list."""
        found = self.find(name)
        values = found.values if found else []
        if len(values) == 1 and isinstance(values[0], list):
            values = values[0]
        good = len(values) >= count and all(isinstance(value, (int, float)) for value in values[:count])
        return tuple(values[:count]) if good else None

    @property
    def title(self):
        """The word that a chunk like an object or a material starts with."""
        values = self.values
        return values[0] if values and isinstance(values[0], str) else ""


@dataclass
class Document:
    text: str  # all of it, with a letter for each byte
    chunks: list
    problem: str = ""
    beside: object = field(default=nothing, repr=False, compare=False)  # finds the files of its pictures

    @classmethod
    def parse(cls, data, tolerant=False):
        """Everything in a file. A damaged one raises FormatError, or a tolerant read gives what there is."""
        data = bytes(data)
        if not accepts(data):
            raise UnknownFormat("This isn't an Anim8or file")
        text = data.decode("latin-1")
        chunks, problem = _parse(text)
        if problem and not tolerant:
            raise FormatError(problem)
        return cls(text, chunks, problem)

    def to_bytes(self):
        return self.text.encode("latin-1")

    def every(self, name):
        return [chunk for chunk in self.chunks if chunk.name == name]


def accepts(data):
    """Whether it starts with the version of the program, as all of its files do."""
    return bool(START.match(bytes(data[:5000])))


def _parse(text):
    """The chunks of a file, and what's wrong with it."""
    root = Chunk("")
    inside, lists = [root], []
    for found in TOKEN.finditer(text):
        kind = found.lastgroup
        if kind is None:
            continue
        token = found.group()
        here = lists[-1] if lists else inside[-1].items
        if kind == "word":
            here.append(_unescaped(token))
        elif kind == "plain":
            here.append(_Name(token, found.start()) if not NUMBER.match(token) else _number(token))
        elif token == "{":
            if lists or not here or not isinstance(here[-1], _Name):
                return root.chunks, "There's a bracket with no name before it"
            if len(inside) > DEEPEST:
                return root.chunks, "There are too many things inside each other"
            name = here.pop()
            here.append(Chunk(str(name), start=name.start, end=len(text)))
            inside.append(here[-1])
        elif token == "}":
            if lists or len(inside) == 1:
                return root.chunks, "There's a bracket too many"
            inside.pop().end = found.end()
        elif token == "(":
            if len(lists) > DEEPEST:
                return root.chunks, "There are too many things inside each other"
            here.append([])
            lists.append(here[-1])
        elif token == ")":
            if not lists:
                return root.chunks, "There's a bracket too many"
            lists.pop()
        else:
            return root.chunks, "There's a word without an end"
    return root.chunks, "The file is cut short" if len(inside) > 1 or lists else ""


class _Name(str):
    """A word without quotes, which is the name of a chunk if a bracket comes after it."""

    __slots__ = ("start",)

    def __new__(cls, text, start):
        made = super().__new__(cls, text)
        made.start = start
        return made


def _number(text):
    value = float(text)
    if abs(value) > FURTHEST:
        return FURTHEST if value > 0 else -FURTHEST
    return int(value) if text.lstrip("-+").isdigit() else value


def _unescaped(word):
    """A word without its quotes. Letters that aren't ASCII are three octal digits."""

    def letter(found):
        code = found.group(1)
        return chr(int(code, 8)) if len(code) == 3 else code

    return ESCAPE.sub(letter, word[word.index('"') + 1 : -1])
