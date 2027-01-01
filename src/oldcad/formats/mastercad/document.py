"""The parts of a Master CAD 1.00 model or print file, as they're stored.

A model is a list of points, and then a list of elements, which are lines and flat faces between some of those points.
Each element has points of its own, in the same order. A print file is what was on the screen, as single lines. All of
the numbers are whole, with their high byte first. Neither kind of file starts with a name, so the numbers have to fit.
"""

import struct
from dataclasses import dataclass, field

from oldcad.errors import FormatError, UnknownFormat

HEADER = struct.Struct(">2i")
POINT = struct.Struct(">3i")
ELEMENT = struct.Struct(">5i")
SEGMENT = struct.Struct(">4i")
STEPS = 2000  # of a model, to a metre
WALL, FLAT = 0, 1  # kinds of element: a line with some height, and everything else
NO_SHADE, MASTER_SHADE, BLACK, WHITE = 0, 1, -1, -9
SHADES = NO_SHADE, MASTER_SHADE, BLACK, -2, -3, -4, -5, -6, -7, WHITE
PRINT = 1  # what a print file starts with
PRINT_STEPS = 2500  # of a print file, to a metre of the drawing
PAGE = 655, 500  # how wide and high the page is in those, for each time that it's smaller than the drawing
END = (-222,) * 4
ENOUGH = 2  # whole elements that a model which was cut off needs, to be told from something else
CUT = "The file ends too early"


@dataclass
class Element:
    points: list  # of three numbers
    kind: int = WALL
    shade: int = NO_SHADE
    object: int = 0


@dataclass
class Document:
    """A model."""

    elements: list = field(default_factory=list)
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        elements, whole = _elements(data)
        if not whole and len(elements) < ENOUGH:
            raise UnknownFormat("Not a Master CAD model")
        if not whole and not tolerant:
            raise FormatError(CUT)
        return cls(elements, "" if whole else CUT)

    def to_bytes(self):
        points, elements = [], []
        for element in self.elements:
            rest = len(element.points), element.kind, element.shade, element.object
            elements.append(ELEMENT.pack(len(points), *rest))
            points += element.points
        parts = (POINT.pack(*point) for point in points)
        return b"".join([HEADER.pack(len(points), len(elements)), *parts, *elements])


@dataclass
class PrintFile:
    """The lines that were inside the page on the screen."""

    zoom: int = 100
    lines: list = field(default_factory=list)  # of four numbers each
    problem: str = ""

    @classmethod
    def parse(cls, data, tolerant=False):
        if not _is_print(data):
            raise UnknownFormat("Not a Master CAD print file")
        _, zoom = HEADER.unpack_from(data)
        size = (len(data) - HEADER.size) // SEGMENT.size * SEGMENT.size
        lines = list(SEGMENT.iter_unpack(data[HEADER.size : HEADER.size + size]))
        whole = lines[-1] == END and HEADER.size + size == len(data)
        if not whole and not tolerant:
            raise FormatError(CUT)
        return cls(zoom, lines[:-1] if lines[-1] == END else lines, "" if whole else CUT)

    def to_bytes(self):
        lines = (SEGMENT.pack(*line) for line in [*self.lines, END])
        return b"".join([HEADER.pack(PRINT, self.zoom), *lines])


def _elements(data):
    """The elements of a model, as far as they make sense, and whether that's all there should be."""
    if len(data) < HEADER.size:
        return [], False
    count, total = HEADER.unpack_from(data)
    start = HEADER.size + count * POINT.size
    size = start + total * ELEMENT.size
    if count < 0 or total < 0 or total > count or size < len(data) or start > len(data):
        return [], False
    found, place = [], 0
    for number in range(min(total, (len(data) - start) // ELEMENT.size)):
        first, many, kind, shade, item = ELEMENT.unpack_from(data, start + number * ELEMENT.size)
        if (
            first != place
            or not 0 < many <= count - first
            or kind not in (WALL, FLAT)
            or shade not in SHADES
            or item < 0
        ):
            return [], False
        points = data[HEADER.size + first * POINT.size : HEADER.size + (first + many) * POINT.size]
        found.append(Element(list(POINT.iter_unpack(points)), kind, shade, item))
        place += many
    return found, size == len(data) and place == count


def _is_print(data):
    if len(data) < HEADER.size + SEGMENT.size:
        return False
    start, zoom = HEADER.unpack_from(data)
    if start != PRINT or not 1 <= zoom <= 1000:
        return False
    # Only the last line can be the end, and one that was cut off still has lines on a page.
    *lines, last = SEGMENT.iter_unpack(data[HEADER.size : len(data) - (len(data) - HEADER.size) % SEGMENT.size])
    return END not in lines and (last == END or len(lines) >= ENOUGH and _on_page([*lines, last], zoom))


def _on_page(lines, zoom):
    return all(0 <= value <= size * zoom for line in lines for value, size in zip(line, PAGE * 2, strict=True))


def accepts(data):
    """Whether it's a model or a print file. They don't say so, but every number in them has to fit the others."""
    data = bytes(data)
    if _is_print(data):
        return True
    elements, whole = _elements(data)
    return whole or len(elements) >= ENOUGH


def parse(data, tolerant=False):
    data = bytes(data)
    return (PrintFile if _is_print(data) else Document).parse(data, tolerant)
