"""Works out the lines and text for shapes that are more than one of them."""

import math
from dataclasses import replace

from oldcad.model.shapes import Arc, Area, Ellipse, Fill, Line, Lines, Outline, Pen, Table, Text
from oldcad.shared import curves

ARROW = 4, 0.8  # the length and half the width of one on the end of a line, in millimetres on paper
CLOSE = 1e-6  # of the size of something, for numbers that are the same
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
    return Area([points], fill or Fill(pen.colour, cover=min(1, pen.weight)), pen)


def line_ends(line, millimetre):
    """What's on the ends of a line or an arc, given how long a millimetre on the paper is."""
    pen = replace(line.pen, dashes=(), dots=())
    found = []
    for place, (name, size) in enumerate(zip(line.ends, line.end_sizes, strict=True)):
        length, half = ARROW[0] * millimetre, ARROW[1] * millimetre
        if size:
            length, half = size, size * ARROW[1] / ARROW[0]
        tip, tail = _end_of(line, place, length)
        if not name or tip is None:
            continue
        if name == "bullet":
            circle = Arc(tip, length / 2, 0, math.tau, pen)
            found.append(Area([circle], Fill(pen.colour, cover=min(1, pen.weight)), pen))
        else:
            angle = math.atan2(tail[1] - tip[1], tail[0] - tip[0])
            found.append(arrow(tip, angle, length, half, "delta", pen))
    return [replace(part, layer=line.layer) for part in found]


def _end_of(line, last, length):
    """The first or last point, and one that's on the way back from there."""
    if isinstance(line, Arc):
        start, end = (line.end, line.start) if last else (line.start, line.end)
        turn = math.copysign(2 * math.asin(min(1, length / (2 * line.radius))) if line.radius else 0, end - start)
        (x, y), more = line.centre[:2], line.centre[2:]
        return [
            (x + line.radius * math.cos(angle), y + line.radius * math.sin(angle), *more)
            for angle in (start, start + turn)
        ]
    points = line.points
    if len(points) < 2:
        return None, None
    return (points[-1], points[-2]) if last else (points[0], points[1])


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


def closed(edge, fill, pen):
    """A closed line or curve, which can be filled or not, and have a line around it or not."""
    if fill:
        return [Area([edge], fill, pen)]
    if not pen:
        return []
    return [Line(edge, pen, True) if isinstance(edge, list) else edge]


def wedge(arc):
    """The part of an ellipse between an arc and its centre."""
    x, y = arc.centre
    ends = [(x + arc.radii[0] * math.cos(angle), y + arc.radii[1] * math.sin(angle)) for angle in (arc.start, arc.end)]
    pen = arc.pen or Pen()
    return Outline([Line([arc.centre, ends[0]], pen), arc, Line([ends[1], arc.centre], pen)], pen, True)


def rounded(box, across, up, pen):
    """A box with a quarter of an ellipse for each corner."""
    left, bottom, right, top = box
    across, up = min(across, (right - left) / 2), min(up, (top - bottom) / 2)
    parts, last = [], None
    corners = (
        (right - across, top - up),
        (left + across, top - up),
        (left + across, bottom + up),
        (right - across, bottom + up),
    )
    for quarter, centre in enumerate(corners):
        start = quarter * math.pi / 2
        first = centre[0] + across * round(math.cos(start)), centre[1] + up * round(math.sin(start))
        if last:
            parts.append(Line([last, first], pen))
        parts.append(Ellipse(centre, (across, up), 0, start, start + math.pi / 2, pen))
        start += math.pi / 2
        last = centre[0] + across * round(math.cos(start)), centre[1] + up * round(math.sin(start))
    parts.append(Line([last, (right, top - up)], pen))
    return Outline(parts, pen, True)


def arc_of(outline):
    """The arc of a wedge, as part of an ellipse, if that's what an outline is."""
    if len(outline.parts) != 3 or not outline.closed or not isinstance(outline.parts[1], (Arc, Ellipse)):
        return None
    arc = outline.parts[1]
    if isinstance(arc, Arc):
        arc = Ellipse(arc.centre, (arc.radius, arc.radius), 0, arc.start, arc.end, arc.pen)
    first, last = (part.points if isinstance(part, Line) else [] for part in outline.parts[::2])
    size = max(arc.radii) * CLOSE
    if len(first) != 2 or len(last) != 2:
        return None
    if math.dist(first[0], arc.centre) > size or math.dist(last[1], arc.centre) > size:
        return None
    return arc


def box_of(outline):
    """The left, bottom, right and top of a level box with round corners, and how far those go across and up."""
    round_ones = outline.parts[::2]
    if len(outline.parts) != 8 or not outline.closed or not all(isinstance(part, Ellipse) for part in round_ones):
        return None
    xs, ys = zip(*(part.centre for part in round_ones), strict=True)
    across, up = round_ones[0].radii
    box = min(xs) - across, min(ys) - up, max(xs) + across, max(ys) + up
    size = max(box[2] - box[0], box[3] - box[1]) * CLOSE
    made = rounded(box, across, up, outline.pen).parts
    for part, other in zip(outline.parts, made, strict=True):
        if type(part) is not type(other):
            return None
        points = zip(curves.flatten(part, size * 1000), curves.flatten(other, size * 1000), strict=False)
        if any(math.dist(a, b) > size for a, b in points):
            return None
    return *box, across, up


def is_box(points):
    """Whether some corners are of an upright rectangle."""
    if len(points) != 4:
        return False
    a, b, c, d = points
    if a[0] == b[0]:
        b, d = d, b
    return a[1] == b[1] and b[0] == c[0] and c[1] == d[1] and d[0] == a[0] and a[0] != b[0] and a[1] != d[1]


def untilted(shape):
    """An ellipse that's turned by quarters, without that. Anything else stays as it is."""
    if not isinstance(shape, Ellipse) or not shape.angle:
        return shape
    quarters = shape.angle / (math.pi / 2)
    if abs(quarters - round(quarters)) > 1e-9:
        return shape
    turn = round(quarters) * math.pi / 2
    radii = shape.radii[::-1] if round(quarters) % 2 else shape.radii
    return replace(shape, radii=radii, angle=0, start=shape.start + turn, end=shape.end + turn)
