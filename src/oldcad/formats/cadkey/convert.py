"""Turns what's in a CADKEY part or pattern into a general drawing."""

import itertools
import math
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.cadkey import conics, figures, letters, tables
from oldcad.formats.cadkey import document as raw
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Area, Bezier, Fill, Line, Lines, Marker, Outline, Pen, Place, Rule
from oldcad.shared import curves, looking, ruling

PROGRAM = "CADKEY"
KINDS = {
    raw.POINT: "point", raw.LINE: "line", raw.ARC: "arc", raw.CONIC: "conic", raw.SPLINE: "spline",
    raw.POLYGON: "polygon", raw.POLYLINE: "polyline", raw.HATCH: "cross-hatching", raw.NOTE: "note",
    raw.LENGTH: "linear dimension", raw.RADIUS: "radius dimension", raw.DIAMETER: "diameter dimension",
    raw.ANGLE: "angular dimension", raw.LABEL: "label", raw.ARROW: "arrow", raw.WITNESS: "witness line",
}  # fmt: skip
OWN_VIEWS = 8  # every part has this many, and the ones after them were made for it
CLOSE = 1e-6  # how close ends are that meet, for the size of what they're in


def convert(document):
    return _Maker(document).run()


def axes(record):
    """The nine numbers that turn places in a view to the ones in space, as three rows."""
    found = record.numbers(72, 9)
    return found[:3], found[3:6], found[6:]


def placed(rows):
    """Where what's in a view goes, or None if that's where it is already."""
    place = Place((0, 0, 0), *zip(*rows, strict=True))
    return None if place == Place() else place


def turned(rows):
    """How a view turns what's in space to face you."""
    place = Place((0, 0, 0), *rows)
    return None if place == Place() else place


