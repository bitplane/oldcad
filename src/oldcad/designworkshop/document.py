"""The text in a DesignWorkshop model, as it is in the file.

It's all lines of text, where most are a word, a colon and a value. Empty lines can be anywhere. x goes to the east,
y to the south and z up.
"""

import math
import re
from dataclasses import dataclass, field

from oldcad.errors import FormatError

KINDS = "Cube", "Extrusion", "Polyhedron", "Polyline"
OPENINGS = "Opening", "PolyOpening"
GROUP, VIEW, PHASES, PHASE, MATERIAL, CURRENT = "Group", "View", "numPhases", "Phase", "Material", "CurrPhase"
COUNT = "//\tNumber of Objects:"
VERSIONS = 2, 4
START = re.compile(rb"\d{1,2}(\r\n|\r|\n)//\t[^\r\n]*(\r\n|\r|\n)//\tNumber of Objects:")
LONGEST_PATH = 2000
HALF, SLASH = "\N{VULGAR FRACTION ONE HALF}", "\N{FRACTION SLASH}"  # the one letter seen that isn't as on a Macintosh
SWAPPED = str.maketrans({HALF: SLASH, SLASH: HALF})


def accepts(data):
    """Whether it starts like a model."""
    return bool(START.match(data[:LONGEST_PATH]))


def decoded(data):
    return data.decode("mac_roman").translate(SWAPPED)


def encoded(text):
    return text.translate(SWAPPED).encode("mac_roman", "replace")


@dataclass
class Opening:
    """A hole through a solid. The first half of its corners are on one face, and the others on the second."""

    kind: str
    faces: tuple
    points: list


@dataclass
class Solid:
    """Anything that's drawn. One without faces is only lines."""

    kind: str
    phase: int = 1
    material: int = 0
    name: str = ""
    colour: tuple = (0, 0, 0)  # each up to 65535
    points: list = field(default_factory=list)
    edges: list = field(default_factory=list)
    faces: list = field(default_factory=list)
    openings: list = field(default_factory=list)
    turn: tuple = ()  # nine numbers, for which way its own sides go if it was turned. The corners are turned already
    lines: list | None = field(default=None, repr=False, compare=False)  # its text, if it came from a file


@dataclass
class Group:
    count: int  # how many of the things before it are in it, where another group is one thing
    name: str = ""
    lines: list | None = field(default=None, repr=False, compare=False)


@dataclass
class Phase:
    number: int
    name: str
    visible: bool = True
    unlocked: bool = True


@dataclass
class View:
    number: int
    name: str
    kind: str
    eye: tuple
    look: tuple


@dataclass
class Document:
    version: int = 4
    settings: dict = field(default_factory=dict)
    phases: list = field(default_factory=list)
    materials: dict = field(default_factory=dict)  # their names, by number
    views: list = field(default_factory=list)
    items: list = field(default_factory=list)  # solids and groups
    head: list = field(default_factory=list, repr=False)  # the text of everything before those
    ending: bytes = b"\r\n"  # of each line
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise FormatError("Not a DesignWorkshop model")
        ending = START.match(data[:LONGEST_PATH]).group(1)
        return _Parser(data, ending).run(tolerant)

    def to_bytes(self):
        lines = list(self.head)
        for item in self.items:
            lines += item.lines if item.lines is not None else text_of(item)
        # The last of them has nothing after it, if the file ends with a whole line.
        return self.ending.join(map(encoded, lines))


def number(value):
    """A number as the program writes it, but with enough digits to be exact."""
    if not math.isfinite(value):
        raise FormatError("A number is too big for DesignWorkshop")
    return f"{value:.9g}" if value else "0.0"


def text_of(item):
    """The lines for something new. An empty one goes before it."""
    if isinstance(item, Group):
        return [f"{GROUP}:", f"Previous {item.count} objects", f"Name: {item.name}", ""]
    lines = [f"{item.kind}:", f"Phase: {item.phase}", f"Mat: {item.material}", f"Name: {item.name}"]
    lines.append("Color: " + " ".join(map(str, item.colour)))
    lines += _corners(item.points)
    lines += [f"numEdges: {len(item.edges)}", *(f"{a} {b}" for a, b in item.edges)]
    lines.append(f"numFaces: {len(item.faces)}")
    for face in item.faces:
        lines += [f"numVerts: {len(face)}", *map(str, face)]
    lines.append(f"numOpenings: {len(item.openings)}")
    for hole in item.openings:
        lines += [f"{hole.kind}:", "faces: {} {}".format(*hole.faces), *_corners(hole.points)]
    if item.turn:
        lines.append("UVW: " + " ".join(f"{value:.6g}" for value in item.turn))
    return [*lines, ""]


def _corners(points):
    return [f"numVerts: {len(points)}", *(" ".join(map(number, point)) + " 1" for point in points)]


