"""Doors and windows: how big they are, their signs on the plan, and what they look like."""

import math
import struct
from dataclasses import dataclass

from oldcad.formats.floorplan3d import document as raw
from oldcad.model.buildings import Swing
from oldcad.model.shapes import Colour, Line, Lines, Pen

BLACK = Colour(rgb=(0, 0, 0))
WIDTHS = {1: 10, 2: 8, 4: 12, 5: 10, 6: 8, 8: 4, 9: 8, 10: 20, 11: 28}  # where the sizes of each kind of window are
LINED, BAYS = (1, 2, 4, 5, 8, 9), (10, 11)  # the ones that have sashes, and that stand out from the wall
SASH = {1: 42, 2: 48, 4: 44, 5: 42, 8: 52, 9: 40}  # where its width is
LEFT, RIGHT, BOTH = 0, 1, 2
HINGED, ARCHED, FOLDING, POCKET, ALONG, GLAZED, ROLLED, TILTED = 1, 2, 7, 8, 9, 10, 11, 12
WAYS = {
    **dict.fromkeys((HINGED, ARCHED), "hinged"),
    FOLDING: "folding",
    **dict.fromkeys((POCKET, ALONG, GLAZED), "sliding"),
    **dict.fromkeys((ROLLED, TILTED), "garage"),
}
MOST = 100000  # millimetres
OVERHEAD = 304.8  # millimetres, that the sign of a garage door comes out of the wall
STEP = math.radians(12)  # of the line that a door swings along
GOLD, LEAF = (Pen(colour=Colour(rgb=rgb)) for rgb in ((218, 182, 37), (154, 147, 101)))  # doors on the plan
GLASS = 190, 215, 230


@dataclass
class Shape:
    """What the type of a door or a window says."""

    width: float  # of the whole hole
    height: float
    depth: float = 0  # of the frame
    frame: float = 0
    leaf: float = 0  # how wide the door is without its frame, or 0 if it's only a hole
    first: float = 0  # the left one of two
    thick: float = 0
    hand: int = LEFT
    style: int = HINGED
    sash: float = 0
    sash_depth: float = 0
    solids: tuple = ()

    @property
    def start(self):
        """Where its left side is from its own place, which is its middle if it has its own shape."""
        return -self.width / 2 if self.solids else 0


def shape_of(kind):
    """The sizes of a type, or None if they aren't known."""
    try:
        found = _shape_of(kind) if kind else None
    except struct.error:
        return None
    sizes = found and (found.width, found.height, found.depth, found.frame, found.first, found.thick, found.sash)
    if not found or not all(0 <= size < MOST for size in sizes) or not found.width or not found.height:
        return None
    return found


def _shape_of(kind):
    if kind.solids:
        points = [point for solid in kind.solids for point in solid.points]
        if not points:
            return None
        xs, ys, zs = zip(*points, strict=True)
        wide = 2 * max(abs(min(xs)), abs(max(xs)))
        return Shape(wide, max(zs), max(ys) - min(ys), solids=tuple(kind.solids))
    sort, family = kind.kind
    if family == raw.DOORS:
        style, panels, hand = struct.unpack_from("<3I", kind.data, 8)
        wide, high, deep, frame, first, thick = struct.unpack_from("<6d", kind.data, 40)
        leaf = wide if panels else 0
        return Shape(wide + 2 * frame, high + frame, deep, frame, leaf, first, thick, hand, style)
    if family == raw.WINDOWS and sort in WIDTHS:
        found = Shape(*struct.unpack_from("<2d", kind.data, WIDTHS[sort]))
        found.frame, found.depth = struct.unpack_from("<2d", kind.data, WIDTHS[sort] + 16)
        if sort in LINED:
            found.sash, found.sash_depth = struct.unpack_from("<2d", kind.data, SASH[sort])
        return found
    return None


def ways_of(shape, part):
    """What sort of door it is, and which way it opens, as somebody sees it from the start of its wall."""
    opens = WAYS.get(shape.style, "") if shape.leaf and not shape.solids else ""
    if opens in ("", "sliding"):
        return opens, None
    # Its leaves go to the right of where it starts, and one that's turned round starts at its far end.
    turned = math.cos(math.radians(part.angle)) < 0
    hinges = (False, True) if shape.hand == BOTH else ((shape.hand == RIGHT) != turned,)
    hinges = () if opens == "garage" else hinges
    return opens, Swing(not turned, hinges, math.radians(90 * min(max(part.opened, 0), 100) / 100))


def _rectangle(builder, left, right, front, back, pen):
    corners = (left, front), (right, front), (right, back), (left, back)
    return Line([builder.at(*corner) for corner in corners], pen, True)


def _pens(found):
    colours = [Pen(colour=Colour(rgb=material.rgb)) for material in found]
    return [*colours, *[Pen(colour=BLACK)] * (5 - len(colours))]


