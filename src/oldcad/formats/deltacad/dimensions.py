"""Makes DeltaCad's own dimensions from another program's.

Each has its points, its text and how tall that is. How long the arrows are, and how far the lines go, is the same for
a whole drawing.
"""

import math
from collections import Counter
from dataclasses import dataclass, replace

from oldcad.formats.deltacad import labels
from oldcad.model.shapes import Dimension
from oldcad.shared import arial, dimensions
from oldcad.shared.dimensions import DIAMETER, RADIUS

LETTERS = 2.5  # millimetres on paper, for a dimension that doesn't say how tall its text is
FAR = 1.5  # how many times longer than the others an arrow can be
CLOSE = 1e-6


@dataclass
class Lengths:
    """What all the dimensions of a drawing have, in its unit."""

    arrow: float
    ratio: float = 3
    before: float = 0
    after: float = 0
    space: float = 0
    leader: float = 0
    outside: float = 0

    def put(self, settings, inch):
        """Settings that have these, given how long an inch on the paper is."""
        sizes = {name: length / inch for name, length in vars(self).items() if name != "ratio"}
        return replace(settings, ratio=self.ratio, **sizes)


def lengths_in(settings, inch):
    """The ones of a file that they're to go in."""
    names = "arrow", "before", "after", "space", "leader", "outside"
    return Lengths(**{name: getattr(settings, name) * inch for name in names})


def remade(original, same, millimetre, lengths=None):
    """A drawing with this program's dimensions, and the lengths for them, or None if it has none."""
    usual, looks = LETTERS * millimetre, []
    if not lengths:

        def see(item):
            if look := dimensions.look_of(item, usual, one_arm=True):
                looks.append(look)

        dimensions.remade(original, same, see)
        if not looks:
            return original, None
        lengths = _usual(looks)
    return dimensions.remade(original, same, lambda item: _ours(item, usual, lengths)), lengths


def _head(look):
    return max(size for _, size in look.heads[look.measure.type == RADIUS :])


def _usual(looks):
    """The lengths that most of them have."""

    def middle(values):
        return sorted(values)[len(values) // 2]

    size = Counter(float(f"{_head(look):.2g}") for look in looks).most_common(1)[0][0]
    found = [look for look in looks if float(f"{_head(look):.2g}") == size]
    straight = [look for look in found if look.straight and look.whole] or found
    height, long = middle([look.height for look in found]), _head(found[0])
    return Lengths(
        long,
        1 / (middle([look.thin for look in found]) or 1),
        middle([look.gap for look in straight]),
        middle([look.past for look in straight]),
        height / 2,
        1.5 * height,
        2 * (long or height),
    )


def _ours(item, usual, lengths):
    shape = item.shapes[0]
    if isinstance(shape.style, labels.Style):
        return item
    look = dimensions.look_of(item, usual, one_arm=True)
    text = look and look.text.strip()
    if not text or "\n" in text or text.encode("cp1252", "replace").decode("cp1252") != text:
        return None
    long = _head(look)
    if max(long, lengths.arrow) > FAR * min(long, lengths.arrow):
        return None
    size = look.height / arial.CAPITAL
    font = look.font if look.proportional and look.font else "Arial" if look.proportional else "Courier New"
    kind, flags, angles, points = _place(item, look, lengths) or (None, 0, 0, 0)
    if kind is None:
        return None
    width = arial.width(text) * size
    style = labels.Style(kind, flags, 0, angles, tuple(points), size, width, font, text)
    more, roles = labels.measured(points, style)
    pen = replace(shape.pen, dashes=(), dots=(), width=0)
    made = Dimension(
        labels.KINDS[kind], [*points, *more], text=text, pen=pen, style=style, roles=roles, layer=shape.layer
    )
    return replace(item, shapes=[made], drawn=None)


def _place(item, look, lengths):
    """The kind, the flags, the angles and the points of one, or None if its text doesn't fit."""
    measure, drawn, near = look.measure, item.drawn, look.height / 5
    a, b = measure.tips
    flags = labels.ALONG * (abs(math.sin(look.angle)) > CLOSE)
    if look.straight:
        first, second = (measure.points[code][:2] for code in (13, 14))
        way, far = math.atan2(b[1] - a[1], b[0] - a[0]), math.dist(a, b)
        flags |= labels.NOT_FIRST * (look.extensions[0] is None) | labels.NOT_LAST * (look.extensions[1] is None)
        outwards = all(
            kind in ("arrow", "open", "") for kind, _ in look.heads
        ) and _goes_on(drawn, (a, way + math.pi), (b, way), lengths.arrow)  # fmt: skip
        along, flags = _along(look, a, b, flags, lengths)
        if 0 <= along <= far:
            room = _across(look, way, flags) / 2
            if min(along, far - along) < room:
                return None
            if not outwards:
                clear = _clear(along, far, room, (lengths.arrow, lengths.arrow))
                outwards, along = clear is None, along if clear is None else clear
        kind, angles = labels.SLOPING, (way, way + math.pi / 2)
        up = [math.atan2(q[1] - p[1], q[0] - p[0]) for p, q in ((first, a), (second, b)) if math.dist(p, q) > near]
        if up and abs(math.cos(up[0] - way)) > 1e-3:
            kind, angles = labels.OBLIQUE, (way, up[0])
        elif abs(math.sin(way)) < CLOSE:
            kind, angles = labels.HORIZONTAL, (0, math.pi / 2)
        elif abs(math.cos(way)) < CLOSE:
            kind, angles = labels.VERTICAL, (math.pi / 2, 0)
        points = [first, second, dimensions.towards(a, way, along)]
    elif measure.type in (RADIUS, DIAMETER):
        whole = measure.type == DIAMETER
        kind, way = labels.DIAMETER if whole else labels.RADIUS, math.atan2(b[1] - a[1], b[0] - a[0])
        centre = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) if whole else a
        inside = math.dist(centre, look.middle) <= math.dist(centre, b)
        if inside:
            along, far = dimensions.beside(look.middle, a, b)[0], math.dist(a, b)
            clear = _clear(along, far, _across(look, way, flags) / 2, (lengths.arrow * whole, lengths.arrow))
            outwards, label = False, dimensions.towards(a, way, along if clear is None else clear)
        else:
            outwards, label = not _crosses(drawn, a, b, near), _elbow(look, centre, b, lengths)
        angles, points = (way, way), [a, b, label]
    else:
        centre, *angles = measure.arc
        radius = math.dist(centre, measure.on)
        arms = dimensions.arms(drawn, measure, near) if drawn else [None, None]
        flags |= labels.NOT_FIRST * (arms[0] is None) | labels.NOT_LAST * (arms[1] is None)
        points = [
            dimensions.towards(centre, way, max(0, arm[0] - lengths.before) if arm else radius)
            for way, arm in zip(angles, arms, strict=True)
        ]
        middle = math.atan2(look.middle[1] - centre[1], look.middle[0] - centre[0])
        points.append(dimensions.towards(centre, middle, radius))
        turn = lengths.arrow / radius if radius else 0
        ends = [
            (dimensions.towards(centre, angle + side * turn, radius), 0)
            for angle, side in zip(angles, (-1, 1), strict=True)
        ]
        outwards = bool(drawn) and dimensions.reaches(drawn, [end for end, _ in ends], near)
        kind = labels.ANGLE
    flags |= labels.OUTSIDE * bool(outwards)
    return kind, flags, tuple(math.degrees(angle) % 360 for angle in angles), points


