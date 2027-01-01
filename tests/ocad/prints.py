"""Reads the shapes in an EPS file that OCAD printed, in hundredths of a millimetre from the middle of the page."""

import re
from dataclasses import dataclass, field

from oldcad.shared import curves
from oldcad.model.shapes import Bezier

MIDDLE = 5000
NUMBER = re.compile(r"-?\d+(\.\d+)?$")


@dataclass
class Printed:
    colour: tuple  # cyan, magenta, yellow and black, up to 200
    kind: str  # "line", "area" or "dot"
    lines: list = field(default_factory=list)  # a list of points for each
    width: float = 0
    ends: tuple = (0, 0)  # the join and the cap


def shapes(data, step=1):
    """Everything that's drawn, from the bottom to the top. Curves are short lines to within a step."""
    text = data.decode("latin-1")
    words = text[text.index("eoclip n") + 8 : text.index("showpage", text.index("eoclip n"))].split()
    found, numbers, lines = [], [], []
    colour, width, join, cap = (0, 0, 0, 200), 1, 1, 0
    for word in words:
        if NUMBER.match(word):
            numbers.append(float(word))
            continue
        if word == "n":
            lines = []
        elif word == "m":
            lines.append([(numbers[0] - MIDDLE, numbers[1] - MIDDLE)])
        elif word == "l":
            x, y = lines[-1][-1]
            lines[-1].append((x + numbers[0], y + numbers[1]))
        elif word == "c":
            # Each point is counted from the one before it.
            place, points = lines[-1][-1], [lines[-1][-1]]
            for x, y in zip(numbers[::2], numbers[1::2], strict=True):
                points.append((place[0] + x, place[1] + y))
            lines[-1] += curves.flatten(Bezier(points), step)[1:]
        elif word in ("S", "s", "f", "b"):
            kind = "area" if word == "f" else "line"
            found.append(Printed(colour, kind, lines, 0 if word == "f" else width, (join, cap)))
        elif word == "d":
            x, y, radius = numbers
            found.append(Printed(colour, "dot", [[(x - MIDDLE, y - MIDDLE)]], 2 * radius))
        elif word == "ci":
            x, y, radius = numbers
            found.append(Printed(colour, "circle", [[(x - MIDDLE, y - MIDDLE), (radius, 0)]], width))
        elif word == "cmyk":
            colour = tuple(numbers)
        elif word == "w":
            width = numbers[0]
        elif word == "j":
            join = int(numbers[0])
        elif word == "J":
            cap = int(numbers[0])
        numbers = []
    return found