def door(shape, builder, materials, opened):
    """The sign of a door, which the program draws wide open, and the door with its frame, from the side of the wall in."""
    leaf, edge, *_ = _pens(materials)
    deep, left, right = shape.depth, shape.frame, shape.width - shape.frame
    drawn = [_rectangle(builder, *ends, 0, deep, GOLD) for ends in ((0, left), (right, shape.width)) if shape.frame]
    for ends in (0, left), (right, shape.width):
        builder.box(ends, (0, deep), (0, shape.height))
    builder.box((left, right), (0, deep), (shape.height - shape.frame, shape.height))
    solids = [builder.mesh(edge.colour)]
    top = shape.height - shape.frame
    if not shape.leaf:
        return drawn, solids
    if shape.style in (HINGED, ARCHED):
        turn = math.radians(90 * min(max(opened, 0), 100) / 100)
        first = {LEFT: shape.leaf, RIGHT: 0, BOTH: shape.first if 0 < shape.first < shape.leaf else shape.leaf / 2}
        long = first.get(shape.hand, shape.leaf)
        for hinge, size, way in ((left, long, 1), (right, shape.leaf - long, -1)):
            if size <= 0:
                continue
            # Each of two doors has the line of the other one to swing along.
            other = shape.leaf - long if shape.hand == BOTH and way > 0 else long if shape.hand == BOTH else size
            steps = [*(STEP * step for step in range(math.ceil(math.pi / 2 / STEP))), math.pi / 2]
            swing = [(hinge + way * other * math.cos(angle), -other * math.sin(angle)) for angle in steps]
            drawn.append(Line([builder.at(*point) for point in swing], GOLD))
            drawn.append(Line([builder.at(hinge, 0), builder.at(hinge, -size)], LEAF))
            x, y = way * math.cos(turn), -math.sin(turn)
            a, b = -y * shape.thick * way, x * shape.thick * way
            corners = (0, 0), (x * size, y * size), (x * size + a, y * size + b), (a, b)
            builder.prism([(hinge + p, q) for p, q in corners], 0, top)
    else:
        if shape.style == FOLDING:
            # It's half open, in three parts for each leaf.
            parts = {LEFT: ((left, 1),), RIGHT: ((right, -1),)}.get(shape.hand, ((left, 1), (right, -1)))
            size = shape.leaf / len(parts) / 3 * math.sqrt(0.5)
            for hinge, way in parts:
                fold = [(hinge + way * size * step, -size * (step % 2)) for step in range(4)]
                drawn.append(Line([builder.at(*point) for point in fold], LEAF))
        elif shape.style == GLAZED:
            # One pane is behind the other, and goes past the middle by its thickness.
            long, thick = shape.leaf / 2 + shape.thick, shape.thick
            for ends, back in (((left, left + long), -1.75), ((right - long, right), -0.25)):
                drawn.append(_rectangle(builder, *ends, deep / 2 + back * thick, deep / 2 + (back + 1) * thick, LEAF))
        elif shape.style in (ROLLED, TILTED):
            drawn.append(_rectangle(builder, 0, shape.width, -OVERHEAD, 0, GOLD))
        else:
            middle = [(left, deep / 2), (right, deep / 2)]
            drawn.append(Line([builder.at(*point) for point in middle], LEAF))
        builder.box((left, right), ((deep - shape.thick) / 2, (deep + shape.thick) / 2), (0, top))
    return drawn, [*solids, builder.mesh(leaf.colour)]


def window(shape, builder, materials):
    """The sign of a window, and its frame with the glass in it."""
    frame, sash, *_ = _pens(materials)
    half, wide, high = shape.depth / 2, shape.width, shape.height
    left, right = shape.frame, wide - shape.frame
    drawn = [_rectangle(builder, 0, wide, -half, half, frame)]
    drawn.append(Lines([[builder.at(x, -half), builder.at(x, half)] for x in (left, right)], frame))
    for xs, zs in (((0, left), (0, high)), ((right, wide), (0, high))):
        builder.box(xs, (-half, half), zs)
    for zs in (0, shape.frame), (high - shape.frame, high):
        builder.box((left, right), (-half, half), zs)
    solids = [builder.mesh(frame.colour)]
    if shape.sash:
        deep = shape.sash_depth / 2
        for ends in (left, left + shape.sash), (right - shape.sash, right):
            drawn.append(_rectangle(builder, *ends, -deep, deep, sash))
        ends = left + shape.sash, right - shape.sash
        drawn.append(Line([builder.at(x, 0) for x in ends], Pen(colour=BLACK)))
        low, top = shape.frame + shape.sash, high - shape.frame - shape.sash
        builder.face(*((x, 0, z) for x, z in ((ends[0], low), (ends[1], low), (ends[1], top), (ends[0], top))))
        solids.append(builder.mesh(Colour(rgb=GLASS)))
    return drawn, solids
