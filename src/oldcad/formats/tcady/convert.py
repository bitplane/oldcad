"""Turns T-CAD-Y's files into the general model.

Its drawings are pictures, without any lines or texts in them. Pixels that touch and have the same colour become one
object, whose area has exactly their edges. Nobody knows how big a drawing is, as that isn't in the file: the unit is
the width of a pixel. They're 2.236 times as high, which is what the program takes them to be when it draws a circle
and when it says how long something is.
"""

from functools import singledispatch

from oldcad.formats.tcady.document import SHEET, Materials, Picture, Polygon
from oldcad.model import drawing
from oldcad.model.shapes import Area, Cell, Colour, Fill, Line, Pen, Table, Text

PROGRAM = "T-CAD-Y"
TALL = 2.236  # how high a pixel is, in widths of one
WHITE, BLACK = 0, 3
# The Atari's own colours for this screen. The program only draws with the first and the last.
PALETTE = (255, 255, 255), (255, 0, 0), (0, 255, 0), (0, 0, 0)
ORIGIN = 1, 10  # where the top left of the sheet is on the screen, in pixels
LETTER, ROW = 8, 20  # how wide a letter of a list is, and how high a line of it
WIDTHS = [25 * LETTER, 15 * LETTER, 14 * LETTER, 13 * LETTER, 13 * LETTER]


@singledispatch
def convert(document):
    """The drawing in a file."""
    raise TypeError(type(document))


@convert.register
def _(document: Picture):
    width, height = document.width, document.height
    new = _drawing(document)
    new.sheets = [drawing.Sheet("", (width, high(height)), "mm")]
    pixels = {
        (x, y): colour for y, row in enumerate(document.rows) for x, colour in enumerate(row[:width]) if colour != WHITE
    }
    if document.is_sheet:
        # The program's own line along the top and down the right is in all of them.
        edge = {place for place in EDGE if pixels.get(place) == BLACK}
        if edge:
            new.objects.append(_object(1, "edge", BLACK, edge, height))
            for place in edge:
                del pixels[place]
    for colour, piece in pieces(pixels):
        new.objects.append(_object(len(new.objects) + 1, "pixels", colour, piece, height))
    return new


@convert.register
def _(document: Polygon):
    new = _drawing(document)
    points = [point_of(corner) for corner in document.corners]
    if points:
        shape = Line(points if len(points) > 1 else points * 2, Pen(colour=_colour(BLACK)))
        new.objects.append(drawing.Object(1, "polygon", shapes=[shape]))
    return new


@convert.register
def _(document: Materials):
    new = _drawing(document)
    pen, top = Pen(colour=_colour(BLACK)), 0
    titles = "TYPE", "SIZE", "AMOUNT", "COST", "TOTAL"
    for number, (name, rows) in enumerate(document.sections(), 1):
        cells = {(y, x): Cell(value) for y, row in enumerate([titles, *rows]) for x, value in enumerate(row)}
        heading = Text((0, top + ROW / 2), name, "", ROW / 2, LETTER, pen=pen)
        table = Table((0, top), list(WIDTHS), [ROW] * (len(rows) + 1), cells, pen, ROW / 2)
        new.objects.append(drawing.Object(number, "materials", shapes=[heading, table], name=name))
        top -= (len(rows) + 3) * ROW
    return new


EDGE = frozenset([(x, 0) for x in range(SHEET[0])] + [(SHEET[0] - 1, y) for y in range(SHEET[1])])


def _drawing(document):
    return drawing.Drawing(PROGRAM, [], palette=PALETTE, problem=document.problem, source=document)


def _colour(number):
    return Colour(number, PALETTE[number])


def high(rows):
    """How high some rows of pixels are."""
    return round(rows * TALL, 3)


def point_of(corner):
    """The middle of a pixel of the screen, from the bottom left of the sheet."""
    x, y = corner
    return x - ORIGIN[0] + 0.5, high(SHEET[1] - (y - ORIGIN[1]) - 0.5)


def _object(number, kind, colour, pixels, height):
    edges = [[(x, high(height - y)) for x, y in edge] for edge in outlines(pixels)]
    return drawing.Object(number, kind, shapes=[Area(edges, Fill(_colour(colour)))])


def pieces(pixels):
    """The pixels that touch, even if it's only at a corner, and have the same colour. The highest come first."""
    left = dict(pixels)
    for first in pixels:
        if first not in left:
            continue
        colour = left.pop(first)
        found, todo = {first}, [first]
        while todo:
            x, y = todo.pop()
            for beside in (
                (x + 1, y),
                (x - 1, y),
                (x, y + 1),
                (x, y - 1),
                (x + 1, y + 1),
                (x - 1, y + 1),
                (x + 1, y - 1),
                (x - 1, y - 1),
            ):
                if left.get(beside) == colour:
                    del left[beside]
                    found.add(beside)
                    todo.append(beside)
        yield colour, found


def outlines(pixels):
    """The edges round some pixels and round the holes in them, the longest first. None of them crosses or touches itself."""
    sides = {}
    for x, y in pixels:
        if (x, y - 1) not in pixels:
            sides.setdefault((x, y), []).append((1, 0))
        if (x + 1, y) not in pixels:
            sides.setdefault((x + 1, y), []).append((0, 1))
        if (x, y + 1) not in pixels:
            sides.setdefault((x + 1, y + 1), []).append((-1, 0))
        if (x - 1, y) not in pixels:
            sides.setdefault((x, y + 1), []).append((0, -1))
    found = []
    for start in sorted(sides):
        while sides.get(start):
            place, way, edge = start, None, []
            while True:
                ways = sides[place]
                # Where two pixels only touch at a corner, it goes on round the one that it was at.
                after = (-way[1], way[0]) if way and len(ways) > 1 else ways[0]
                ways.remove(after)
                if after != way:
                    edge.append(place)
                place, way = (place[0] + after[0], place[1] + after[1]), after
                if place == start:
                    break
            found.append(edge)
    return sorted(found, key=len, reverse=True)
