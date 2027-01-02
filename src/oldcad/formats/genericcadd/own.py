"""Makes Generic CADD's own dimensions from another program's.

Each has its points, how everything in it looks, and how far its text is from the usual place. So the text can go just
where it was, but always along the line, or level in an angle. The number is the program's own if that writes the same,
and is typed if not.
"""

import math
from dataclasses import dataclass, replace

from oldcad.formats.genericcadd import document as raw
from oldcad.formats.genericcadd import figures, letters, tables
from oldcad.formats.genericcadd.convert import points_and_roles
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Dimension, named
from oldcad.shared import dimensions
from oldcad.shared.dimensions import ALIGNED, DIAMETER, RADIUS

LETTERS = 2.5  # millimetres on paper, for a dimension that doesn't say how tall its text is
WIDER = 1.2  # how much longer a text can be than it was
DIAMETERS = "Ø⌀ø∅"
LONGEST = 250  # letters that can be typed
ON_LINE = 0.6  # heights from the line to the middle of a text that's on it
OVER = 2  # and the most to one that's over it, and not moved by hand
NEAR = 0.05  # heights that a text can be from the usual place without being moved
LINE = 0.01  # of its length that a straight one can be off the way that it says
KINDS = {
    "arrow": figures.FILLED,
    "open": figures.OPEN,
    "slash": figures.SLASH,
    "dot": figures.CIRCLE,
    "circle": figures.CIRCLE,
}
FRACTIONS = 2, 4, 8, 16, 32, 64


@dataclass(frozen=True)
class Ours:
    """One that isn't in a file yet, with the three points that it's drawn from."""

    style: figures.Style
    points: tuple
    reach: float  # how long it was from the first to the second of the dimension's own points, when it was made


def packed(shape, size):
    """The kind and the rows of a dimension that's one of these, wherever it is now."""
    ours = shape.style
    bigger = math.dist(shape.places[0], shape.places[1]) / ours.reach
    # The first two points, or the corner too, are the same ones that the file has.
    count = 3 if ours.style.kind == raw.ANGLE else 2
    points = [tuple(point[:2]) for point in shape.places[:count]]
    return ours.style.kind, figures.packed(points, _bigger(ours.style, bigger), size)


def _bigger(style, size):
    if math.isclose(size, 1, rel_tol=1e-9):
        return style
    names = ["far", "offset", "height", "arrow", "past", "before", "above", "gap"]
    names += ["less", "more"] if style.kind != raw.ANGLE else []
    shift = tuple(value * size for value in style.shift)
    return replace(style, shift=shift, **{name: getattr(style, name) * size for name in names})


def remade(original, same, millimetre):
    """A drawing with this program's dimensions. `millimetre` is how long one on the paper is."""

    def make(item):
        return _ours(original, item, LETTERS * millimetre)

    return dimensions.remade(original, same, make, placed=False)  # as some are always level or upright


def _ours(original, item, usual):
    shape = item.shapes[0]
    inches = UNITS.get(original.unit, 1) / UNITS["in"]
    other_size = dimensions.has_another_size(original, item)
    old = shape.style
    if isinstance(old, figures.Style):
        count = 3 if old.kind == raw.ANGLE else 2
        points = [point[:2] for point in shape.places[:count]]
        if old.kind in (raw.RADIUS, raw.DIAMETER):
            old = replace(old, angle=dimensions.way_to(*points))
        found = points_and_roles(points, old)
        near = math.dist(*points[:2]) * 1e-5
        if found and all(map(lambda a, b: math.dist(a[:2], b[:2]) <= near, found[1], shape.places)):
            if other_size and old.words is None:
                old = replace(old, words=" ".join(figures.says(points, old, inches)), tolerance=0)
            return _made(item, old, points)
    look = dimensions.look_of(item, usual)
    made = look and _style(look, item.drawn or (), not other_size and original.unit, inches)
    return made and _made(item, *made)


