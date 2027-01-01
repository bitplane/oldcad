"""Turns a general drawing into a CAD GEM file.

All that the program has is lines between points, in one colour. Figures that came from there and haven't changed stay as
they are, and everything else goes in one more figure. A new drawing is made as big as the screen.
"""

from oldcad.errors import FormatError
from oldcad.formats.cadgem.convert import CYAN, EYE, PROGRAM, RED, convert
from oldcad.formats.cadgem.document import Document, Figure, Point
from oldcad.shared import wires

ROOM = 150, 90  # from the middle to the edges of the screen, a little way inside them
DEEPEST = 150
FURTHEST = 9999  # that a point can be from the middle and still be written
MOST = 400  # points, and lines. The program doesn't say how many it has room for, and its own largest sample has fewer
DIGITS = 4  # after the decimal point, which are as many as the program shows
NAME = b"DRAWING"

LIMITS = wires.limits(PROGRAM, paper=RED)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    if before and before == original:
        return source.to_bytes(), []
    if before and before.unit != original.unit:
        before = None
    same = wires.unchanged(original, before)
    found, new = wires.wires(original, LIMITS, same, _needs, MOST, 0 if before else 2 * ROOM[0])
    if not before:
        found, _ = wires.placed(found, new, ROOM, DEEPEST, EYE[2])
    if any(wire.kept is None and wire.rgb != CYAN for wire in found):
        new.note("colour-changed: Everything has the same colour, as CAD GEM has no others")
    document = Document()
    for wire in found:
        if isinstance(wire.kept, Figure):
            _keep(document, source, wire.kept)
    loose = [line for wire in found if not isinstance(wire.kept, Figure) for line in _lines(wire, source)]
    if loose:
        kept = {wire.kept.name for wire in found if isinstance(wire.kept, Figure)}
        names = [figure.name for figure in source.figures if figure.name not in kept] if before else []
        _add(document, loose, names[0] if names else NAME, new)
    if not document.lines:
        raise FormatError("There's nothing in the drawing that CAD GEM can have, and it doesn't save an empty one")
    return document.to_bytes(), new.notes


def _needs(found):
    """How many points or lines there are, whichever is more."""
    lines = points = 0
    for wire in found:
        if isinstance(wire.kept, Figure):
            first, last = wire.kept.points
            start, end = wire.kept.lines
            points, lines = points + last - first + 1, lines + end - start + 1
        elif wire.kept is None:
            points, lines = points + len(wire.points), lines + len(wire.points) - 1 + wire.closed
        else:
            points, lines = points + 2, lines + 1
    return max(points, lines)


def _keep(document, source, figure):
    """A figure with the texts of its own points."""
    first, last = figure.points
    start, end = figure.lines
    lines = [line for line in source.lines[start : end + 1] if max(line) < len(source.points)]
    wanted = [number for number in range(first, last + 1) if number < len(source.points)]
    wanted = list(dict.fromkeys([*wanted, *(number for line in lines for number in line)]))
    places = {number: len(document.points) + place for place, number in enumerate(wanted)}
    points = len(document.points), len(document.points) + len(wanted) - 1
    document.figures.append(Figure(figure.name, points, (len(document.lines), len(document.lines) + len(lines) - 1)))
    document.points += [source.points[number] for number in wanted]
    document.lines += [tuple(places[number] for number in line) for line in lines]


def _lines(wire, source):
    """The two ends of each line in a wire, as the file has them."""
    if wire.kept is not None:
        return [tuple(tuple(source.points[end].values) for end in wire.kept)]
    points = [tuple(round(value, DIGITS) + 0.0 for value in (x, -y, -z)) for x, y, z in wire.points]
    if len(points) == 1:
        return [(points[0], points[0])]
    after = [*points[1:], points[0]] if wire.closed else points[1:]
    return list(zip(points, after, strict=False))


def _add(document, lines, name, new):
    """One more figure, whose lines share their points."""
    near = [line for line in lines if all(abs(value) <= FURTHEST for point in line for value in point)]
    if len(near) < len(lines):
        new.note("object-lost: Something was too far away for the program, and was left out")
    known, start, made = {}, len(document.points), {}
    for line in near:
        ends = tuple(known.setdefault(point, start + len(known)) for point in line)
        made.setdefault(frozenset(ends), ends)
    if made:
        first = len(document.lines)
        document.figures.append(Figure(name, (start, start + len(known) - 1), (first, first + len(made) - 1)))
        document.points += map(Point.made, known)
        document.lines += made.values()
