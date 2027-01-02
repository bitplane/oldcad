"""Turns what's in a file from JIL2D into a general drawing.

Everything is black, and has its real size in inches unless the file says millimetres.
"""

import itertools
import math
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.jil2d import document as raw
from oldcad.formats.jil2d import figures, letters
from oldcad.formats.jil2d.own import Kind
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Colour, Dimension, Line, Lines, Marker, Outline, Pen, Place, Reference
from oldcad.shared import atari
from oldcad.shared.beside import stays

PROGRAM = "JIL2D"
INK = Colour(1, atari.BLACK)
HATCHING, CONSTRUCTION, SYMBOL, TEXT = "hatching", "construction line", "symbol", "text"
NAMES = {raw.DIMENSIONS: "dimensions", raw.TEXTS: "text", raw.HATCHES: HATCHING}
# What each line style looks like, in dots of the screen.
STYLES = {2: (12, 4), 4: (2, 6), 6: (8, 3, 2, 3)}
WIDE, WIDTH = (3, 5), 3
LIBRARIES = "standard.lib", "*.lib"  # the one that the program starts with, and one that goes with the drawing
ARROW = "arrow"  # the figure that all dimensions need
MILLIMETRES = "mm2in", "mm2dual"  # ways to write a number that only make sense for those
LARGEST = 1e30
SPACE = 1  # between the figures of a library, in inches
KINDS = {
    figures.SLOPING: "aligned", figures.LEVEL: "horizontal", figures.UPRIGHT: "vertical",
    figures.RADIUS: "radius", figures.RADIUS_INSIDE: "radius", figures.DIAMETER: "diameter",
    figures.DIAMETER_INSIDE: "diameter", figures.ANGLE: "angle",
}  # fmt: skip


def convert(document, beside=lambda name: None):
    return _Converter(document, beside).run()


def near(value):
    """A number from a file. The program worked most of them out with half of the figures that there's room for."""
    if value == figures.single(value):
        for places in range(6, 9):
            found = float(f"{value:.{places}g}")
            if figures.single(found) == value:
                return found
    return value


def unit_of(document):
    """The unit that the numbers of a drawing are in, which most files don't say."""
    if unit := document.values.get(raw.UNIT):
        return "mm" if unit.strip().lower().startswith("mm") else "in"
    ways = [record.words.decode("latin-1") for record in document.records if record.is_dimension]
    return "mm" if any(f":{name}:" in way for way in ways for name in MILLIMETRES) else "in"


def scale_of(document):
    """How long an inch on paper is in the drawing, or None if the file doesn't say."""
    try:
        scale = float(document.values.get(raw.SCALE, ""))
    except ValueError:
        return None
    return 1 / scale if math.isfinite(scale) and 1e-9 < scale < 1e9 else None