class _Parser:
    def __init__(self, data, ending):
        self.lines = decoded(data).split(ending.decode("ascii"))
        self.place = 0
        self.made = Document(ending=ending)

    def run(self, tolerant):
        made = self.made
        made.version = int(self.lines[0])
        count = 0
        start = None
        try:
            if made.version not in VERSIONS:
                raise FormatError(f"DesignWorkshop files of version {made.version} aren't known")
            count = self.whole(self.lines[2].removeprefix(COUNT))
            self.place = 3
            self.head()
            start = self.place
            made.head = self.lines[:start]
            while self.more():
                start = self.place
                item = self.group() if self.word() == GROUP else self.solid()
                while self.place < len(self.lines) and not self.lines[self.place].strip():
                    self.place += 1
                item.lines = self.lines[start : self.place]
                made.items.append(item)
            if len(made.items) < count:
                raise FormatError(f"The model only has {len(made.items)} of its {count} objects")
        except FormatError as error:
            if not tolerant:
                raise
            made.problem = str(error)
            if start is None:
                made.head = self.lines[: self.place]
        return made

    # Lines.

    def more(self):
        """Go to the next line with something on it, and say whether there is one."""
        while self.place < len(self.lines) and not self.lines[self.place].strip():
            self.place += 1
        return self.place < len(self.lines)

    def next(self):
        if not self.more():
            raise FormatError("The model ends too early")
        self.place += 1
        return self.lines[self.place - 1].strip()

    def word(self):
        """What's before the colon of the next line, or nothing if it has none."""
        if not self.more():
            return ""
        name, colon, _ = self.lines[self.place].partition(":")
        return name.strip() if colon else ""

    def value(self, name):
        """What's after a word that has to be there."""
        if self.word() != name:
            raise FormatError(f"Line {self.place + 1} of the model doesn't have {name}")
        return self.next().partition(":")[2].strip()

    def whole(self, text):
        if not re.fullmatch(r"\s*-?\d{1,9}\s*", text, re.ASCII):
            raise FormatError(f"Line {self.place} of the model should have a number")
        return int(text)

    def wholes(self, text, count):
        return tuple(map(self.whole, self.parts(text, count)))

    def parts(self, text, count):
        found = text.split()
        if len(found) != count:
            raise FormatError(f"Line {self.place} of the model should have {count} numbers")
        return found

    def reals(self, text, count):
        try:
            found = tuple(map(float, self.parts(text, count)))
        except ValueError:
            raise FormatError(f"Line {self.place} of the model has something other than numbers") from None
        if not all(map(math.isfinite, found)):
            raise FormatError(f"Line {self.place} of the model has a number without an end")
        return found

    # What's before the objects.

    def head(self):
        made = self.made
        while self.more():
            word = self.word()
            if word in KINDS or word == GROUP:
                return
            if word == PHASES:
                self.next()
            elif word == PHASE:
                name = self.value(PHASE)
                number, visible, unlocked = self.wholes(self.next(), 3)
                made.phases.append(Phase(number, name, bool(visible), bool(unlocked)))
            elif word == MATERIAL:
                name = self.value(MATERIAL)
                made.materials[self.whole(self.next())] = name
                self.skip()
            elif word == VIEW:
                self.view()
            elif word:
                name, _, value = self.next().partition(":")
                made.settings.setdefault(name.strip(), value.strip())
            else:
                raise FormatError(f"Line {self.place + 1} of the model isn't known")

    def skip(self):
        """Go past the settings of a material, which end with an empty line."""
        while self.place < len(self.lines) and self.lines[self.place].strip() and self.word() not in (MATERIAL, *KINDS):
            self.place += 1

    def view(self):
        name = self.value(VIEW)
        number = self.whole(self.next())
        kind = self.value("ViewType")
        eye, look = (self.reals(self.value(word), 3) for word in ("EyePoint", "LookPoint"))
        self.made.views.append(View(number, name, kind, eye, look))

    # Objects.

    def group(self):
        self.value(GROUP)
        said = re.fullmatch(r"Previous (\d{1,9}) objects?", self.next(), re.ASCII)
        if not said:
            raise FormatError(f"Line {self.place} of the model should say what's in a group")
        return Group(int(said.group(1)), self.value("Name") if self.word() == "Name" else "")

    def solid(self):
        word = self.word()
        if word not in KINDS:
            raise FormatError(f"Line {self.place + 1} of the model isn't the start of an object")
        self.next()
        made = Solid(word)
        made.phase, made.material = self.whole(self.value("Phase")), self.whole(self.value("Mat"))
        made.name = self.value("Name")
        made.colour = self.wholes(self.value("Color"), 3)
        made.points = self.points()
        made.edges = [self.ends(len(made.points)) for _ in range(self.size("numEdges"))]
        for _ in range(self.size("numFaces")):
            corners = [self.whole(self.next()) for _ in range(self.size("numVerts"))]
            self.check(corners, len(made.points))
            made.faces.append(corners)
        for _ in range(self.size("numOpenings")):
            kind = self.word()
            if kind not in OPENINGS:
                raise FormatError(f"Line {self.place + 1} of the model isn't the start of an opening")
            self.next()
            faces = self.wholes(self.value("faces"), 2)
            self.check(faces, len(made.faces))
            points = self.points()
            if len(points) % 2:
                raise FormatError(f"An opening before line {self.place} of the model has an odd number of corners")
            made.openings.append(Opening(kind, faces, points))
        if self.word() == "UVW":
            values = self.value("UVW").split()
            while len(values) < 9:
                values += self.next().split()
            made.turn = self.reals(" ".join(values), 9)
        return made

    def size(self, word):
        """How many lines or more follow, which can't be more than there are."""
        count = self.whole(self.value(word))
        if not 0 <= count <= len(self.lines) - self.place:
            raise FormatError(f"Line {self.place} of the model says that there are {count}, which there aren't")
        return count

    def points(self):
        return [self.reals(self.next(), 4)[:3] for _ in range(self.size("numVerts"))]

    def ends(self, count):
        pair = self.wholes(self.next(), 2)
        self.check(pair, count)
        return pair

    def check(self, numbers, count):
        if not all(0 <= number < count for number in numbers):
            raise FormatError(
                f"Something before line {self.place + 1} of the model has a corner or a face that isn't there"
            )
