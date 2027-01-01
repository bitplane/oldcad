"""The two kinds of text that EPANET 2 has: an `.inp` with a whole network, and a `.map` with only its places.

Both are sections with a name in brackets, and a line for each thing. A semicolon starts a remark, which is also where
the descriptions of things are. Programs for other kinds of water have files like these, with sections of their own.
"""

import codecs
import math
import re

from oldcad.formats.epanet.network import (
    FLOW,
    JUNCTION,
    LINK,
    LINKS,
    MAP_UNITS,
    NODE,
    NODES,
    OPTIONS,
    PIPE,
    PUMP,
    QUALITY,
    RESERVOIR,
    TANK,
    TRACE,
    TRACED,
    UNUSED,
    VALVE,
    Curve,
    Label,
    Link,
    Network,
    Node,
    Pattern,
    values_for,
)

PLACES = "COORDINATES", "VERTICES", "LABELS", "BACKDROP"
SECTIONS = (
    *("TITLE", "JUNCTIONS", "RESERVOIRS", "TANKS", "PIPES", "PUMPS", "VALVES", "TAGS", "DEMANDS", "STATUS"),
    *("PATTERNS", "CURVES", "CONTROLS", "RULES", "ENERGY", "EMITTERS", "QUALITY", "SOURCES", "REACTIONS"),
    *("MIXING", "TIMES", "REPORT", "OPTIONS", *PLACES, "END"),
)
WRONG = "Some lines couldn't be read"
STATES = {"OPEN": "Open", "CLOSED": "Closed", "CV": "CV"}
CURVES = "PUMP", "EFFICIENCY", "VOLUME", "HEADLOSS"
MIXED = {"MIXED": "Mixed", "2COMP": "2COMP", "FIFO": "FIFO", "LIFO": "LIFO"}
FURTHEST = 1e30
SHORTEST = 4  # letters of a name that has been cut short
MOST_DIGITS = 9  # after the point

# What each line of a setting is called, in the order of the program, and its place among the options.
ORDERED = {
    "ENERGY": (("Global Efficiency", 32), ("Global Price", 33), ("Global Pattern", 34), ("Demand Charge", 35)),
    "REACTIONS": (
        ("Order Bulk", 17),
        ("Order Tank", 16),
        ("Order Wall", 18),
        ("Global Bulk", 19),
        ("Global Wall", 20),
        ("Limiting Potential", 21),
        ("Roughness Correlation", 22),
    ),
    "TIMES": (
        ("Duration", 23),
        ("Hydraulic Timestep", 24),
        ("Quality Timestep", 25),
        ("Pattern Timestep", 26),
        ("Pattern Start", 27),
        ("Report Timestep", 28),
        ("Report Start", 29),
        ("Start ClockTime", 30),
        ("Statistic", 31),
    ),
    "REPORT": (("Status", 10),),
    "OPTIONS": (
        ("Units", FLOW),
        ("Headloss", 1),
        ("Specific Gravity", 2),
        ("Viscosity", 3),
        ("Trials", 4),
        ("Accuracy", 5),
        ("CHECKFREQ", 36),
        ("MAXCHECK", 37),
        ("DAMPLIMIT", 38),
        ("Unbalanced", 6),
        ("Pattern", 7),
        ("Demand Multiplier", 8),
        ("Emitter Exponent", 9),
        ("Quality", TRACED),
        ("Diffusivity", 13),
        ("Tolerance", 15),
    ),
}
SETTINGS = {section: {name.upper(): place for name, place in rows} for section, rows in ORDERED.items()}


def decoded(data):
    """The text of a file, which is in the letters of Windows unless it's good UTF-8."""
    data = data.removeprefix(codecs.BOM_UTF8)
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        return data.decode("cp1252", "replace")


def section_of(line):
    """The section that a line starts, "" if it's a strange one, or None if it isn't the start of one.

    The program knows one by its first few letters, and some people only write those.
    """
    name = re.match(r"\s*\[([^\]\r\n]*)\]?\s*(;.*)?$", line)
    if not name:
        return None
    name = name[1].strip().upper()
    if len(name) < SHORTEST and name not in SECTIONS:
        return ""
    return next((section for section in SECTIONS if section.startswith(name)), "")