def _made(item, style, points):
    shape = item.shapes[0]
    found = points_and_roles(points, style)
    if not found:
        return None
    kind, places, roles = found
    ours = Ours(style, tuple(points), math.dist(places[0], places[1]))
    pen = replace(shape.pen, dashes=(), dots=(), width=0)
    made = Dimension(kind, named(roles, places), 0, style.words or "", pen, ours, layer=shape.layer)
    return replace(item, shapes=[made], drawn=None, worked_out=False)


def _style(look, drawn, unit, inches):
    """The settings and the points for a dimension that looks like another, or None if there aren't any."""
    measure, height = look.measure, look.height
    text = look.text.strip()
    if measure.type == DIAMETER or measure.type == RADIUS and "R" not in text:
        for sign in DIAMETERS:
            text = text.replace(sign, "").strip()  # as it has no such letter, and its kind says it
    if not text or len(text) > LONGEST or not set(text) <= letters.CELLS.keys() | {" "}:
        return None
    natural = figures.length_of(text, figures.Style(0))
    height = min(height, look.length * WIDER / natural) if look.length else height
    heads = look.heads[1:] if measure.type == RADIUS else look.heads
    known = [(kind, size) for kind, size in heads if kind in KINDS]
    kind, long = max(known, key=lambda head: head[1], default=("open", 0))
    barb = math.atan(look.thin / 2)
    arrow = long / math.cos(barb)
    if kind == "slash":
        barb, arrow = math.pi / 4, 2 * long
    elif kind in ("dot", "circle"):
        arrow = long
    shown = [kind in KINDS for kind, _ in heads]
    style = figures.Style(
        0,
        height=height,
        barb=barb,
        arrow=arrow or height,
        past=look.past,
        before=look.past,
        offset=look.gap,
        gap=height / 2,
        above=height / 4,
        arrows=tuple((*shown, False)[:2]),
        extensions=(False, False),
        arrow_kind=KINDS[kind],
        stretched=True,
        words=text,
    )
    if look.straight:
        style, points = _straight(look, style, drawn)
    elif measure.type in (RADIUS, DIAMETER):
        style, points = _across(look, style)
    else:
        style, points = _angle(look, style, drawn)
    if not style:
        return None
    return _counted(style, points, unit, inches), points


def _counted(style, points, unit, inches):
    """The same, but with the program's own number if it writes that as the text is."""
    plain = replace(style, words=None)
    numbers = [number for number, name in tables.NAMES.items() if name == unit]
    if style.kind == raw.ANGLE:
        numbers = [0]  # as it has minutes with inches
    for number in numbers:
        for sign in (False, True):
            places = dimensions.places_of(style.words.rstrip("\"'°m c"))
            tries = [(False, places)] if places <= figures.MOST_DECIMALS else []
            tries += [(True, below) for below in FRACTIONS] if "/" in style.words or "'" in style.words else []
            for fractions, decimals in tries:
                one = replace(plain, unit=number, bare=sign, fractions=fractions, decimals=decimals)
                if figures.says(points, one, inches) == [style.words]:
                    return one
    return style


def _straight(look, style, drawn):
    measure, height = look.measure, style.height
    first, second = (tuple(measure.points[code][:2]) for code in (13, 14))
    a, b = (tuple(tip[:2]) for tip in measure.tips)
    long = math.dist(a, b)
    if not long:
        return None, ()
    flat = long * 1e-5
    fixed = dimensions.way_to(a, b)
    if measure.type == ALIGNED:
        direction = figures.ALIGNED
    elif abs(a[1] - b[1]) < flat:
        direction = figures.LEVEL
    elif abs(a[0] - b[0]) < flat:
        direction = figures.UPRIGHT
    else:
        direction = figures.TURNED
    outside = bool(look.head) and dimensions.goes_on(drawn, (a, fixed + math.pi), (b, fixed), look.head)
    extensions = tuple(found is not None for found in look.extensions)
    style = replace(
        style, kind=raw.LINEAR, direction=direction, fixed=fixed, outside=outside, extensions=extensions,
        past=look.past if any(extensions) else height / 2,
    )  # fmt: skip
    points = [first, second]
    found = []
    for other in (False, True):
        one = replace(style, other_side=other)
        (start, _), up = figures.line_of(points, one)
        found.append(replace(one, far=(a[0] - start[0]) * up[0] + (a[1] - start[1]) * up[1]))
    style = max(found, key=lambda one: one.far)
    (start, end), _ = figures.line_of(points, style)
    if max(math.dist(start, a), math.dist(end, b)) > LINE * long:
        return None, ()
    middle = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    level = figures.level_of(figures.way(points, style))
    along, over = _from(middle, level, look.middle)
    if abs(over) < ON_LINE * look.height:
        style, over = replace(style, in_line=True), 0
    elif height / 2 < over < OVER * look.height:
        style, over = replace(style, above=over - height / 2), 0
    else:
        over -= style.above + height / 2
    if abs(along) < NEAR * look.height:
        along = 0
    return replace(style, shift=_turned(along, over, level)), points


