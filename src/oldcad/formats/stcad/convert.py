"""Turns the records of an ST CAD drawing into a general drawing."""

import math

from oldcad.formats.stcad import document as raw
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Area, Ellipse, Fill, Line, Marker, Pen, Text
from oldcad.shared.black_and_white import INK, PALETTE, PAPER
from oldcad.shared.fonts.atari import TALL
from oldcad.shared.lettering import edges

PROGRAM = "ST CAD"
BASE = 3  # dots from the place of a text up to the row that its letters stand on
NAMES = {
    raw.LINE: "line",
    raw.ON: "line on",
    raw.FRAME: "frame",
    raw.CIRCLE: "circle",
    raw.OVAL: "oval",
    raw.ARC: "arc",
    raw.POINT: "point",
    raw.TEXT: "text",
}


def convert(document):
    """The drawing, where one unit is a dot of the screen."""
    new = drawing.Drawing(PROGRAM, [], paper=PAPER.rgb, palette=PALETTE, source=document, problem=document.problem)
    for number, record in enumerate(document.objects, 1):
        if record.kind == raw.EMPTY:
            continue
        shapes, drawn = _shapes(record)
        item = drawing.Object(number, NAMES[record.kind], shapes=shapes, drawn=drawn, source=record)
        item.worked_out = drawn is not None
        new.objects.append(item)
        if record.kind == raw.ARC:
            new.note("curve-changed: The angles of an arc aren't in the file, so it's the upper half")
        elif record.kind == raw.TEXT and len(record.text) > raw.MOST_LETTERS:
            new.note(f"text-lost: A text was cut to {raw.MOST_LETTERS} letters, as the program does")
    if document.spare and document.spare.kind != raw.EMPTY:
        new.note("file-lost: The last record was left out, as it's what was taken back or from another drawing")
    return new


def _at(x, y):
    return x, -y


def _shapes(record):
    """What a record is, and what's drawn for that if it isn't the same."""
    pen, place, other = Pen(colour=INK), _at(record.x, record.y), _at(record.x2, record.y2)
    # The program takes these for a point when it opens a file, but it saved the radii.
    across, up = abs(record.x2), abs(record.y2)
    match record.kind:
        case raw.LINE:
            return [Line([place, other], pen)], None
        case raw.ON:
            return [Line([other, place], pen)], None
        case raw.FRAME:
            return [Line([place, (other[0], place[1]), other, (place[0], other[1])], pen, True)], None
        case raw.CIRCLE:
            return [Arc(place, across, 0, math.tau, pen)], None
        case raw.OVAL:
            return [Ellipse(place, (across, up), 0, 0, math.tau, pen)], None
        case raw.ARC:
            return [Ellipse(place, (across, up), 0, 0, math.pi, pen)], None
        case raw.POINT:
            return [Marker("point", [place])], [_dots(place, {(0, 0)})]
    said = record.text[: raw.MOST_LETTERS]
    if not said:
        return [], None
    place = place[0], place[1] + BASE
    text = Text(place, said, TALL.name, TALL.height, TALL.width, length=TALL.width * len(said), pen=pen)
    # A text covers what's behind it, with paper round its letters.
    rows = TALL.tall - TALL.under
    left, right, low, high = place[0] - 0.5, place[0] + text.length - 0.5, -TALL.under - 0.5, rows - 0.5
    corners = [(x, place[1] + y) for x, y in ((left, low), (right, low), (right, high), (left, high))]
    drawn = [Area([corners], Fill(PAPER))]
    dots = {(x + TALL.width * number, y) for number, letter in enumerate(said) for x, y in TALL.dots(letter)}
    return [text], [*drawn, _dots(place, dots)] if dots else drawn


def _dots(place, dots):
    """Some dots, counted from the one at a place, which is in the middle of it."""
    left, bottom = place[0] - 0.5, place[1] - 0.5
    return Area([[(left + x, bottom + y) for x, y in edge] for edge in edges(dots)], Fill(INK))
