"""The program's parts, and what they look like from above.

Its own shapes for doors, windows and everything that stands in a house are in a library that comes with it. The ones here
are plain stand-ins of about the same size.
"""

import math
from dataclasses import dataclass

from oldcad.model.shapes import Arc, Colour, Ellipse, Fill, Line, Lines, Pen

WHITE, BLACK, ORANGE, GREY = PALETTE = (255, 255, 255), (0, 0, 34), (255, 136, 0), (85, 85, 102)
PAPER, INK, WARM, PALE = (Colour(number, rgb) for number, rgb in enumerate(PALETTE))
PEN = Pen(colour=INK)
DASHES = (12, 3, 2, 3)  # dots of the screen

LINE, DIMENSION_LINE, WIRING, SURVEY = 1, 2, 3, 500
DIMENSION, LABEL = 10001, 10003
LEVEL_WALL, UPRIGHT_WALL, ANGLED_WALL = 10, 15, 20
ROOF, CUT = 400, 30000
FLOOR, FREE_FLOOR, PAVEMENT, FREE_PAVEMENT = 200, 201, 600, 601
LINES = {LINE: ("line", INK), DIMENSION_LINE: ("dimension", PALE), WIRING: ("wiring", WARM)}


def _dots(rows, colour=INK, back=PAPER):
    """A pattern, with every row twice, as the screen has dots that are taller than they're wide."""
    return Fill(colour, dots=tuple(row for row in rows for _ in range(2)), back=back)


PLAIN = Fill(WARM)
STIPPLE = _dots((0x55, 0xAA, 0x55, 0xAA))
BOARDS = _dots((0x11, 0x22, 0x44, 0x88), back=WARM)
HARDWOOD = Fill(INK, dots=(0xFF, 0, 0, 0, 0, 0, 0, 0), back=WARM)
CARPET = _dots((0x41, 0x14, 0x82, 0x28), back=PALE)
TILES = _dots((0x55, 0xAA, 0x55, 0xAA), back=WARM)
VINYL = _dots((0x33, 0x33, 0xCC, 0xCC))
BETTER_VINYL = _dots((0x55, 0xAA, 0x55, 0xAA), back=PALE)
SOLID = Fill(INK)

# Areas, by their codes: what they are, a name and a fill.
AREAS = {
    70: ("deck", "deck", BOARDS),
    71: ("deck", "free-form deck", BOARDS),
    200: ("floor", "floor", PLAIN),
    201: ("floor", "free-form floor", PLAIN),
    203: ("ceiling", "ceiling", PLAIN),
    204: ("ceiling", "free-form ceiling", PLAIN),
    210: ("floor covering", "hardwood", HARDWOOD),
    220: ("floor covering", "carpet", CARPET),
    230: ("floor covering", "ceramic tile", TILES),
    240: ("floor covering", "cheap vinyl", VINYL),
    250: ("floor covering", "expensive vinyl", BETTER_VINYL),
    390: ("pad", "pad", STIPPLE),
    391: ("pad", "free-form pad", STIPPLE),
    600: ("pavement", "pavement", STIPPLE),
    601: ("pavement", "free-form pavement", STIPPLE),
}
FREE = (71, 201, 204, 391, 601)  # whose corners are in another file. Each is followed by a second row

# What goes from one place to another and has a thickness. Level, upright and angled ones have their own codes.
WALLS = {
    **dict.fromkeys((10, 15, 20), '3 1/2" wall'),
    **dict.fromkeys((30, 35, 40), '6" wall'),
}
FOUNDATIONS = {
    **dict.fromkeys((310, 311, 312, 313, 315), '8" foundation wall'),
    **dict.fromkeys((330, 331, 332, 333, 335), '12" foundation wall'),
}
FOOTERS = dict.fromkeys((320, 321, 322, 323, 325, 340, 341, 342, 343, 345), "footer")
RAILS = dict.fromkeys((80, 81, 82, 83, 85), "rail")
COUNTERS = {
    **dict.fromkeys((11000, 11003, 11005), "counter"),
    **dict.fromkeys((12000, 12003, 12005), "cabinets"),
}
LUMBER = {
    code: f"{size} lumber"
    for code, size in enumerate(["2x4", "2x6", "2x8", "2x10", "2x12", "4x4", "4x6", "4x8", "6x8", "8x8"], 820)
}
LUMBER |= dict.fromkeys(range(810, 820), "lumber")
# What covers a wall is a line on the plan, and some of it isn't shown there at all.
COVERINGS = {
    168: "vapour barrier",
    169: "felt",
    170: "painted sheetrock",
    171: "papered sheetrock",
    172: "painted plaster",
    173: "papered plaster",
    174: "low-grade panelling",
    175: "high-grade panelling",
    176: "brick",
    177: "clapboard",
    178: "generic siding",
    179: "shingles",
    180: "stucco",
    190: '3 1/2" insulation',
    191: '6" insulation',
    192: '12" insulation',
}
SHOWN = {**dict.fromkeys((176, 177, 178, 179), PALE), 190: WARM}