class _Converter:
    def __init__(self, document, beside):
        self.document, self.beside, self.numbers = document, beside, itertools.count(1)
        unit = unit_of(document)
        self.inch = scale_of(document)
        self.paper = self.inch and self.inch * drawing.UNITS[unit] / drawing.UNITS["in"]
        self.new = drawing.Drawing(PROGRAM, [], unit, atari.WHITE, palette=atari.PENS, source=document)
        self.new.problem = document.problem
        self.symbols = {}

    def run(self):
        new, document = self.new, self.document
        if document.figures is not None:
            self.library(document.figures)
            return new
        for record in document.records:
            self.add(record, new.objects)
        self.find_figures()
        for copy in document.copies:
            self.copy(copy)
        return new

    def layer(self, number):
        if number not in self.new.layers:
            self.new.layers[number] = drawing.Layer(number, INK, NAMES.get(number, ""), scale=self.paper)
        return number

    def add(self, record, objects):
        """The object for a line, a text or a dimension."""
        item = drawing.Object(next(self.numbers), layer=self.layer(record.layer), source=record)
        if not all(math.isfinite(value) and abs(value) < LARGEST for point in record.points for value in point[:2]):
            self.new.note("object-lost: Something is in a place that isn't a number")
            return
        if record.is_text:
            item.word, item.shapes = TEXT, self.text(record)
            said = letters.shown(record.words)
            if item.shapes and said != item.shapes[0].text:
                item.drawn = [replace(item.shapes[0], text=said)]
        elif record.is_dimension:
            item.word = "dimension"
            self.dimension(record, item)
        else:
            self.lines(record, item)
        if item.shapes:
            objects.append(item)

    # Lines.

    @staticmethod
    def pen(record):
        style = record.look >> raw.STYLE
        return Pen(weight=WIDTH if style in WIDE else 1, dots=STYLES.get(style, ()), colour=INK)

    def lines(self, record, item):
        pen = self.pen(record)
        paths = [*paths_of(record.points)]
        if record.layer == raw.HATCHES:
            item.word = HATCHING
        elif record.look & raw.CONSTRUCTION:
            item.word = CONSTRUCTION
        if not paths:
            # Nobody sees a point on its own, but it's something to draw from.
            item.word, item.drawn = "point", []
            item.shapes = [Marker("point", [_place(point) for point in record.points])] if record.points else []
            return
        straight = [_points(parts) for parts, _ in paths if all(isinstance(part, list) for part in parts)]
        if len(straight) == len(paths) > 1:
            closed = [points + points[:1] * shut for points, (_, shut) in zip(straight, paths, strict=True)]
            item.shapes = [Lines(closed, pen)]
            return
        for parts, closed in paths:
            if all(isinstance(part, list) for part in parts):
                item.shapes.append(Line(_points(parts), pen, closed))
            elif len(parts) == 1:
                item.shapes.append(Arc(*parts[0], pen))
            else:
                shapes = [Line(part, pen) if isinstance(part, list) else Arc(*part, pen) for part in parts]
                item.shapes.append(Outline(shapes, pen, closed))
        item.word = item.word or ("line" if straight else "")

    # Texts.

    def text(self, record):
        said, high = letters.decode(record.words), near(abs(record.height)) * (self.inch or 1)
        numbers = high, record.angle, *record.middle
        if (
            not said.strip()
            or not high
            or not all(math.isfinite(number) and abs(number) < LARGEST for number in numbers)
        ):
            return []
        rows, (x, y) = said.split("\n"), _place(record.points[0])
        wide, tall = figures.size_of(said, high)
        across, up = (-(near(part) + 1) / 2 for part in record.middle)
        up = up * tall + tall - high
        align, angle = "left", near(record.angle)
        along = across * wide
        if len(rows) == 1 and across in (-0.5, -1):
            # The letters don't go to the end of the last square.
            gap = high * (1 - letters.WIDTH / letters.HEIGHT)
            align, along = ("centre", -gap / 2) if across == -0.5 else ("right", -gap)
        if along or up:
            cos, sin = math.cos(angle), math.sin(angle)
            x, y = x + along * cos - up * sin, y + along * sin + up * cos
        return [figures.text(said, (x, y), high, max(map(len, rows)), Pen(colour=INK), angle, align=align)]

    def dimension(self, record, item):
        needed = 4 if record.kind == figures.ANGLE else 3
        if record.kind not in KINDS or len(record.points) < needed:
            self.new.note("object-lost: There's a dimension of a kind that oldcad doesn't know")
            return
        words, kind = letters.decode(record.words), record.kind
        said = figures.written(words, figures.measured(kind, record.points))
        points = [_place(point) for point in record.points[:needed]]
        # Its lines have the style of any other.
        pen = self.pen(record)
        item.drawn = figures.draw(kind, points, said, self.inch or 1, pen)
        item.worked_out = True
        roles, radius = ("first", "second", "line"), 0
        if kind == figures.ANGLE:
            roles = "first", "corner", "second", _side_of(points)
        elif kind not in figures.STRAIGHT:
            roles, radius = ("centre", "edge", "towards"), math.dist(*points[:2])
        item.shapes = [Dimension(KINDS[kind], points, radius, "", Pen(colour=INK), Kind(kind, words), roles=roles)]

    # Figures.

    def find_figures(self):
        """Look for the figures that a drawing has copies of."""
        wanted, found = {copy.name for copy in self.document.copies}, {}
        for name in LIBRARIES:
            library = wanted and self.read(name)
            for figure in library.figures or () if library else ():
                if figure.name in wanted:
                    found.setdefault(figure.name, figure)
        for name in sorted(wanted):
            called = name.decode("latin-1")
            alone = name not in found and stays(called) and self.read(called + ".fig")
            if alone and alone.figures is None:
                found[name] = raw.Figure(name, tuple(alone.records))
            if name in found:
                self.figure(found[name])
            elif called == ARROW:
                self.arrow(name)

    def read(self, name):
        data = self.beside(name)
        try:
            return raw.Document.parse(data, tolerant=True) if data else None
        except FormatError:
            return None

    def figure(self, figure):
        made = drawing.Object(next(self.numbers), SYMBOL, name=letters.decode(figure.name), source=figure)
        for record in figure.records:
            self.add(record, made.children)
        self.symbols[figure.name] = made
        self.new.symbols.append(made)
        return made

    def arrow(self, name):
        """The one figure that the program can't do without."""
        made = drawing.Object(next(self.numbers), SYMBOL, self.layer(0), name=ARROW)
        made.shapes = figures.arrow((0, 0), 0, 1, Pen(colour=INK))
        self.symbols[name] = made
        self.new.symbols.append(made)

    def copy(self, copy):
        numbers = *copy.place, copy.angle, copy.scale
        if not all(math.isfinite(number) and abs(number) < LARGEST for number in numbers):
            self.new.note("object-lost: Something is in a place that isn't a number")
            return
        x, y, angle, scale = map(near, numbers)
        symbol, name = self.symbols.get(copy.name), letters.decode(copy.name)
        if not symbol:
            self.new.note("symbol-lost: A figure is in a library that isn't beside the drawing")
        place = Place.at((x, y), (scale, scale), angle)
        shape = Reference(name, place, symbol and symbol.id)
        self.new.objects.append(drawing.Object(next(self.numbers), SYMBOL, self.layer(0), shapes=[shape], source=copy))

    def library(self, found):
        """All the figures of a library, in a row."""
        x = 0
        for figure in found:
            made = self.figure(figure)
            edges = [(px, py) for record in figure.records for px, py, _ in record.points]
            edges = [point for point in edges if all(math.isfinite(value) and abs(value) < LARGEST for value in point)]
            left = near(min((px for px, _ in edges), default=0))
            place = Place.at((near(x - left), 0))
            self.new.objects.append(
                drawing.Object(next(self.numbers), SYMBOL, self.layer(0), shapes=[Reference(made.name, place, made.id)])
            )
            x += max((px for px, _ in edges), default=0) - left + SPACE


