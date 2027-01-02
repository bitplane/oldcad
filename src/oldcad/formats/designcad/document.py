"""What's in a DesignCAD file, before any of it is made into a drawing.

There are two forms. DC2 and DC3 files are text: a line with where the drawing is, some
settings, and then each object as a line of numbers with a line for each of its points.
DC and DCD files are compound files, whose streams are lists of numbered values. Both say
the same things about an object, so it's a `Record` either way.
"""

import math
import re
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat
from oldcad.model.shapes import Place
from oldcad.shared import compound

DIMENSIONS = range(74, 82)
FLAT_TEXT, TEXT = 3, 13  # which are the same but for where the corners are
ATTRIBUTE, HATCH, ON_ARC, SYMBOL = 15, 17, 22, 26
MESH, ROW, WINDOW = 32, 33, 91
ON_PAPER = 4057
EIGHTHS = 8  # of a unit of the paper, in the points that are on it
INCH = 1015  # how many of those units there are in one, as the size of the paper is always in inches
WITH_TEXT = {3, 13, ATTRIBUTE, HATCH, ON_ARC, SYMBOL, *DIMENSIONS}
MOST_POINTS = 1000000  # in one object
MOST_RECORDS = 1000000
FURTHEST = 1e12  # that a point can be from 0
CODES = 10  # letters before the name of a font that say how it looks

FIRST = re.compile(rb"\s*-?\d+\.\d+(\s+-?\d+\.\d+){3}(\s+\d+|\s+-?\d+(\.\d+)?){1,3}\s*")
SECOND = re.compile(rb"\s*(20|40|42|21|23|\d{1,2})\s+\d+(\s+-?\d+(\.\d+)?){2,12}\s*")
HEAD = b"\x88\x13"  # the first value, which says what the rest is
HEADS = b"DesignCAD Drawing", b"DesignCAD Document"


@dataclass
class Record:
    """An object as the file has it, with its points in the file's own unit."""

    kind: int
    points: list = field(default_factory=list)
    scale: float = 1  # of the line's dashes or the hatch, or the angle of a text in degrees
    width: float = 0
    style: int = 0  # of the line, or the arrowhead, or the mark, or where a text is lined up
    style_name: str = ""
    number: int | None = None  # the colour's, in the text files
    rgb: tuple | None = None
    solid: int = 0  # the same for all the faces of one
    filled: bool = True
    group: int = 0
    material: int = 0
    layer: int = 0
    last: int = 0  # nobody knows what the last number of a DC3 object is
    text: str = ""
    font: str = ""
    look: str = ""  # digits that say if the font is bold and so on
    strokes: str = ""  # the name of the program's own font, if it's used in place of the other
    side: int = 0  # of a double line: 1 is the left, 0 the middle and 2 the right
    ends: int = 0
    factors: tuple = ()  # how much bigger a symbol is
    rows: list = field(default_factory=list)  # the records with the points of a mesh
    window: dict = field(default_factory=dict)  # the numbers of one on paper, by their tags


@dataclass
class LayerInfo:
    name: str = ""
    visible: bool = True
    rgb: tuple | None = None


@dataclass
class SymbolInfo:
    """A drawing inside the drawing."""

    name: str
    corners: list
    records: list
    unit: float


@dataclass
class LayoutInfo:
    """A sheet of paper, and what's on it."""

    name: str = ""
    size: tuple = (0, 0)
    inch: float = 1  # how many of the units there are in one
    current: bool = False  # the one that's in use, if the paper shows
    unit: float = 1
    records: list = field(default_factory=list)