def _across(look, style):
    """A radius, or a diameter. Its text goes past the edge, or on the line if it's inside."""
    measure = look.measure
    whole = measure.type == DIAMETER
    a, b = (tuple(tip[:2]) for tip in measure.tips)
    centre = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) if whole else a
    edge = b
    if whole and math.dist(a, look.middle) < math.dist(b, look.middle):
        edge = a
        style = replace(style, arrows=style.arrows[::-1])
    radius = math.dist(centre, edge)
    if not radius:
        return None, ()
    angle = dimensions.way_to(centre, edge)
    angle += math.tau * (angle < -math.pi / 2)  # as the program only turns the text round for one from half a turn up
    half = figures.length_of(style.words, style) * style.height / 2
    along, over = _from(centre, angle, look.middle)
    outside = along - radius - style.gap - half
    if along > radius:
        far = max(outside, 0)
        usual = radius + far + style.gap + half
    else:
        far = -radius
        usual = 0 if whole else radius / 2
    shift = along - usual, over
    shift = (0, 0) if math.hypot(*shift) < NEAR * look.height else _turned(*shift, angle)
    arrows = tuple(style.arrows[::-1]) if whole else style.arrows
    kind = raw.DIAMETER if whole else raw.RADIUS
    return replace(style, kind=kind, angle=angle, far=far, shift=shift, arrows=arrows), [centre, edge]


def _angle(look, style, drawn):
    measure = look.measure
    centre, start, end = measure.arc
    centre = tuple(centre[:2])
    radius = math.dist(centre, measure.on)
    if not radius or end - start > math.tau * (1 - 1e-6):
        return None, ()
    arms = dimensions.arms(drawn, measure, look.height / 5) if drawn else (None, None)
    points = [
        dimensions.towards(centre, angle, arm[0] if arm and arm[0] > radius * 1e-3 else radius)
        for angle, arm in zip((start, end), arms, strict=True)
    ]
    past = max((arm[1] - radius for arm in arms if arm), default=0)
    style = replace(
        style,
        kind=raw.ANGLE,
        angle=(start + end) / 2,
        far=radius,
        offset=0,
        past=max(past, 0),
        before=max(past, 0),
        extensions=tuple(arm is not None for arm in arms),
        outside=bool(look.head) and dimensions.goes_past(drawn, centre, radius, (start, end), look.head),
    )
    middle = dimensions.towards(centre, (start + end) / 2, radius)
    shift = look.middle[0] - middle[0], look.middle[1] - middle[1]
    shift = (0, 0) if math.hypot(*shift) < NEAR * look.height else shift
    return replace(style, shift=shift), [*points, centre]


def _from(start, angle, point):
    """How far a point is along a direction and to the left of it."""
    x, y = point[0] - start[0], point[1] - start[1]
    return x * math.cos(angle) + y * math.sin(angle), y * math.cos(angle) - x * math.sin(angle)


def _turned(along, over, angle):
    cos, sin = math.cos(angle), math.sin(angle)
    return along * cos - over * sin, along * sin + over * cos
