"""The parts of a Giga-CAD file, as they're stored.

An object file has the numbers of surfaces, corners and macros as text, and then where the corners of each surface
start, all the corners, and the names of the macros. The first surface and the first corner aren't real. A macro file
has the name, and then each surface with its own corners.

A corner is how far it comes towards you, how far it is to the right, and how far it's down, in tenths, with 32768 for
0. (GIGA-CAD Plus has the same kind of file with other numbers in it, and those are left alone.)
"""

import itertools
import re
import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

END = b"\r"
COUNT = re.compile(rb" (\d{1,5}) \r")
SURFACE = struct.Struct("<HB")
CORNER = struct.Struct("<3H")
ZERO, TENTHS = 32768, 10
MOST_CORNERS = 30  # in a surface
MOST_MACROS = 63
NAME = 16  # letters, at most
LAST = 0xFF  # the byte that a macro file ends with
NO_NAME = b"\xbf" * 13 + END  # which an object without macros has, as the program always writes one
CUT = "The file is cut short"
DAMAGED = "The file is damaged"


@dataclass
class Surface:
    corners: list  # each is how far it comes towards you, to the right, and down, as the numbers in the file
    rule: int = 0  # how it's shaded where it meets others: flat, or two kinds of smooth
    macro: int = 0  # the number of the one that it's in, from 1

    @property
    def points(self):
        """How far each corner is to the right, up and towards you."""
        return [
            ((right - ZERO) / TENTHS, (ZERO - down) / TENTHS, (near - ZERO) / TENTHS)
            for near, right, down in self.corners
        ]

    @classmethod
    def made(cls, points, rule=0, macro=0):
        return cls([tuple(round(value * TENTHS) + ZERO for value in (z, x, -y)) for x, y, z in points], rule, macro)


@dataclass
class Document:
    surfaces: list = field(default_factory=list)
    names: list = field(default_factory=list)  # of the macros
    number: int | None = None  # which only a macro file has, and isn't known
    rest: bytes = field(default=NO_NAME, repr=False)
    problem: str = ""
    whole: bytes = field(default=b"", repr=False)  # a damaged file as it was

    @classmethod
    def parse(cls, data, tolerant=False):
        document = _object(data) or _macro(data)
        if document is None:
            raise UnknownFormat("Not a Giga-CAD object")
        if document.problem and not tolerant:
            raise FormatError(document.problem)
        return document

    def to_bytes(self):
        if self.whole:
            return self.whole
        if self.number is not None:
            parts = [b" %d \r" % self.number, self.names[0], END]
            for surface in self.surfaces:
                parts.append(bytes([surface.rule, len(surface.corners)]))
                parts += [CORNER.pack(*corner) for corner in surface.corners]
            return b"".join(parts) + self.rest
        corners = [corner for surface in self.surfaces for corner in surface.corners]
        counts = len(self.surfaces) + 1, len(corners), len(self.names)
        parts = [b" %d \r" % count for count in counts] + [SURFACE.pack(0, 0)]
        start = 1
        for surface in self.surfaces:
            parts.append(SURFACE.pack(start, surface.rule << 6 | surface.macro))
            start += len(surface.corners)
        parts += [CORNER.pack(*corner) for corner in [(0, 0, 0), *corners]]
        return b"".join(parts) + b"".join(name + END for name in self.names) + self.rest


def _corners(data, at, count):
    """Some corners, or as many as there are of them."""
    return list(CORNER.iter_unpack(data[at : at + min(count, (len(data) - at) // CORNER.size) * CORNER.size]))


def _strange(surfaces):
    """Whether the places are from GIGA-CAD Plus, where 0 is 0 and so most of them would be far away here."""
    values = [value for surface in surfaces for corner in surface.corners for value in corner]
    return 0 in values or 2 * sum(abs(value - ZERO) > ZERO // 2 for value in values) > len(values)


def _object(data):
    """What's in an object file, as far as it goes, or None if it isn't one."""
    counts, at = [], 0
    for _ in range(3):
        found = COUNT.match(data, at)
        if not found:
            return None
        counts.append(int(found[1]))
        at = found.end()
    count, corners, macros = counts
    if count < 2 or corners < count - 1 or macros > MOST_MACROS or data[at : at + SURFACE.size] != bytes(SURFACE.size):
        return None
    table = data[at : at + count * SURFACE.size]
    entries = list(SURFACE.iter_unpack(table[: len(table) // SURFACE.size * SURFACE.size]))
    starts = [start for start, _ in entries[1:]] + [corners + 1] * (len(entries) == count)
    sizes = [after - start for start, after in itertools.pairwise(starts)]
    if not sizes or starts[0] != 1 or not all(0 < size <= MOST_CORNERS for size in sizes):
        return None
    at += count * SURFACE.size
    if any(data[at : at + CORNER.size]):
        return None
    points = _corners(data, at, corners + 1)
    document = Document()
    for start, size, (_, flags) in zip(starts, sizes, entries[1:], strict=False):
        found = points[start : start + size]
        if len(found) < size:
            break
        document.surfaces.append(Surface(found, flags >> 6, flags & MOST_MACROS))
    if not document.surfaces or _strange(document.surfaces):
        return None
    at += (corners + 1) * CORNER.size
    names = data[at:].split(END)
    if len(document.surfaces) < count - 1 or len(names) <= macros:
        document.problem, document.whole = CUT, data
    document.names = names[: min(macros, len(names) - 1)]
    document.rest = data[at + sum(len(name) + 1 for name in document.names) :]
    return document


def _macro(data):
    """What's in a macro file, as far as it goes, or None if it isn't one."""
    found = COUNT.match(data)
    end = found and data.find(END, found.end(), found.end() + NAME + 1)
    if (
        not found
        or end <= found.end()
        or not all(32 <= letter < 127 or letter > 160 for letter in data[found.end() : end])
    ):
        return None
    document = Document([], [data[found.end() : end]], int(found[1]))
    at = end + 1
    while at < len(data) and data[at] != LAST:
        rule, count = data[at], data[at + 1] if at + 1 < len(data) else 0
        corners = _corners(data, at + 2, count)
        if rule > 3 or not 0 < count <= MOST_CORNERS or len(corners) < count:
            document.problem = DAMAGED if rule > 3 or count > MOST_CORNERS else CUT
            break
        document.surfaces.append(Surface(corners, rule))
        at += 2 + count * CORNER.size
    if not document.surfaces or _strange(document.surfaces):
        return None
    if at >= len(data):
        document.problem = CUT
    if document.problem:
        document.whole = data
    document.rest = data[at:]
    return document


def accepts(data):
    """Whether something is a Giga-CAD object or macro, going by what's in it."""
    return bool(_object(data) or _macro(data))
