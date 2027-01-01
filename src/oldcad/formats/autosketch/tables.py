"""What AutoSketch 5 knows without its files saying so: colours, line styles, hatching and how wide letters are."""

import math
import re

from oldcad.formats.allycad.tables import SERIFS, length_of
from oldcad.formats.drafix.tables import MARKERS, UNITS
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Area, Fill, Line, Mark, Pen, Place

INCH = drawing.UNITS["in"]
WHITE = (255, 255, 255)
COLOURS = (
    ("Black", (0, 0, 0)),
    ("Red", (255, 0, 0)),
    ("Blue", (0, 0, 255)),
    ("Yellow", (255, 255, 0)),
    ("Green", (0, 255, 0)),
    ("Cyan", (0, 255, 255)),
    ("Magenta", (255, 0, 255)),
    ("White", WHITE),
    ("Gray", (192, 192, 192)),
    ("Dark Red", (128, 0, 0)),
    ("Dark Blue", (0, 0, 128)),
    ("Dark Yellow", (128, 128, 0)),
    ("Dark Green", (0, 128, 0)),
    ("Dark Cyan", (0, 128, 128)),
    ("Dark Magenta", (128, 0, 128)),
    ("Dark Gray", (128, 128, 128)),
)
WEIGHTS = 1, 3, 5, 7, 9  # how many dots across each width of line is
# The names of the line styles, and their dashes and gaps in dots.
STYLES = (
    ("Solid", ()),
    ("Short Dash", (8, 4)),
    ("Long Dash", (16, 8)),
    ("Center Line", (40, 8, 8, 8)),
    ("Phantom", (40, 8, 8, 8, 8, 8)),
    ("Dotted", (3, 3)),
    ("Dash Dot", (9, 6, 3, 6)),
    ("Divided", (9, 3, 3, 3, 3, 3)),
    ("Border", (16, 8, 16, 8, 2, 8)),
)
# The styles in the program's library are in inches. There's a half and a double size of each of the first ones.
_LIBRARY = {
    "BORDER": (0.5, 0.25, 0.5, 0.25, 0, 0.25),
    "CENTER": (1.25, 0.25, 0.25, 0.25),
    "DASHDOT": (0.5, 0.25, 0, 0.25),
    "DASHED": (0.5, 0.25),
    "DIVIDE": (0.5, 0.25, 0, 0.25, 0, 0.25),
    "DOT": (0, 0.25),
    "HIDDEN": (0.25, 0.125),
    "PHANTOM": (1.25, 0.25, 0.25, 0.25, 0.25, 0.25),
}
_LONG, _SHORT, _DOT, _HALF = (24, 3), (6, 3), (0.5, 3), (12, 3)
_ISO = (
    _HALF,
    (12, 18),
    _LONG + _DOT,
    _LONG + 2 * _DOT,
    _LONG + 3 * _DOT,
    _DOT,
    _LONG + _SHORT,
    _LONG + 2 * _SHORT,
    _HALF + _DOT,
    2 * _HALF + _DOT,
    _HALF + 2 * _DOT,
    2 * _HALF + 2 * _DOT,
    _HALF + 3 * _DOT,
    2 * _HALF + 3 * _DOT,
)
LIBRARY = {
    **{
        name + end: tuple(length * size for length in dashes)
        for name, dashes in _LIBRARY.items()
        for end, size in (("", 1), ("2", 0.5), ("X2", 2))
    },
    **{f"ACAD_ISO{number:02}W100": dashes for number, dashes in enumerate(_ISO, 2)},
    "DOTS": (0.05, 0.05),
}

LINE_SPACING = 1.5  # heights
AVERAGE = 0.5794, 0.5482  # how wide the letters of Arial and Times are, for the width that the file has
ALIGNS = "left", "centre", "right"

DOT = 25.4 / 96  # millimetres
_SOLID, _LONG_DASH, _DOTTED, _DASH_DOT = (), STYLES[2][1], STYLES[5][1], STYLES[6][1]
_SLANTED, _BACK = 45, 135
# The lines in each kind of hatching: their angle, how far off they are and how far it is to the next, and their dashes.
HATCHES = {
    "Iron": ((_SLANTED, 0, 1, _SOLID),),
    "Steel": tuple((_SLANTED, away, 3, _SOLID) for away in (0, 2)),
    "Brass": ((_SLANTED, 0, 2, _SOLID), (_SLANTED, 1, 2, _LONG_DASH)),
    "Plastic": tuple((_SLANTED, away, 5, _SOLID) for away in (0, 2, 3, 4)),
    "Firebrick": ((_SLANTED, 0, 2, _SOLID), (_SLANTED, 1, 2, _DASH_DOT)),
    "Glass": ((_SLANTED, 0, 1, _DASH_DOT),),
    "Insulation": ((_SLANTED, 0, 1, _SOLID), (_BACK, 0, 1, _SOLID)),
    "Aluminum": ((_SLANTED, 0, 2, _SOLID), (_BACK, 0, 2, _LONG_DASH)),
    "Clay": ((0, 0, 3, _SOLID), (0, 1, 3, _LONG_DASH), (0, 2, 3, _SOLID), (0, 2.5, 3, _SOLID)),
    "Diamond": ((60, 0, 1, _SOLID), (120, 0, 1, _SOLID)),
    "Grate": ((0, 0, 0.5, _SOLID), (90, 0, 2, _SOLID)),
    "Square Grid": ((0, 0, 1, _SOLID), (90, 0, 1, _SOLID)),
    "Triangle": ((0, 0, 1, _SOLID), (60, 0, 1, _SOLID), (120, 0.5, 1, _SOLID)),
    "Dashed": ((_SLANTED, 0, 1, _LONG_DASH),),
    "Dotted": ((0, 0, 1, _DOTTED),),
}
HATCH_POINT = 0.125, 0.125  # where the lines are measured from, in inches. A PORt file has them the other way round
STEP = 25  # millimetres to cut a whole line into
FILLED = {5, 6, 7, 11, 12, 13, 20}  # markers
LAST_MARKER = 26
BLOBS = {23: 0.25, 24: 0.5, 25: 0.75, 26: 1}  # markers that are only a dot, and how big each one is


