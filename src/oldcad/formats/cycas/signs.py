"""The signs for doors and windows on a plan, which CYCAS draws without keeping their lines in the file."""

import math

from oldcad.model.shapes import Arc, Lines

HOLE, DOOR, WINDOW = 1, 2, 3
KINDS = {HOLE: "opening", DOOR: "door", WINDOW: "window"}
FRAME = 0.08  # how wide and deep one is, in metres
AXIS = 0.1  # how much longer the line along the middle of an opening is at each end
OUTSIDE, FAR = 0.07, 0.15  # from a door whose leaf is wider than the opening to the two sides of its other post
NARROWER = 0.01  # that leaf than the opening
OTHER_SIDE, OUTWARDS = 1, 2  # of a door's leaf


class Sign:
    """The lines of one sign. Places in it are how far along the opening they are, and how far into the wall."""

    def __init__(self, opening, plain, dashed, axis):
        self.opening, self.plain, self.dashed = opening, plain, dashed
        a, b, c = (point[:2] for point in opening["lower"][:3])
        self.corner, self.wide, self.deep = a, math.dist(a, b), math.dist(b, c)
        self.lines, self.broken, self.shapes = [], [], []
        if not self.wide or not self.deep:
            return
        self.along = [(q - p) / self.wide for p, q in zip(a, b, strict=True)]
        self.across = [(q - p) / self.deep for p, q in zip(b, c, strict=True)]
        {HOLE: self.hole, DOOR: self.door, WINDOW: self.window}.get(opening["kind"], lambda sign: None)(opening["sign"])
        if self.lines:
            self.shapes.append(Lines(self.lines, plain))
        if self.broken:
            self.shapes.append(Lines(self.broken, dashed))
        if opening["kind"] == HOLE and opening["sign"] in (2, 4, 6):
            middle = [self.at(x, self.deep / 2) for x in (-AXIS, self.wide + AXIS)]
            self.shapes.append(Lines([middle], axis))

    def at(self, x, y):
        return tuple(p + x * a + y * b for p, a, b in zip(self.corner, self.along, self.across, strict=True))

    def line(self, *places, lines=None):
        (self.lines if lines is None else lines).append([self.at(*place) for place in places])

    def hole(self, sign):
        lines = self.broken if sign in (5, 6) else self.lines
        if sign:
            self.line((0, 0), (self.wide, 0), lines=lines)
        if sign > 2:
            self.line((0, self.deep), (self.wide, self.deep), lines=lines)

    def frame(self, panes, start=0, more=0):
        """Posts with panes between them. Behind a stop it's wider than the opening at both ends."""
        wide = self.wide
        self.line((0, 0), (wide, 0))
        self.line((0, start), (wide, start))
        self.line((-more, start + FRAME), (wide + more, start + FRAME))
        sides = [FRAME - more]
        for number in range(1, panes):
            sides += [wide * number / panes - FRAME / 2, wide * number / panes + FRAME / 2]
        sides.append(wide + more - FRAME)
        for side in sides:
            self.line((side, start), (side, start + FRAME))
        for left, right in zip(sides[::2], sides[1::2], strict=True):
            self.line((left, start + FRAME / 2), (right, start + FRAME / 2))

    def window(self, sign):
        if not sign:
            return
        stop = self.opening["stop_depth"]
        more = self.opening["stop_width"] if stop else 0
        self.frame((sign + 1) // 2, stop, more)
        if sign % 2 == 0:
            self.line((-more, self.deep), (self.wide + more, self.deep))

    def leaf(self, hinge, length, way, start, side, dashed=False):
        """A leaf that's open, and the quarter of a circle that it closes along."""
        pen = self.dashed if dashed else self.plain
        self.line((hinge, start), (hinge, start + side * length), lines=self.broken if dashed else self.lines)
        centre, ends = self.at(hinge, start), [(hinge, start + side * length), (hinge + way * length, start)]
        first, last = (math.atan2(y - centre[1], x - centre[0]) for x, y in (self.at(*end) for end in ends))
        self.shapes.append(Arc(centre, length, first, first + math.remainder(last - first, math.tau), pen))

    def door(self, sign):
        wide, leaf = self.wide, self.opening["leaf"]
        outwards, side = leaf & OUTWARDS, -1 if leaf & OUTWARDS else 1
        start = 0 if outwards else self.opening["stop_depth"] or self.deep
        hinge, way = (wide, -1) if leaf & OTHER_SIDE else (0, 1)
        if sign == 1:
            self.leaf(hinge, wide, way, start, side)
        elif sign == 2:
            self.leaf(0, wide / 2, 1, start, side)
            self.leaf(wide, wide / 2, -1, start, side)
        elif sign == 3:
            self.leaf(hinge, wide / 2, way, start, side)
            self.leaf(wide - hinge, wide / 2, -way, self.deep if outwards else 0, -side)
            self.line((wide / 2, 0), (wide / 2, self.deep))
        elif sign == 4:
            self.frame(1)
            self.leaf(wide - FRAME, wide - 2 * FRAME, -1, FRAME, 1, dashed=True)
        elif sign == 5:
            self.frame(2)
            for hinge, way in ((FRAME, 1), (wide - FRAME, -1)):
                self.leaf(hinge, wide / 2 - 1.5 * FRAME, way, FRAME, 1, dashed=True)
        elif sign:
            self.line((0, 0), (wide, 0))
            self.line((wide - FRAME, FRAME), (wide, FRAME))
            for up in (0, FRAME):
                self.line((-OUTSIDE, up), (0, up))
            for side in (FRAME, wide - FRAME, -OUTSIDE, -FAR):
                self.line((side, 0), (side, FRAME))
            self.line((-FAR, FRAME / 2), (FRAME, FRAME / 2))
            self.leaf(wide - FRAME, wide - NARROWER, -1, FRAME, 1)
