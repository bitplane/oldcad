"""Finds a sheet and a scale for a drawing from elsewhere, for the Atari programs that only have a few sheets."""

import math
from dataclasses import replace

from oldcad.model import drawing
from oldcad.model.shapes import Marker
from oldcad.shared.extent import around
from oldcad.shared.simplify import at_real_size

MARGIN = 0.95  # how much of the sheet a drawing takes up, at most
CLOSE = 1.04  # how much bigger than the part to draw on a sheet can be, as that leaves out the edges of the paper
EDGE = 0.5  # millimetres that have to be free at the edge of a sheet
TINY = 0.02  # of the sheet, for a drawing that's made bigger


def _is_mark(item):
    return bool(item.picture) and all(isinstance(shape, Marker) for shape in item.picture)


class Paper:
    """One of a program's sheets, and where things go on it. Places on it are in units from its top left, going down."""

    def __init__(self, original, program, sheets, unit, usual):
        self.program = program
        self.sheets = sheets  # by number: the name of each, and how wide and high it is, in units
        self.unit = unit  # millimetres
        self.usual = usual  # the numbers of an upright one and of a wide one
        self.notes = []
        self.scale, self.offset = 1, (0, 0)  # millimetres in the drawing for each on the sheet, and then on that
        scales = {layer.scale for layer in original.layers.values() if layer.scale}
        if original.sheet and (original.views or len(scales) == 1):
            self.scale = 1 if original.views else scales.pop()
            self.for_sheet(original)
        else:
            self.choose(original)
        self.high = self.sheets[self.number][1][1]

    def for_sheet(self, original):
        """The sheet that's most like one that the drawing has."""
        if at_real_size(original) is not original:
            ((_, view),) = original.views.items()
            size, inch = drawing.UNITS.get(original.unit, 1) / view.scale, drawing.UNITS[original.sheet.unit]
            self.scale = view.scale
            self.offset = tuple(
                start * size + place * inch for start, place in zip(view.origin, view.corner, strict=True)
            )
        wanted = original.millimetres
        for number in self.sheets:
            if all(abs(a - b) < 0.1 for a, b in zip(self.size(number), wanted, strict=True)):
                self.number = number
                return
        shares = {number: min(a / b for a, b in zip(self.size(number), wanted, strict=True)) for number in self.sheets}
        fits = [number for number, share in shares.items() if share * CLOSE >= 1]
        self.number = (
            min(fits, key=lambda number: math.prod(self.size(number))) if fits else max(shares, key=shares.get)
        )
        if not fits:
            share = shares[self.number]
            self.notes.append(f"place-changed: The sheet is smaller, as {self.program} doesn't have paper that big")
            self.scale /= share
            self.offset = tuple(value * share for value in self.offset)
            wanted = [length * share for length in wanted]
        self.offset = tuple(
            value + (a - b) / 2 for value, a, b in zip(self.offset, self.size(self.number), wanted, strict=True)
        )

    def choose(self, original):
        """Find a sheet and a scale for a drawing that doesn't have one."""
        # Marks aren't written, so they don't need any room.
        seen = [item for item in original.objects if item.children or not _is_mark(item)]
        left, bottom, right, top = around(replace(original, objects=seen))
        needed = right - left, top - bottom
        known = {layer.scale for layer in original.layers.values() if layer.scale}
        known |= {item.scale for item in original.everything() if item.scale}
        self.scale = known.pop() if len(known) == 1 else 0
        if self.scale:
            self.number = self.least(needed, self.scale)
            if not self.number:
                self.notes.append(
                    f"scale-changed: It's too big for {self.program}'s paper at 1:{self.scale:g}, so it's smaller"
                )
                self.scale = 0
        if not self.scale:
            self.number = self.usual[0] if needed[1] >= needed[0] else self.usual[1]
            share = max(need / (length * MARGIN) for need, length in zip(needed, self.size(self.number), strict=True))
            self.scale = 1
            if share > 1:
                steps = (step * 10**power for power in range(300) for step in (1, 2, 5))
                self.scale = next(step for step in steps if step >= share)
            elif 0 < share < TINY:
                self.scale = max(1e-6, 10.0 ** math.ceil(math.log10(share)))
        if self.scale != 1:
            self.notes.append(f"scale-changed: It's at 1:{self.scale:g} on the sheet")
        middle = (left + right) / 2, (bottom + top) / 2
        size = self.size(self.number)
        edge = EDGE * self.scale
        far = [length * self.scale - edge for length in size]
        if seen and (left < edge or bottom < edge or right > far[0] or top > far[1]):
            self.notes.append("place-changed: It was moved to the middle of the sheet")
            self.offset = tuple(length / 2 - place / self.scale for length, place in zip(size, middle, strict=True))

    def least(self, needed, scale):
        """The smallest sheet with room for something, or None."""
        fits = [
            number
            for number in self.sheets
            if all(need <= (length - 2 * EDGE) * scale for need, length in zip(needed, self.size(number), strict=True))
        ]
        return min(fits, key=lambda number: math.prod(self.size(number)), default=None)

    def scaled(self, original):
        """The drawing with the scale on its layers, for what has a size on paper."""
        layers = {number: replace(layer, scale=layer.scale or self.scale) for number, layer in original.layers.items()}
        return original if original.sheet else replace(original, layers=layers)

    def at(self, point):
        """A place on the sheet in units, from one in the drawing in millimetres."""
        x, y = (value / self.scale + away for value, away in zip(point[:2], self.offset, strict=True))
        return x / self.unit, self.high - y / self.unit

    def long(self, length):
        return length / self.scale / self.unit

    def size(self, number):
        """How big the part of a sheet is that can be drawn on, in millimetres."""
        return tuple(length * self.unit for length in self.sheets[number][1])
