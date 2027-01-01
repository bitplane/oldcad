"""Turns what's in a bCAD file into the general model. Everything is flat and in millimetres at full size."""

import itertools
import math
import statistics

from oldcad.formats.bcad import letters
from oldcad.formats.bcad.document import ARC, CIRCLE, CURVE, FILLED, GROUP, POLYLINE, TEXT
from oldcad.model.drawing import Drawing, Layer, Object
from oldcad.model.shapes import Arc, Area, Colour, Fill, Line, Lines, Pen, Place, Spline, Text
from oldcad.shared import curves, geometry

PROGRAM = "bCAD"
PAPER = (0, 0, 0)
LIGHT = 7
RGB = {
    1: (170, 0, 0),
    2: (255, 255, 0),
    3: (0, 170, 0),
    4: (0, 170, 170),
    5: (0, 85, 170),
    6: (170, 0, 170),
    LIGHT: (170, 170, 170),
    8: (85, 85, 85),
    9: (255, 170, 0),
    10: (170, 85, 0),
    11: (85, 85, 0),
    12: (0, 85, 85),
    13: (85, 0, 85),
    14: (255, 170, 170),
    15: (255, 255, 255),
}
DASHED, CENTRE, PHANTOM, THICK = 1, 2, 3, 4
DASH, GAP, DOT = 5, 3, 1  # the usual lengths
HEAVY = 3  # dots across a thick line
NEAR = 0.01  # how far off a curve can be, in its size, before it was stretched
NEAR_LETTERS = 0.06  # the same for a text, in heights of it, as small ones are rounded


def convert(document):
    """The drawing in a file."""
    new = Drawing(PROGRAM, [], "mm", PAPER, problem=document.problem, source=document)
    numbers = itertools.count(1)
    for number, layer in enumerate(document.layers, 1):
        new.layers[number] = Layer(number, colour_of(LIGHT), words(layer.name))
        new.objects += [item(record, number, numbers) for record in layer.records]
    return new


def words(letters_):
    """Letters from a file, where two signs have their own numbers."""
    text = letters_.decode("cp866")
    for sign, code in letters.SIGNS.items():
        text = text.replace(code, sign)
    return text


def colour_of(number):
    return Colour(number, RGB[number])


def item(record, layer, numbers):
    new = Object(next(numbers), record.kind, layer, source=record)
    pen = Pen(HEAVY if record.line == THICK else 1, dashes=dashes(record), colour=colour_of(record.colour))
    if record.kind == GROUP:
        new.children = [item(part, None, numbers) for part in record.parts if part.kind != TEXT or part.text]
        if _is_dimension(record):
            new.word = "dimension"
    elif record.kind == CIRCLE:
        new.shapes = [_circle(record, pen)]
    elif record.kind == ARC:
        _arc(new, record, pen)
    elif record.kind == POLYLINE:
        _polyline(new, record, pen)
    elif record.text:
        _text(new, record, pen)
    return new


def dashes(record):
    """The lengths of the dashes and gaps in a line, from the pieces that it's in."""
    if record.line in (0, THICK):
        return ()
    lengths = [
        sum(itertools.starmap(math.dist, itertools.pairwise(piece)))
        for piece in record.pieces[1:-1] or record.pieces[:-1]
    ]
    gaps = [math.dist(a[-1], b[0]) for a, b in itertools.pairwise(record.pieces) if a and b]
    most = max(lengths, default=0)
    long = statistics.median([length for length in lengths if length > most / 2] or [DASH])
    short = statistics.median([length for length in lengths if length <= most / 2] or [DOT])
    gap = statistics.median(gaps or [GAP])
    long, short, gap = (round(length, 2) for length in (long, short, gap))
    if not long or not gap:
        return ()
    return {DASHED: (long, gap), CENTRE: (long, gap, short, gap), PHANTOM: (long, gap, *(short, gap) * 2)}[record.line]


def _flat(points):
    return [point[:2] for point in points]


def _is_dimension(group):
    """Whether a group looks like a dimension, which has three texts, of which two are half as high."""
    texts = [part for part in group.parts if part.kind == TEXT]
    if len(texts) != 3 or not any(part.shape == FILLED for part in group.parts):
        return False
    return all(math.isclose(part.size[1], texts[0].size[1] / 2, rel_tol=0.01) for part in texts[1:])