@dataclass
class Document:
    form: str  # "dc2", "dc3", "old" for a DC2 from before there was a DC3, "dc" or "dcd"
    data: bytes = field(default=b"", repr=False)
    unit: float = 0  # how much of the file's unit is one of the drawing's, or 0 if the file doesn't say
    layers: dict = field(default_factory=dict)
    records: list = field(default_factory=list)
    symbols: dict = field(default_factory=dict)
    patterns: dict = field(default_factory=dict)  # the lines of a hatch, by its name
    layouts: list = field(default_factory=list)
    on_paper: bool = False  # the paper was showing when it was saved
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        if not accepts(data):
            raise UnknownFormat("Not a DesignCAD file")
        reader = _Tagged(data, tolerant) if compound.is_compound(data) else _Text(data, tolerant)
        reader.found.data = data
        return reader.found


def accepts(data):
    if compound.is_compound(data):
        try:
            contents = compound.read(data).stream("Contents")
        except FormatError:
            return False
        return contents is not None and contents[:2] == HEAD and contents[4:].startswith(HEADS)
    lines = data[:4000].replace(b"\r\n", b"\n").split(b"\n")
    if len(lines) < 2 or not FIRST.fullmatch(lines[0]) or len(lines[0].split()) not in (5, 7):
        return False
    if not SECOND.fullmatch(lines[1]):
        return lines[1].strip(b"\x1a \0") == b"" and len(lines) == 2
    kind, count, *rest = lines[1].split()
    if kind in (b"20", b"40", b"42", b"21", b"23"):
        return all(value == b"0" for value in rest)
    # The first object, which has a point on each of the next lines.
    points = lines[2 : 2 + min(int(count), 3)]
    return len(rest) in (3, 4, 10, 12) and all(re.fullmatch(rb"\s*-?[\d.]+(\s+-?[\d.]+){1,2}\s*", p) for p in points)


def cross(a, b):
    return a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]


def look_of(font):
    """The digits before the name of a font, and the name."""
    return (font[:CODES], font[CODES:]) if font[:CODES].isdigit() and len(font) > CODES else ("", font)


def _set_text(record, data, mark):
    text, found, font = data.partition(mark)
    font, _, strokes = font.partition(b"\x15")
    record.text = text.decode("cp1252", "replace")
    if found:
        record.look, record.font = look_of(font.decode("cp1252", "replace"))
    if strokes:
        record.strokes = strokes.decode("cp1252", "replace")


def counted(text, more):
    """The settings of a dimension, with more added to its arrowhead and taken from its form.

    Both are one off in the text files.
    """
    return f"{text[0]}{chr(max(0, ord(text[1]) + more))}{chr(max(0, ord(text[2]) - more))}{text[3:]}"


def _number(value):
    found = float(value)
    if not abs(found) <= FURTHEST:
        raise ValueError("A number is too big")
    return found


