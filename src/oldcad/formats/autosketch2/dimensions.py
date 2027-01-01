"""How the program lays out a dimension, for writing one that it didn't make."""

import math
import struct

from oldcad.errors import FormatError
from oldcad.formats.autosketch2 import tables
from oldcad.shared import lettering
from oldcad.shared.dimensions import ANGULAR, Measure
from oldcad.shared.fonts import autosketch

# All in heights of the text.
ARROW, HALF_ARROW = 0.8, 2 / 15  # how long an arrow is, and half of how wide
GAP = 0.4  # between a measured point and the line from it
OVER = 0.5  # how far that goes past the dimension's own line, and how far the text is from there
BESIDE, ABOVE = 0.4, 0.9  # how far an arc stays from the text in it
LONGEST = 19  # letters in what one says
STEPS = 2000  # to look for where an arc has to stop
ARC_LINES = 8  # to draw each part of the arc with, which would be one straight line without it
SIZE = 354 - 4  # of the record without its check value


def length_of(text, font, height):
    """How long a text is from the first line in it to the last."""
    known = lettering.KNOWN.get(autosketch.FONTS.get(font.lower(), font))
    if not known:
        return len(text) * tables.LETTER * height
    reach = known.reach(text) or [0]
    return (max(reach) - min(reach)) / known.height * height


def record(shape, letters):
    """What's in the record of a dimension after its look, and the box around it, given its text with codes."""
    data = bytearray(SIZE)
    style = shape.style
    height = style.height

    def put(place, *points):
        values = [value for point in points for value in (point if isinstance(point, tuple) else (point,))]
        struct.pack_into(f"<{len(values)}f", data, place, *values)

    length = length_of(shape.text, style.font, height)
    layout = _angle if shape.kind == "angle" else _straight
    text, angle, around = layout(shape, length, put)
    if shape.kind == "angle":
        struct.pack_into("<I", data, 62, ARC_LINES)
    put(146, text, angle, height)
    data[166 : 166 + LONGEST] = letters.ljust(LONGEST, b"\0")
    struct.pack_into("<HxxH", data, 266, style.architectural, style.digits)
    font = style.font.encode("latin-1", "replace")[:12]
    data[274 : 274 + len(font)] = font
    xs, ys = zip(*around, strict=True)
    return data, (min(xs), min(ys), max(xs), max(ys))


def _straight(shape, length, put):
    a, b, at = (point[:2] for point in shape.points)
    height = shape.style.height
    if shape.kind == "horizontal":
        along = math.copysign(1, b[0] - a[0]), 0
    elif shape.kind == "vertical":
        along = 0, math.copysign(1, b[1] - a[1])
    else:
        away = math.dist(a, b)
        if not away:
            raise FormatError("A dimension measures nothing")
        along = (b[0] - a[0]) / away, (b[1] - a[1]) / away
    up = -along[1], along[0]

    def level(point):
        return (at[0] - point[0]) * up[0] + (at[1] - point[1]) * up[1]

    feet = [_moved(point, up, level(point)) for point in (a, b)]
    put(38, a, b, tuple((p + q) / 2 for p, q in zip(*feet, strict=True)))
    for place, point, foot in zip((66, 82), (a, b), feet, strict=True):
        way = math.copysign(1, level(point))
        put(place, _moved(point, up, way * GAP * height), _moved(foot, up, way * OVER * height))
    put(98, *feet)
    for place, tip, way in zip((114, 130), feet, (1, -1), strict=True):
        tail = _moved(tip, along, way * ARROW * height)
        put(place, *(_moved(tail, up, side * HALF_ARROW * height) for side in (-1, 1)))
    # The text is on the far side of the line, and never upside down.
    angle = math.atan2(along[1], along[0]) % math.tau
    outward = math.copysign(1, level(a))
    if math.pi / 2 + 1e-6 < angle < 1.5 * math.pi - 1e-6:
        angle = angle - math.pi
        along, up, outward = (-along[0], -along[1]), (-up[0], -up[1]), -outward
    middle = tuple((p + q) / 2 for p, q in zip(*feet, strict=True))
    start = _moved(middle, along, -length / 2)
    start = _moved(start, up, OVER * height if outward > 0 else -(OVER + 1) * height)
    corners = [start, _moved(start, along, length), _moved(start, up, height)]
    corners.append(_moved(corners[1], up, height))
    ends = [
        _moved(foot, up, math.copysign(1, level(point)) * OVER * height)
        for point, foot in zip((a, b), feet, strict=True)
    ]
    return start, angle, [a, b, *feet, *ends, *corners]


def _moved(point, way, length):
    return point[0] + way[0] * length, point[1] + way[1] * length


def _angle(shape, length, put):
    points = [point[:2] for point in shape.points]
    height = shape.style.height
    centre, start, end = Measure(ANGULAR, dict(zip((13, 10, 15, 14, 16), points, strict=True))).arc
    radius = math.dist(centre, points[4])
    if not radius:
        raise FormatError("A dimension measures nothing")

    def on(angle):
        return centre[0] + radius * math.cos(angle), centre[1] + radius * math.sin(angle)

    between = (start + end) / 2
    middle = on(between)
    corner = middle[0] - length / 2, middle[1] - height / 2
    wide, high = length / 2 + BESIDE * height, (0.5 + ABOVE) * height

    def clear(way):
        """Where the arc is out of the way of the text, going from the middle to an end."""
        last = start if way < 0 else end
        for step in range(STEPS + 1):
            angle = between + (last - between) * step / STEPS
            x, y = on(angle)
            if abs(x - middle[0]) > wide or abs(y - middle[1]) > high:
                return angle
        return last

    a, d, c, b, _ = points
    put(54, points[4])
    put(98, on(start), on(end))
    for place, tip, first, way in ((114, on(start), start, 1), (130, on(end), end, -1)):
        # An arrow lies along the part of the arc that it covers.
        turn = first + way * (math.pi / 2 + math.asin(min(1, ARROW * height / (2 * radius))))
        along = math.cos(turn), math.sin(turn)
        across = -along[1], along[0]
        tail = _moved(tip, along, ARROW * height)
        put(place, *(_moved(tail, across, side * way * HALF_ARROW * height) for side in (1, -1)))
    put(186, a, b, c, d)
    put(222, centre, radius, start, clear(-1))
    put(242, centre, radius, clear(1), end)
    put(258, end - start)
    put(262, *struct.unpack("<f", struct.pack("<I", 1)))
    far = corner[0] + length, corner[1] + height
    put(342, far)
    turns = range(math.ceil(start / (math.pi / 2)), math.floor(end / (math.pi / 2)) + 1)
    arc = [on(angle) for angle in (start, end, *(turn * math.pi / 2 for turn in turns))]
    return corner, 0, [a, b, c, d, *arc, corner, far]