def _circle(record, pen):
    """A circle as it's drawn, as making it bigger or wider only changes that."""
    centre, radius = record.points[0][:2], abs(record.radius)
    away = [math.dist(centre, point[:2]) for piece in record.pieces for point in piece]
    if not away or not max(away):
        return Arc(centre, radius, pen=pen)
    if max(away) - min(away) <= NEAR * max(away):
        return Arc(centre, radius if abs(radius - max(away)) <= NEAR * radius else max(away), pen=pen)
    # It starts at one place and goes right round, so a quarter of the way on is the other half of an ellipse.
    points = _flat(record.pieces[0])
    if len(record.pieces) > 1 or len(points) % 4 != 1 or points[0] != points[-1]:
        return Lines([_flat(piece) for piece in record.pieces], pen)
    ways = [tuple(a - b for a, b in zip(points[at], centre, strict=True)) for at in (0, len(points) // 4)]
    return curves.moved(Arc((0, 0), 1, pen=pen), Place((*centre, 0), (*ways[0], 0), (*ways[1], 0)), NEAR)


def _arc(new, record, pen):
    start, middle, end = _flat(record.points)
    centre = geometry.circle_through(start, middle, end)
    if not centre:
        new.shapes = [Line([start, end], pen)]
        return
    radius = math.dist(centre, start)
    a, b, c = (math.atan2(y - centre[1], x - centre[0]) for x, y in (start, middle, end))
    turn = (c - a) % math.tau
    if (b - a) % math.tau > turn:
        turn -= math.tau
    new.shapes = [Arc(centre, radius, a, a + turn, pen)]
    if any(abs(math.dist(centre, point[:2]) - radius) > NEAR * radius for piece in record.pieces for point in piece):
        new.drawn = [_lines(record)]


def _lines(record):
    """The lines that it drew, which are in dashes already."""
    weight = HEAVY if record.line == THICK else 1
    return Lines([_flat(piece) for piece in record.pieces], Pen(weight, colour=colour_of(record.colour)))


def _polyline(new, record, pen):
    points = _flat(record.points[::-1])
    if record.shape == FILLED:
        new.word = "solid"
        new.shapes = [Area([points], Fill(pen.colour))]
    elif record.shape == CURVE:
        new.word = "curve"
        new.shapes = [Spline(points, pen)]
        if record.pieces:
            new.drawn = [_lines(record)]
    elif not record.line and len(record.pieces) > 1:
        # Two of the hatchings are like this.
        new.shapes = [_lines(record)]
    else:
        closed = len(points) > 3 and points[0] == points[-1]
        new.shapes = [Line(points[:-1] if closed else points, pen, closed)]


def _text(new, record, pen):
    """A text, with its letters as they're drawn, as turning it or making it wider only changes those."""
    (x, y, _), (width, height) = record.points[0], record.size
    angle, slant = (math.remainder(value, math.tau) for value in (record.angle, record.slant))
    text, pieces = _forwards(record)
    ours = letters.lines(text)
    down = letters.BASE / letters.UP
    base = math.tan(slant) * height * down, height * down
    shape = Text(
        base,
        text,
        letters.FONT,
        height * (letters.TOP - letters.BASE) / letters.UP,
        width * letters.WIDTH / letters.ACROSS,
        slant=slant,
        pen=pen,
    )
    place = Place.at((x, y), angle=angle)
    new.shapes = [curves.moved(shape, place, NEAR)]
    if not ours or [len(line) for line in ours] != [len(piece) for piece in pieces]:
        new.drawn = [_lines(record)] if pieces else []
        return
    lean = math.tan(slant) * height
    ours = [(along * width + up * lean, up * height) for line in ours for along, up in line]
    real = [point[:2] for piece in pieces for point in piece]
    if all(math.dist(place.point(a)[:2], b) <= NEAR_LETTERS * abs(height) for a, b in zip(ours, real, strict=True)):
        return
    if moved := _place_of(ours, real):
        new.shapes = [curves.moved(shape, moved, NEAR)]
    else:
        new.drawn = [_lines(record)]


def _forwards(record):
    """A text and its lines from the first letter on. Both turn round each time that a drawing is opened and saved."""
    text, pieces = words(record.text), record.pieces
    if len(text) > 1 and len(pieces) > 1:
        # While it's the right way round, they start with the last letter, which is further from its corner.
        first, last = (
            min((math.dist(point, record.points[0]) for point in piece), default=0) for piece in (pieces[0], pieces[-1])
        )
        if first < last:
            return text[::-1], [piece[::-1] for piece in pieces]
    return text, pieces[::-1]


def _place_of(ours, real):
    """Where points were moved to, if they were all moved in the same way."""
    count = len(ours)
    middles = [[sum(point[axis] for point in points) / count for axis in (0, 1)] for points in (ours, real)]
    a = [(x - middles[0][0], y - middles[0][1]) for x, y in ours]
    b = [(x - middles[1][0], y - middles[1][1]) for x, y in real]
    xx, yy, xy = (sum(p[i] * p[j] for p in a) for i, j in ((0, 0), (1, 1), (0, 1)))
    size = xx * yy - xy * xy
    if size <= 1e-9 * max(xx, yy) ** 2:
        return None
    ways = []
    for axis in (0, 1):
        px, py = (sum(p[i] * q[axis] for p, q in zip(a, b, strict=True)) for i in (0, 1))
        ways.append(((px * yy - py * xy) / size, (py * xx - px * xy) / size))
    (ax, bx), (ay, by) = ways
    origin = (
        middles[1][0] - ax * middles[0][0] - bx * middles[0][1],
        middles[1][1] - ay * middles[0][0] - by * middles[0][1],
    )
    place = Place((*origin, 0), (ax, ay, 0), (bx, by, 0))
    most = NEAR_LETTERS * max(math.dist(p, q) for p, q in itertools.product(real[:1], real))
    return place if all(math.dist(place.point(p)[:2], q) <= most for p, q in zip(ours, real, strict=True)) else None
