"""Works out what a line looks like from its symbol: its dashes, edges, filling and the small symbols on it.

The program measures a length along a line in a way of its own, so dashes on a slanted line are a bit shorter.
"""

import bisect
import itertools
import math
from dataclasses import dataclass

from oldcad.formats.ocad import document as raw
from oldcad.shared import geometry

CHORDS = 4  # that the program measures a curve with
STEPS = 6  # short lines for each of those, to draw it
MOST = 20000  # dashes or symbols on one line


@dataclass
class Stroke:
    """Part of a line. Its curves are lists of four points, and its straight pieces of two."""

    pieces: list
    colour: int
    width: float
    round: bool = False


@dataclass
class Face:
    boundary: list
    colour: int


@dataclass
class Copy:
    """A small symbol somewhere. It's first stretched across, then made bigger and turned."""

    parts: list
    place: tuple
    angle: float
    size: float = 1
    stretch: float = 1


def length_of(a, b):
    """How long the program thinks that a straight piece is."""
    wide, high = abs(b[0] - a[0]), abs(b[1] - a[1])
    return max(wide, high) + min(wide, high) / 2


def on_curve(points, part):
    while len(points) > 1:
        points = [_between(a, b, part) for a, b in itertools.pairwise(points)]
    return points[0]


def _between(a, b, part):
    return a[0] + (b[0] - a[0]) * part, a[1] + (b[1] - a[1]) * part


def _part_of(points, start, end):
    """Some of a piece."""
    if start <= 0 and end >= 1:
        return list(points)
    if len(points) == 2:
        return [_between(*points, start), _between(*points, end)]
    _, points = _split(points, start)
    first, _ = _split(points, (end - start) / (1 - start) if start < 1 else 1)
    return first


def _split(points, part):
    first, second = [points[0]], [points[-1]]
    while len(points) > 1:
        points = [_between(a, b, part) for a, b in itertools.pairwise(points)]
        first.append(points[0])
        second.append(points[-1])
    return first, second[::-1]


def pieces_of(points):
    """The pieces of a line with marks, and for each the marks of the point that it starts at."""
    pieces, marks = [], []
    place, count = 0, len(points)
    while place < count - 1:
        mark = points[place][2]
        curved = (
            place + 3 < count and points[place + 1][2] & raw.FIRST_HANDLE and points[place + 2][2] & raw.SECOND_HANDLE
        )
        end = place + (3 if curved else 1)
        piece = [point[:2] for point in points[place : end + 1]]
        if any(point != piece[0] for point in piece):
            pieces.append(piece)
            marks.append(mark)
        place = end
    return pieces, marks


class Path:
    """A line that can be measured and cut."""

    def __init__(self, points):
        self.pieces, self.marks = pieces_of(points)
        self.places = []  # for each of its points: how far along it is, its piece and how far along that
        self.points = []
        self.starts = []  # of each piece
        at = 0
        for number, piece in enumerate(self.pieces):
            self.starts.append(at)
            chords, steps = (CHORDS, STEPS) if len(piece) == 4 else (1, 1)
            if not number:
                self.places.append((0, 0, 0))
                self.points.append(piece[0])
            for chord in range(chords):
                size = length_of(*(on_curve(piece, part / chords) for part in (chord, chord + 1)))
                for step in range(1, steps + 1):
                    part = (chord + step / steps) / chords
                    self.places.append((at + size * step / steps, number, part))
                    self.points.append(on_curve(piece, part))
                at += size
        self.length = at

    @property
    def corners(self):
        """Where the corners are along it that start its pattern anew, and the piece after each."""
        return [(self.starts[n], n) for n, mark in enumerate(self.marks) if n and mark & raw.CORNER]

    def runs(self, start, end):
        """The stretches between corners from one place to another."""
        stops = [start, *(at for at, _ in self.corners if start < at < end), end]
        return list(itertools.pairwise(stops))

    def _find(self, at, before=False):
        """The piece that's at a place, and how far along it that is."""
        keys = [place[0] for place in self.places]
        found = (bisect.bisect_left if before else bisect.bisect_right)(keys, at)
        found = min(max(found, 1), len(keys) - 1)
        (a, first, one), (b, number, two) = self.places[found - 1 : found + 1]
        part = (at - a) / (b - a) if b > a else 0
        one = one if first == number else 0
        return number, one + (two - one) * min(max(part, 0), 1)

    def cut(self, start, end):
        """The pieces between two places."""
        first, one = self._find(start)
        last, two = self._find(end, True)
        if first == last:
            return [_part_of(self.pieces[first], one, two)]
        between = [list(piece) for piece in self.pieces[first + 1 : last]]
        return [_part_of(self.pieces[first], one, 1), *between, _part_of(self.pieces[last], 0, two)]

    def at(self, place, before=False):
        """The point at a place and which way the line goes there."""
        number, part = self._find(place, before)
        return on_curve(self.pieces[number], part), self.way(number, part)

    def way(self, number, part):
        piece = self.pieces[number]
        if len(piece) == 4:
            near = [on_curve(piece, min(max(part + step, 0), 1)) for step in (-0.001, 0.001)]
            if near[0] != near[1]:
                piece = near
        (ax, ay), (bx, by) = piece[0], piece[-1]
        return math.atan2(by - ay, bx - ax)

    def beside(self, distance):
        """The points of a line to the left of it, which are as many as its own."""
        kept = [self.points[0]]
        for point in self.points[1:]:
            kept.append(point if point != kept[-1] else (point[0] + 1e-6, point[1]))
        return geometry.offset(kept, distance)