def _place(point):
    return near(point[0]), near(point[1])


def _side_of(points):
    """What the place of the number of an angle is. The program never shows more than half a turn."""
    first, corner, second, label = points
    ways = [math.atan2(y - corner[1], x - corner[0]) for x, y in (first, second, label)]
    turn = math.remainder(ways[1] - ways[0], math.tau)
    aside = math.remainder(ways[2] - ways[0], math.tau)
    return "line" if 0 < aside / (turn or 1) < 1 else ""


def _points(parts):
    """All the points of straight lines that follow each other."""
    return [*parts[0], *(point for part in parts[1:] for point in part[1:])]


def paths_of(points):
    """The lines that a list of points draws, each as its parts and whether it's closed.

    A part is a list of points, or the centre, radius, start and end of an arc.
    """
    parts, closed, whole = [], False, True
    for place, (x, y, flags) in enumerate(points):
        if not place:
            continue
        before, here = points[place - 1], (near(x), near(y))
        if flags & raw.CENTRE:
            if (
                place + 1 < len(points)
                and not before[2] & raw.CENTRE
                and (arc := _arc(here, flags, before, points[place + 1]))
            ):
                parts.append(arc)
            continue
        if before[2] & raw.CENTRE:
            continue  # as the arc comes here, or there isn't one
        if flags & raw.DRAWN:
            if parts and isinstance(parts[-1], list):
                parts[-1].append(here)
            else:
                parts.append([_place(before), here])
            continue
        if parts:
            yield parts, False
        whole, parts = whole and not parts, []
    if len(points) > 2 and points[0][2] & raw.DRAWN and not points[-1][2] & raw.CENTRE:
        closed = whole and bool(points[1][2] & (raw.DRAWN | raw.CENTRE))
        first, last = _place(points[0]), _place(points[-1])
        if not closed and parts and isinstance(parts[-1], list):
            parts[-1].append(first)
        elif not closed:
            parts.append([last, first])
    if parts:
        yield parts, closed


def _arc(centre, flags, start, end):
    """The centre, radius, start and end of an arc, or None if there isn't one. Backwards is clockwise."""
    start, end = _place(start), _place(end)
    radius = math.dist(centre, start)
    if not radius:
        return None
    first, last = (math.atan2(y - centre[1], x - centre[0]) for x, y in (start, end))
    if flags & raw.CLOCKWISE:
        turn = (first - last) % math.tau
        return centre, radius, first, first - (turn if turn > 1e-9 else math.tau)
    turn = (last - first) % math.tau
    return centre, radius, first, first + (turn if turn > 1e-9 else math.tau)
