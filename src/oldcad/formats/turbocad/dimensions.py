"""TurboCAD's dimensions: how another program's become its own, and how it draws them.

It draws each again as it opens a file, from its points and settings. What's in the file of that can be left out.
"""

import itertools
import math
from dataclasses import dataclass, field, replace

from oldcad.formats.turbocad import tables
from oldcad.model.shapes import Arc, Area, Fill, Line, Text, named
from oldcad.shared import dimensions, geometry, parts
from oldcad.shared.dimensions import ALIGNED, ORDINATE, RADIUS, ROTATED, THREE_POINT
from oldcad.shared.typefaces import length_of

# The kinds of their points. The last two are where the text is now, and where it'd be by itself.
POINTS = {
    "linear": (0x802, 0xC2, 0xC2, 0x882, 0x892, 0x802),
    "angle": (0x802, 0xC2, 0xC2, 0xC2, 0xC2, 0x882, 0x892, 0x802),
    "radius": (0x52, 0xD2, 0xB2, 0x802, 0xB2),
    "diameter": (0x52, 0xD2, 0xB2, 0x802, 0xB2),
}
# The settings of each: their number, type and usual value, in the order that they're kept in.
SETTINGS = (
    *((1, 18, 1), (2, 5, 0.25), (19, 18, 0), (3, 18, 1), (4, 18, 1), (5, 18, 1), (6, 19, 0), (7, 19, 0), (8, 19, 0)),
    *((9, 5, 0.0), (10, 5, 0.125), (11, 5, 0.0625), (12, 5, 0.0625), (13, 5, 1.0), (14, 18, 0), (15, 18, 0)),
    *((16, 18, 0), (17, 18, 0), (18, 18, 0), (20, 18, 1), (21, 5, 1.0), (22, 18, 1), (23, 18, 0), (24, 5, 0.0)),
    *((25, 5, 0.0), (26, 18, 1), (27, 18, 1), (28, 18, 0), (29, 18, 0), (30, 5, 0.0), (31, 5, 0.25), (32, 18, 1)),
    *((33, 18, 1), (34, 5, 0.375), (35, 5, 1.0), (36, 5, 0.01), (37, 19, 0), (38, 5, 1.0), (39, 18, 0)),
)
HEAD_SIZE, FIRST_HEAD, SECOND_HEAD, PAST, GAP, UNDER, NO_FIRST, NO_SECOND = 2, 4, 5, 10, 11, 12, 16, 17
ABOVE, INSIDE, SIZE, ZEROS, BY_ITSELF, TIMES, STEP, WITH_UNIT = 20, 23, 31, 32, 33, 35, 36, 39
COLOURS = 6, 7, 8  # of the line, the ones to what's measured, and the text
WHOLE = 13  # how many times bigger the other sizes are
LENGTHS = HEAD_SIZE, PAST, GAP, UNDER, SIZE
HEADS = {"": 0, "arrow": 1, "open": 5, "slash": 10, "circle": 11, "dot": 12}
USUAL_SIZE = 2.5  # millimetres on paper, for letters
MOST_DECIMALS = 8


@dataclass
class Style:
    """What goes with a dimension that has the points that TurboCAD needs."""

    settings: dict = field(default_factory=dict)  # the lengths are in heights of its letters
    text: str = ""  # instead of the measurement
    number: str = ""  # the measurement as it was written
    font: str = ""
    value: float = 0  # the measurement, whatever scale it's drawn at now


def settings_of(shape):
    """The settings of a dimension that came from TurboCAD, or nothing."""
    found = shape.style if isinstance(shape.style, dict) else {}
    return found if found.keys() == {number for number, _, _ in SETTINGS} else {}


