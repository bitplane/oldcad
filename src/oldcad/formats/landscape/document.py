"""The text of a 3D Landscape file, as it's stored.

After its first line, a file has three blocks of settings and then one for each item, which starts with its number and
what kind of item it is. A block has a name and a value on each line, and the doors and so on of a house are blocks in
the one for the house. Places and lengths are in feet, with y going up, and are kept to a 4096th.
"""

import math
import re
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

MAGIC = b"Landscape 1.0"
START = re.compile(rb"Landscape 1\.0(\r?\n)<\r?\n\t[A-Z]+:\t")
HEAD = re.compile(r"(\d{1,9})\t(.+)")
NUMBER = re.compile(r"-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?")
STEPS = 4096  # in a foot, or in whatever else a number is of
SETTINGS = 3  # blocks before the items: how it's shown, the place, and the ground
VIEW, SITE, GROUND = range(SETTINGS)
MOST_ITEMS = 200000
DEEPEST = 20  # blocks in blocks


@dataclass
class Block:
    """Some settings, or an item. What's on its lines is kept as it is."""

    number: int | None = None
    kind: str = ""
    lines: list = field(default_factory=list)  # pairs of a name and a value
    items: list = field(default_factory=list)  # which are attached to this one, and come after its lines

    def words(self, name):
        return next((value for key, value in self.lines if key == name), "")

    def numbers(self, name, count=None):
        """The numbers on a line, or an empty list if there aren't as many as there should be, or any is no use."""
        words = self.words(name)
        words = words.partition(": ")[2] if words.startswith("[") else words
        found = [float(number) for number in NUMBER.findall(words)]
        if count is not None and len(found) != count or not all(map(math.isfinite, found)):
            return []
        return found

    def number_of(self, name, usual=0):
        found = self.numbers(name, 1)
        return found[0] if found else usual

    def points(self, name):
        """The points of a list, which starts with how many there are."""
        values = self.numbers(name)
        return list(zip(values[::2], values[1::2], strict=True)) if len(values) % 2 == 0 else []

    def changed(self, **values):
        """A copy with other values on some lines, which has them in the same order."""
        lines = [(name, values.get(name, value)) for name, value in self.lines]
        return Block(self.number, self.kind, lines, self.items)


def plain(value):
    """A number as the program writes it."""
    text = f"{round(value * STEPS) / STEPS:.6f}".rstrip("0").rstrip(".")
    return "0" if text == "-0" else text


def point_text(point):
    return f"<{plain(point[0])}, {plain(point[1])}>"


def points_text(points):
    return f"[{len(points)}: {', '.join(map(point_text, points))}]"


@dataclass
class Document:
    settings: list  # the three blocks
    items: list = field(default_factory=list)
    newline: str = "\n"
    rest: str = ""  # anything after the last item
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        start = START.match(data)
        if not start:
            raise UnknownFormat("Not a 3D Landscape drawing")
        newline = start[1].decode()
        document = cls([], newline=newline)
        try:
            # Five bytes have no letter in Windows, and the surrogates bring them back as they were.
            text = data.decode("cp1252", "surrogateescape")
            document.read(text.split(newline)[1:])
        except FormatError as error:
            document.problem = str(error)
        if document.problem and not tolerant:
            raise FormatError(document.problem)
        while len(document.settings) < SETTINGS:
            document.settings.append(Block())
        return document

    def read(self, lines):
        inside, head, count = [], None, 0
        for place, line in enumerate(lines):
            if line == "<":
                block = Block(*head) if head else Block()
                if head:
                    (inside[-1] if inside else self).items.append(block)
                elif inside or len(self.settings) == SETTINGS:
                    raise FormatError("There's something in the file that isn't an item")
                else:
                    self.settings.append(block)
                inside.append(block)
                head, count = None, count + 1
                if count > MOST_ITEMS or len(inside) > DEEPEST:
                    raise FormatError("There's too much in the file")
                continue
            if head:
                break
            if line == ">" and inside:
                inside.pop()
                continue
            if inside and line.startswith("\t") and ":\t" in line and not inside[-1].items:
                inside[-1].lines.append(tuple(line[1:].split(":\t", 1)))
                continue
            head = HEAD.fullmatch(line)
            if head and len(self.settings) == SETTINGS:
                head = int(head[1]), head[2]
                continue
            if inside or len(self.settings) < SETTINGS or any(lines[place:]):
                break
            self.rest = self.newline.join(lines[place:])
            return
        raise FormatError("The file is cut short, or damaged")

    def to_bytes(self):
        lines = [MAGIC.decode()]
        for block in self.settings:
            _write(block, lines)
        for item in self.items:
            _write(item, lines)
        text = self.newline.join([*lines, self.rest])
        return text.encode("cp1252", "surrogateescape")


def _write(block, lines):
    if block.number is not None:
        lines.append(f"{block.number}\t{block.kind}")
    lines.append("<")
    lines += [f"\t{name}:\t{value}" for name, value in block.lines]
    for item in block.items:
        _write(item, lines)
    lines.append(">")


def accepts(data):
    """Whether it's a garden, from the start of it."""
    return bool(START.match(data))
