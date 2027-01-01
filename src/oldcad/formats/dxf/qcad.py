"""What the first QCad has in its DXF files that no other program does."""

import math
import re
from dataclasses import replace

from oldcad.formats.dxf import dimensions, tables
from oldcad.formats.dxf.document import real
from oldcad.model.shapes import BY_LAYER, Arc, Colour, Hatch, Line, Lines, Mark, Pen
from oldcad.shared import curves, geometry, parts
from oldcad.shared.parts import LETTER

PAPER = 255, 255, 255
# Its own list, which isn't AutoCAD's. It saves the last one, white, as 0.
COLOURS = (
    (0, 0, 0), (0, 0, 128), (0, 128, 0), (0, 128, 128), (128, 0, 0), (128, 0, 128), (128, 128, 0), (192, 192, 192),
    (128, 128, 128), (0, 0, 255), (0, 255, 0), (0, 255, 255), (255, 0, 0), (255, 0, 255), (255, 255, 0),
)  # fmt: skip
# The dashes and gaps of its styles on the screen, in dots for a thin line and in widths for a wide one.
# They aren't in the file, and are the same size however near the drawing is.
THIN = {"DASH": (18, 6), "DOT": (3, 3), "DASHDOT": (9, 6, 3, 6), "DASHDOTDOT": (9, 3, 3, 3, 3, 3)}
WIDE = {"DASH": (3, 1), "DOT": (1, 1), "DASHDOT": (3, 1, 1, 1), "DASHDOTDOT": (3, 1, 1, 1, 1, 1)}
MOST_WIDE = 8  # dots
GLYPH = 0.45  # how wide most letters are without the gap after them, in heights
LINES = {"0": (0, 2), "45": (45, math.sqrt(2)), "90": (90, 2), "135": (135, math.sqrt(2))}  # angles and spacings
HEXAGON = 4.83  # the side of one in a honeycomb
SIZES = {"$DIMTXT": 5, "$DIMASZ": 3, "$DIMEXE": 2, "$DIMEXO": 2}  # of the parts of a dimension, in millimetres
BARB = math.tan(math.radians(15))  # how far each side of an arrow is from the middle, for its length
SMALL = 0.5  # how tall a tolerance is, in heights of the number before it


def colour(number):
    return Colour(number, COLOURS[number]) if 0 <= number < len(COLOURS) else BY_LAYER


def pen(entity):
    """How something is drawn. Its width is in dots, where any other program has how far it stands up."""
    weight = min(max(1, entity.whole(39)), MOST_WIDE)
    style, dots = entity.text(6).upper(), ()
    if entity.kind in ("LINE", "ARC", "CIRCLE"):
        dots = THIN.get(style, ()) if weight == 1 else tuple(weight * part for part in WIDE.get(style, ()))
    return Pen(weight, dots, colour=colour(entity.whole(62, -1)))


def wording(value, measure, rounding, angle_places):
    """What a dimension says, and its upper and lower tolerances, from what's to go in place of the number and those."""
    label, upper, lower = (*(part.strip() for part in value.split(";", 2)), "", "")[:3]
    if label in ("", "ø"):
        angle = measure.type in (dimensions.ANGULAR, dimensions.THREE_POINT)
        places = angle_places if angle else -math.floor(math.log10(rounding)) if rounding > 0 else 4
        number = dimensions.written(measure, min(max(places, 0), 8))
        label = f"Ø{number}" if label else number
    return label, upper, lower


def measured(entity, measure):
    """The measure of a radius, whose second point is where its text is and not on the circle."""
    centre, on, radius = *measure.points.values(), abs(entity.number(40))
    away = math.dist(centre, on)
    if not radius or not away:
        return measure
    on = tuple(a + (b - a) * radius / away for a, b in zip(centre, on, strict=True))
    return replace(measure, points=dict(zip(measure.points, (centre, on), strict=True)))