def kind_of(data):
    """ "inp" or "map", or None for the text of any other program, or something that isn't text."""
    start = data.removeprefix(codecs.BOM_UTF8)[:4096].lstrip()
    if start[:1] not in (b"[", b";") or b"\0" in data:
        return None
    found, before, lines = [], True, 0
    for line in decoded(data).splitlines():
        if line.lstrip().startswith("["):
            section = section_of(line)
            if not section:
                return None
            found.append(section)
            before = False
        elif line.strip() and not line.lstrip().startswith(";"):
            lines += 1
            if before:
                return None
    nodes = [name for name in ("JUNCTIONS", "RESERVOIRS", "TANKS") if name in found]
    if nodes and ("PIPES" in found or "COORDINATES" in found):
        return "inp"
    if found and set(found) <= {*PLACES, "END"} and "COORDINATES" in found and len(set(found)) > 1:
        return "map"
    return None


def parse(data):
    """The network in a text, and what's wrong with it if anything is."""
    reader = _Reader(kind_of(data) == "map")
    reader.run(decoded(data).splitlines())
    return reader.found, WRONG if reader.wrong else ""


def number(word):
    found = float(word)
    if not abs(found) < FURTHEST:
        raise ValueError
    return found


class _Reader:
    def __init__(self, only_places):
        self.only_places = only_places
        self.found = Network()
        self.nodes, self.links, self.patterns, self.curves = {}, {}, {}, {}
        self.wrong = 0
        self.remark = ""
        self.sized = False
        self.many = set()  # the junctions whose demands are in a list

    def run(self, lines):
        section = None
        for line in lines:
            if line.lstrip().startswith("["):
                section = section_of(line)
                self.remark = ""
                if section == "END":
                    break
                continue
            read = getattr(self, f"_{section.lower()}", None) if section else None
            if section in ("TITLE", "CONTROLS", "RULES"):
                self.line(section, line)
            elif not line.strip():
                continue
            elif line.lstrip().startswith(";"):
                self.remark = line.lstrip()[1:].strip()
            elif section == "LABELS":
                self.attempt(self._label, line)
            elif section in SETTINGS and self.setting(section, line):
                continue
            elif read:
                words, _, rest = line.partition(";")
                self.attempt(read, words.split(), rest.strip())
        self.finish()

    def attempt(self, read, *what):
        try:
            read(*what)
        except (ValueError, IndexError, KeyError):
            self.wrong += 1

    def line(self, section, line):
        found = self.found
        if section == "TITLE":
            found.remarks.append(line)
        elif line.strip() and not line.lstrip().startswith(";"):
            (found.controls if section == "CONTROLS" else found.rules).append(line)

    def finish(self):
        found = self.found
        while found.remarks and not found.remarks[-1].strip():
            found.remarks.pop()
        if found.remarks:
            found.title, *found.remarks = found.remarks
        if found.options[16] == found.options[17]:
            found.options[16] = ""  # as the program does, which only ever has the one
        # It has them in this order too.
        found.nodes = sorted(self.nodes.values(), key=lambda node: (*NODES, NODE).index(node.kind))
        found.links = sorted(self.links.values(), key=lambda link: (*LINKS, LINK).index(link.kind))
        found.patterns, found.curves = list(self.patterns.values()), list(self.curves.values())
        for node in found.nodes:
            if node.kind != JUNCTION:
                continue
            if len(node.demands) > 1:
                node.values[3:6] = [part.strip() for part in node.demands[0].split("\r")[:2]] + [str(len(node.demands))]
            elif not node.demands:
                node.demands = ["\r".join((node.values[3], node.values[4] or " ", " "))]
        if not self.sized:
            places = [(node.x, node.y) for node in found.nodes if node.placed]
            places += [bend for link in found.links for bend in link.bends]
            places += [(label.x, label.y) for label in found.labels]
            if places:
                xs, ys = zip(*places, strict=True)
                found.size = min(xs), min(ys), max(xs), max(ys)

    # The network.

    def node(self, kind, name, given, rest):
        node = Node(kind, name, values=values_for(kind, {**given, 0: rest}))
        self.nodes[name] = node

    def _junctions(self, words, rest):
        name, *more = words
        given = dict(zip((2, 3, 4), more, strict=False))
        self.node(JUNCTION, name, given, rest)

    def _reservoirs(self, words, rest):
        name, *more = words
        self.node(RESERVOIR, name, dict(zip((2, 3), more, strict=False)), rest)

    def _tanks(self, words, rest):
        name, *more = words
        self.node(TANK, name, dict(zip(range(2, 9), more, strict=False)), rest)

    def link(self, kind, words, given, rest):
        name, start, end = words[:3]
        self.links[name] = Link(kind, name, start, end, values=values_for(kind, {**given, 0: rest}))

    def _pipes(self, words, rest):
        given = dict(zip(range(2, 7), words[3:], strict=False))
        if given.get(5, "").upper() in STATES:  # as the loss can be left out
            given[5], given[6] = "0", given[5]
        if 6 in given:
            given[6] = STATES[given[6].upper()]
        self.link(PIPE, words, given, rest)

    def _pumps(self, words, rest):
        given, more = {}, words[3:]
        for key, value in zip(more[::2], more[1::2], strict=True):
            given[{"HEAD": 2, "POWE": 3, "SPEE": 4, "PATT": 5}[key.upper()[:4]]] = value
        self.link(PUMP, words, given, rest)

    def _valves(self, words, rest):
        given = dict(zip(range(2, 6), words[3:], strict=False))
        if 3 in given:
            given[3] = given[3].upper()
        self.link(VALVE, words, given, rest)

    def _tags(self, words, rest):
        kind, name, *tag = words
        things = self.nodes if kind.upper() == "NODE" else self.links
        things[name].values[1] = " ".join(tag)

    def _demands(self, words, rest):
        name, demand, *pattern = words
        if name.upper() == "MULTIPLY":
            return
        node = self.nodes[name]
        if name not in self.many:
            self.many.add(name)
            node.demands = []
        node.demands.append("\r".join((demand, pattern[0] if pattern else " ", rest or " ")))
        if len(node.demands) == 1:
            node.values[3:5] = demand, pattern[0] if pattern else ""

    def _status(self, words, rest):
        name, state = words
        link = self.links[name]
        known = STATES.get(state.upper())
        if known:
            link.values[6] = known
        elif link.kind == PUMP:
            number(state)
            link.values[4] = state
        else:
            number(state)
            link.values[4] = state

    def _patterns(self, words, rest):
        name, *values = words
        if name not in self.patterns:
            self.patterns[name] = Pattern(name, self.remark)
        self.patterns[name].values += values
        self.remark = ""

    def _curves(self, words, rest):
        name, *values = words
        if name not in self.curves:
            kind, colon, about = self.remark.partition(":")
            known = colon and kind.strip().upper() in CURVES
            self.curves[name] = Curve(name, about.strip() if known else self.remark)
            if known:
                self.curves[name].kind = kind.strip().upper()
        for x, y in zip(values[::2], values[1::2], strict=True):
            self.curves[name].x.append(x)
            self.curves[name].y.append(y)
        self.remark = ""

    def _energy(self, words, rest):
        _, name, key, value = words
        place = {"EFFI": 7, "PRIC": 8, "PATT": 9}[key.upper()[:4]]
        self.links[name].values[place] = value

    def _emitters(self, words, rest):
        name, value = words
        self.nodes[name].values[6] = value

    def _quality(self, words, rest):
        name, value = words
        node = self.nodes[name]
        node.values[QUALITY[node.kind]] = value

    def _sources(self, words, rest):
        name, kind, value, *pattern = words
        node = self.nodes[name]
        first = QUALITY[node.kind] + 1
        node.values[first : first + 3] = value, pattern[0] if pattern else "", kind.upper()

    def _reactions(self, words, rest):
        kind, name, value = words
        if kind.upper() == "TANK":
            self.nodes[name].values[11] = value
        else:
            self.links[name].values[{"BULK": 7, "WALL": 8}[kind.upper()]] = value

    def _mixing(self, words, rest):
        name, model, *part = words
        self.nodes[name].values[9:11] = MIXED[model.upper()], part[0] if part else ""

    def setting(self, section, line):
        """Put one of the options in its place, if the line is one."""
        line = line.partition(";")[0]
        upper = " ".join(line.upper().split())
        for name, place in SETTINGS[section].items():
            if upper.startswith(name + " "):
                break
        else:
            return section in ("REPORT", "OPTIONS", "TIMES")
        value = line.split(None, len(name.split()))[-1]
        value = value if section == "TIMES" else value.strip()  # as the program keeps a space after a time
        words = value.split()
        options = self.found.options
        if name == "QUALITY" and words:
            kind = words[0].capitalize() if words[0].upper() in ("NONE", "CHEMICAL", "AGE", "TRACE") else words[0]
            if kind == "Trace":
                options[TRACE] = words[1] if len(words) > 1 else ""
            elif len(words) > 1:
                options[12] = words[1]
            value = kind
        elif name == "UNBALANCED" and words and words[0].upper().startswith("CONT"):
            value = "Continue"
        elif name == "ORDER WALL":
            value = {"0": "Zero", "1": "First"}.get(value, value)
        elif name == "UNITS":
            value = value.upper()
        options[place] = value
        return True

    # The map.

    def _coordinates(self, words, rest):
        name, x, y = words
        x, y = number(x), number(y)
        if name not in self.nodes and self.only_places:
            self.nodes[name] = Node(NODE, name)
        self.nodes[name].x, self.nodes[name].y = x, y

    def _vertices(self, words, rest):
        name, x, y = words
        place = number(x), number(y)
        if name not in self.links and self.only_places:
            self.links[name] = Link(LINK, name)
        self.links[name].bends.append(place)

    def _label(self, line):
        x, y, rest = line.split(None, 2)
        found = re.match(r'"([^"]*)"\s*(\S*)', rest) or re.match(r"(\S+)\s*(\S*)", rest)
        self.found.labels.append(Label(found[1], number(x), number(y), found[2]))

    def _backdrop(self, words, rest):
        key, values = words[0].upper(), words[1:]
        if key.startswith("DIM"):
            left, bottom, right, top = map(number, values)
            self.found.size = left, bottom, right, top
            self.sized = True
        elif key.startswith("UNI") and values:
            names = [name.upper() for name in MAP_UNITS]
            self.found.map_units = names.index(values[0].upper())
        elif key.startswith("FIL"):
            self.found.backdrop = " ".join(values)
        elif key.startswith("OFF") and len(values) == 2:
            self.found.offset = tuple(map(number, values))


