"""Turns curves into lines, and finds where dashes and hatching go."""

import itertools
import math

MOST_STEPS = 2000  # in a curve: only a damaged file needs more
MOST_SPLINE_STEPS = 200000
MOST_CORNERS = 2000000  # to look at for one object's hatching
STRAY = 50  # times bigger that something far away has to make the picture, to be left out of it


def turn_steps(radius, angle, tolerance):
    """How many straight lines to use for part of a circle, to stay within a tolerance of it."""
    steps = max(abs(angle) / (math.pi / 2), abs(angle) * math.sqrt(radius / (8 * tolerance)))
    return max(1, math.ceil(min(MOST_STEPS, steps)))


def flatten_ellipse(centre, radii, angle, start, end, tolerance):
    """Part of an ellipse, which is clockwise if the end is less than the start. It's level if its centre has a height."""
    turn = max(-math.tau, min(math.tau, end - start))
    steps = turn_steps(max(map(abs, radii)), turn, tolerance)
    cos, sin = math.cos(angle), math.sin(angle)
    points = []
    for step in range(steps + 1):
        at = start + turn * step / steps
        x, y = radii[0] * math.cos(at), radii[1] * math.sin(at)
        points.append((centre[0] + x * cos - y * sin, centre[1] + x * sin + y * cos, *centre[2:]))
    return points


def disc(centre, radius, tolerance):
    """The boundary of something round."""
    return flatten_ellipse(centre, (radius, radius), 0, 0, math.tau, tolerance)


def circle_through(a, b, c):
    """The middle of the circle through three points, or None if they're in a line."""
    bx, by, cx, cy = b[0] - a[0], b[1] - a[1], c[0] - a[0], c[1] - a[1]
    cross = 2 * (bx * cy - by * cx)
    if abs(cross) <= 1e-9 * (math.hypot(bx, by) * math.hypot(cx, cy)):
        return None
    b2, c2 = bx * bx + by * by, cx * cx + cy * cy
    return a[0] + (cy * b2 - by * c2) / cross, a[1] + (bx * c2 - cx * b2) / cross


class _Way:
    """The way from a to b on the circle that also goes through a third point, which isn't between them."""

    def __init__(self, a, b, third):
        self.a, self.b = a, b
        self.centre = circle_through(a, b, third) if third else None
        self.turn, self.length = 0, math.dist(a, b)
        if self.centre:
            self.radius = math.dist(self.centre, a)
            self.start, end, other = (math.atan2(p[1] - self.centre[1], p[0] - self.centre[0]) for p in (a, b, third))
            self.turn = (end - self.start) % math.tau
            if (other - self.start) % math.tau < self.turn:
                self.turn -= math.tau
            self.length = self.radius * abs(self.turn)

    def at(self, part):
        if self.centre is None:
            return tuple(a + (b - a) * part for a, b in zip(self.a, self.b, strict=True))
        angle = self.start + self.turn * part
        return self.centre[0] + self.radius * math.cos(angle), self.centre[1] + self.radius * math.sin(angle)


