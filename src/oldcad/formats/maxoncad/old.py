"""Reads the files of version 1, which have marks in them and no letters."""

import math
import struct
from dataclasses import replace

from oldcad.formats.maxoncad.document import (
    DIMENSIONS,
    NUMBERS,
    Element,
    Layer,
    Library,
    Measure,
    Symbol,
    text_at,
)

SLANT = 0.2618  # of leaning letters, which these files don't say
MARK = b"\xff\xff\xff"
SETTINGS, END, LAYER, LAYER_END, LIBRARY, LIBRARY_END, SYMBOL, SYMBOL_END = 1, 2, 3, 4, 7, 8, 9, 10
USED_LIBRARY, USED_LIBRARY_END, USED_SYMBOL, GROUP, FIXED_GROUP = 11, 12, 13, 14, 15
TAGS = {
    1: "LINE", 2: "CIRC", 3: "CARC", 4: "ELLP", 5: "EARC", 6: "RELL", 7: "REAC", 8: "POLY", 9: "TEXT", 10: "SYMB",
    13: "SIDE", 14: "MLIN", 15: "MARC",
}  # fmt: skip
GROUPED = 0x40  # its kind, if the number of a group comes next
TURN = math.tau / 2**30
ANGLES = {"CARC": 2, "EARC": 2, "RELL": 1, "REAC": 3, "MARC": 4}  # how many of the last numbers are angles


def read(document, data):
    """Fill in a document."""
    _Reader(document, data).run()


class _Group:
    def __init__(self, parent, kind, count, fixed=None):
        self.parent, self.kind, self.count, self.fixed = parent, kind, count, fixed
        self.members = []
        self.sides, self.measure = {}, None  # of a dimension


