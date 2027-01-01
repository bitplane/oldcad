"""Turns a general drawing into a Giga-CAD object.

The program has surfaces in space with up to 30 corners, which can be in macros with a name. Ones that came from there
and haven't changed stay as they are. A new drawing is made as big as the screen.
"""

from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.gigacad import document as raw
from oldcad.formats.gigacad.convert import INK, PAPER, PROGRAM, convert
from oldcad.formats.gigacad.document import Document, Surface
from oldcad.shared import wires

ROOM = 150, 85  # from the middle to the edges of the screen, a little way inside them
DEEPEST = 150
FURTHEST = 3276  # that a corner can be from the middle
MOST_SURFACES, MOST_CORNERS = 421, 1322  # in memory

LIMITS = wires.limits(PROGRAM, paper=PAPER)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold. Only a macro file that's changed becomes another."""
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    if before and before == original:
        return source.to_bytes(), []
    if before and before.unit != original.unit:
        before = None
    same = wires.unchanged(original, before)
    plain = replace(original, groups=[]) if before and before.groups == original.groups else original
    found, new = wires.wires(plain, LIMITS, same, _needs, 1, 0 if before else 2 * ROOM[0])
    if not before:
        found, _ = wires.placed(found, new, ROOM, DEEPEST)
    if any(wire.kept is None and wire.rgb != INK for wire in found):
        new.note("colour-changed: Everything has the same colour, as Giga-CAD has no others")
    alone = before and source.number is not None
    document = Document(names=list(source.names) if before else [])
    if alone:
        document.number, document.rest = source.number, bytes([raw.LAST])
    elif document.names:
        document.rest = b""
    lost = 0
    for wire in found:
        if wire.kept is not None:
            there = wire.kept.macro <= len(document.names)
            document.surfaces.append(wire.kept if there else replace(wire.kept, macro=0))
            continue
        for points in wires.polygons(wire, raw.MOST_CORNERS):
            if any(abs(value) > FURTHEST for point in points for value in point):
                new.note("object-lost: Something was too far away for the program, and was left out")
                continue
            # The program has no single points, so they're very short lines.
            points = points if len(points) > 1 else [points[0], (points[0][0] + 1 / raw.TENTHS, *points[0][1:])]
            surface = Surface.made(points)
            lost = max(
                lost,
                *(abs(a - b) for p, q in zip(points, surface.points, strict=True) for a, b in zip(p, q, strict=True)),
            )
            document.surfaces.append(surface)
    if lost > 1e-6:
        new.note("place-changed: Places are at the nearest tenths", lost)
    if not document.surfaces:
        raise FormatError("There's nothing in the drawing that Giga-CAD can have, and it doesn't save an empty one")
    return document.to_bytes(), new.notes


def _needs(found):
    """How much of the room there is some wires take."""
    corners = [
        len(part)
        for wire in found
        for part in ([wire.kept.corners] if wire.kept is not None else wires.polygons(wire, raw.MOST_CORNERS))
    ]
    return max(len(corners) / MOST_SURFACES, sum(corners) / MOST_CORNERS)