HINGED = {
    30001: "2' 6\" exterior door",
    30002: "2' 8\" exterior door",
    30003: "3' exterior door",
    30004: "3' 6\" exterior door",
    30005: "2' 6\" interior door",
    30006: "2' 8\" interior door",
    30007: "3' interior door",
    30008: "2' French door",
    30009: "2' 4\" French door",
    30010: "2' 6\" French door",
    30011: "2' 8\" French door",
    30012: "3' French door",
}
# The plain ones among them, and how wide they are in inches.
DOOR_WIDTHS = {30001: 30, 30002: 32, 30003: 36, 30004: 42, 30008: 24}
LEAF = 105  # how thick one is, in the units of the file


@dataclass(frozen=True)
class Part:
    """Something that the program has its own shape for. This is the stand-in, whose corner or middle is at 0,0."""

    kind: str
    name: str
    shapes: tuple

    @property
    def opens(self):
        """How a door that isn't hinged does."""
        return "" if self.kind != "door" else "garage" if "garage" in self.name else "sliding"


def _box(left, top, right, bottom):
    """A box, with places counted down from the top as they are in the file."""
    return Line([(left, -top), (right, -top), (right, -bottom), (left, -bottom)], PEN, True)


def _lines(*lines):
    return Lines([[(x, -y) for x, y in line] for line in lines], PEN)


def _crossed(wide, deep):
    return _box(0, 0, wide, deep), _lines([(0, 0), (wide, deep)], [(wide, 0), (0, deep)])


def _steps(count):
    return _box(0, 0, 12 * count, 36), *(
        [_lines(*([(12 * step, 0), (12 * step, 36)] for step in range(1, count)))] if count > 1 else []
    )


def _seat(left, right):
    return _box(left, 0, right, 8), Ellipse((9, -16), (8, 8), 0, 0, math.tau, PEN)


def _ring(radius):
    return (Arc((0, 0), radius, 0, math.tau, PEN),)


def _plant(reach, count):
    """A star of branches, as a tree is on the program's plans."""
    ends = [(place * math.tau / count, reach * (1 if place % 2 else 0.75)) for place in range(count)]
    return (_lines(*([(0, 0), (long * math.cos(turn), long * math.sin(turn))] for turn, long in ends)),)


def _jambs(wide, thick):
    return _box(0, -1, thick, 3), _box(wide - thick, -1, wide, 3)


def _casement(wide):
    """A window that's open half way, with its hinge at the start."""
    reach = (wide - 2) * math.sqrt(0.5)
    return *_jambs(wide, 1), _lines([(1, 3), (wide - 1, 3)], [(1, 0), (1 + reach, -reach)])


def _sash(wide):
    return _box(0, -1, wide, 3), *_jambs(wide, 1), _lines(*([(1, y), (wide - 1, y)] for y in (1.25, 2)))


def _sliding(wide, leaves):
    """Panes of glass that overlap a little, every other one in front."""
    pane = (wide - 4) / leaves
    panes = [(2 + pane * place, 0.25 + place % 2, 2 + pane * (place + 1)) for place in range(leaves)]
    return *_jambs(wide, 2), *(_box(left, top, right, top + 1) for left, top, right in panes)


def _garage(wide):
    return *_jambs(wide, 2), _lines([(2, 2), (wide - 2, 2)]), _box(wide / 2 - 2, 0.5, wide / 2 + 2, 2)


def _part(kind, name, *shapes):
    return Part(kind, name, shapes)