def _across(look, way, flags):
    """How much of its line a text takes."""
    if flags & labels.ALONG:
        return look.length
    across, up = abs(math.cos(way)), abs(math.sin(way))
    return min(look.length / across if across > CLOSE else math.inf, look.height / up if up > CLOSE else math.inf)


def _clear(along, far, room, arrows):
    """How far along a line its text can go without being on an arrow, as near as can be. None if there's no room."""
    low, high = arrows[0] + room, far - arrows[1] - room
    return min(max(along, low), high) if low <= high else None


def _along(look, a, b, flags, lengths):
    """How far along something straight its text goes, and the flags for that. It's the middle of the text, or where it
    starts if that's past one of the ends.
    """
    way, far = math.atan2(b[1] - a[1], b[0] - a[0]), math.dist(a, b)
    along, across = dimensions.beside(look.middle, a, b)
    if 0 <= along <= far:
        return along, flags
    side = 1 if along > far else -1
    right = math.cos(way) * side > CLOSE
    # The program only puts a level text on the left of an upright line.
    if abs(math.sin(way)) > labels.LEVEL and across and (-across * math.sin(way) > 0) != right:
        flags |= labels.ALONG
    if abs(math.sin(way)) < labels.LEVEL or flags & labels.ALONG:
        along -= side * look.length / 2
    else:
        room = (lengths.leader + lengths.space + look.length / 2) * (1 if right else -1)
        along, _ = dimensions.beside((look.middle[0] - room, look.middle[1]), a, b)
    return max(along, far * (1 + CLOSE)) if side > 0 else min(along, -far * CLOSE), flags


def _elbow(look, centre, edge, lengths):
    """Where the line out of a circle turns level."""
    way, radius = math.atan2(edge[1] - centre[1], edge[0] - centre[0]), math.dist(centre, edge)
    side = 1 if math.cos(way) > CLOSE else -1
    room = lengths.leader + lengths.space + look.length / 2
    along, _ = dimensions.beside((look.middle[0] - side * room, look.middle[1]), centre, edge)
    return dimensions.towards(centre, way, max(along, radius * (1 + CLOSE)))


def _goes_on(drawn, *ends):
    """Whether a line goes on past both ends, for arrows that point in from there."""
    *ends, long = ends
    if not drawn:
        return False
    return all(
        any(
            abs(math.sin(math.atan2(q[1] - p[1], q[0] - p[0]) - way)) < 0.02
            and min(math.dist(p, tip), math.dist(q, tip)) < long * 1.05
            and max(dimensions.beside(end, tip, dimensions.towards(tip, way, 1))[0] for end in (p, q)) > long * 1.05
            for p, q in dimensions.segments(drawn)
        )
        for tip, way in ends
    )


def _crosses(drawn, a, b, near):
    """Whether there's a line from one point to another, or past that."""
    if not drawn:
        return True
    far = math.dist(a, b)
    for pair in dimensions.segments(drawn):
        (low, one), (high, other) = sorted(dimensions.beside(point, a, b) for point in pair)
        if max(abs(one), abs(other)) < near and low < near and high > far / 3:
            return True
    return False
