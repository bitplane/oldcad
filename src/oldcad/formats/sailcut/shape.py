"""Works out the surface of a sail from the numbers in its definition.

What's here was measured from the panels that the program exports. Simple sails are the same as its own, and ones with
everything in them are within a thousandth of their height.
"""

import math
from functools import lru_cache

ACROSS, UP = 24, 24  # how many pieces the surface is in, each way
SAMPLES = 400  # along a chord, to find where it's deepest
GAFF_OF_A_JIB = math.radians(10)  # above level, whatever its angle says


class Shape:
    """A sail before it's cut into panels. X goes aft, Y goes up, and Z is its depth."""

    def __init__(self, values, profiles):
        self.values = values
        self.profiles = profiles
        self.corners()

    def get(self, name):
        return self.values.get(name, 0.0)

    def corners(self):
        """Where the edges meet. It's a ValueError if their lengths don't."""
        luff, gaff, foot, leech = (self.get(name) for name in ("luffL", "gaffL", "footL", "leechL"))
        if min(luff, foot, leech) <= 0:
            raise ValueError("One of its edges has no length")
        jib = self.get("sailType") == "JIB"
        low = self.get("tackY")
        if jib:
            stay = self.get("foreJ"), self.get("foreI")
            length = math.hypot(*stay)
            if not stay[1]:
                raise ValueError("Its stay isn't upright")
            way = stay[0] / length, stay[1] / length
            self.tack = low * stay[0] / stay[1], low
        else:
            lean = self.get("rake") / luff
            if abs(lean) >= 1:
                raise ValueError("Its luff leans more than it's long")
            way = lean, math.sqrt(1 - lean * lean)
            self.tack = self.get("tackX"), low
        self.head = tuple(a + b * luff for a, b in zip(self.tack, way, strict=True))
        angle = GAFF_OF_A_JIB if jib else math.atan2(way[1], way[0]) - math.radians(self.get("gaffDeg"))
        self.peak = self.head[0] + math.cos(angle) * gaff, self.head[1] + math.sin(angle) * gaff
        across, up = self.peak[0] - self.tack[0], self.peak[1] - self.tack[1]
        far = math.hypot(across, up)
        along = (foot * foot - leech * leech + far * far) / (2 * far) if far else math.inf
        if abs(along) > foot:
            raise ValueError("Its foot and leech don't meet")
        off = math.sqrt(foot * foot - along * along)
        self.clew = (
            self.tack[0] + (along * across + off * up) / far,
            self.tack[1] + (along * up - off * across) / far,
        )
        if self.peak[1] <= max(self.tack[1], self.clew[1]):
            raise ValueError("Its peak isn't above its foot")

    def edge(self, start, end, name, share, out=1):
        """A point on an edge, which bends out from a straight line in two halves of a parabola."""
        length = math.dist(start, end)
        if not length:
            return start
        most = min(0.99, max(0.01, self.get(f"{name}RP") / 100))
        part = most if share < most else 1 - most
        bend = out * self.get(f"{name}R") * (1 - ((share - most) / part) ** 2)
        x, y = ((b - a) / length for a, b in zip(start, end, strict=True))
        return start[0] + x * length * share + y * bend, start[1] + y * length * share - x * bend

    def across(self, start, end, name, height, out=1):
        """How far aft an edge is at a height. It's straight beyond its ends."""
        share = (height - start[1]) / ((end[1] - start[1]) or 1)
        if not self.get(f"{name}R") or not 0 < share < 1:
            return start[0] + (end[0] - start[0]) * share
        low, high = 0.0, 1.0
        for _ in range(40):
            middle = (low + high) / 2
            if self.edge(start, end, name, middle, out)[1] < height:
                low = middle
            else:
                high = middle
        return self.edge(start, end, name, low, out)[0]

    def grid(self):
        """Rows of points from the foot up, each from the luff to the leech."""
        rows = []
        for row in range(UP + 1):
            up = row / UP
            rows.append([self.point(self.plan(column / ACROSS, up), row == UP) for column in range(ACROSS + 1)])
        return rows

    def plan(self, along, up):
        """A point of the sail when it's flat, blended from its four edges."""
        fore = self.edge(self.tack, self.head, "luff", up, -1)
        aft = self.edge(self.clew, self.peak, "leech", up)
        foot = self.edge(self.tack, self.clew, "foot", along)
        gaff = self.edge(self.head, self.peak, "gaff", along, -1)
        corners = (self.tack, (1 - along) * (1 - up)), (self.clew, along * (1 - up))
        corners += (self.head, (1 - along) * up), (self.peak, along * up)
        return tuple(
            fore[axis] * (1 - along)
            + aft[axis] * along
            + foot[axis] * (1 - up)
            + gaff[axis] * up
            - sum(corner[axis] * share for corner, share in corners)
            for axis in (0, 1)
        )

    def point(self, plan, on_the_gaff):
        """Where a point of the flat sail goes when the wind is in it."""
        x, y = plan
        fore = self.across(self.tack, self.head, "luff", y, -1)
        chord = self.across(self.clew, self.peak, "leech", y) - fore
        share = min(1, max(0, (x - fore) / chord)) if chord > 0 else 0
        # The gaff is straight, whatever the sail below it does.
        deep = 0 if on_the_gaff else self.depth(share, y) * chord
        turn = (y - self.clew[1]) / (self.peak[1] - self.clew[1])
        angle = math.radians(self.get("sheetDeg") + self.get("twistDeg") * min(1, max(0, turn)))
        x -= fore
        return (
            fore + x * math.cos(angle) - deep * math.sin(angle),
            y,
            x * math.sin(angle) + deep * math.cos(angle),
        )

    def depth(self, share, height):
        """How deep it is along a chord, for each unit of that chord."""
        if len(self.profiles) != 3 or not 0 < share < 1:
            return 0
        up = min(1, max(0, (height - self.tack[1]) / (self.peak[1] - self.tack[1])))
        middle = min(0.99, max(0.01, self.get("vertpos") / 100))
        below = up < middle
        away = abs(up - middle) / (middle if below else 1 - middle)
        end, centre = self.profiles[0 if below else 2], self.profiles[1]

        def between(name, part):
            return centre.get(name, 0) + (end.get(name, 0) - centre.get(name, 0)) * part

        luff = round(between("kluff", away), 2)
        leech = round(between("kleech", math.sqrt(away) if below else 0), 3)
        return between("depth", away * away) * _chord(share, luff, leech) / _deepest(luff, leech)


def _chord(share, luff, leech):
    """The height of a curve that bends by (1 - x) ** luff + leech * x, and is 0 at both ends."""
    power = max(0, luff) + 2

    def bend(x):
        return (1 - (1 - x) ** power) / (power * (power - 1)) - leech * x**3 / 6

    return bend(share) - share * bend(1)


@lru_cache(maxsize=1000)
def _deepest(luff, leech):
    return max(abs(_chord(step / SAMPLES, luff, leech)) for step in range(SAMPLES + 1)) or 1


def both_wings(rows, values):
    """The two halves of a wing, which lean up from the middle by the angle between them."""
    lean = math.radians((180 - values.get("dihedralDeg", 180)) / 2)
    low = values.get("tackY", 0)
    cos, sin = math.cos(lean), math.sin(lean)
    one = [[(x, low + (y - low) * cos - z * sin, (y - low) * sin + z * cos) for x, y, z in row] for row in rows]
    return one, [[(x, -y, z) for x, y, z in row] for row in one]