class _Maker:
    def __init__(self, document):
        self.document = document
        settings = document.settings
        unit = settings.word(6) if settings else 1
        self.shown = int.from_bytes(settings.body[10:42], "little") if settings else -1
        record = next(iter(document.of(raw.COLOURS)), None)
        self.colours = tables.palette(record) if record else dict(tables.COLOURS)
        self.new = drawing.Drawing(PROGRAM, [], "", tables.BLACK, source=document)
        if not document.is_pattern:
            self.new.unit = tables.UNITS[unit] if unit < len(tables.UNITS) else ""
        self.new.palette = [tables.paint(number, self.colours) for number in sorted(self.colours)]
        self.new.problem = document.problem
        self.views = {}
        for view in document.of(raw.VIEW):
            self.views.setdefault(view.word(12), axes(view))
        self.made = {}  # the objects by their own numbers
        self.groups = {}

    def run(self):
        others = {}
        for record in self.document.of(raw.HATCHED):
            others.setdefault(record.read(64, "I")[0], record)
        for record in self.document.objects:
            if record.kind == raw.HATCHED or len(record.body) < raw.NEEDS.get(record.kind, 0):
                continue
            if record.kind not in KINDS:
                self.new.note("object-lost: There's an object of a kind that isn't known")
                continue
            self.object(record, others.get(record.number))
        self.levels()
        self.looks()
        settings = self.document.settings
        for number, members in sorted(self.groups.items()):
            name = b""
            if settings and number <= raw.GROUP_COUNT:
                start = raw.GROUPS + raw.GROUP * (number - 1)
                name = settings.body[start : start + raw.GROUP].split(b"\0")[0]
            self.new.groups.append(drawing.Group(letters.said(name) or str(number), members))
        return self.new

    def levels(self):
        names = {}
        for record in self.document.of(raw.LEVEL):
            if 0 < record.word(4) <= raw.LEVELS:
                names[record.word(4)] = letters.said(record.body[6:38].split(b"\0")[0]).strip()
        active = self.document.settings.word(4) if self.document.settings else 1
        for number in sorted({item.layer for item in self.new.objects} | set(names) | {active or 1}):
            shown = bool(self.shown >> (number - 1) & 1)
            self.new.layers[number] = drawing.Layer(
                number, tables.ink(1, self.colours), names.get(number, str(number)), shown, shown
            )

    def looks(self):
        """What the window showed, and the views that somebody made."""
        for record in self.document.of(raw.VIEW):
            if record.word(12) > OWN_VIEWS:
                end = 146 + record.word(144)
                name = letters.said(record.body[146:end].split(b"\0")[0])
                looking.add(self.new, name, None, turn=turned(axes(record)))
        windows = self.document.of(raw.WINDOW)
        front = next((window for window in windows if window.word(6)), None) or next(iter(windows), None)
        if front:
            left, bottom, _, right, top, _ = front.numbers(8, 6)
            rows = self.views.get(front.word(4))
            looking.add(self.new, "", (left, bottom, right, top), last=True, turn=rows and turned(rows))

    def object(self, record, hatched):
        made = drawing.Object(len(self.new.objects) + 1, KINDS[record.kind], record.level, source=record)
        try:
            made.shapes, made.drawn = self.shapes(record, hatched)
        except FormatError:
            if not self.new.problem:
                raise
            return
        if not made.shapes:
            return
        made.worked_out = made.drawn is not None and record.kind in (raw.NOTE, raw.POINT)
        flat = record.kind not in raw.IN_SPACE and not (record.kind == raw.SPLINE and record.body[113])
        if flat and record.view in self.views:
            made.place = placed(self.views[record.view])
        self.made.setdefault(record.number, made)
        self.new.objects.append(made)
        if record.group:
            self.groups.setdefault(record.group, []).append(made.id)

    def shapes(self, record, hatched):
        """What something is, and what to draw for it if that's not the same."""
        kind, pen = record.kind, tables.pen(record, self.colours)
        if kind == raw.NOTE:
            words = figures.text(record, self.colours)
            return ([words], letters.drawn(words)) if words.text.strip() else ([], None)
        if kind[0] == 4:
            return figures.shapes(record, self.colours, record.numbers(80, 1)[0] if kind in raw.WORDED else 0)
        if kind == raw.HATCH:
            return self.hatching(record, hatched, pen)
        return self.simple(record, kind, pen), None

    def simple(self, record, kind, pen):
        if kind == raw.POINT:
            return [Marker("point", _flat(record.points(64, 1)))]
        if kind == raw.LINE:
            return [Line(_flat(record.points(64, 2)), pen)]
        if kind == raw.ARC:
            radius, start, sweep = record.numbers(88, 3)
            return [Arc(*_flat(record.points(64, 1)), radius, *_ends(start, sweep), pen)] if radius > 0 else []
        if kind == raw.CONIC:
            return conics.shapes(record, pen)
        if kind == raw.SPLINE:
            return [self.spline(record, pen)]
        if kind == raw.POLYGON:
            points = _flat(record.points(70, (len(record.body) - 70) // 24))
            if not record.body[64]:
                return [Line(points, pen, closed=True)] if len(points) > 1 else []
            return [Area([points], Fill(tables.paint(record.word(68), self.colours)))] if len(points) > 2 else []
        count = record.read(68, "I")[0]
        stored = count + max(0, count - 2) // (raw.BLOCK - 1)
        if 80 + 24 * stored > len(record.body):
            raise FormatError("A polyline is longer than its record")
        # Each block of points starts with the last one of the block before it.
        points = record.points(80, stored)
        points = _flat([point for place, point in enumerate(points) if not place or place % raw.BLOCK])
        closed = bool(record.body[64]) and len(points) > 3 and points[0] == points[-1]
        return [Line(points[:-1] if closed else points, pen, closed=closed)] if points else []

    def spline(self, record, pen):
        """Pieces with the powers of a number from 0 to 1, as the points of Bézier curves."""
        count, deep = record.word(118), record.body[113]
        across = 3 if deep else 2
        depth = record.numbers(120, 1)[0]
        numbers = record.numbers(144, count * 4 * across)
        points = []
        for start in range(0, len(numbers), 4 * across):
            corners = [_corners(*numbers[start + 4 * axis : start + 4 * axis + 4]) for axis in range(across)]
            if not deep and depth:
                corners.append([depth] * 4)
            piece = list(zip(*corners, strict=True))
            points += piece if not points else piece[1:]
        if not points:
            raise FormatError("A spline has no pieces")
        return Bezier(_flat(points) if deep else points, pen)

    def hatching(self, record, hatched, pen):
        count, lines = record.word(68), []
        start = 76 + 32 * record.word(66)
        if start + 34 * count > len(record.body):
            raise FormatError("Hatching has more lines than its record")
        for place in range(start, start + 34 * count, 34):
            x, y, a, b = record.numbers(place, 4)
            lines.append((record.word(place + 32), [(x, y), (a, b)]))
        found = []
        for style in sorted({style for style, _ in lines}):
            look = tables.look(record.colour, style, record.width, self.colours)
            found.append(Lines([ends for other, ends in lines if other == style], look))
        edges, apart = self.edges(record, hatched) if hatched and lines else ([], 0)
        if not edges or not apart > 0:
            return found, None
        if len(found) > 1:
            material = tables.MATERIALS.get(record.word(64), str(record.word(64)))
            return [Area(edges, Fill(pen.colour, pattern=material))], found
        (x, y), (a, b) = max((ends for _, ends in lines), key=lambda ends: math.dist(*ends))
        return [ruling.hatched(edges, Rule(math.atan2(b - y, a - x) % math.pi, apart, found[0].pen))], found

    def edges(self, record, hatched):
        """The lines round what's hatched, and how far apart its own lines are."""
        count = hatched.read(76, "I")[0]
        if 80 + 4 * count > len(hatched.body):
            return [], 0
        parts, whole = [], []
        mine = self.views.get(record.view)
        for number in hatched.read(80, f"{count}I"):
            item = self.made.get(number)
            shape = item.shapes[0] if item else None
            if isinstance(shape, Area) and len(shape.boundaries) == 1:
                shape = Line(shape.boundaries[0], closed=True)
            if not isinstance(shape, (Line, Arc, Bezier, conics.Ellipse)):
                return [], 0
            shape = replace(shape, pen=Pen())
            if item.source.view != record.view or isinstance(shape, Line):
                back = Place((0, 0, 0), *mine) if mine else Place()
                shape = curves.moved(shape, back.inside(Place()) if not item.place else item.place.inside(back), 1e-3)
            shape = _level(shape)
            (whole if _is_closed(shape) else parts).append(shape)
        joined = _join(parts)
        if joined is None:
            return [], 0
        edges = [shape.points if isinstance(shape, Line) else shape for shape in whole]
        return edges + joined, hatched.numbers(68, 1)[0]


def _flat(points):
    """Points without their heights, if none of them has one."""
    return [tuple(point[:2]) for point in points] if not any(point[2] for point in points) else points


def _level(shape):
    if isinstance(shape, (Line, Bezier)):
        return replace(shape, points=[tuple(point[:2]) for point in shape.points])
    return replace(shape, centre=tuple(shape.centre[:2]))


def _ends(start, sweep):
    return (0, math.tau) if abs(abs(sweep) - math.tau) < 1e-9 else (start, start + sweep)


def _corners(a, b, c, d):
    """The corners of a curve from how much of each power of a number it has, the third one first."""
    return d, d + c / 3, d + (2 * c + b) / 3, a + b + c + d


def _tips(shape):
    points = curves.flatten(shape, 1)
    return points[0], points[-1]


def _is_closed(shape):
    if isinstance(shape, Line) and shape.closed:
        return True
    if isinstance(shape, (Arc, conics.Ellipse)):
        return abs(shape.end - shape.start) >= math.tau - 1e-9
    start, end = _tips(shape)
    return math.dist(start, end) <= CLOSE * max(map(abs, (*start, 1)))


def _turned_round(shape):
    if isinstance(shape, (Line, Bezier)):
        return replace(shape, points=shape.points[::-1])
    return replace(shape, start=shape.end, end=shape.start)


def _join(parts):
    """Closed outlines from lines and curves that meet, or None if some of them don't."""
    left, found = list(parts), []
    near = CLOSE * max((abs(value) for part in parts for point in _tips(part) for value in point), default=1)
    while left:
        chain = [left.pop(0)]
        first, end = _tips(chain[0])
        while math.dist(first, end) > near:
            for place, part in enumerate(left):
                start, other = _tips(part)
                if min(math.dist(start, end), math.dist(other, end)) <= near:
                    back = math.dist(start, end) > math.dist(other, end)
                    chain.append(_turned_round(left.pop(place)) if back else left.pop(place))
                    end = start if back else other
                    break
            else:
                return None
        if all(isinstance(part, Line) for part in chain):
            found.append(list(itertools.chain.from_iterable(part.points[:-1] for part in chain)))
        else:
            found.append(Outline(chain, closed=True))
    return found
