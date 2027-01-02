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
from oldcad.shared.simplify import at_real_size

ROOM = 150, 85  # from the middle to the edges of the screen, a little way inside them
DEEPEST = 150
FURTHEST = 3276  # that a corner can be from the middle
MOST_SURFACES, MOST_CORNERS = 421, 1322  # in memory

LIMITS = wires.limits(PROGRAM, paper=PAPER)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold. Only a macro file that's changed becomes another."""
    return _Writer(original).run()


class _Writer(wires.WireWriter):
    limits, document = LIMITS, Document
    dots, room, deepest = 2 * ROOM[0], ROOM, DEEPEST

    def convert(self, source):
        return convert(source)

    def prepared(self):
        before, original = self.before, self.original
        if before and before.groups == original.groups:
            original = replace(original, groups=[])
        return at_real_size(original)

    def needs(self, found):
        corners = [
            len(part)
            for wire in found
            for part in ([wire.kept.corners] if wire.kept is not None else wires.polygons(wire, raw.MOST_CORNERS))
        ]
        return max(len(corners) / MOST_SURFACES, sum(corners) / MOST_CORNERS)

    def file(self):
        new, source = self.new, self.source
        if any(wire.kept is None and wire.rgb != INK for wire in self.wires):
            new.note("colour-changed: Everything has the same colour, as Giga-CAD has no others")
        document = Document(names=list(source.names) if source else [])
        if source and source.number is not None:
            document.number, document.rest = source.number, bytes([raw.LAST])
        elif document.names:
            document.rest = b""
        self.lost = 0
        for wire in self.wires:
            if wire.kept is None:
                document.surfaces += filter(None, map(self.surface, wires.polygons(wire, raw.MOST_CORNERS)))
            else:
                there = wire.kept.macro <= len(document.names)
                document.surfaces.append(wire.kept if there else replace(wire.kept, macro=0))
        if self.lost > 1e-6:
            new.note("place-changed: Places are at the nearest tenths", self.lost)
        if not document.surfaces:
            raise FormatError("There's nothing in the drawing that Giga-CAD can have, and it doesn't save an empty one")
        return document.to_bytes()

    def surface(self, points):
        if any(abs(value) > FURTHEST for point in points for value in point):
            self.new.note("object-lost: Something was too far away for the program, and was left out")
            return None
        # The program has no single points, so they're very short lines.
        points = points if len(points) > 1 else [points[0], (points[0][0] + 1 / raw.TENTHS, *points[0][1:])]
        surface = Surface.made(points)
        pairs = zip(points, surface.points, strict=True)
        self.lost = max(self.lost, *(abs(a - b) for pair in pairs for a, b in zip(*pair, strict=True)))
        return surface
