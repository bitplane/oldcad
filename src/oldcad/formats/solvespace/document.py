"""What's in a SolveSpace file, which is text with one value on each line.

There are groups, the requests that were made in them, the numbers that it solved for, and the entities and constraints
that came from those. At the end there's the solid that they make, as surfaces with the curves that trim them, or as
triangles.
"""

import math
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

MAGIC = b"\xb1\xb2\xb3SolveSpaceREVa"
KINDS = "Group", "Param", "Request", "Entity", "Constraint", "Style"
MOST_DEGREE = 3
TEXTS = "name", "str", "font", "comment", "impFile", "impFileRel"
IN_HEX = "color", "fillColor", "style", "disp.style", "textOrigin"


@dataclass
class Record:
    """A group, request, entity or anything else, with its values as the text that they are."""

    kind: str
    values: dict = field(default_factory=dict)

    @property
    def handle(self):
        return self.link("h")

    @property
    def type(self):
        return int(self.number("type"))

    def number(self, name, usual=0.0):
        return _number(self.values.get(name) or usual)

    def link(self, name):
        """The handle of something, or 0."""
        return _handle(self.values.get(f"{name}.v") or "0")

    def flag(self, name):
        return bool(self.number(name))

    def vector(self, name, axes="xyz"):
        return tuple(self.number(f"{name}.{axis}") for axis in axes)


@dataclass
class Trim:
    """Part of a curve along the edge of a surface."""

    curve: int
    backwards: bool
    start: tuple
    end: tuple


@dataclass
class Surface:
    """A Bézier surface, with the rows of points that pull on it, and how hard each one does."""

    handle: int
    colour: int
    degrees: tuple
    points: dict = field(default_factory=dict)  # by their place along each way
    weights: dict = field(default_factory=dict)
    trims: list = field(default_factory=list)


@dataclass
class Document:
    groups: list = field(default_factory=list)
    params: dict = field(default_factory=dict)
    requests: list = field(default_factory=list)
    entities: dict = field(default_factory=dict)
    constraints: list = field(default_factory=list)
    styles: dict = field(default_factory=dict)
    surfaces: list = field(default_factory=list)
    curves: dict = field(default_factory=dict)  # the points along each, by their handles
    triangles: list = field(default_factory=list)  # a face, a colour and three points
    data: bytes = b""
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("This isn't a SolveSpace file")
        new = cls(data=bytes(data))
        try:
            new._read(new.data[len(MAGIC) :].decode("cp1252", "replace"))
        except FormatError as error:
            if not tolerant:
                raise
            new.problem = str(error)
        return new

    def _read(self, text):
        record, surface, curve = None, None, None
        lines = iter(enumerate(text.split("\n"), 1))
        for number, line in lines:
            line = line.rstrip("\r")
            try:
                name, equals, value = line.partition("=")
                kind, dot, name = name.partition(".")
                if equals and dot and kind in KINDS:
                    if record is None or record.kind != kind:
                        record = Record(kind)
                    if value == "{":
                        for _, inside in lines:
                            if inside.strip() == "}":
                                break
                        else:
                            raise FormatError("A list has no end")
                    else:
                        name = name.replace(".v.", ".v")
                        record.values[name] = _checked(name, value)
                elif line.startswith("Add") and line[3:] in KINDS:
                    if record is None or record.kind != line[3:]:
                        raise FormatError("There's nothing to add")
                    self._add(record)
                    record = None
                elif line:
                    words = line.split()
                    if words[0] == "Surface":
                        surface = Surface(_handle(words[1]), _handle(words[2]), (_degree(words[4]), _degree(words[5])))
                    elif words[0] == "SCtrl":
                        place = int(words[1]), int(words[2])
                        surface.points[place] = _point(words[3:6])
                        surface.weights[place] = _number(words[7])
                    elif words[0] == "TrimBy":
                        ends = _point(words[3:6]), _point(words[6:9])
                        surface.trims.append(Trim(_handle(words[1]), words[2] == "1", *ends))
                    elif words[0] == "AddSurface":
                        self._add_surface(surface)
                        surface = None
                    elif words[0] == "Curve":
                        curve = _handle(words[1])
                        self.curves[curve] = []
                    elif words[0] == "CurvePt":
                        self.curves[curve].append(_point(words[2:5]))
                    elif words[0] == "Triangle":
                        points = [_point(words[at : at + 3]) for at in (3, 6, 9)]
                        self.triangles.append((_handle(words[1]), _handle(words[2]), points))
                    elif words[0] not in ("CCtrl", "AddCurve"):
                        raise FormatError(f"{words[0][:40]!r} isn't known")
            except (ValueError, IndexError, KeyError, AttributeError, FormatError) as error:
                raise FormatError(f"Line {number} can't be read: {error}") from None
        if record or surface:
            raise FormatError("The end of the file is missing")
        if not self.groups:
            raise FormatError("It has no groups")

    def _add(self, record):
        if record.kind == "Param":
            self.params[record.handle] = record.number("val")
        elif record.kind in ("Entity", "Style"):
            {"Entity": self.entities, "Style": self.styles}[record.kind][record.handle] = record
        else:
            {"Group": self.groups, "Request": self.requests, "Constraint": self.constraints}[record.kind].append(record)

    def _add_surface(self, surface):
        across, along = surface.degrees
        if len(surface.points) != (across + 1) * (along + 1) or min(surface.weights.values()) <= 0:
            raise FormatError("A surface doesn't have all its points")
        self.surfaces.append(surface)


def accepts(data):
    return bytes(data[: len(MAGIC)]) == MAGIC


def _checked(name, value):
    """A value, if it's one that what it's called can have."""
    if value and name not in TEXTS:
        (_handle if name.endswith(".v") or name in IN_HEX else _number)(value)
    return value


def _number(text):
    value = float(text)
    if not math.isfinite(value):
        raise FormatError("A number isn't finite")
    return value


def _handle(text):
    return int(text, 16)


def _degree(text):
    value = int(text)
    if not 1 <= value <= MOST_DEGREE:
        raise FormatError(f"A surface can't have a degree of {value}")
    return value


def _point(words):
    x, y, z = map(_number, words)
    return x, y, z