# Writing.

HEADS = {
    "JUNCTIONS": (("ID", 16), ("Elev", 12), ("Demand", 12), ("Pattern", 16)),
    "RESERVOIRS": (("ID", 16), ("Head", 12), ("Pattern", 16)),
    "TANKS": (
        ("ID", 16),
        ("Elevation", 12),
        ("InitLevel", 12),
        ("MinLevel", 12),
        ("MaxLevel", 12),
        ("Diameter", 12),
        ("MinVol", 12),
        ("VolCurve", 0),
    ),
    "PIPES": (
        *(("ID", 16), ("Node1", 16), ("Node2", 16), ("Length", 12), ("Diameter", 12), ("Roughness", 12)),
        *(("MinorLoss", 12), ("Status", 0)),
    ),
    "PUMPS": (("ID", 16), ("Node1", 16), ("Node2", 16), ("Parameters", 0)),
    "VALVES": (
        *(("ID", 16), ("Node1", 16), ("Node2", 16), ("Diameter", 12), ("Type", 0), ("Setting", 12)),
        ("MinorLoss", 12),
    ),
    "TAGS": (),
    "DEMANDS": (("Junction", 16), ("Demand", 12), ("Pattern", 16), ("Category", 0)),
    "STATUS": (("ID", 16), ("Status/Setting", 0)),
    "PATTERNS": (("ID", 16), ("Multipliers", 0)),
    "CURVES": (("ID", 16), ("X-Value", 12), ("Y-Value", 0)),
    "EMITTERS": (("Junction", 16), ("Coefficient", 0)),
    "QUALITY": (("Node", 16), ("InitQual", 0)),
    "SOURCES": (("Node", 16), ("Type", 12), ("Quality", 12), ("Pattern", 0)),
    "REACTIONS": (("Type", 9), ("Pipe/Tank", 16), ("Coefficient", 0)),
    "MIXING": (("Tank", 16), ("Model", 0)),
    "COORDINATES": (("Node", 16), ("X-Coord", 16), ("Y-Coord", 0)),
    "VERTICES": (("Link", 16), ("X-Coord", 16), ("Y-Coord", 0)),
}
IN_A_ROW = 6  # factors of a pattern


