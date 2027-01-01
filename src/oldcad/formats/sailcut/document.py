"""The files of Sailcut CAD, which are all text.

A `.saildef` has the numbers that a sail is worked out from. A `.sail3d` has the panels that it's sewn from, either in
the shape of the sail or flat on the cloth, and a `.sailrig` has several of those. They're XML. The `.txt` and the
`.sp4`, for a plotter, have the same panels in plain text. Lengths are in millimetres.
"""

import math
import re
from dataclasses import dataclass, field
from xml.etree import ElementTree

from oldcad.errors import FormatError, UnknownFormat

DEFINITION, SAIL, RIG, TEXT, PLOTTER = "definition", "sail", "rig", "text", "plotter"
ROOTS = {"CSailDef": DEFINITION, "CSail": SAIL, "CRigDef": RIG}
HEAD = "<!DOCTYPE Sailcut>"
PLOTTER_HEAD = b"Sailcut Carlson plotter development:"
PANEL = re.compile(rb"^===== CPanel : \d+ ====\r?$", re.MULTILINE)
SIDES = "left", "top", "right", "bottom"  # the first two go round the panel, and the others go against it
CUTS = "cutLeft", "cutTop", "cutRight", "cutBottom"
FLAT, CUT = "draw", "cut"  # the lines of a plotter file
DEFINITION_PARTS = 60  # which is more than any has
MOST_POINTS = 2_000_000


@dataclass
class Panel:
    """A piece of cloth. Each of its sides is a list of points."""

    sides: dict
    label: dict = field(default_factory=dict)  # only in the plain text

    @property
    def empty(self):
        """A wing has some panels with nothing in them."""
        return not any(any(point) for points in self.sides.values() for point in points)


@dataclass
class Sail:
    name: str = ""
    panels: list = field(default_factory=list)
    # Only in a rig.
    file: str = ""
    kind: str = "SAIL3D"  # of that file, or SAILDEF
    origin: tuple = (0, 0, 0)


@dataclass
class Document:
    kind: str
    sails: list = field(default_factory=list)
    values: dict = field(default_factory=dict)  # of a definition
    profiles: list = field(default_factory=list)  # a dictionary for each, from the foot up
    data: bytes = b""
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        kind = _kind_of(data)
        if not kind:
            raise UnknownFormat("This isn't a Sailcut CAD file")
        new = cls(kind, data=bytes(data))
        reader = {TEXT: _Text, PLOTTER: _Plotter}.get(kind, _Xml)(new, tolerant)
        try:
            reader.run()
        except FormatError as error:
            if not tolerant:
                raise
            new.problem = str(error)
        return new

    def to_bytes(self):
        """The XML of some panels or a rig, as the program writes it."""
        lines = [HEAD, "<CSailDoc>"]
        if self.kind == RIG:
            lines += [' <CRigDef name="rigdef">', *_vector("rigsail", self.sails, _rig_sail, 2), " </CRigDef>"]
        else:
            lines += _sail(self.sails[0], 1)
        return ("\n".join([*lines, "</CSailDoc>"]) + "\n").encode()


def accepts(data):
    return bool(_kind_of(data))


def _kind_of(data):
    start = bytes(data[:4096])
    if start.startswith(PLOTTER_HEAD):
        return PLOTTER
    if start.lstrip().startswith(HEAD.encode()):
        # Files that are cut off before this are too short to have anything in them.
        found = re.search(rb"<CSailDoc[^>]*>\s*<(\w+)", start)
        return ROOTS.get(found[1].decode()) if found else None
    found = PANEL.search(start)
    # The sail's name is on the line above the first panel.
    return TEXT if found and b"\0" not in start and start[: found.start()].count(b"\n") == 1 else None


def _number(text):
    try:
        value = float(text)
    except (TypeError, ValueError):
        raise FormatError(f"{str(text)[:40]!r} isn't a number") from None
    if not math.isfinite(value):
        raise FormatError("A number isn't finite")
    return value