def _joined(stretches):
    """The same with those joined that meet."""
    found = []
    for start, end in stretches:
        if found and start - found[-1][1] < 1e-6:
            found[-1] = found[-1][0], end
        elif end - start > 1e-6:
            found.append((start, end))
    return found


def _cut_line(path, points, distance, start, end):
    """Part of a line that runs beside a path, between two places on the path."""

    def at(place, last):
        (x, y), way = path.at(place, last)
        return x - math.sin(way) * distance, y + math.cos(way) * distance

    between = [point for (key, *_), point in zip(path.places, points, strict=True) if start + 1e-6 < key < end - 1e-6]
    return [at(start, False), *between, at(end, True)]


def finished(symbol, points):
    """What to draw for a line of a symbol, in the symbol's own order, or None if it would be far too much."""
    line, path = symbol.line, Path(points)
    if not path.pieces:
        return []
    found = _double(line, path)
    lists = dict(zip(("main", "second", "corner", "start", "end"), symbol.parts, strict=True))
    strokes, copies = _middle(line, path, lists)
    if found is None or strokes is None:
        return None
    return [*found, *strokes, *copies]


def _double(line, path):
    """The filling and the two edges."""
    found = []
    if not line["double"]:
        return found
    wide = line["double_width"] / 2
    if line["filled"] & 1 and wide > 0:
        boundary = [*path.beside(wide), *reversed(path.beside(-wide))]
        found.append(Face(boundary, line["fill"]))
    for side, name, missing, dashed in ((1, "left", raw.NO_LEFT, 2), (-1, "right", raw.NO_RIGHT, 3)):
        width = line[f"{name}_width"]
        if width <= 0:
            continue
        stretches = [(0, path.length)]
        if line["double"] >= dashed and line["dash_gap"] > 0 and line["dash"] > 0:
            stretches = []
            for start, end in path.runs(0, path.length):
                size = end - start
                count = max(1, round(size / (line["dash"] + line["dash_gap"])))
                if count > MOST:
                    return None
                dash = (size - (count - 1) * line["dash_gap"]) / count
                step = dash + line["dash_gap"]
                stretches += [(start + n * step, start + n * step + dash) for n in range(count)]
        stretches = _without(path, _joined(stretches), missing)
        distance = side * (wide + width / 2)
        points = path.beside(distance)
        for start, end in stretches:
            cut = _cut_line(path, points, distance, start, end)
            found.append(Stroke([list(pair) for pair in itertools.pairwise(cut)], line[name], width))
    return found


def _without(path, stretches, mark):
    """What's left of some stretches without the pieces that have a mark."""
    ends = [*path.starts[1:], path.length]
    there = [(a, b) for a, b, marks in zip(path.starts, ends, path.marks, strict=True) if not marks & mark]
    if len(there) == len(ends):
        return stretches
    there = _joined(there)
    return [(max(a, c), min(b, d)) for a, b in stretches for c, d in there if min(b, d) - max(a, c) > 1e-6]