def as_ours(item, unit):
    """An object whose dimension is one of TurboCAD's, or None if it can't be, or would look quite different."""
    shape = item.shapes[0]
    measure = dimensions.measure_of(shape)
    if not measure or measure.type == ORDINATE:
        return None
    tips = measure.tips
    texts = [part for part in item.drawn or () if isinstance(part, Text) and not part.along and part.height > 0]
    text = texts[0] if texts else None
    size = text.height if text else getattr(shape.text_style, "height", 0)
    if item.drawn and not size > 0:
        return None
    said = (shape.text or dimensions.wording(item.drawn)).replace("<>", dimensions.written(measure))
    straight = measure.type in (ROTATED, ALIGNED)
    points = {code: point[:2] for code, point in measure.points.items()}
    known = settings_of(shape)
    whole = known.get(WHOLE, 1) / (size or 1)
    settings = {number: value * whole if number in LENGTHS else value for number, value in known.items()}
    if item.drawn:
        ends = [1] if measure.type == RADIUS else [0, 1]
        if not dimensions.reaches(item.drawn, [tips[end] for end in ends], size / 5):
            return None
        if not known:
            settings |= _looks(item.drawn, measure, size)
    level = text and abs(math.sin(text.angle)) < 1e-6 and math.cos(text.angle) > 0
    middle = tuple((a + b) / 2 for a, b in zip(*tips, strict=True))
    if straight:
        (x, y), long = points[13], math.dist(*tips) or 1
        way = x - (tips[1][0] - tips[0][0]) / long, y - (tips[1][1] - tips[0][1]) / long
        kind, places = "linear", [way, points[13], points[14], tips[1]]
        roles = "way", "first", "second", "line", "", ""
    elif "angle" in dimensions.KINDS[measure.type]:
        centre, start, end = measure.arc
        radius, between = math.dist(centre, measure.on), (start + end) / 2
        middle = centre[0] + radius * math.cos(between), centre[1] + radius * math.sin(between)
        kind, roles = "angle", ("", "first", "second", "first end", "second end", "", "", "line")
        ends = [points[code] for code in (13, 15, 14, 10)]
        if measure.type == THREE_POINT:
            ends = [points[15], points[15], *tips]
        places = [ends[0], *ends, middle]
    else:
        kind, roles = "radius" if measure.type == RADIUS else "diameter", ("centre", "edge", "", "", "")
        centre, edge = tips[0] if kind == "radius" else middle, tips[1]
        radius, place = math.dist(centre, edge), dimensions.middle_of(text) if text else middle
        across, up = edge[0] - centre[0], edge[1] - centre[1]
        far = ((place[0] - centre[0]) * across + (place[1] - centre[1]) * up) / radius**2
        # The text has to fit between the arrows, or there'd be nothing else.
        room = radius if kind == "radius" else 2 * radius
        long = (
            length_of(said or dimensions.written(measure, 0) + ".00", "Arial") / tables.ARIAL.capital
            + 2 * settings.get(HEAD_SIZE, 1)
        ) * size
        inside = math.dist(place, centre) < radius and long < room
        settings = {**settings, INSIDE: int(inside)} if not known else settings
        # The line turns there, and the text is after that.
        far = 0.5 if inside else max(far, 1.1)
        middle = centre[0] + far * across, centre[1] + far * up
        if known:
            middle = shape.places[2][:2]
        places, level = [centre, edge, middle], False
    places += [dimensions.middle_of(text) if level else middle, middle]
    settings[BY_ITSELF] = int(places[-1] == places[-2])
    found = dimensions.reading(said, measure)
    sign = found and found.after in ("", "°" if kind == "angle" else f" {unit}")
    plain = not said or sign and found.before in ("", "R", "Ø", "ø") and (known or "/" not in found.number)
    if plain and not known:
        settings[WITH_UNIT] = int(bool(found and kind != "angle" and found.after))
    number, font = found.number if plain and found else "", text.font if text else ""
    value = measure.value * settings.get(TIMES, 1)
    style = Style(settings, "" if plain else said, number, font, value)
    # Nothing here needs a radius, so that's how tall the letters are, which gets any other size along with the points.
    made = replace(shape, kind=kind, points=named(roles, places), radius=size, text=said, style=style)
    # An angle can be one of four, and which one is up to where its text is.
    again = dimensions.measure_of(made)
    same = again and math.isclose(again.value, measure.value, rel_tol=1e-6)
    return replace(item, word=kind, shapes=[made]) if same else None


def _looks(drawn, measure, size):
    """The settings for something that was drawn by another program."""
    found, tips = {}, measure.tips
    heads = [dimensions.head_at(drawn, tip, measure, size / 5) for tip in tips]
    found |= {FIRST_HEAD: HEADS[heads[0][0]], SECOND_HEAD: HEADS[heads[1][0]]}
    if long := max(long for _, long in heads):
        found[HEAD_SIZE] = long / size
    if measure.type not in (ROTATED, ALIGNED):
        return found
    for code, tip, left_out in ((13, tips[0], NO_FIRST), (14, tips[1], NO_SECOND)):
        ends = dimensions.extension(drawn, measure.points[code][:2], tip, size / 5)
        found[left_out] = int(ends is None)
        if ends:
            found |= {GAP: ends[0] / size, PAST: ends[1] / size}
    return found