class _Text:
    """Reads the text files."""

    def __init__(self, data, tolerant):
        self.lines = data.partition(b"\x1a")[0].split(b"\n")
        self.lines = [line.removesuffix(b"\r") for line in self.lines]
        while self.lines and not self.lines[-1].strip(b" \0"):
            self.lines.pop()
        self.place = 1
        self.layer = 0
        self.found = Document("old" if len(self.lines[0].split()) == 5 else "dc2")
        try:
            while self.place < len(self.lines):
                self.next()
        except (ValueError, IndexError, OverflowError) as error:
            problem = f"The file is damaged at line {self.place}"
            if not tolerant:
                raise FormatError(problem) from error
            self.found.problem = problem

    def line(self):
        self.place += 1
        return self.lines[self.place - 1]

    def next(self):
        line = self.line()
        if line.startswith(b";") or not line.strip():
            return
        kind, count, *rest = line.split()
        kind, count = int(kind), int(count)
        if kind == 21:
            self.layer = count
        elif kind in (20, 40, 42):
            self.settings(kind)
        elif kind == 50:
            self.place += count
        elif kind == 23:
            for number in range(count):
                if name := self.line().decode("cp1252", "replace"):
                    self.found.layers[number] = LayerInfo(name)
        elif not 0 <= count <= min(MOST_POINTS, len(self.lines) - self.place):
            raise ValueError("There are too few points")
        elif record := self.record(kind, count, rest):
            rows = self.found.records[-1] if self.found.records else None
            if kind == ROW and rows and rows.kind == MESH:
                rows.rows.append(record)
            else:
                self.found.records.append(record)

    def settings(self, kind):
        found = self.found
        if kind == 40:
            found.unit = _number(self.line().split()[0])
            return
        if kind == 42:
            found.form = "dc3"
        first = self.line().split(b",")
        found.unit = _number(first[0])
        if kind == 20 and len(first) == 2:
            found.unit = _number(self.line())
        while self.place < len(self.lines):
            line = self.lines[self.place]
            if kind == 42 and (line.startswith(b";") or re.fullmatch(rb"(21|23|50) \d+( 0){3,4}", line)):
                return
            self.place += 1
            if kind == 20 and line.strip() == b"*":
                return

    def record(self, kind, count, rest):
        record = Record(kind, layer=self.layer, scale=_number(rest[0]))
        if len(rest) == 3:
            _, style, record.number = rest
            record.style = int(float(style))
        else:
            _, width, style, record.number, *rest = rest
            record.width, record.style = _number(width), int(float(style))
        record.number = int(record.number)
        if len(rest) >= 6:
            record.solid, filled, record.group, *rgb = map(int, rest[:6])
            record.filled = filled != 0
            record.rgb = tuple(value & 255 for value in rgb)
        if len(rest) >= 8:
            record.material, record.last = map(int, rest[6:8])
        if kind == MESH:
            return record
        for _ in range(count):
            point = tuple(map(_number, self.line().split()))
            if len(point) not in (2, 3):
                raise ValueError("A point has to have two or three numbers")
            record.points.append(point)
        if kind in WITH_TEXT:
            _set_text(record, self.line(), b"\0")
            if kind in DIMENSIONS and len(record.text) > 2:
                record.text = counted(record.text, 1)
        return record


SIZES = {1: 8, 2: 24, 4: 1, 6: 2, 7: 4, 8: 8}  # of a value, by the thousands of its number
PAIRS = 2007, 2008  # which have two numbers and not three
OPENS = {100, 102, 104, 110, 112, 132, 134, 150, 190, 200}  # and the next number closes each
OBJECT, PROPERTIES, POINTS, WALL, LAYERS, IN_WINDOW, END = 100, 102, 104, 190, 112, 150, 999
ABOUT_IT = [OBJECT, PROPERTIES], [OBJECT, POINTS], [OBJECT, PROPERTIES, WALL], [OBJECT, WALL]


def values(data):
    """The numbered values in a stream. It stops where one doesn't make sense, and then the last is None."""
    place = 0
    while place + 2 <= len(data):
        [tag] = struct.unpack_from("<H", data, place)
        place += 2
        kind = tag // 1000
        if not kind:
            yield tag, 0
            if tag == END:
                return
            continue
        try:
            if kind == 5:
                [size] = struct.unpack_from("<H", data, place)
                value = data[place + 2 : place + 2 + size]
                size += 2
            elif kind == 3:
                [count] = struct.unpack_from("<H", data, place)
                each = 1 if tag < 3100 else 3 if tag < 3600 else 4
                numbers = struct.unpack_from(f"<{count * each}d", data, place + 2)
                value = [numbers[start : start + each] for start in range(0, len(numbers), each)]
                size = 2 + 8 * len(numbers)
            elif kind not in SIZES:
                raise struct.error("There's no such value")
            else:
                size = 16 if tag in PAIRS else SIZES[kind]
                code = {1: "d", 2: f"{size // 8}d", 4: "B", 6: "H", 7: "I", 8: "8s"}[kind]
                value = struct.unpack_from(f"<{code}", data, place)
                value = value if kind == 2 else value[0]
            if place + size > len(data):
                raise struct.error("The end is missing")
        except struct.error:
            yield None, place
            return
        yield tag, value
        place += size