class _Xml:
    def __init__(self, new, tolerant):
        self.new, self.tolerant = new, tolerant

    def run(self):
        if b"<!ENTITY" in self.new.data:
            raise FormatError("It has XML in it that Sailcut CAD doesn't write")
        parser = ElementTree.XMLPullParser(("start",))
        problem, root = "", None
        try:
            parser.feed(self.new.data)
            parser.close()
        except ElementTree.ParseError as error:
            problem = f"Its XML is damaged, {error}"
        for _, tag in parser.read_events():
            root = tag
            break
        if problem and not self.tolerant:
            raise FormatError(problem)
        if root is None or not len(root):
            raise FormatError(problem or "There's nothing in it")
        found = root[0]
        if self.new.kind == DEFINITION:
            self.definition(found)
        elif self.new.kind == SAIL:
            self.sail(found)
        else:
            self.rig(found)
        if problem:
            raise FormatError(problem)

    def definition(self, found):
        for part in found[:DEFINITION_PARTS]:
            name, text = part.get("name", ""), part.get("value")
            if part.tag == "CSailMould":
                self.mould(part)
            elif text is not None:
                number = part.tag in ("real", "int")
                self.new.values[name] = _number(text) if number else text

    def mould(self, found):
        for part in found:
            if part.tag == "int":
                self.new.values[part.get("name", "")] = _number(part.get("value"))
            elif part.tag == "vector":
                for profile in _in_order(part):
                    self.new.profiles.append({value.get("name"): _number(value.get("value")) for value in profile})

    def rig(self, found):
        for part in _in_order(found.find("vector")):
            inside = part.find("CSail")
            sail = self.sail(() if inside is None else inside)
            for value in part:
                if value.get("name") == "filename":
                    sail.file = value.get("value", "")
                elif value.get("name") == "type":
                    sail.kind = value.get("value", "")
                elif value.get("name") == "origin":
                    sail.origin = _point(value)

    def sail(self, found):
        new = Sail()
        self.new.sails.append(new)
        for part in found:
            if part.get("name") == "sailID":
                new.name = part.get("value", "")
            elif part.tag == "vector":
                for panel in _in_order(part):
                    new.panels.append(Panel({}))
                    for side in panel.iterfind("CSide"):
                        points = [_point(point) for point in _in_order(side.find("vector"))]
                        new.panels[-1].sides[side.get("name")] = points
        return new


def _in_order(vector):
    """What's in a list. The program goes by the numbers, which are in order in all of its own files."""
    if vector is None:
        return []
    return sorted(vector, key=lambda part: _number(part.get("name")))


def _point(found):
    values = {part.get("name"): _number(part.get("value")) for part in found}
    return tuple(values.get(name, 0.0) for name in "xyz")


class _Text:
    def __init__(self, new, tolerant):
        self.new = new

    def run(self):
        lines = _decode(self.new.data).splitlines()
        sail = Sail(lines[0])
        self.new.sails.append(sail)
        panel, points, label = None, None, None
        for number, line in enumerate(lines[1:], 2):
            words = line.split()
            if line.startswith("===== CPanel :"):
                panel, points, label = Panel({}), None, None
                sail.panels.append(panel)
            elif line.startswith("== CSide :") and panel and len(words) > 3:
                points, label = panel.sides.setdefault(words[3], []), None
            elif line.startswith("== CPanelLabel :") and panel and len(words) > 3:
                points, label = None, words[3]
            elif label:
                triple = label in ("origin", "direction")
                panel.label[label] = tuple(map(_number, words)) if triple else line
                label = None
            elif points is not None and len(words) == 4 and words[0].startswith("#"):
                points.append(tuple(map(_number, words[1:])))
            elif words:
                raise FormatError(f"Line {number} isn't like those of Sailcut CAD")
        _check_whole(sail)


