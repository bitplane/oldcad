"""Turns a general drawing into a CAD-M file.

The program has polygons in space with up to 16 corners and one of three colours. Ones that came from there and haven't
changed keep their bytes. A new drawing is made as big as the screen.
"""

from dataclasses import replace

from oldcad.formats.cadm import document as raw
from oldcad.formats.cadm.convert import PROGRAM, convert
from oldcad.formats.cadm.document import Document, Polygon
from oldcad.shared import c64, wires
from oldcad.shared.colours import distance

ROOM = 8000, 8000  # from the middle to the edges of the program's world, a little way inside them
DOTS = 150  # that a new drawing is across
COLOURS = c64.BLACK, c64.WHITE, 7, c64.LIGHT_RED  # of the paper and the lines, as the program starts
USED = 3  # colours for lines
MEMORY = 12000  # bytes that are sure to be free

LIMITS = replace(wires.limits(PROGRAM, palette=c64.COLOURS), about=("comment",))


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    if before and before == original:
        return source.to_bytes(), []
    if before and before.unit != original.unit:
        before = None
    same = wires.unchanged(original, before)
    limits = replace(LIMITS, paper=_nearest(original.paper, c64.COLOURS))
    found, new = wires.wires(original, limits, same, _needs, 1, 0 if before else DOTS)
    if not before:
        found, _ = wires.placed(found, new, ROOM, ROOM[0])
    numbers = _colours(before.source.colours if before else COLOURS, found, new, bool(same))
    document = Document(_header(before, numbers))
    if original.comment != document.text:
        document.header = (
            document.header[: raw.NOTE.start] + raw.note(original.comment) + document.header[raw.NOTE.stop :]
        )
    lost = 0
    for wire in found:
        if wire.kept is not None:
            document.polygons.append(wire.kept)
            continue
        shown = [c64.COLOURS[number] for number in numbers[1:]]
        colour = shown.index(_nearest(wire.rgb, shown)) + 1
        if shown[colour - 1] != wire.rgb:
            new.note(f"colour-changed: There are only {USED} colours, so some became the nearest of those")
        for points in wires.polygons(wire, raw.MOST_POINTS):
            whole = [tuple(round(value) for value in point) for point in points]
            if any(abs(value) > raw.WORLD for point in whole for value in point):
                new.note("object-lost: Something was too far away for the program, and was left out")
                continue
            lost = max(
                lost, *(abs(a - b) for p, q in zip(points, whole, strict=True) for a, b in zip(p, q, strict=True))
            )
            document.polygons.append(Polygon.made(whole, colour))
    if lost > 1e-6:
        new.note("scale-changed: Places are at the nearest whole numbers")
    return document.to_bytes(), new.notes


def _needs(found):
    """How much of the room there is some wires take."""
    points = [
        len(part)
        for wire in found
        for part in ([wire.kept.points] if wire.kept is not None else wires.polygons(wire, raw.MOST_POINTS))
    ]
    return max(len(points) / raw.MOST_POLYGONS, sum(13 + 6 * count for count in points) / MEMORY)


def _nearest(rgb, colours):
    return min(colours, key=lambda other: distance(other, rgb))


def _header(before, numbers):
    """The start of the file, with the colours in it."""
    header = before.source.header if before else Document.new(numbers).header
    return header[: raw.COLOURS.start] + bytes(numbers[::-1]) + header[raw.COLOURS.stop :]


def _colours(numbers, found, new, kept):
    """The numbers of the colours of the paper and the three kinds of lines."""
    paper = c64.COLOURS.index(new.paper)
    numbers = [paper, *numbers[1:]]
    wanted = [c64.COLOURS.index(rgb) for rgb in wires.common(found, USED)]
    if kept:
        return numbers  # as what's there already uses them
    free = [place for place in range(1, USED + 1) if numbers[place] not in wanted]
    for number in wanted:
        if number not in numbers[1:]:
            numbers[free.pop(0)] = number
    return numbers