PARTS = {
    11750: _part("fixture", "kitchen island", _box(0, 0, 24, 36)),
    13000: _part(
        "fixture",
        "stove",
        _box(0, 0, 30, 24),
        *(Arc((x, -y), 3, 0, math.tau, PEN) for x in (8, 22) for y in (7, 17)),
    ),
    14000: _part("fixture", "refrigerator", _box(0, 0, 30, 30)),
    14500: _part("fixture", "dishwasher", _box(0, 0, 30, 24)),
    15000: _part("fixture", "washer and dryer", _box(0, 0, 30, 24), _lines([(0, 5), (30, 5)])),
    16000: _part("fixture", "bath tub", _box(0, 0, 60, 30), _box(3, 3, 53, 27)),
    17000: _part("fixture", "shower stall", *_crossed(30, 30)),
    18000: _part("fixture", "toilet", *_seat(0, 18)),
    19000: _part("fixture", "bidet", *_seat(3, 15)),
    20000: _part("fixture", "kitchen sink", _box(0, 0, 25, 24), _box(2, 5, 23, 22)),
    20001: _part("fixture", "bathroom sink", Ellipse((10, -6), (10, 6), 0, 0, math.tau, PEN)),
    20002: _part("fixture", "corner sink", Line([(0, 0), (18, 0), (0, -18)], PEN, True)),
    20003: _part("fixture", "wash basin", _box(0, 0, 30, 24), _lines([(0, 19), (30, 19)])),
    20004: _part("fixture", "water meter", _box(-3, -2, 9, 2)),
    20005: _part("fixture", "water heater", *_ring(12)),
    25000: _part("skylight", "skylight", *_crossed(32, 32)),
    30013: _part("door", "5' sliding door", *_sliding(60, 2)),
    30014: _part("door", "6' sliding door", *_sliding(72, 2)),
    30015: _part("door", "9' sliding door", *_sliding(108, 3)),
    30016: _part("door", "5' patio door", *_sliding(60, 2)),
    30017: _part("door", "6' patio door", *_sliding(72, 2)),
    30018: _part("door", "9' patio door", *_sliding(108, 3)),
    30019: _part("door", "8' garage door", *_garage(96)),
    30020: _part("door", "16' garage door", *_garage(192)),
    40000: _part("electrical", "electric plug", _box(-1, -4, 1, 0)),
    40001: _part("electrical", "electric switch", _box(-1, -4, 1, 0)),
    40004: _part("electrical", "breaker box", _box(0, 0, 16, 5)),
    45002: _part("light", "cheap light", _box(-3, -3, 3, 3)),
    45003: _part("light", "expensive light", _box(-5, -5, 5, 5)),
    50000: _part("tree", "tree", *_plant(96, 17)),
    55000: _part("bush", "bush", *_plant(14, 11)),
}
PARTS |= {
    code: _part("steps", f"{count} step{'s' * (count > 1)}", *_steps(count))
    for code, count in ((67046, 1), (67047, 5), (67048, 8), (67049, 13))
}
PARTS |= {
    code: _part("steps", f"{count} deck step{'s' * (count > 1)}", *_steps(count))
    for code, count in ((67076, 1), (67077, 2), (67078, 5), (67079, 8), (67080, 13))
}
_SASHES = "20x56 26x40 26x48 26x56 30x40 30x48 30x56 32x40 32x48 32x56 32x68 38x40 38x48 38x56 38x64 42x40 42x48 42x56"
PARTS |= {
    code: _part("window", f'{size}" double-hung window', *_sash(int(size.partition("x")[0])))
    for code, size in enumerate(_SASHES.split(), 35001)
}
PARTS |= {
    35019 + 6 * row + place: _part("window", f'{wide}x{high}" casement', *_casement(wide))
    for row, wide in enumerate((20, 24, 40))
    for place, high in enumerate((32, 40, 48, 56, 64, 72))
}
PARTS[35037] = _part("window", '120x72" casement', *_jambs(120, 1), *(
    _lines([(1, 3), (119, 3)], *([(x, 0), (x + way * 27, -27)] for x, way in ((1, 1), (41, 1), (119, -1))))
,))  # fmt: skip
IN_WALLS = {code for code in (*HINGED, *PARTS) if CUT < code < 40000}

_KNOWN = {
    *LINES, SURVEY, DIMENSION, LABEL, ROOF, CUT, *AREAS, *(code + 1 for code in FREE), *WALLS, *FOUNDATIONS, *FOOTERS,
    *RAILS, *COUNTERS, *LUMBER, *COVERINGS, *HINGED, *PARTS, 410, 30021,
}  # fmt: skip


def is_known(code):
    """Whether the program has parts with this number."""
    return code in _KNOWN


__all__ = [name for name in globals() if not name.startswith("_")]
