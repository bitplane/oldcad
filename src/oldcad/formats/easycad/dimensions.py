"""Makes EasyCAD's own dimensions from another program's.

Its files only have what's measured and the number of a style, which has the words around the number.
"""

import math
import struct
from dataclasses import dataclass, field, replace

from oldcad.formats.easycad import document as raw
from oldcad.formats.easycad import labels
from oldcad.formats.fastcad import dimensions as others
from oldcad.formats.fastcad import tables
from oldcad.formats.fastcad.labels import FILLED, NONE
from oldcad.model.shapes import Dimension, named
from oldcad.shared import dimensions
from oldcad.shared.dimensions import DIAMETER, RADIUS

WORDS = 39  # letters before the number, and after it
OVER = 0.5  # how far a text above its line is from that, in heights
CLOSE = 1e-6


@dataclass
class Ours:
    """What there is besides the points. The lengths of the style are in heights of its letters."""

    flags: int
    style: raw.DimensionStyle = field(repr=False)
    font: str = ""
    proportional: bool = True


def remade(original, same, millimetre):
    """A drawing with this program's dimensions."""
    usual = others.LETTERS * millimetre

    def make(item):
        return None if dimensions.has_another_size(original, item) else _ours(item, usual)

    return dimensions.remade(original, same, make)


def _ours(item, usual):
    look = dimensions.look_of(item, usual, one_arm=True)
    said = look and others.words_of(look, WORDS)
    if not said:
        return None
    shape, measure, size = item.shapes[0], look.measure, look.height
    a, b = measure.tips
    places = dimensions.places_of(said.number)
    value = math.degrees(measure.value) if "angle" in dimensions.KINDS[measure.type] else measure.value
    if f"{value:.{places}f}" != said.number:
        return None  # as it always writes what it measures
    (kind, long), *_ = look.heads[::-1]
    arrow = others.HEADS.get(kind, FILLED) if long else NONE
    wide = 1 if arrow in others.ROUND else look.thin
    style = raw.DimensionStyle(
        0, 0, places, 0, said.before, said.after, 1, look.past / size, look.gap / size, long / size,
        wide * long / size, arrow, False,
    )  # fmt: skip
    flags, margin = 0, others.margin_of(look)
    if look.straight:
        points = [measure.points[13][:2], measure.points[14][:2], a, b]
        along, high = dimensions.beside(look.middle, a, b)
        sides = look.extensions
        if along < 0:
            # It can only put a text that has no room in the line after the second end.
            points, sides, along = [points[1], points[0], b, a], sides[::-1], math.dist(a, b) - along
        level = abs(a[1] - b[1]) <= CLOSE * math.dist(a, b)
        turned = abs(math.sin(look.angle)) > CLOSE
        over = abs(high) > OVER * size and (level or turned)
        style.flags = labels.ALONG * (turned or level)  # which is the same for a level one
        if over:
            up = high if math.cos(look.angle) * (b[0] - a[0]) + math.sin(look.angle) * (b[1] - a[1]) >= 0 else -high
            style.flags |= labels.OVER if up > 0 else labels.UNDER
        room = look.length + 2 * margin
        if not level and not turned:
            room = min(room, (size + 2 * margin) * math.dist(a, b) / abs(a[1] - b[1]))
        if (along < math.dist(a, b)) != (math.dist(a, b) >= room + labels.FIT * long):
            return None  # as the text would be somewhere else
        upright = abs(a[0] - b[0]) <= CLOSE * math.dist(a, b)
        flags = labels.START * (sides[0] is not None) | labels.END * (sides[1] is not None)
        flags |= labels.SLANTED * (measure.type == dimensions.ALIGNED or not level and not upright)
        name, roles = "linear", ("first", "second", "line", "line end")
    elif measure.type in (RADIUS, DIAMETER):
        whole = measure.type == DIAMETER
        centre = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) if whole else a
        flags = labels.DIAMETER * whole
        points = [centre, b, b]
        if math.dist(look.middle, centre) > math.dist(b, centre):
            flags |= labels.OUTSIDE
            points[2] = others.leader(look, centre, b, long)
            style.inside = dimensions.reaches(item.drawn, [a], size / 5)
        else:
            style.flags = labels.ALONG * (abs(math.sin(look.angle)) > CLOSE)
        name, roles = "diameter" if whole else "radius", ("centre", "edge", "")
    else:
        points = others.corners_of(look)
        arms = dimensions.arms(item.drawn or (), measure, size / 5)
        flags = labels.START * (arms[0] is not None) | labels.END * (arms[1] is not None)
        radius = math.dist(*points[:2])
        style.past = min((arm[1] - radius for arm in arms if arm), default=0) / size
        # The line starts a gap away from what's measured, which has to be in the circle.
        points += [dimensions.towards(points[0], way, max(0, arm[0]) if arm else radius)
                   for way, arm in zip(measure.arc[1:], arms, strict=True)]  # fmt: skip
        name, roles = "angle", ("corner", "start", "arc at", "end", "", "")
    pen = replace(shape.pen, dashes=(), dots=(), width=0)
    made = Ours(flags, style, look.font, look.proportional)
    made = Dimension(name, named(roles, points), size, look.text, pen, made, layer=shape.layer)
    return replace(item, shapes=[made], drawn=None)


def style_of(shape, font):
    """The style that one needs, given the number of its font."""
    ours, size = shape.style, shape.radius
    height = size / (tables.CAPITAL if ours.proportional else tables.COURIER_CAPITAL)
    style = ours.style
    lengths = (style.past, style.gap, style.arrow_length, style.arrow_height)
    past, gap, long, wide = (rounded(length * size) for length in lengths)
    return replace(
        style, font=font, height=rounded(height), past=past, gap=gap, arrow_length=long, arrow_height=wide
    )  # fmt: skip


def rounded(value):
    """A length as it will be in the file, but never so small that two that are nearly alike differ."""
    return struct.unpack("<f", struct.pack("<f", float(f"{value:.5g}")))[0]


def packed(style):
    """An entry of the table of styles."""
    words = [word.encode("cp1252", "replace").ljust(40, b"\0") for word in (style.before, style.after)]
    name = f"Style {style.number}".encode().ljust(32, b"\0")
    head = struct.pack(
        "<2H32sHBBH",
        raw.DIMENSION_STYLE,
        style.number,
        name,
        raw.FROM_MIDDLE * style.inside,
        style.flags,
        style.places,
        style.font,
    )
    lengths = style.height, style.past, style.gap, style.arrow_length, style.arrow_height
    return head + b"".join(words) + struct.pack("<5fH", *lengths, style.arrow)


def entity(shape, style):
    """The kind and the body of one, given the number of its style."""
    points, flags = [tuple(point[:2]) for point in shape.places], shape.style.flags
    flat = [value for point in points for value in point]
    nowhere = 0, 0, 0  # as its text hasn't been moved
    if shape.kind == "linear":
        value = math.dist(points[2], points[3])
        return raw.LENGTH, struct.pack("<2H12f", style, flags, value, *flat, *nowhere)
    if shape.kind == "angle":
        radius, start, turn = others.turn_of(points)
        leaders = [math.dist(points[0], point) for point in points[4:]]
        return raw.ANGLE, struct.pack("<2H10f", style, flags, *points[0], radius, start, turn, *leaders, *nowhere)
    centre, edge, tip = points
    along, _ = dimensions.beside(tip, centre, edge)
    radius, way = math.dist(centre, edge), math.atan2(edge[1] - centre[1], edge[0] - centre[0])
    return raw.RADIUS, struct.pack("<2H8f", style, flags, *centre, radius, way, along - radius, *nowhere)