def flatten_spline(points, closed, tolerance):
    """The curve through some points, where each part goes evenly from one circle to the next.

    The first circle is through the points at each end and the one before, and the second
    is through them and the one after. If there isn't one, it's a straight line instead.
    """
    curve = [points[0]]
    last = len(points) - 1
    most = max(1, min(MOST_STEPS, MOST_SPLINE_STEPS // len(points)))
    for place in range(last):
        a, b = points[place], points[place + 1]
        # A closed one ends where it starts, so the point at the join is there twice.
        before = points[place - 1] if place else points[-2] if closed else None
        after = points[place + 2] if place + 2 <= last else points[1] if closed else None
        ways = _Way(a, b, before), _Way(a, b, after)
        # How sharply it bends, at most: each circle's own bend, and going from one to the other.
        bend = max(way.length * abs(way.turn) for way in ways)
        if ways[0].centre != ways[1].centre:
            bend += 2 * (ways[0].length + ways[1].length)
        steps = min(most, max(1, math.ceil(math.sqrt(bend / (8 * tolerance)))))
        for step in range(1, steps + 1):
            part = step / steps
            curve.append(tuple(p + (q - p) * part for p, q in zip(*(way.at(part) for way in ways), strict=True)))
    return curve


def _bends(points, degree, tolerance):
    """How many straight lines to use for a curve that's pulled towards some points."""
    most = 0
    for a, b, c in zip(points, points[1:], points[2:]):
        most = max(most, math.hypot(*(p - 2 * q + r for p, q, r in zip(a, b, c, strict=True))))
    return min(MOST_STEPS, max(1, math.ceil(math.sqrt(degree * (degree - 1) * most / (8 * tolerance)))))


def flatten_bezier(points, tolerance):
    """One Bézier curve, with as many points as it likes between its ends."""
    curve = [tuple(points[0])]
    steps = _bends(points, len(points) - 1, tolerance)
    for step in range(1, steps):
        left = points
        part = step / steps
        while len(left) > 1:
            left = [tuple(p + (q - p) * part for p, q in zip(a, b, strict=True)) for a, b in itertools.pairwise(left)]
        curve.append(left[0])
    return [*curve, tuple(points[-1])]


def flatten_b_spline(points, degree, knots, weights, tolerance):
    """A B-spline. Its knots are evenly spaced if there aren't any, so it doesn't reach the points at its ends."""
    count = len(points)
    degree = min(degree, count - 1)
    knots = list(knots) or list(range(count + degree + 1))
    if degree < 1 or len(knots) != count + degree + 1 or any(b < a for a, b in itertools.pairwise(knots)):
        return [tuple(point) for point in points]
    weights = weights or (1,) * count
    # Weights are one more direction, which is divided out at the end.
    lifted = [(*(value * weight for value in point), weight) for point, weight in zip(points, weights, strict=True)]
    least = min(map(abs, weights)) or 1
    most = max(1, min(MOST_STEPS, MOST_SPLINE_STEPS // count))
    curve = []
    for span in range(degree, count):
        start, end = knots[span], knots[span + 1]
        if start == end:
            continue
        bends = _bends(points[span - degree : span + 1], degree, tolerance)
        steps = min(most, math.ceil(bends * math.sqrt(max(map(abs, weights)) / least)))
        for step in range(0 if not curve else 1, steps + 1):
            at = start + (end - start) * step / steps
            left = lifted[span - degree : span + 1]
            for level in range(1, degree + 1):
                for place in range(degree, level - 1, -1):
                    low, high = knots[place + span - degree], knots[place + 1 + span - level]
                    part = (at - low) / (high - low)
                    left[place] = tuple(p + (q - p) * part for p, q in zip(left[place - 1], left[place], strict=True))
            *point, weight = left[degree]
            curve.append(tuple(value / weight for value in point))
    return curve


def follows(points, curve, tolerance):
    """Whether points are all on a curve, in order and from end to end."""
    if math.dist(points[0], curve[0]) > tolerance or math.dist(points[-1], curve[-1]) > tolerance:
        return False
    place = 0
    for point in points:
        # Look along from the last one, which was on or before this one.
        while _distance(point, curve[place], curve[place + 1]) > tolerance:
            place += 1
            if place == len(curve) - 1:
                return False
    return True


def _distance(point, a, b):
    """How far a point is from the nearest part of a straight line."""
    x, y = b[0] - a[0], b[1] - a[1]
    size = x * x + y * y
    part = ((point[0] - a[0]) * x + (point[1] - a[1]) * y) / size if size else 0
    part = max(0, min(1, part))
    return math.hypot(point[0] - a[0] - x * part, point[1] - a[1] - y * part)


def split_dashes(lines, pattern, most):
    """Cut lines into dashes, given the lengths of the dashes and gaps in turn. They're left whole if it's too many."""
    total = sum(math.dist(a, b) for points in lines for a, b in itertools.pairwise(points))
    repeat = sum(pattern)
    if not repeat > 0 or total * len(pattern) / repeat > most:
        return lines
    return [dash for points in lines for dash in _dashes(points, pattern)]


def _dashes(points, pattern):
    dash = [points[0]]
    place, left = 0, pattern[0]
    for a, b in itertools.pairwise(points):
        length = math.dist(a, b)
        done = 0
        while length - done > left:
            done += left
            point = tuple(p + (q - p) * done / length for p, q in zip(a, b, strict=True))
            if place % 2 == 0:
                yield [*dash, point]
            dash = [point]
            place = (place + 1) % len(pattern)
            left = pattern[place]
        left -= length - done
        dash.append(b)
    if place % 2 == 0:
        yield dash


def hatch_lines(boundaries, spacing, angle, most, first=None):
    """Lines across an area, measured from its lowest corner when it's turned so that they're level.
    The `first` can have a height of its own, when it's turned like that.

    There aren't any if there'd be too many, or too many corners to look at for each.
    """
    cos, sin = math.cos(angle), math.sin(angle)
    turned = [[(x * cos + y * sin, y * cos - x * sin) for x, y in points] for points in boundaries]
    heights = [y for points in turned for _, y in points]
    if not spacing > 0 or (max(heights) - min(heights)) / spacing * max(100, len(heights)) > most:
        return []
    lines = []
    start = min(heights) if first is None else first - spacing
    for number in range(1, int((max(heights) - start) / spacing) + 1):
        y = start + number * spacing
        crossings = []
        for points in turned:
            for (ax, ay), (bx, by) in zip(points, [*points[1:], points[0]], strict=True):
                if (ay <= y) != (by <= y):
                    crossings.append(ax + (bx - ax) * (y - ay) / (by - ay))
        crossings.sort()
        lines += [
            [(x * cos - y * sin, x * sin + y * cos) for x in pair]
            for pair in zip(crossings[::2], crossings[1::2], strict=True)
        ]
    return lines


def repeated_marks(boundaries, marks, size, most):
    """Short lines all over an area, cut off at its edges. There aren't any if there'd be too many."""
    xs, ys = [x for points in boundaries for x, _ in points], [y for points in boundaries for _, y in points]
    left, bottom, right, top = min(xs), min(ys), max(xs), max(ys)
    edges = [pair for points in boundaries for pair in zip(points, [*points[1:], points[0]], strict=True)]
    lines = []
    for mark in marks:
        (ax, ay), (bx, by), step, row = (
            tuple(value * size for value in pair) for pair in (mark.start, mark.end, mark.step, mark.row)
        )
        turn = step[0] * row[1] - step[1] * row[0]
        if not turn or (right - left) * (top - bottom) / abs(turn) * max(10, len(edges)) > most:
            continue
        # Which steps and rows the corners of the area are at, and one more for a mark that starts outside.
        corners = [(x - ax - left, y - ay - bottom) for x in (left, right) for y in (bottom, top)]
        steps = [(x * row[1] - y * row[0]) / turn for x, y in corners]
        rows = [(y * step[0] - x * step[1]) / turn for x, y in corners]
        more = 1 + math.ceil(math.dist((ax, ay), (bx, by)) / min(math.hypot(*step), math.hypot(*row)))
        for i in range(math.floor(min(steps)) - more, math.ceil(max(steps)) + more + 1):
            for j in range(math.floor(min(rows)) - more, math.ceil(max(rows)) + more + 1):
                x, y = left + i * step[0] + j * row[0], bottom + i * step[1] + j * row[1]
                a, b = (x + ax, y + ay), (x + bx, y + by)
                if (
                    max(a[0], b[0]) < left
                    or min(a[0], b[0]) > right
                    or max(a[1], b[1]) < bottom
                    or min(a[1], b[1]) > top
                ):
                    continue
                lines += _inside(a, b, edges)
    return lines


def _inside(a, b, edges):
    """The parts of a line that are in an area, given its edges."""
    (ax, ay), (dx, dy) = a, (b[0] - a[0], b[1] - a[1])
    cuts = [0, 1]
    for (px, py), (qx, qy) in edges:
        turn = dx * (qy - py) - dy * (qx - px)
        if turn:
            along = ((px - ax) * (qy - py) - (py - ay) * (qx - px)) / turn
            across = ((px - ax) * dy - (py - ay) * dx) / turn
            if 0 < along < 1 and -1e-9 <= across <= 1 + 1e-9:
                cuts.append(along)
    places = [(ax + dx * place, ay + dy * place) for place in sorted(cuts)]
    # Each part is looked at by its middle, as a line through a corner can seem to cross both edges there or neither.
    return [
        [start, end]
        for start, end in itertools.pairwise(places)
        if start != end and within(((start[0] + end[0]) / 2, (start[1] + end[1]) / 2), edges)
    ]


def within(point, edges):
    """Whether a point is in an area, by the edges to the right of it."""
    x, y = point
    inside = False
    for (px, py), (qx, qy) in edges:
        if (py > y) != (qy > y) and x < px + (qx - px) * (y - py) / (qy - py):
            inside = not inside
    return inside


def offset(points, distance):
    """A line to the left of another one, with sharp corners."""
    ways = []
    for a, b in itertools.pairwise(points):
        length = math.dist(a, b)
        ways.append(((a[1] - b[1]) / length, (b[0] - a[0]) / length))
    moved = []
    for (x, y), before, after in zip(points, [ways[0], *ways], [*ways, ways[-1]], strict=True):
        across = before[0] + after[0], before[1] + after[1]
        size = across[0] ** 2 + across[1] ** 2
        # A corner that turns back on itself would stick out forever.
        reach = 2 * distance / size if size > 0.1 else distance
        moved.append((x + across[0] * reach, y + across[1] * reach))
    return moved


def widen(points, width, round_to=0):
    """The boundary of a wide line, or of a dot if it goes nowhere. They aren't joined if they meet, as X-CAD's aren't.

    Its ends are square, or round if there's a tolerance for the short lines that they're made of.
    """
    points = [tuple(point[:2]) for point in points]  # as the width is on the paper, whatever the height
    points = [p for p, q in zip(points, [None, *points]) if p != q]
    if len(points) == 1:
        # It's only a dot.
        (x, y), half = points[0], width / 2
        square = [(x - half, y - half), (x + half, y - half), (x + half, y + half), (x - half, y + half)]
        return disc(points[0], half, round_to) if round_to else [*square, square[0]]
    if not points:
        return []
    left, right = offset(points, width / 2), offset(points, -width / 2)
    if round_to and not _meets(points, width):
        left += _cap(points[-1], points[-2], width / 2, round_to)
        right = [*_cap(points[0], points[1], width / 2, round_to)[::-1], *right]
    return [*left, *reversed(right), left[0]]


def _meets(points, width):
    """Whether a wide line's ends come together, where round ones would be on top of each other."""
    return math.dist(points[0], points[-1]) < width and sum(map(math.dist, points, points[1:])) > 3 * width


def _cap(end, before, radius, tolerance):
    """The points between the two sides of a round end, going clockwise."""
    steps = max(4, math.ceil(math.pi / 2 / math.acos(max(0, 1 - tolerance / radius)))) if radius else 1
    way = math.atan2(end[1] - before[1], end[0] - before[0])
    angles = [way + math.pi / 2 - math.pi * step / steps for step in range(1, steps)]
    return [(end[0] + radius * math.cos(angle), end[1] + radius * math.sin(angle)) for angle in angles]


def _cross(a, b, axis, edge):
    part = (edge - a[axis]) / (b[axis] - a[axis])
    other = a[1 - axis] + (b[1 - axis] - a[1 - axis]) * part
    return (edge, other) if axis == 0 else (other, edge)


def _edges(box):
    left, top, right, bottom = box
    return (0, left, 1), (1, top, 1), (0, right, -1), (1, bottom, -1)


def clip_area(points, box):
    """The part of an area that's in a box."""
    for axis, edge, side in _edges(box):
        kept = []
        for a, b in zip([points[-1], *points[:-1]] if points else [], points, strict=True):
            a_in, b_in = (a[axis] - edge) * side >= 0, (b[axis] - edge) * side >= 0
            if a_in != b_in:
                kept.append(_cross(a, b, axis, edge))
            if b_in:
                kept.append(b)
        points = kept
    return points


def clip_line(points, box):
    """The parts of a line that are in a box."""
    runs, run = [], []
    for a, b in itertools.pairwise(points):
        for axis, edge, side in _edges(box):
            a_in, b_in = (a[axis] - edge) * side >= 0, (b[axis] - edge) * side >= 0
            if not a_in and not b_in:
                a = None
                break
            if not a_in:
                a = _cross(a, b, axis, edge)
            elif not b_in:
                b = _cross(a, b, axis, edge)
        if a is None:
            continue
        if run and run[-1] == a:
            run.append(b)
        else:
            run = [a, b]
            runs.append(run)
    return runs


def separate(boundaries):
    """Groups of the boundaries that could be holes in each other. The groups are side by side."""
    boxes = []
    for points in filter(None, boundaries):
        xs, ys = zip(*(point[:2] for point in points), strict=True)
        boxes.append([min(xs), min(ys), max(xs), max(ys), [points]])
    boxes.sort(key=lambda box: box[0])
    groups = []
    for box in boxes:
        # Touching isn't enough, as something in a hole has to be further in.
        near = [other for other in groups if box[0] < other[2] and box[1] < other[3] and box[3] > other[1]]
        for other in near:
            groups.remove(other)
            box = [
                min(box[0], other[0]),
                min(box[1], other[1]),
                max(box[2], other[2]),
                max(box[3], other[3]),
                other[4] + box[4],
            ]
        groups.append(box)
    return [box[4] for box in groups]


def cut_up(points, most):
    """Parts of an area that have few enough corners, from halving it again and again."""
    if len(points) <= most:
        return [points]
    found, left = [], [(points, 0)]
    while left:
        points, deep = left.pop()
        if len(points) <= most or deep > 40:
            found.append(points[:most])
            continue
        sizes = [max(values) - min(values) for values in zip(*points, strict=True)]
        axis = sizes.index(max(sizes))
        middle = min(point[axis] for point in points) + sizes[axis] / 2
        for way in (1, -1):
            half = _clip(points, axis, middle, way)
            if len(half) > 2:
                left.append((half, deep + 1))
    return found


def _clip(points, axis, middle, way):
    """The part of an area on one side of a level or upright line."""
    kept = []
    for a, b in zip(points, [*points[1:], points[0]], strict=True):
        here, there = (a[axis] - middle) * way, (b[axis] - middle) * way
        if here >= 0:
            kept.append(a)
        if here * there < 0:
            part = here / (here - there)
            cut = [p + (q - p) * part for p, q in zip(a, b, strict=True)]
            cut[axis] = middle
            kept.append(tuple(cut))
    # Only the ends matter of a run along the cut.
    return [
        point
        for before, point, after in zip(
            [kept[-1:] and kept[-1], *kept[:-1]], kept, [*kept[1:], kept[0]] if kept else [], strict=True
        )
        if not (before[axis] == point[axis] == after[axis] == middle)
    ]


def join_holes(boundaries):
    """One boundary that goes along each of them in turn, through slits with no width."""
    boundaries = [points for points in boundaries if points]
    joined = list(boundaries[0]) if boundaries else []
    for hole in boundaries[1:]:
        # The nearest corners, out of enough of them to be close.
        ours, theirs = (range(0, len(points), max(1, len(points) // 100)) for points in (joined, hole))
        here, there = min(((a, b) for a in ours for b in theirs), key=lambda p: math.dist(joined[p[0]], hole[p[1]]))
        joined[here + 1 : here + 1] = [*hole[there:], *hole[: there + 1], joined[here]]
    return joined


def without_strays(boxes):
    """A box around the others, without any few that would make it far too big, and how many those are."""
    middles = [((left + right) / 2, (bottom + top) / 2) for left, bottom, right, top in boxes]
    middle = [sorted(values)[len(values) // 2] for values in zip(*middles, strict=True)]
    boxes = sorted(boxes, key=lambda box: max(abs(box[0] - middle[0]), abs(box[1] - middle[1])))
    around = [boxes[0]]
    for box in boxes[1:]:
        last = around[-1]
        around.append((*map(min, last[:2], box[:2]), *map(max, last[2:], box[2:])))
    most = max(1, len(boxes) // STRAY) if len(boxes) > 2 else 0
    for strays in range(most, 0, -1):
        kept, more = around[-strays - 1], around[-strays]
        size, bigger = (max(box[2] - box[0], box[3] - box[1]) for box in (kept, more))
        if size > 0 and bigger > size * STRAY:
            return kept, strays
    return around[-1], 0


def join_lines(lines, near=0, most=math.inf):
    """The same lines, with the ones that meet at their ends made into one, up to some number of points."""
    size = 1 / near if near else 0

    def key(point):
        return tuple(round(value * size) for value in point) if size else point

    ends = {}
    for number, line in enumerate(lines):
        for point in (line[0], line[-1]):
            ends.setdefault(key(point), []).append(number)
    left = set(range(len(lines)))

    def after(point):
        """A line that starts or ends at a point, going away from it."""
        there = ends[key(point)]
        while there:
            number = there.pop()
            if number in left:
                left.remove(number)
                line = lines[number]
                return line if key(line[0]) == key(point) else line[::-1]
        return None

    found = []
    # A line that starts where an odd number of them meet has to end there anyway.
    odd = {point for point, there in ends.items() if len(there) % 2}
    for number in sorted(
        range(len(lines)), key=lambda number: not {key(lines[number][0]), key(lines[number][-1])} & odd
    ):
        if number not in left:
            continue
        left.remove(number)
        line = lines[number]
        joined = list(line if key(line[0]) in odd or key(line[-1]) not in odd else line[::-1])
        while len(joined) < most and (more := after(joined[-1])):
            joined += more[1:]
        found.append(joined)
    return found


def upright(angle):
    """The angle for a text along a line, so that it isn't upside down."""
    angle = math.remainder(angle, math.pi)
    return angle + math.pi if angle <= -math.pi / 2 + 1e-9 else angle
