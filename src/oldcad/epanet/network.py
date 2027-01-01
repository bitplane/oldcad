"""What's in a network of water pipes, whichever kind of file it was in.

Everything about a node or a link is kept as the text that somebody typed, in the order that a `.net` has it in. The
tables here say what each place in that is for.
"""

import math
from dataclasses import dataclass, field

JUNCTION, RESERVOIR, TANK, NODE = "junction", "reservoir", "tank", "node"
PIPE, PUMP, VALVE, LINK = "pipe", "pump", "valve", "link"
NODES = JUNCTION, RESERVOIR, TANK  # in the order that a file has them
LINKS = PIPE, PUMP, VALVE
VALUES = 26  # about each node or link
OPTIONS = 39
NOWHERE = -1e10  # for both places of a node that isn't on the map

# The place of each value, what it's called, and what it's measured in if that's a length.
PROPERTIES = {
    JUNCTION: {
        0: ("description", ""),
        1: ("tag", ""),
        2: ("elevation", "long"),
        3: ("demand", "flow"),
        4: ("demand pattern", ""),
        6: ("emitter coefficient", ""),
        7: ("initial quality", ""),
        8: ("source quality", ""),
        9: ("source pattern", ""),
        10: ("source type", ""),
    },
    RESERVOIR: {
        0: ("description", ""),
        1: ("tag", ""),
        2: ("head", "long"),
        3: ("head pattern", ""),
        4: ("initial quality", ""),
        5: ("source quality", ""),
        6: ("source pattern", ""),
        7: ("source type", ""),
    },
    TANK: {
        0: ("description", ""),
        1: ("tag", ""),
        2: ("elevation", "long"),
        3: ("initial level", "long"),
        4: ("minimum level", "long"),
        5: ("maximum level", "long"),
        6: ("diameter", "long"),
        7: ("minimum volume", ""),
        8: ("volume curve", ""),
        9: ("mixing model", ""),
        10: ("mixing fraction", ""),
        11: ("reaction coefficient", ""),
        12: ("initial quality", ""),
        13: ("source quality", ""),
        14: ("source pattern", ""),
        15: ("source type", ""),
    },
    PIPE: {
        0: ("description", ""),
        1: ("tag", ""),
        2: ("length", "long"),
        3: ("diameter", "wide"),
        4: ("roughness", ""),
        5: ("loss coefficient", ""),
        6: ("status", ""),
        7: ("bulk coefficient", ""),
        8: ("wall coefficient", ""),
    },
    PUMP: {
        0: ("description", ""),
        1: ("tag", ""),
        2: ("curve", ""),
        3: ("power", ""),
        4: ("speed", ""),
        5: ("pattern", ""),
        6: ("status", ""),
        7: ("efficiency curve", ""),
        8: ("energy price", ""),
        9: ("price pattern", ""),
    },
    VALVE: {
        0: ("description", ""),
        1: ("tag", ""),
        2: ("diameter", "wide"),
        3: ("type", ""),
        4: ("setting", ""),
        5: ("loss coefficient", ""),
        6: ("fixed status", ""),
    },
    NODE: {},
    LINK: {},
}
QUALITY = {JUNCTION: 7, RESERVOIR: 4, TANK: 12}  # where the first of its four values is
UNUSED = "CONCEN"  # what kind of source a node is, if it isn't one
DEFAULTS = {
    JUNCTION: {2: "0", 3: "0", 5: "1", 10: UNUSED},
    RESERVOIR: {2: "0", 7: UNUSED},
    TANK: {2: "0", 3: "10", 4: "0", 5: "20", 6: "50", 9: "Mixed", 15: UNUSED},
    PIPE: {2: "1000", 3: "12", 4: "100", 5: "0", 6: "Open"},
    PUMP: {6: "Open"},
    VALVE: {2: "12", 3: "PRV", 4: "0", 5: "0", 6: "None"},
    NODE: {},
    LINK: {},
}
SETTINGS = (
    "GPM", "H-W", "1", "1", "40", "0.001", "Continue", "1", "1.0", "0.5", "No", "None", "mg/L", "1", "", "0.01", "",
    "1", "First", "0", "0", "0", "0", "0", "1:00", "0:05", "1:00", "0:00", "1:00", "0:00", "12 am", "None", "75", "0",
    "", "0", "2", "10", "0",
)  # fmt: skip
FLOW, TRACED, TRACE = 0, 11, 14  # the places of some of the options
CUSTOMARY = "CFS", "GPM", "MGD", "IMGD", "AFD"  # with feet and inches, as all the others are metric
MAP_UNITS = "Feet", "Meters", "Degrees", "None"
UNIT_OF = "ft", "m", "", ""


@dataclass
class Node:
    kind: str
    id: str
    x: float = NOWHERE
    y: float = NOWHERE
    values: list = field(default_factory=list)
    demands: list = field(default_factory=list)

    @property
    def placed(self):
        return math.isfinite(self.x) and math.isfinite(self.y) and not (self.x == self.y == NOWHERE)


@dataclass
class Link:
    kind: str
    id: str
    start: str = ""
    end: str = ""
    bends: list = field(default_factory=list)
    values: list = field(default_factory=list)


@dataclass
class Label:
    text: str
    x: float
    y: float
    anchor: str = ""
    font: str = "Arial"
    size: int = 10  # in points
    bold: bool = False
    italic: bool = False
    meter: int = 0  # 1 if it shows a value from a node, or 2 from a link
    meter_id: str = ""


@dataclass
class Pattern:
    id: str
    comment: str = ""
    values: list = field(default_factory=list)


@dataclass
class Curve:
    id: str
    comment: str = ""
    kind: str = "PUMP"
    x: list = field(default_factory=list)
    y: list = field(default_factory=list)


@dataclass
class Network:
    title: str = ""
    remarks: list = field(default_factory=list)
    options: list = field(default_factory=lambda: list(SETTINGS))
    odd: bool = False  # whatever comes after the options
    patterns: list = field(default_factory=list)
    curves: list = field(default_factory=list)
    nodes: list = field(default_factory=list)
    links: list = field(default_factory=list)
    controls: list = field(default_factory=list)
    rules: list = field(default_factory=list)
    labels: list = field(default_factory=list)
    size: tuple = (0.0, 0.0, 10000.0, 10000.0)  # the left, bottom, right and top of the map
    map_units: int = 3
    backdrop: str = ""  # the path of a picture
    offset: tuple = (0.0, 0.0)  # of that
    display: bytes = b""  # the rest of a `.net`

    def of(self, *kinds):
        return [thing for thing in (*self.nodes, *self.links) if thing.kind in kinds]

    @property
    def metric(self):
        return self.options[FLOW].strip().upper() not in CUSTOMARY


def values_for(kind, given=()):
    """The values of a new thing, with some of them filled in."""
    found = [""] * VALUES
    for place, value in {**DEFAULTS[kind], **dict(given)}.items():
        found[place] = value
    return found
