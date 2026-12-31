"""Works out the lines and text for shapes that are more than one of them."""

import math
from dataclasses import replace

from oldcad import curves
from oldcad.shapes import Area, Fill, Line, Lines, Pen, Table, Text

ARROW = 4, 0.8  # the length and half the width of one on the end of a line, in millimetres on paper
UNDER = 0.2  # how far under the letters a line goes, in heights
LETTER = 1.25  # how far it is from one letter to the next, in widths, for a font we don't have


def arrow(tip, angle, length, half, kind="notch", pen=None, fill=None):
    """An arrowhead, whose angle is the way from its tip to its tail."""
    cos, sin = math.cos(angle), math.sin(angle)

    def at(along, across):
        return tip[0] + along * cos - across * sin, tip[1] + along * sin + across * cos

    corners = {
        "notch": [(0, 0), (length, half), (0.75 * length, 0), (length, -half)],
        "delta": [(0, 0), (length, half), (length, -half)],
        "half": [(0, 0), (length, half), (length, 0)],
        "wire": [(length, half), (0, 0), (length, -half)],
    }[kind]
    points = [at(*corner) for corner in corners]
    if kind == "wire":
        return Line(points, pen)
    return Area([points], fill or Fill(pen.colour), pen)


def line_ends(line, millimetre):
    """What's on the ends of a line, given how long a millimetre on the paper is."""
    points = line.points
    if len(points) < 2:
        return []
    length, half = (size * millimetre for size in ARROW)
    found = []
    for name, tip, tail in ((line.ends[0], points[0], points[1]), (line.ends[1], points[-1], points[-2])):
        if name:
            angle = math.atan2(tail[1] - tip[1], tail[0] - tip[0])
            found.append(arrow(tip, angle, length, half, "delta", replace(line.pen, dashes=(), dots=())))
    return [replace(part, layer=line.layer) for part in found]


def cell_name(row, column):
    """What a spreadsheet calls a cell, such as B3."""
    letters = ""
    column += 1
    while column:
        column, letter = divmod(column - 1, 26)
        letters = chr(65 + letter) + letters
    return f"{letters}{row + 1}"


def cell_text(cell):
    if cell.problem:
        return cell.problem
    if isinstance(cell.value, float):
        return f"{cell.value:.10g}"
    return "" if cell.value is None else str(cell.value)


def table(shape: Table):
    """A grid of lines, and what's in each cell with numbers on its right."""
    (left, top), wide, high = shape.position[:2], sum(shape.widths), sum(shape.heights)
    columns, rows = [left], [top]
    for width in shape.widths:
        columns.append(columns[-1] + width)
    for height in shape.heights:
        rows.append(rows[-1] - height)
    lines = [[(x, top), (x, top - high)] for x in columns] + [[(left, y), (left + wide, y)] for y in rows]
    parts = [Lines(lines, shape.pen, layer=shape.layer)]
    for (row, column), cell in sorted(shape.cells.items()):
        text = cell_text(cell)
        if not text or not (0 <= row < len(shape.heights) and 0 <= column < len(shape.widths)):
            continue
        size = shape.text_height or shape.heights[row] / 2
        gap = (shape.heights[row] - size) / 2
        number = isinstance(cell.value, (int, float)) and not cell.problem
        x = columns[column + 1] - gap if number else columns[column] + gap
        align = "right" if number else "left"
        place = x, rows[row + 1] + gap
        parts.append(Text(place, text, "", size, 0.8 * size, align=align, pen=shape.pen, layer=shape.layer))
    return parts


def text_along(shape: Text, tolerance):
    """The letters of a text, each where it goes on its curve."""
    curve = [point[:2] for point in curves.flatten(shape.along, tolerance)]
    letters, place, done = [], 0, 0
    at = 0
    for letter in shape.text.replace("\n", " "):
        while place < len(curve) - 2 and done + math.dist(curve[place], curve[place + 1]) < at:
            done += math.dist(curve[place], curve[place + 1])
            place += 1
        a, b = curve[place], curve[place + 1] if len(curve) > 1 else (curve[place][0] + 1, curve[place][1])
        length = math.dist(a, b) or 1
        part = (at - done) / length
        point = tuple(p + (q - p) * part for p, q in zip(a, b, strict=True))
        angle = math.atan2(b[1] - a[1], b[0] - a[0])
        if letter != " ":
            letters.append(replace(shape, position=point, text=letter, angle=angle, along=None, align="left"))
        at += shape.width * (LETTER + shape.letter_spacing)
    return letters


def underlines(shape: Text):
    """The line under each line of a text."""
    cos, sin = math.cos(shape.angle), math.sin(shape.angle)
    rows = shape.text.splitlines()
    letters = max(map(len, rows), default=0)
    found = []
    for number, row in enumerate(rows):
        longest = shape.length or letters * shape.width
        length = longest * len(row) / letters if letters else 0
        start = {"left": 0, "centre": -length / 2, "right": -length}[shape.align]
        up = -shape.height * (UNDER + number * shape.line_spacing) * (-1 if shape.mirrored else 1)
        ends = [
            (shape.position[0] + x * cos - up * sin, shape.position[1] + x * sin + up * cos, *shape.position[2:])
            for x in (start, start + length)
        ]
        if length:
            found.append(Line(ends, Pen(colour=shape.pen.colour), layer=shape.layer))
    return found


def dimension(shape, height):
    """The points that are measured, joined up, for a program whose way of drawing it isn't known."""
    points = [point[:2] for point in shape.points]
    parts = [Line(points, shape.pen)] if len(points) > 1 else []
    if shape.text and points:
        middle = tuple(sum(values) / len(points) for values in zip(*points, strict=True))
        parts.append(Text(middle, shape.text, "", height, 0.8 * height, align="centre", pen=shape.pen))
    return parts
