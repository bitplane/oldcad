"""Lettering that's made of lines, for the programs whose letters we know."""

import itertools
import math
import unicodedata
from dataclasses import dataclass, field, replace
from importlib import import_module

from oldcad.model.shapes import Lines, Text
from oldcad.shared.fonts import PLACES

BOLD = 0.16  # how wide the lines of bold letters are, in heights of a capital


@dataclass(frozen=True)
class Lettering:
    """Letters on a grid, from the left end of the line that they stand on."""

    letters: dict  # the lines in each one, as lists of points
    height: float  # of a capital, in steps of the grid
    width: float  # of a letter
    step: float  # from the start of a letter to the start of the next
    under: float  # how far down a line under them is
    over: float  # how much longer that is than they are
    steps: dict = field(default_factory=dict)  # one for each letter, if they aren't all as wide

    def starts(self, row):
        """Where each letter of a row starts, and where the last line of them ends."""
        if not self.steps:
            return [place * self.step for place in range(len(row))], len(row) * self.step - self.step + self.width
        starts = list(itertools.accumulate((self.steps.get(letter, 0) for letter in row), initial=0))
        return starts[:-1], max(self.reach(row), default=starts[-1])

    def reach(self, row):
        """How far along every point in a row is, for letters with their own steps."""
        starts = itertools.accumulate((self.steps.get(letter, 0) for letter in row), initial=0)
        letters = zip(starts, row, strict=False)
        return [start + x for start, letter in letters for line in self.letters.get(letter, ()) for x, _ in line]


class _Fonts(dict):
    """Fonts by their names, which come from their own modules when somebody looks for them."""

    def __contains__(self, name):
        if not super().__contains__(name) and name in PLACES:
            import_module(PLACES[name])
        return super().__contains__(name)

    def __missing__(self, name):
        if name in self:
            return self[name]
        raise KeyError(name)

    def get(self, name, default=None):
        return super().get(name, default) if name in self else default


KNOWN = _Fonts()


def lines(text: Text):
    """What a text looks like in a font that's in `KNOWN`."""
    font = KNOWN[text.font]
    rows = text.text.splitlines()
    longest = max((font.starts(row)[1] for row in rows), default=0)
    wide = text.length / longest if text.length and longest and not text.letter_spacing else text.width / font.width
    gaps = [text.letter_spacing * font.width] * len(rows)
    if text.length and text.letter_spacing:
        gaps = [(text.length / wide - font.starts(row)[1]) / max(1, len(row) - 1) for row in rows]
    tall = text.height / font.height
    cos, sin, lean = math.cos(text.angle), math.sin(text.angle), math.tan(text.slant)
    found = []
    for number, row in enumerate(rows):
        starts, length = font.starts(row)
        starts = [start + gaps[number] * place for place, start in enumerate(starts)]
        length += gaps[number] * max(0, len(row) - 1)
        start = {"left": 0, "centre": -length / 2, "right": -length}[text.align]
        strokes = [
            [(x + place, y, lean) for x, y in stroke]
            for place, letter in zip(starts, row, strict=True)
            for stroke in font.letters.get(letter, ())
        ]
        if text.underlined:
            strokes.append([(0, -font.under, 0), (length + font.over, -font.under, 0)])
        for stroke in strokes:
            points = []
            for x, y, slope in stroke:
                up = y * tall
                along = (x + start) * wide + up * slope
                up = (up - number * text.line_spacing * text.height) * (-1 if text.mirrored else 1)
                place = text.position[0] + along * cos - up * sin, text.position[1] + along * sin + up * cos
                points.append((*place, *text.position[2:]))
            found.append(points)
    pen = text.pen
    if text.bold and pen.width < BOLD * text.height:
        pen = replace(pen, weight=1, width=BOLD * text.height, round=True, on_paper=False)
    return Lines(found, pen, layer=text.layer)


def drawn(shape: Text, font, note):
    """A text as the lines of one of the fonts here, for a program without letters, or None if nobody would see it.

    `note` is called with what changed.
    """
    known = KNOWN[font]
    plain = "".join(nearest(letter, known.letters) for letter in shape.text)
    if not plain.strip() or not shape.height:
        return None
    if plain != shape.text:
        note("text-changed: Some of the letters became the nearest ones that there are lines for")
    note("text-changed: A text became the lines of its letters")
    width = shape.width or shape.height * known.width / known.height
    return lines(replace(shape, text=plain, font=font, width=width))


def strokes(code):
    """The lines in a letter, from their points. For an X they're "0,0 4,8/0,8 4,0"."""
    return [[tuple(map(float, point.split(","))) for point in line.split()] for line in code.split("/") if line]


def strokes_of_dots(rows, across):
    """The lines in a letter that's made of dots, given its rows from the top, with the leftmost dot in the highest bit.

    Dots that touch are joined up, corner to corner only where nothing else joins them. One on its own is a line
    that goes nowhere. Lines inside a solid part are left out, as they'd show when it's bigger. The last row is at 0.
    """
    dots = {(x, len(rows) - 1 - y) for y, row in enumerate(rows) for x in range(across) if row >> (across - 1 - x) & 1}
    found, joined = [], set()

    def full(corner):
        x, y = corner
        return {(x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)} <= dots

    def beside(x, y, up):
        """The two squares of dots that share the side from here to the next dot."""
        return ((x, y), (x - 1, y)) if up else ((x, y), (x, y - 1))

    for step_x, step_y in ((1, 0), (0, 1), (1, 1), (1, -1)):
        steps = set()
        for x, y in dots:
            there = x + step_x, y + step_y
            corner = step_x and step_y and ({(x + step_x, y), (x, y + step_y)} & dots)
            if there in dots and not corner and not (0 in (step_x, step_y) and all(map(full, beside(x, y, step_y)))):
                steps.add((x, y))
        for x, y in sorted(steps):
            if (x - step_x, y - step_y) in steps:
                continue
            end = x, y
            while end in steps:
                joined.add(end)
                end = end[0] + step_x, end[1] + step_y
            joined.add(end)
            found.append([(x, y), end])
    return found + [[dot, dot] for dot in sorted(dots - joined)]


def edges(dots):
    """The lines round some dots, and round the holes in them."""
    sides = {}
    for x, y in dots:
        corners = [(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)]
        beside = [(x, y - 1), (x + 1, y), (x, y + 1), (x - 1, y)]
        for start, end, other in zip(corners, corners[1:] + corners[:1], beside, strict=True):
            if other not in dots:
                sides.setdefault(start, []).append(end)
    found = []
    while sides:
        start = place = min(sides)
        edge, before = [], None
        while not edge or place != start:
            end = sides[place].pop()
            if not sides[place]:
                del sides[place]
            way = end[0] - place[0], end[1] - place[1]
            if way != before:
                edge.append(place)
            place, before = end, way
        found.append([*edge, start])
    return found


def nearest(letter, known):
    """The same letter if there are lines for it, or else without its accent, or a question mark."""
    plain = unicodedata.normalize("NFKD", letter)[0]
    return next((one for one in (letter, plain) if one in known or one.isspace()), "?")