def dashes_of(name):
    """The dashes of a line style in dots, and those of one in the library in inches."""
    plain = dict(STYLES)
    return plain.get(name, ()), LIBRARY.get(name.upper(), ()) if name not in plain else ()


def width(text, letter, font):
    """How long a line of text is, where the file says how wide its letters are."""
    serif = any(name in font.lower() for name in (*SERIFS, "serif"))
    return length_of(text, "Times" if serif else "Arial") * letter / AVERAGE[serif]


def hatching(name, spacing, angle, corner, millimetre):
    """The marks of some hatching, for an area with its bottom left corner here, and for paper of this scale."""
    marks = []
    for turn, away, row, dashes in HATCHES[name]:
        turn = math.radians(turn) + angle + math.pi  # as they go left and down from there on the screen
        along, across = (math.cos(turn), math.sin(turn)), (-math.sin(turn), math.cos(turn))
        first = [
            (place + away * spacing * way - edge) / millimetre
            for place, way, edge in zip(HATCH_POINT, across, corner, strict=True)
        ]
        lengths = [length * DOT for length in dashes] or [STEP, 0]
        step = tuple(way * sum(lengths) for way in along)
        rows = tuple(way * row * spacing / millimetre for way in across)
        start = 0
        for dash, gap in zip(lengths[::2], lengths[1::2], strict=True):
            ends = (
                tuple(at + way * there for at, way in zip(first, along, strict=True)) for there in (start, start + dash)
            )
            marks.append(Mark(*ends, step, rows))
            start += dash + gap
    return tuple(marks)


def marker(number, point, size, angle, pen):
    """The lines, arcs and areas of a marker, where it goes. Its size is how wide and how tall it is."""
    place = Place.at(point, size, angle)
    if number in BLOBS:
        radius = BLOBS[number] * min(size) / 2
        return [Area([Arc(tuple(point), radius, 0, math.tau, pen)], Fill(pen.colour), pen)]
    parts = MARKERS[number][1]
    thin = Pen(pen.weight, colour=pen.colour)
    found = []
    for part in parts[:1] if number in FILLED else parts:
        if isinstance(part, tuple):
            x, y, radius, start, end = part
            edge = Arc(place.point((x, y)), radius * min(size), start + angle, end + angle, thin)
            found.append(Area([edge], Fill(pen.colour), thin) if number in FILLED else edge)
            continue
        closed = part[0] == part[-1]
        points = [place.point(corner) for corner in (part[:-1] if closed else part)]
        found.append(Area([points], Fill(pen.colour), thin) if number in FILLED else Line(points, thin, closed))
    return found


def _fraction(value, digits):
    """A number with a fraction whose parts are halves, quarters and so on."""
    parts = 2 ** min(digits, 10)
    whole, part = divmod(round(value * parts), parts)
    if not part:
        return str(whole)
    common = math.gcd(part, parts)
    return f"{whole}-{part // common}/{parts // common}"


def measure(inches, shown, digits, sign=True):
    """How the program writes a length, given the number of the unit and how many digits or halvings there are."""
    digits = min(max(digits, 0), 20)
    shown = shown if 0 <= shown < len(UNITS) else 0
    unit, minus, inches = UNITS[shown], "-" if inches < 0 else "", abs(inches)
    if shown in (2, 8):
        steps = 10**digits if shown == 2 else 2 ** min(digits, 10)
        feet, rest = divmod(round(inches * steps), 12 * steps)
        rest = f"{rest / steps:.{digits}f}" if shown == 2 else _fraction(rest / steps, digits)
        return f"{minus}{feet}' {rest}" + ('"' if sign else "")
    value = inches * INCH / drawing.UNITS[unit]
    text = _fraction(value, digits) if shown in (6, 7) else f"{value:.{digits}f}"
    return minus + text + ({"in": '"', "ft": "'"}.get(unit, f" {unit}") if sign else "")


def plain(name):
    """A name as people would type it."""
    return re.sub(r"\s+", " ", name.decode("cp1252", "replace")).strip()