def _middle(line, path, lists):
    """The line in the middle with its gaps, and the symbols on it."""
    width, main = line["width"], lists["main"]
    start, end = line["from_start"], path.length - line["to_end"]
    strokes, copies = [], []
    if end - start > 1e-6:
        runs = path.runs(start, end)
        stretches = []
        for number, (a, b) in enumerate(runs):
            plan = _pattern(line, b - a, number == 0, number == len(runs) - 1, main or lists["second"])
            if plan is None:
                return None, None
            dashes, gaps, seconds = plan
            stretches += [(a + one, a + two) for one, two in dashes]
            for place, size in gaps if main else ():
                count = max(line["symbols"], 1)
                for which in range(count):
                    at = a + place + (which - (count - 1) / 2) * line["apart"] * size
                    copies.append(Copy(main, *path.at(at, at >= b), size))
            if lists["second"]:
                copies += [Copy(lists["second"], *path.at(a + place), size) for place, size in seconds]
        if width > 0:
            round_ends = line["ends"] != raw.FLAT
            strokes = [Stroke(path.cut(a, b), line["colour"], width, round_ends) for a, b in _joined(stretches)]
    if width > 0 and line["ends"] == raw.POINTED:
        strokes += _points(line, path)
    for _, number in path.corners if lists["corner"] else ():
        before, after = path.way(number - 1, 1), path.way(number, 0)
        half = math.remainder(after - before, math.tau) / 2
        stretch = 1 / max(math.cos(half), 0.1)
        copies.append(Copy(lists["corner"], path.pieces[number][0], before + half, 1, stretch))
    for name, place in ("start", 0), ("end", path.length):
        if lists[name]:
            copies.append(Copy(lists[name], *path.at(place, place > 0)))
    return strokes, copies


def _points(line, path):
    """The ends of a line that get thinner and thinner."""
    found, half = [], line["width"] / 2
    for long, tip in (line["from_start"], 0), (line["to_end"], path.length):
        long = min(long, path.length)
        if long <= 0:
            continue
        left, right = [], []
        for part, wide in ((1, half), (0.5, half * 2 / 3)):
            (x, y), way = path.at(tip + long * part if not tip else tip - long * part)
            across, up = -math.sin(way) * wide, math.cos(way) * wide
            left.append((x + across, y + up))
            right.append((x - across, y - up))
        found.append(Face([*left, path.at(tip)[0], *reversed(right)], line["colour"]))
    return found


def _pattern(line, length, first, last, symbols):
    """The dashes in a stretch, and the middles of its gaps and dashes with how big the symbols are there."""
    main, end, gap = line["main"], line["end"], max(line["gap"], 0)
    whole = [(0, length)], [], []
    if main <= 0 or not (gap or symbols):
        return whole
    shrinks = {1: (1, line["last"] / 100), 2: (line["last"] / 100, 1)}.get(line["shrinks"])
    sizes = None
    if shrinks and line["last"] > 0:
        if line["shrinks"] == 1:
            sizes = (lambda part: 1 + (shrinks[1] - 1) * part) if last else None
        else:
            small = shrinks[0]
            if first and last:

                def sizes(part):
                    return 1 - (1 - small) * abs(2 * part - 1)
            elif first or last:

                def sizes(part):
                    return small + (1 - small) * (part if first else 1 - part)

    middling = (1 + line["last"] / 100) / 2 if sizes else 1
    wanted = round((length / middling - 2 * end + main) / (main + gap))
    count = max(wanted, line["least"] + 1)
    if count > MOST:
        return None
    if count <= 0 or length <= count * gap:
        return whole
    # How long each dash is: first the one at the start, then those between the gaps, then the one at the end.
    at = [sizes(number / (count - 1) if count > 1 else 0) if sizes else 1 for number in range(count)]
    dashes = [end * at[0], *(main * (a + b) / 2 for a, b in itertools.pairwise(at)), end * at[-1]]
    holes = [max(line["end_gap"], 0), *[max(line["second_gap"], 0)] * (count - 1), max(line["end_gap"], 0)]
    if count > wanted or any(hole >= dash for hole, dash in zip(holes, dashes, strict=True) if hole):
        holes = [0] * len(holes)
    ink = sum(dashes) - sum(holes)
    left = length - count * gap - sum(holes)
    if ink <= 0 or left <= 0:
        return whole
    found, gaps, seconds = [], [], []
    place = 0
    for number, (dash, hole) in enumerate(zip(dashes, holes, strict=True)):
        size = (dash - hole) * left / ink
        if hole:
            found += [(place, place + size / 2), (place + size / 2 + hole, place + size + hole)]
        else:
            found.append((place, place + size))
        if 0 < number < count:
            seconds.append((place + (size + hole) / 2, (at[number - 1] + at[number]) / 2))
        place += size + hole
        if number < count:
            gaps.append((place + gap / 2, at[number]))
            place += gap
    return found, gaps, seconds