def picture(measure, label, sizes, pen, end=None):
    """The lines and then the text of a dimension, with arrows that are only lines.

    The sizes are those of the text and the arrows, how far the lines from what's measured go past the dimension
    line, and the gap before them. A radius also has the end of its line, which the text is beside.
    """
    height, arrow, over, gap = sizes
    *lines, text = dimensions.picture(measure, label, height, pen) or [None]
    if not text:
        return []
    tips = []
    if measure.type in (dimensions.ROTATED, dimensions.ALIGNED):
        a, b = dimensions.line_of(measure)
        lines = [Line([a, b], pen)]
        for start, to in ((measure.points[13][:2], a), (measure.points[14][:2], b)):
            length = math.dist(start, to)
            if length > gap:
                ends = [tuple(p + (q - p) * far / length for p, q in zip(start, to, strict=True))
                        for far in (gap, length + over)]  # fmt: skip
                lines.append(Line(ends, pen))
        angle = math.atan2(b[1] - a[1], b[0] - a[0])
        tips = [(a, angle), (b, angle + math.pi)]
    elif measure.type == dimensions.RADIUS:
        centre, edge = (point[:2] for point in measure.points.values())
        end = end or edge
        lines = [Line([centre, max(edge, end, key=lambda point: math.dist(centre, point))], pen)]
        tips = [(edge, math.atan2(centre[1] - edge[1], centre[0] - edge[0]))]
        place = tuple(at + (b - a) / 2 for at, a, b in zip(text.position, centre, end, strict=True))
        text = replace(text, position=place)
    elif measure.type == dimensions.ANGULAR:
        lines = [line for line in lines if isinstance(line, Arc)]
        for arc in lines:
            for at, way in ((arc.start, 1), (arc.end, -1)):
                tip = tuple(a + arc.radius * b for a, b in zip(arc.centre, (math.cos(at), math.sin(at)), strict=True))
                # Its tail is on the arc too, or nearly.
                lean = min(arrow / arc.radius, math.pi) / 2
                tips.append((tip, at + way * (math.pi / 2 + lean)))
    else:
        return [*lines, text]
    return [*lines, *(parts.arrow(tip, angle, arrow, arrow * BARB, "wire", pen) for tip, angle in tips), text]


def with_tolerances(text, upper, lower):
    """A dimension's text with its tolerances after it, one above the other and smaller."""
    if not upper and not lower:
        return [text]
    height = text.height * SMALL
    gap = height / 2
    longest = max(map(tables.length_of, (upper, lower))) * height
    cos, sin = math.cos(text.angle), math.sin(text.angle)

    def at(along, up):
        x, y = text.position[:2]
        return x + along * cos - up * sin, y + along * sin + up * cos

    start = (text.length - gap - longest) / 2 + gap
    found = [replace(text, position=at(-(gap + longest) / 2, 0))]
    for words, up in ((upper, 0.6 * text.height), (lower, -0.1 * text.height)):
        if words:
            length = tables.length_of(words) * height
            found.append(
                replace(text, position=at(start, up), text=words, height=height, width=text.width * SMALL,
                        align="left", length=length)
            )  # fmt: skip
    return found


def style(value):
    """The font, what kind of arc it follows, whether it has a fixed width, and its three sizes, from a text's style."""
    name, *sizes = value.split("#")
    match = re.fullmatch(r"(.*?)(?:_r([io]))?(_fix)?", name, re.DOTALL)
    radius = real(sizes.pop(0)) if match[2] and sizes else 0
    letter, word = (*map(real, sizes), 0.0, 0.0)[:2]
    return match[1], match[2] or "", bool(match[3]), (abs(radius), letter, word)


def styled(text, value):
    """A text in the font and with the gaps that its style says, on an arc if it has one."""
    font, bend, fixed, (radius, letter, word) = style(value)
    words = text.text.split(" ")
    glyph = GLYPH * text.height
    length = sum(tables.length_of(part) * glyph + max(0, len(part) - 1) * letter for part in words)
    length = max(length + (len(words) - 1) * word, glyph)
    text = replace(text, font=font, width=length / len(text.text), length=length, proportional=not fixed)
    if not bend or radius < text.height / 100:
        return text
    # The place is the middle of the circle, and the angle is where on it the text starts.
    turn = length / radius * (-1 if bend == "i" else 1)
    curve = Arc(text.position, radius, text.angle, text.angle + turn, Pen())
    start = tuple(a + radius * b for a, b in zip(text.position, (math.cos(text.angle), math.sin(text.angle))))
    spacing = text.width / glyph - LETTER
    return replace(text, position=(*start, *text.position[2:]), align="left", width=glyph,
                   letter_spacing=spacing, length=0, along=curve)  # fmt: skip


def hatch(entity, edges, pen):
    """The lines in a hatch, and whether its pattern is known.

    A file only has the pattern's name and how much bigger to make it. Its size is in the drawing's units.
    """
    name, size, turn = entity.text(2), abs(entity.number(41, 1)) or 1, math.radians(entity.number(52))
    if name == "honeycomb" and not turn:
        wide = HEXAGON * math.sqrt(3)
        corner, low, high = (wide / 2, 0), (0, HEXAGON / 2), (wide, HEXAGON / 2)
        ends = (corner, low), (corner, high), (low, (0, 1.5 * HEXAGON))
        marks = [Mark(start, end, (wide, 0), (wide / 2, 1.5 * HEXAGON)) for start, end in ends]
        boundaries = [curves.flatten(edge, HEXAGON * size / 100) for edge in edges]
        if lines := geometry.repeated_marks(boundaries, marks, size, geometry.MOST_CORNERS):
            return Lines(lines, pen), True
    angle, spacing = LINES.get(name, LINES["45"])
    return Hatch(edges, spacing * size, math.radians(angle) + turn, pen), name in LINES