def settings_for(shape, size, decimals, letter, colour):
    """What a file has for a dimension whose letters are this tall. `letter` is that for the whole of one."""
    given = {HEAD_SIZE: 1, PAST: 0.5, GAP: 0.25, UNDER: 0.25} | shape.style.settings | {SIZE: letter}
    found = {number: given.get(number, usual) for number, _, usual in SETTINGS}
    for number in LENGTHS:
        found[number] = float(found[number] * size)
    found[WHOLE], now = 1.0, dimensions.measure_of(shape).value
    found[TIMES] = 1.0 if shape.kind == "angle" else _plain(shape.style.value / now)
    known = WHOLE in shape.style.settings  # as it came from TurboCAD
    if not known:
        found |= dict.fromkeys(COLOURS, colour % 2**32)
    if shape.style.number and not known:
        found[ZEROS] = int(dimensions.places_of(shape.style.number) == decimals > 0)  # or there'd be a dot after it
        found[STEP] = 10.0 ** -dimensions.places_of(shape.style.number)
    return found


def _plain(number):
    """The same number, if it's only a rounding away from a whole one or a whole part of one."""
    near = next(
        (n for n in (round(number), 1 / (round(1 / number) or 1)) if math.isclose(n, number, rel_tol=1e-6)), number
    )
    return float(near)


def says(shape, settings, decimals, unit):
    """What the program writes, and the same only if it isn't the measurement."""
    if shape.style.text:
        return shape.style.text, shape.style.text
    if "/" in shape.style.number:
        return shape.text, ""
    measure = dimensions.measure_of(shape)
    angle = shape.kind == "angle"
    value, step = math.degrees(measure.value) if angle else measure.value * settings[TIMES], settings[STEP]
    number = f"{round(value / step) * step if step > 0 else value:.{decimals}f}"
    if "." in number and not settings[ZEROS]:
        number = number.rstrip("0").rstrip(".")
    after = "°" if angle else f" {unit}" if settings[WITH_UNIT] else ""
    return {"radius": "R", "diameter": "Ø"}.get(shape.kind, "") + number + after, ""


def picture(shape, settings, pen, font):
    """About what the program draws for a dimension, when that isn't in its file."""
    measure = dimensions.measure_of(shape)
    size = settings.get(SIZE, 0) * settings.get(WHOLE, 1)
    if not measure or not size > 0 or not shape.text:
        return []
    kind, known = shape.kind, tables.font(font)
    height = size * known.capital / known.cell
    long = length_of(shape.text, font) * height / known.capital
    middle = shape.places[-1 if kind == "angle" else -2]
    if shape.places[-1] == middle and kind == "linear":
        a, b = measure.tips
        middle = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        if settings[ABOVE] and abs(a[1] - b[1]) < 1e-6 * math.dist(a, b):
            middle = middle[0], middle[1] + settings[UNDER] * settings[WHOLE] + size / 2
    lines = _lines(shape, measure, settings, pen)
    if kind in ("radius", "diameter"):
        centre, _, turn = shape.places[:3]
        outside = not settings[INSIDE]
        if outside:
            # A line from the edge, and one under the text.
            edge = measure.tips[1]
            side = 1 if turn[0] >= edge[0] else -1
            end = turn[0] + side * (long + size / 4), turn[1]
            middle = turn[0] + side * (long / 2 + size / 4), turn[1] + size / 2 + settings[UNDER] * settings[WHOLE]
            lines.append(Line([edge, turn, end], pen))
        else:
            middle = turn if kind == "radius" else centre
    wide, tall = long / 2 + size / 10, size * 0.6
    box = middle[0] - wide, middle[1] - tall, middle[0] + wide, middle[1] + tall
    found = [part for line in lines for part in _around(line, box)]
    place = middle[0], middle[1] - height / 2
    return [*found, Text(place, shape.text, font, height, 0, align="centre", pen=pen, length=long)]