class _Plotter:
    def __init__(self, new, tolerant):
        self.new = new

    def run(self):
        lines = iter(enumerate(_decode(self.new.data).splitlines()[1:], 2))
        sail = Sail()
        self.new.sails.append(sail)
        for number, line in lines:
            words = line.replace(",", " ").split()
            if words == ["EOF"]:
                return
            if words[:1] == ["panel"] and "," in line:
                name, *values = (word.strip() for word in line.split(",")[1:])
                if len(values) != 5:
                    raise FormatError(f"Line {number} has {len(values)} numbers, and a panel has 5")
                _, x, y, angle, height = map(_number, values)
                sail.panels.append(Panel({}, {"name": name, "origin": (x, y, 0.0), "angle": angle, "height": height}))
            elif words[:1] in ([FLAT], [CUT]) and len(words) == 2 and sail.panels:
                points = sail.panels[-1].sides[words[0]] = []
                for _ in range(min(MOST_POINTS, int(_number(words[1])))):
                    number, line = next(lines, (number, ""))
                    pair = line.split()
                    if len(pair) != 2:
                        raise FormatError(f"Line {number} should have a point in it")
                    points.append((*map(_number, pair), 0.0))
            elif words:
                raise FormatError(f"Line {number} isn't like those of Sailcut CAD")
        raise FormatError("The end of the file is missing")


def _check_whole(sail):
    """Plain text doesn't say where it ends, so the last panel has to be like the others."""
    missing = [panel for panel in sail.panels if any(not panel.sides.get(side) for side in SIDES)]
    sizes = [[len(panel.sides.get(side, ())) for side in SIDES] for panel in sail.panels]
    if missing or any(size != sizes[0] for size in sizes):
        raise FormatError("Some of the points of a panel are missing")


def _decode(data):
    """The program writes its plain text in whatever the computer uses."""
    try:
        return data.decode()
    except UnicodeDecodeError:
        return data.decode("latin-1")


# What the program's own XML looks like, one space further in at every level.


def _escaped(value):
    return str(value).replace("&", "&amp;").replace("<", "&lt;").replace('"', "&quot;")


def _tag(kind, value, name, deep):
    return f'{" " * deep}<{kind} value="{_escaped(value)}" name="{name}"/>'


def _vector(name, items, lines_of, deep):
    if not items:
        return [f'{" " * deep}<vector size="0" name="{name}"/>']
    inside = [line for number, item in enumerate(items) for line in lines_of(item, number, deep + 1)]
    return [f'{" " * deep}<vector size="{len(items)}" name="{name}">', *inside, f"{' ' * deep}</vector>"]


def _real(value, name, deep):
    return _tag("real", f"{value + 0:.6g}", name, deep)


def _point_lines(point, name, deep):
    numbers = [_real(value, axis, deep + 1) for axis, value in zip("xyz", point, strict=True)]
    return [f'{" " * deep}<CPoint3d name="{name}">', *numbers, f"{' ' * deep}</CPoint3d>"]


def _panel(panel, number, deep):
    pad, lines = " " * deep, []
    for name in (*SIDES, *CUTS):
        if name == CUTS[0]:
            hems = name in panel.sides
            lines.append(_tag("int", int(hems), "hasHems", deep + 1))
            if not hems:
                break
        points = _vector("point", panel.sides[name], _point_lines, deep + 2)
        lines += [f'{pad} <CSide name="{name}">', *points, f"{pad} </CSide>"]
    return [f'{pad}<CPanel name="{number}">', *lines, f"{pad}</CPanel>"]


def _sail(sail, deep):
    pad = " " * deep
    inside = [_tag("string", sail.name, "sailID", deep + 1), *_vector("panel", sail.panels, _panel, deep + 1)]
    return [f'{pad}<CSail name="sail">', *inside, f"{pad}</CSail>"]


def _rig_sail(sail, number, deep):
    pad = " " * deep
    return [
        f'{pad}<CRigSail name="{number}">',
        _tag("string", sail.file, "filename", deep + 1),
        _tag("enumRigSailType", sail.kind, "type", deep + 1),
        *_point_lines(sail.origin, "origin", deep + 1),
        *_sail(sail, deep + 1),
        f"{pad}</CRigSail>",
    ]