def digits_for(found):
    """How many to write after the point. The program always has 2, which isn't enough for a small map."""
    left, bottom, right, top = found.size
    size = max(abs(right - left), abs(top - bottom))
    return (
        2 if size >= 100 or not size or not math.isfinite(size) else min(MOST_DIGITS, 4 - math.floor(math.log10(size)))
    )


def to_inp(found, digits=None):
    return _Writer(found, digits).inp()


def to_map(found, digits=None):
    return _Writer(found, digits).map()


class _Writer:
    def __init__(self, found, digits):
        self.found = found
        self.digits = digits_for(found) if digits is None else digits
        self.lines = []

    def text(self):
        return "".join(line + "\r\n" for line in self.lines).encode("cp1252", "replace")

    def section(self, name, rows=()):
        self.lines.append(f"[{name}]")
        if HEADS.get(name):
            self.lines.append(";" + "\t".join(title.ljust(wide) for title, wide in HEADS[name]))
        self.lines += rows
        self.lines.append("")

    def row(self, *parts):
        """Words, each with how wide it is."""
        self.lines.append(" " + "\t".join(word.ljust(wide) for word, wide in parts))

    def place(self, value):
        return f"{value:.{self.digits}f}"

    def inp(self):
        found = self.found
        self.lines.append("[TITLE]")
        self.lines += [found.title, *found.remarks, ""]
        self.nodes()
        self.links()
        self.more()
        self.settings()
        self.places()
        self.lines.append("[END]")
        return self.text()

    def map(self):
        self.places()
        return self.text()

    def begin(self, name):
        self.section(name)
        self.lines.pop()

    def end(self):
        self.lines.append("")

    def nodes(self):
        for name, kind, last in (("JUNCTIONS", JUNCTION, 5), ("RESERVOIRS", RESERVOIR, 4), ("TANKS", TANK, 9)):
            self.begin(name)
            for node in self.found.of(kind):
                words = [(word, 12) for word in node.values[2:last]]
                if kind == TANK:
                    words[5] = words[5][0] or "0", 12  # as the program reads this by its place
                words[-1] = words[-1][0], 16
                self.row((node.id, 16), *words, (";" + node.values[0], 0))
            self.end()

    def links(self):
        self.begin("PIPES")
        for link in self.found.of(PIPE):
            words = [(word, 12) for word in link.values[2:6]]
            self.row(*self.ends(link), *words, (link.values[6], 6), (";" + link.values[0], 0))
        self.end()
        self.begin("PUMPS")
        for link in self.found.of(PUMP):
            words = zip(("HEAD", "POWER", "SPEED", "PATTERN"), link.values[2:6], strict=True)
            words = [(f"{word} {value}", 0) for word, value in words if value]
            self.row(*self.ends(link), *words, (";" + link.values[0], 0))
        self.end()
        self.begin("VALVES")
        for link in self.found.of(VALVE):
            wide, kind, setting, loss = link.values[2:6]
            words = (wide, 12), (kind, 4), (setting, 12), (loss, 12)
            self.row(*self.ends(link), *words, (";" + link.values[0], 0))
        self.end()

    def ends(self, link):
        return (link.id, 16), (link.start, 16), (link.end, 16)

    def more(self):
        found = self.found
        self.begin("TAGS")
        for word, things in (("NODE", found.nodes), ("LINK", found.links)):
            for thing in things:
                if thing.values[1]:
                    self.row((word, 5), (thing.id, 16), (thing.values[1], 0))
        self.end()
        self.begin("DEMANDS")
        for node in found.of(JUNCTION):
            for demand in node.demands if len(node.demands) > 1 else ():
                value, pattern, about = (*(demand.split("\r")), "", "")[:3]
                self.row((node.id, 16), (value.strip(), 12), (pattern.strip(), 16), (";" + about, 0))
        self.end()
        self.begin("STATUS")
        for link in found.of(PUMP, VALVE):
            state = link.values[6]
            if link.kind == PUMP and state.upper() != "CLOSED":
                state = link.values[4]
            if state and state != "None":
                self.row((link.id, 16), (state, 0))
        self.end()
        self.begin("PATTERNS")
        for pattern in found.patterns:
            self.lines.append(";" + pattern.comment)
            for first in range(0, len(pattern.values), IN_A_ROW):
                words = pattern.values[first : first + IN_A_ROW]
                self.row((pattern.id, 16), *((word, 12) for word in words))
        self.end()
        self.begin("CURVES")
        for curve in found.curves:
            self.lines.append(f";{curve.kind}: {curve.comment}")
            for x, y in zip(curve.x, curve.y, strict=False):
                self.row((curve.id, 16), (x, 12), (y, 12))
        self.end()
        self.section("CONTROLS", found.controls)
        self.section("RULES", found.rules)

    def settings(self):
        found = self.found
        self.setting("ENERGY", 19, end=False)
        for link in found.of(PUMP):
            for word, value in zip(("Efficiency", "Price", "Pattern"), link.values[7:10], strict=True):
                if value:
                    self.row(("Pump", 5), (link.id, 16), (word, 10), (value, 0))
        self.end()
        self.begin("EMITTERS")
        for node in found.of(JUNCTION):
            if node.values[6]:
                self.row((node.id, 16), (node.values[6], 0))
        self.end()
        self.begin("QUALITY")
        for node in found.nodes:
            value = node.values[QUALITY[node.kind]]
            if value:
                self.row((node.id, 16), (value, 0))
        self.end()
        self.begin("SOURCES")
        for node in found.nodes:
            first = QUALITY[node.kind] + 1
            value, pattern, kind = node.values[first : first + 3]
            if value:
                self.row((node.id, 16), (kind or UNUSED, 12), (value, 12), (pattern, 0))
        self.end()
        self.begin("REACTIONS")
        for word, place in (("Bulk", 7), ("Wall", 8)):
            for link in found.of(PIPE):
                if link.values[place]:
                    self.row((word, 9), (link.id, 16), (link.values[place], 0))
        for node in found.of(TANK):
            if node.values[11]:
                self.row(("Tank", 9), (node.id, 16), (node.values[11], 0))
        self.lines += ["", ""]
        self.setting("REACTIONS", 22)
        self.begin("MIXING")
        for node in found.of(TANK):
            model, part = node.values[9:11]
            if model and (model != "Mixed" or part):
                self.row((node.id, 16), (model, 12), (part, 0))
        self.end()
        self.setting("TIMES", 19)
        self.setting("REPORT", 19, end=False)
        self.lines += [" Summary            \tNo", " Page               \t0", ""]
        self.setting("OPTIONS", 19)

    def setting(self, section, wide, end=True):
        options = [*self.found.options, *[""] * OPTIONS]
        self.lines.append(f"[{section}]")
        for name, place in ORDERED[section]:
            value = options[place]
            if name == "Order Tank" and not value:
                value = options[17]
            elif name == "Order Wall":
                value = {"Zero": "0", "First": "1"}.get(value, value)
            elif name == "Quality":
                value += " " + (options[TRACE] if value == "Trace" else options[12])
            elif name == "Unbalanced" and value == "Continue":
                value = "Continue 10"
            if name == "Global Pattern" and not value:
                continue
            self.lines.append(f" {name.ljust(wide)}\t{value}")
        if end:
            self.end()

    def places(self):
        found = self.found
        self.begin("COORDINATES")
        for node in found.nodes:
            if node.placed:
                self.row((node.id, 16), (self.place(node.x), 16), (self.place(node.y), 16))
        self.end()
        self.begin("VERTICES")
        for link in found.links:
            for x, y in link.bends:
                self.row((link.id, 16), (self.place(x), 16), (self.place(y), 16))
        self.end()
        self.lines += ["[LABELS]", ";X-Coord           Y-Coord          Label & Anchor Node"]
        for label in found.labels:
            words = label.text.replace('"', "'")
            self.lines.append(
                f' {self.place(label.x):16} {self.place(label.y):16} "{words}" {label.anchor:16}',
            )
        self.lines += ["", "[BACKDROP]"]
        self.row(("DIMENSIONS", 15), *((self.place(value), 16) for value in found.size))
        units = MAP_UNITS[found.map_units] if 0 <= found.map_units < len(MAP_UNITS) else "None"
        self.row(("UNITS", 15), (units, 0))
        self.row(("FILE", 15), (found.backdrop, 0))
        self.row(("OFFSET", 15), *((self.place(value), 16) for value in found.offset))
        self.end()