def _rgb(value):
    return tuple(value >> shift & 255 for shift in (0, 8, 16))


class _Tagged:
    """Reads the compound files."""

    def __init__(self, data, tolerant):
        self.found = found = Document("dc")
        self.tolerant = tolerant
        folder = compound.read(data)
        contents = folder.stream("Contents")
        found.form = "dcd" if contents[4:].startswith(HEADS[1]) else "dc"
        found.unit, found.records, _ = self.contents(contents)
        found.on_paper = any(tag == ON_PAPER and value for tag, value in values(contents))
        self.layers(folder.stream("Layer") or contents)
        self.plane(folder.stream("Working Plane") or contents)
        self.patterns(folder.stream("Hatch Pattern") or b"")
        symbols = folder.entries.get("SYMBOL")
        if isinstance(symbols, compound.Folder):
            self.symbols(symbols)
        paper = folder.entries.get("PAPER SPACE")
        if isinstance(paper, compound.Folder):
            self.layouts(paper)

    def damaged(self, what):
        problem = f"The file is damaged in {what}"
        if not self.tolerant:
            raise FormatError(problem)
        self.found.problem = self.found.problem or problem

    def contents(self, data, what="its objects"):
        """The unit, the objects and the corners of a drawing, and any symbols that are in the same stream."""
        unit, records, corners = 1, [], []
        stack = []
        record = None
        symbol = None  # one that's in the way of the drawing itself
        for tag, value in values(data):
            if tag is None:
                self.damaged(what)
                break
            if tag < 1000:
                if tag == 140:
                    symbol = [b"", 1, [], []]
                elif tag == 141 and symbol:
                    name, *rest = symbol
                    self.symbol(name, name, *rest)
                    symbol = None
                elif stack and tag == stack[-1] + 1:
                    if tag == OBJECT + 1 and record:
                        self.add(symbol[2] if symbol else records, record)
                        record = None
                    stack.pop()
                elif tag in OPENS:
                    stack.append(tag)
                    if tag == OBJECT and len(stack) == 1:
                        record = Record(0, layer=1, scale=1, filled=False)
                        if len(records) > MOST_RECORDS:
                            raise FormatError("There are too many objects")
            elif record and stack:
                if stack == [OBJECT, IN_WINDOW]:
                    record.window[tag] = value
                if stack not in ABOUT_IT:
                    continue
                self.property(record, tag, value)
            elif symbol and tag == 5008:
                symbol[0] = value
            elif tag == 1000:
                unit, symbol = (unit, [symbol[0], value, *symbol[2:]]) if symbol else (value, None)
            elif tag == 3400:
                corners, symbol = (corners, [*symbol[:3], value]) if symbol else (value, None)
        if record:
            self.damaged(what)
        if not (math.isfinite(unit) and unit > 0):
            unit = 1
        return unit, records, corners

    def add(self, records, record):
        points = [point for part in (record, *record.rows) for point in part.points]
        if any(not abs(value) <= FURTHEST for point in points for value in point):
            self.damaged("a point")
            return
        if record.kind == ROW and records and records[-1].kind == MESH:
            records[-1].rows.append(record)
        else:
            records.append(record)

    def property(self, record, tag, value):
        names = {
            1003: "scale",
            1004: "width",
            6000: "style",
            6001: "group",
            6003: "layer",
            6024: "layer",
            6023: "kind",
            6028: "solid",
            6029: "material",
            4060: "side",
            4061: "ends",
            2210: "factors",
        }
        if tag == 3600:
            record.points = [point[:3] for point in value]
        elif tag == 5001:
            _set_text(record, value, b"\x14")
        elif tag == 5011:
            record.strokes = value.decode("cp1252", "replace")
        elif tag == 5025:
            record.style_name = value.decode("cp1252", "replace")
        elif tag == 7000:
            record.rgb = _rgb(value)
        elif tag == 4032:
            record.filled = value != 0
        elif tag in names:
            if tag in (1003, 1004) and not abs(value) <= FURTHEST:
                self.damaged("an object")
                return
            setattr(record, names[tag], value)

    def layers(self, data):
        layer = None
        inside = False
        for tag, value in values(data):
            if tag in (LAYERS, LAYERS + 1):
                if tag != LAYERS:
                    break
                inside = True
            elif tag == OBJECT:
                break  # as windows on paper have some of their own
            elif inside and tag == 6024:
                layer = self.found.layers[value] = LayerInfo()
            elif layer and tag == 5003:
                layer.name = value.decode("cp1252", "replace")
            elif layer and tag == 6026:
                layer.visible = bool(value & 2)
            elif layer and tag == 7013:
                layer.rgb = _rgb(value)

    def plane(self, data):
        """Every point is kept along the axes that were chosen last. They're written out in full, in the drawing's unit."""
        for tag, value in values(data):
            if tag == OBJECT:
                return
            if tag == 5027:
                break
        else:
            return
        found = re.findall(rb":\s*([-\d.e]+),\s*([-\d.e]+),\s*([-\d.e]+)", value)
        try:
            origin, x, y = (tuple(map(_number, point)) for point in found)
        except ValueError:
            self.damaged("the plane it was drawn on")
            return
        place = Place(tuple(value * self.found.unit for value in origin), x, y, cross(x, y))
        for record in self.found.records:
            for part in (record, *record.rows):
                part.points = [tuple(round(value, 9) for value in place.point(point)) for point in part.points]

    def patterns(self, data):
        """Each set of lines is an angle, a point and a step that are along the lines and across them, and dashes."""
        size, lines = 1, None
        for tag, value in values(data):
            if tag == 5012:
                size, lines = 1, self.found.patterns.setdefault(value.decode("cp1252", "replace"), [])
            elif tag == 1118:
                size = value
            elif lines is not None and tag == 1101:
                lines.append([value, (0, 0), (0, 0)])
            elif lines and tag in PAIRS:
                lines[-1][tag - 2006] = tuple(number * size for number in value)
            elif lines and tag == 1102:
                gap = len(lines[-1]) % 2 == 0  # as every other one is
                lines[-1].append(-value * size if gap else value * size)

    def layouts(self, folder):
        """Each has a folder, and its points are in eighths, as they are in a new drawing."""
        names = [value for tag, value in values(folder.stream("Layout Table") or b"") if tag == 5022]
        for name in names:
            inside = folder.entries.get(name.decode("cp1252", "replace"))
            if not isinstance(inside, compound.Folder):
                continue
            about = dict(values(inside.stream("Layout Configuration") or b""))
            size = about.get(1103, 0), about.get(1104, 0)
            inch = about.get(INCH, 1)
            if not all(0 < length <= FURTHEST for length in (*size, inch)):
                self.damaged("the size of a sheet")
                continue
            _, records, _ = self.contents(inside.stream("Contents") or b"", "what's on a sheet")
            title = about.get(5021, b"").decode("cp1252", "replace")
            self.found.layouts.append(LayoutInfo(title, size, inch, bool(about.get(4061)), EIGHTHS, records))

    def symbols(self, folder):
        found = {}
        for tag, value in values(folder.stream("Symbol Table") or b""):
            if tag in (5014, 5015, 5020):
                found[tag] = value
            if tag == 215:
                key, name, stream = (found.get(tag, b"") for tag in (5014, 5015, 5020))
                data = folder.stream(stream.decode("cp1252", "replace"))
                if data is not None:
                    unit, records, corners = self.contents(data, "a symbol")
                    self.symbol(key, name or key, unit, records, corners)
                found = {}

    def symbol(self, key, name, unit, records, corners):
        key, name = (text.decode("cp1252", "replace") for text in (key, name))
        name = re.split(r"[\\/]", name)[-1]
        self.found.symbols[key] = SymbolInfo(name, corners, records, unit)