def _lines(shape, measure, settings, pen):
    """Everything but the text."""
    kind, (a, b) = shape.kind, measure.tips
    head, past, gap = (settings[number] * settings[WHOLE] for number in (HEAD_SIZE, PAST, GAP))
    found, way = [], math.atan2(b[1] - a[1], b[0] - a[0])
    ways, starts = (way, way + math.pi), ()
    if kind == "angle":
        centre, start, end = measure.arc
        radius = math.dist(centre, measure.on)
        found.append(Arc(centre, radius, start, end, pen))
        # An arrow lies along the arc, so it's turned by half of what it covers.
        half = head / 2 / radius if radius else 0
        ways = start + math.pi / 2 + half, end - math.pi / 2 - half
        sides, starts = (shape.places[1:3], shape.places[3:5]), []
        for tip in (a, b):
            on = [side for side in sides if _off(tip, *side) < 1e-6 * (radius or 1)]
            starts.append(min(on[0], key=lambda point, tip=tip: math.dist(point, tip)) if on else tip)
    elif kind == "linear":
        found.append(Line([a, b], pen))
        starts = shape.places[1:3]
    elif kind == "diameter" or settings[INSIDE] or math.dist(a, shape.places[2]) > math.dist(a, b):
        found.append(Line([a, b], pen))  # a radius whose text is between the two only has a line from there
    for start, tip, left_out in zip(starts, (a, b), (NO_FIRST, NO_SECOND), strict=False):
        long = math.dist(start, tip)
        if long > 1e-9 and not settings[left_out]:
            parts_of = gap / long, 1 + past / long
            at = [tuple(p + (q - p) * part for p, q in zip(start, tip, strict=True)) for part in parts_of]
            found.append(Line(at, pen))
    for tip, way, number in ((a, ways[0], FIRST_HEAD), (b, ways[1], SECOND_HEAD)):
        if settings[number] and head > 0 and not (kind == "radius" and number == FIRST_HEAD):
            found.append(_head(settings[number], tip, way, head, pen))
    return found


def _head(kind, tip, way, size, pen):
    """One end of the line. The round ones are as wide as the others are long."""
    if kind in (HEADS["dot"], HEADS["circle"]):
        ring = Arc(tip, size / 2, 0, math.tau, pen)
        return Area([ring], Fill(pen.colour)) if kind == HEADS["dot"] else ring
    if kind == HEADS["slash"]:
        across = [size / 2 * part(way + math.pi / 4) for part in (math.cos, math.sin)]
        return Line([tuple(t + side * d for t, d in zip(tip, across, strict=True)) for side in (1, -1)], pen)
    wire = kind in (HEADS["open"], 8)
    return parts.arrow(
        tip, way, size, size * 0.13, "wire" if wire else "delta", pen if wire else None, Fill(pen.colour)
    )


def _off(point, start, end):
    """How far a point is from the line through two others."""
    (x, y), (a, b), (c, d) = point[:2], start[:2], end[:2]
    long = math.dist(start, end)
    return abs((c - a) * (y - b) - (d - b) * (x - a)) / long if long else math.dist(point, start)


def _around(shape, box):
    """What's left of a line or an arc outside a box. Anything else is left alone."""
    if isinstance(shape, Line) and len(shape.points) == 2:
        inside = geometry.clip_line(shape.points, box)
        if not inside:
            return [shape]
        (a, b), cut = shape.points, sorted(inside[0], key=lambda point: math.dist(point, shape.points[0]))
        pairs = (a, cut[0]), (cut[-1], b)
        return [replace(shape, points=list(pair)) for pair in pairs if math.dist(*pair) > 1e-9]
    if isinstance(shape, Arc):
        steps = [shape.start + (shape.end - shape.start) * step / 180 for step in range(181)]
        (x, y), radius = shape.centre[:2], shape.radius
        places = ((x + radius * math.cos(turn), y + radius * math.sin(turn)) for turn in steps)
        out = [not (box[0] < a < box[2] and box[1] < b < box[3]) for a, b in places]
        runs = [
            [turn for _, turn in run]
            for free, run in itertools.groupby(zip(out, steps, strict=True), lambda p: p[0])
            if free
        ]
        return [replace(shape, start=run[0], end=run[-1]) for run in runs if len(run) > 1]
    return [shape]
