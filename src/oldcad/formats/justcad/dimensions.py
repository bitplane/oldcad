"""Makes JustCad's own dimensions from another program's.

Each has its points, the size of its arrows, and a text with a place of its own. It has none for a diameter.
"""

import math
from dataclasses import dataclass, replace

from oldcad.formats.justcad import document as raw
from oldcad.formats.justcad import labels, tables
from oldcad.model.shapes import Dimension, named
from oldcad.shared import dimensions
from oldcad.shared.dimensions import DIAMETER, RADIUS

LETTERS = 2.5  # millimetres on paper, for a dimension that doesn't say how tall its text is
APART = 0.3  # how far a text is from its line, in heights
ARROWS = {"arrow": raw.CLOSED, "open": raw.OPEN, "slash": raw.SLASH}


@dataclass(frozen=True)
class Ours(labels.Style):
    """One for a dimension that may still be moved, turned or made bigger with its points, from where its text was."""

    reach: tuple = (1, 0)  # from the first of the points to the last, when these were its sizes

    def moved(self, points):
        """The sizes and the angle that go with its points now."""
        now = complex(points[-1][0] - points[0][0], points[-1][1] - points[0][1]) / complex(*self.reach)
        angle = self.angle + math.atan2(now.imag, now.real)
        return replace(self, size=self.size * abs(now), height=self.height * abs(now), angle=angle)


def remade(original, same, millimetre, fonts):
    """A drawing with this program's dimensions."""
    usual = LETTERS * millimetre
    return dimensions.remade(original, same, lambda item: _ours(item, usual, fonts))


def _ours(item, usual, fonts):
    if isinstance(item.shapes[0].style, labels.Style):
        return item
    look = dimensions.look_of(item, usual)
    said = look and look.text.strip()
    if not said or "\n" in said or look.measure.type == DIAMETER:
        return None
    shape, measure = item.shapes[0], look.measure
    (arrow, size), *_ = look.heads[::-1]
    if arrow not in ARROWS or look.straight and not look.whole:
        return None  # as it always has an arrow, and lines from what's measured
    if arrow == "slash":
        size /= math.sqrt(2) * labels.HALF
    height = look.height / tables.CAPITAL
    if look.length:
        height = min(height, look.length / tables.width(said) * 1.2)
    a, b = measure.tips
    radius, middle = 0, look.middle
    if look.straight:
        kind, places = raw.LINEAR, [*(measure.points[code][:2] for code in (13, 14)), a, b]
        middle = _beside(look, a, b)
    elif measure.type == RADIUS:
        kind, (*places, middle) = raw.RADIAL, _radial(look, size)
    else:
        kind, (corner, *_) = raw.ANGULAR, measure.arc
        radius = math.dist(corner, measure.on)
        arms = dimensions.arms(item.drawn or (), measure, look.height / 5)
        near = [max(radius / 1000, arm[0] - labels.GAP * size) if arm else radius for arm in arms]
        ways = measure.arc[1:]
        places = [corner, *(dimensions.towards(corner, way, far) for way, far in zip(ways, near, strict=True))]
        places.append(labels.on_arc(places, radius))
    wide, high = height * tables.width(said), height * tables.CAPITAL
    top = height * tables.FONT - high / 2  # from the middle of the letters to where the text starts
    left = dimensions.towards(middle, look.angle, -wide / 2)
    places.append(dimensions.towards(left, look.angle + math.pi / 2, top))
    font = look.font if look.font in fonts else fonts[0] if look.proportional else "Courier New"
    reach = places[-1][0] - places[0][0], places[-1][1] - places[0][1]
    if not any(reach):
        return None
    style = Ours(kind, ARROWS[arrow], size, height, look.angle, font, reach=reach)
    pen = replace(shape.pen, dashes=(), dots=(), width=0)
    made = Dimension(labels.KINDS[kind], named(labels.ROLES[kind], places), radius, said, pen, style, layer=shape.layer)
    return replace(item, shapes=[made], drawn=None)


def _beside(look, a, b):
    """The middle of a text that's next to its line, as the program doesn't leave a gap in that."""
    along, across = dimensions.beside(look.middle, a, b)
    way = math.atan2(b[1] - a[1], b[0] - a[0])
    turn = look.angle - way
    room = abs(look.length / 2 * math.sin(turn)) + abs(look.height / 2 * math.cos(turn)) + APART * look.height
    if abs(across) >= room - 2 * APART * look.height or not 0 <= along <= math.dist(a, b):
        return look.middle
    side = 1 if math.cos(way) > 1e-6 or abs(math.cos(way)) <= 1e-6 and math.sin(way) > 0 else -1
    if abs(across) > look.height / 10:
        side = math.copysign(1, across)
    elif abs(math.sin(turn)) > 0.1:
        side = -math.copysign(1, dimensions.beside(look.measure.points[13], a, b)[1])  # away from what's measured
    return dimensions.towards(dimensions.towards(a, way, along), way + math.pi / 2, side * room)


def _radial(look, size):
    """The centre, where the line out of the circle turns level, where it ends, the edge, and the middle of the text."""
    centre, edge = look.measure.tips
    way, radius = math.atan2(edge[1] - centre[1], edge[0] - centre[0]), math.dist(centre, edge)
    outside = math.dist(look.middle, centre) > radius
    side = 1 if (math.cos(way) >= 0) == outside else -1
    room = look.length / 2 + size / 2
    end = look.middle[0] - side * room, look.middle[1]
    along, _ = dimensions.beside((end[0] - side * size, end[1]), centre, edge)
    there = max(along, radius + 2 * size) if outside else min(max(along, 0), radius - 2 * size)
    elbow = dimensions.towards(centre, way, there)
    if there == along:
        return [centre, elbow, (end[0], elbow[1]), edge, look.middle]
    end = elbow[0] + side * size, elbow[1]
    return [centre, elbow, end, edge, (end[0] + side * room, elbow[1])]