class _Reader:
    def __init__(self, document, data):
        self.new, self.data, self.place = document, data, 4
        self.groups = []

    def numbers(self, form):
        found = struct.unpack_from(">" + form, self.data, self.place)
        self.place += struct.calcsize(">" + form)
        return found

    def text(self):
        found, self.place = text_at(self.data, self.place, 4)
        return found

    def run(self):
        new, top = self.new, []
        try:
            self.marks(top)
        except (struct.error, ValueError, LookupError, OverflowError):
            new.problem = "The file is cut short, or there's something in it that isn't known"
        new.elements = self.in_groups(top)
        new.fonts = {1: b""}
        looks = dict.fromkeys(one.pen for one in _all(new.elements + [e for s in new.symbols for e in s.elements]))
        new.pens = dict(enumerate(looks, 1))

    def marks(self, top):
        """Everything in the file. What's in a group goes in `top` as well, to be sorted out later."""
        new, layer, symbol = self.new, None, None
        while True:
            start = self.data[self.place : self.place + 4]
            self.place += 4
            if start[:3] != MARK:
                if symbol is not None:
                    symbol[2].append(self.symbol_part(start))
                elif layer is not None:
                    top.append(self.element(start, layer))
                else:
                    raise ValueError
                continue
            mark = start[3]
            if mark in (END, LIBRARY_END):
                return
            if mark == SETTINGS:
                _, _, x, y = self.numbers("2I2i")
                new.origin = float(x), float(y)
            elif mark == GROUP:
                self.groups.append(_Group(*self.numbers("I2H")))
            elif mark == FIXED_GROUP:
                parent, kind, count, x, y = self.numbers("I2H2i")
                self.groups.append(_Group(parent, kind, count, (float(x), float(y))))
            elif mark == USED_LIBRARY:
                new.libraries.append(Library(self.text(), self.text()))
            elif mark == USED_SYMBOL:
                library = new.libraries.pop()
                new.libraries.append(replace(library, symbols=(*library.symbols, self.text())))
                new.references[len(new.references) + 1] = len(new.libraries) - 1, new.libraries[-1].symbols[-1]
            elif mark == LAYER:
                name = self.text()
                layer = len(new.layers) + 1
                new.layers.append(Layer(layer, *self.numbers("2H"), name))
            elif mark == LAYER_END:
                layer = None
            elif mark == SYMBOL:
                symbol = self.text(), tuple(map(float, self.numbers("4i"))), []
            elif mark == SYMBOL_END:
                new.symbols.insert(0, Symbol(symbol[0], symbol[1], tuple(reversed(symbol[2]))))
                symbol = None
            elif mark not in (USED_LIBRARY_END, LIBRARY):
                raise ValueError

    def element(self, start, layer):
        """An object, with the group that it's in."""
        kind, *pen = start
        number = self.numbers("I")[0] if kind & GROUPED else None
        if number == 0:
            raise ValueError
        group = self.groups[number - 1] if number else None
        tag = TAGS[kind & ~GROUPED]
        made = Element(tag, layer, tuple(pen))
        if tag in NUMBERS:
            numbers = self.numbers(f"{NUMBERS[tag]}i")
            flat = len(numbers) - ANGLES.get(tag, 0)
            made = replace(made, numbers=(*map(float, numbers[:flat]), *(one * TURN for one in numbers[flat:])))
            if tag in ("MLIN", "MARC"):
                ends, size, unit, step = self.numbers("4I")
                made = replace(made, kind=ends, size=size)
                if group:
                    group.measure = unit, step
        elif tag == "SIDE":
            *numbers, side = self.numbers("4iI")
            made = replace(made, tag="LINE", numbers=tuple(map(float, numbers)))
            if group:
                group.sides[side] = made.numbers[:2]
        elif tag == "POLY":
            x, y, words = self.numbers("2iI")
            end, steps = self.place + 2 * words, []
            while self.place < end:
                # How many words the next steps have, which is less than 0 if each step needs two.
                here = self.numbers("h")[0]
                steps += self.numbers(f"{here}h" if here > 0 else f"{-here // 2}i")
            if len(steps) % 2:
                raise ValueError
            self.place = end + end % 4
            made = replace(made, numbers=(float(x), float(y), *map(float, steps)))
        elif tag == "TEXT":
            x, y, align, width, height, angle = self.numbers("2iI3i")
            numbers = float(x), float(y), float(height), width / (height or 1), angle * TURN, SLANT
            made = replace(made, numbers=numbers, kind=align, text=self.text(), looks=self.text())
        elif tag == "SYMB":
            x, y, *parts, symbol = self.numbers("2i" + "iI" * 4 + "I")
            turned = (_real(*parts[at : at + 2]) for at in range(0, 8, 2))
            library, name = self.new.references.get(symbol, (0, b""))
            made = replace(made, numbers=(float(x), float(y), *turned), text=name, library=library)
        return group, made

    def symbol_part(self, start):
        """An object in a symbol, which has its own way to keep the round ones."""
        _, kind, *pen = start
        pen = (*pen, 0)
        if kind == 1:
            return Element("LINE", 0, pen, tuple(map(float, self.numbers("4i"))))
        if kind not in (2, 3):
            raise ValueError
        x, y, wide, high = map(float, self.numbers("4i"))
        turn, *ends = (one * TURN for one in self.numbers("3i" if kind == 3 else "i"))
        # Then it has what it works out from those: the angles in 256ths and where the ends are, and the sine and cosine.
        self.numbers("2I2i4i" if kind == 3 else "2i")
        size, turned = ((wide,), ()) if wide == high else ((wide, high), (turn,) if turn else ())
        tag = {(1, 0): "CIRC", (1, 2): "CARC", (2, 0): "ELLP", (2, 2): "EARC", (3, 0): "RELL", (3, 2): "REAC"}
        return Element(tag[len(size + turned), len(ends)], 0, pen, (x, y, *size, *turned, *ends))

    def in_groups(self, top):
        """The objects, with the groups first as the newer version has them."""
        loose = []
        for group, made in top:
            (group.members if group else loose).append(made)
        for group in self.groups:
            group.members.reverse()  # as they're from the last to the first
        found = []
        for number, group in enumerate(self.groups, 1):
            if 0 < group.parent < number:
                self.groups[group.parent - 1].members.append(group)
            else:
                found.append(group)
        return [*(_made(one) for one in found if one.members), *loose]


def _real(number, power):
    """A number that's kept as a fraction and a power of two."""
    return math.ldexp(number / 2**31, power - 2**32 if power >= 2**31 else power)


def _made(one):
    if isinstance(one, Element):
        return one
    members = tuple(map(_made, one.members))
    measure = None
    if one.kind in DIMENSIONS:
        measure = _measure(one, next((x.numbers for x in members if x.tag in ("MLIN", "MARC")), ()))
    return Element("GRP ", kind=one.kind, fixed=one.fixed, measure=measure, members=members)


def _measure(one, numbers):
    """What the newer version says about a dimension. A point that has no line here is at an end of what's measured."""
    unit, step = one.measure or (3, 3)
    ends = (numbers[4:6], numbers[6:8]) if len(numbers) == 8 else ((0.0, 0.0), (0.0, 0.0))
    first, second = (one.sides.get(side, ends[side - 1]) for side in (1, 2))
    return Measure(first, second, unit, step, sum(one.sides))


def _all(elements):
    for one in elements:
        if one.members:
            yield from _all(one.members)
        elif one.tag != "GRP ":
            yield one
