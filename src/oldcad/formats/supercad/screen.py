"""The dots that SuperCAD has on its screen in the normal view.

A flood fill is only a point in the file. It runs out from there over the dots that are still white, and letters turn
black dots white, so both depend on everything that was drawn before them.
"""

import math

from oldcad.formats.gem.tables import LINES

DOT = 4  # units in a dot
MOST_WORK = 3000000  # rows of dots to change, for a drawing that can't be more than an odd one
MENU = 19  # rows above the sheet, as patterns are in step with the corner of the whole screen
FURTHEST = 1 << 14  # dots from the corner, for anything that's worth drawing


class TooMuch(Exception):
    """There's more to draw than any real drawing has."""


class Screen:
    """Rows of dots, where the lowest bit of each is the leftmost dot. Places are in dots."""

    def __init__(self, wide, high, left=0, top=0, endless=False):
        self.wide, self.high, self.left, self.top = wide, high, left, top
        self.rows = [0] * high
        self.all = (1 << wide) - 1
        self.work = 0
        self.endless = endless  # it has no sheet, so a fill that gets to its edge would never end

    def spend(self, work):
        self.work += work
        if self.work > MOST_WORK:
            raise TooMuch

    def span(self, y, start, end, row=-1):
        """The bits from one place to another in a row, where both are in it, and any pattern."""
        start, end = max(0, start - self.left), min(self.wide - 1, end - self.left)
        if start > end or not 0 <= y - self.top < self.high:
            return 0
        return ((1 << end + 1) - (1 << start)) & row

    # What's drawn.

    def line(self, a, b, mask=0xFFFF, weight=1):
        """A straight line between two dots. A wide one never has gaps."""
        if weight > 1:
            self.wide_line(a, b, weight)
            return
        (x, y), (right, low) = a, b
        # The Atari always goes to the right.
        if x > right:
            x, y, right, low = right, low, x, y
        across, down, step = right - x, abs(low - y), 1 if low >= y else -1
        long, short = max(across, down), min(across, down)
        self.spend(long + 1)
        left = long // 2
        for place in range(long + 1):
            if mask >> (15 - place % 16) & 1:
                self.dot(x, y)
            left -= short
            other = left < 0
            left += long * other
            if across >= down:
                x, y = x + 1, y + step * other
            else:
                x, y = x + other, y + step

    def dot(self, x, y):
        x, y = x - self.left, y - self.top
        if 0 <= x < self.wide and 0 <= y < self.high:
            self.rows[y] |= 1 << x

    def wide_line(self, a, b, weight):
        length = math.dist(a, b) or 1
        half = (weight - 1) / 2 / length
        x, y = (b[1] - a[1]) * half, (a[0] - b[0]) * half
        corners = [(a[0] + x, a[1] + y), (b[0] + x, b[1] + y), (b[0] - x, b[1] - y), (a[0] - x, a[1] - y)]
        self.area([corners])
        for one, other in zip(corners, corners[1:] + corners[:1], strict=True):
            self.line(tuple(map(round, one)), tuple(map(round, other)))

    def area(self, edges, dots=None):
        """Fill an area, which covers what's behind it. The dots are 8 or 16 rows of a pattern, or None for black."""
        crossings = {}
        bottom = self.top + self.high
        for edge in edges:
            for (x, y), (right, low) in zip(edge, [*edge[1:], edge[0]], strict=True):
                if y == low:
                    continue
                if y > low:
                    x, y, right, low = right, low, x, y
                first, last = max(self.top, math.ceil(y)), min(bottom, math.ceil(low))
                self.spend(max(0, last - first))
                slope = (right - x) / (low - y)
                for row in range(first, last):
                    crossings.setdefault(row, []).append(x + (row - y) * slope)
        for y, xs in crossings.items():
            xs.sort()
            bits = 0
            for start, end in zip(xs[::2], xs[1::2], strict=False):
                bits |= self.span(y, math.ceil(start), math.floor(end))
            place = y - self.top
            self.rows[place] = self.rows[place] & ~bits | bits & self.pattern(dots, y)

    def pattern(self, dots, y):
        """A row of a pattern, all the way across."""
        if dots is None:
            return self.all
        size = len(dots) // (1 if len(dots) == 8 else 2)
        many = 1 if len(dots) == 8 else 2
        row = (y + MENU) % size
        bits = "".join(f"{value:08b}" for value in dots[row * many : row * many + many])[::-1]
        times = (self.wide + self.left % len(bits)) // len(bits) + 1
        return int(bits * times, 2) >> self.left % len(bits) & self.all

    def turn_over(self, dots):
        """Letters make black what's white, and the other way round. It gives the dots that they made white."""
        self.spend(len(dots) // 8 + 1)
        white = set()
        for x, y in dots:
            across, down = x - self.left, y - self.top
            if 0 <= across < self.wide and 0 <= down < self.high:
                if self.rows[down] >> across & 1:
                    white.add((x, y))
                self.rows[down] ^= 1 << across
        return white

    def black(self, y, x, bits):
        """The ones of some bits that are black already, where the lowest of them is at x."""
        if not 0 <= y - self.top < self.high:
            return 0
        right = x - self.left
        row = self.rows[y - self.top]
        return (row >> right if right >= 0 else row << -right) & bits

    def flood(self, x, y, dots):
        """Fill from a point to whatever isn't white, and give the rows of what that was."""
        x, y = x - self.left, y - self.top
        if not (0 <= x < self.wide and 0 <= y < self.high) or self.rows[y] >> x & 1:
            return {}
        found, left = {}, {y: 1 << x}
        while left:
            row, new = left.popitem()
            free = self.all & ~self.rows[row] & ~found.get(row, 0)
            new &= free
            if not new:
                continue
            self.spend(1)
            # Adding carries each bit up to the end of the free ones that it's in, and turned round it goes down.
            new = self._along(new, free)
            found[row] = found.get(row, 0) | new
            for other in (row - 1, row + 1):
                if 0 <= other < self.high:
                    left[other] = left.get(other, 0) | new
        edge = 1 | 1 << self.wide - 1
        if self.endless and (0 in found or self.high - 1 in found or any(bits & edge for bits in found.values())):
            return {}
        for row, bits in found.items():
            self.rows[row] |= bits & self.pattern(dots, row + self.top)
        return {row + self.top: bits for row, bits in found.items()}

    def _along(self, bits, free):
        """All the free bits that are beside some of them."""
        up = (((bits & free) + free) ^ free) & free | bits
        size = self.wide
        turned, room = (int(f"{value:0{size}b}"[::-1], 2) for value in (up, free))
        down = ((turned + room) ^ room) & room | turned
        return int(f"{down:0{size}b}"[::-1], 2)


def mask_of(style, weight):
    """The dots of a type of line, which only the thinnest has."""
    return LINES.get(style, 0xFFFF) if weight == 1 else 0xFFFF


def fewer(points, reach):
    """The corners of an outline without the ones that are within reach of a straight line between others."""
    if len(points) < 4:
        return points
    found, start = [points[0]], points[0]
    last, low, high = points[0], -math.inf, math.inf
    for point in [*points[1:], points[0]]:
        far, way = math.dist(start, point), math.atan2(point[1] - start[1], point[0] - start[0])
        if low > -math.inf:
            # The angle that's nearest to the ones that it's compared with.
            middle = (low + high) / 2
            way = middle + math.remainder(way - middle, math.tau)
        if far > reach and not low <= way <= high:
            found.append(last)
            start, low, high = last, -math.inf, math.inf
            far, way = math.dist(start, point), math.atan2(point[1] - start[1], point[0] - start[0])
        if far > reach:
            open_by = math.asin(reach / far)
            low, high = max(low, way - open_by), min(high, way + open_by)
        last = point
    return found
