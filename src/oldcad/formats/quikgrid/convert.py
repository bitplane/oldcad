"""Turns what's in a QuikGrid file into the general model."""

from oldcad.formats.quikgrid import contours
from oldcad.formats.quikgrid.document import POINTS
from oldcad.model import drawing
from oldcad.model.shapes import Colour, Lines, Marker, Pen, Place, Text
from oldcad.model.solids import Mesh
from oldcad.shared import arial

PROGRAM = "QuikGrid"
BLUE = Colour(rgb=(0, 0, 255))  # of its grid
BLACK = Colour(rgb=(0, 0, 0))
THICK = 2  # dots across a bold contour
# The numbers on contours are always the same size on the screen. This is what they are in its window when it's opened,
# in parts of how far the grid is across, or up if that's more.
EM = 11 / 591
CAPITAL = 0.716  # of that
ROOM = 1.15  # from the top to the bottom of the white behind one, in ems
ABOVE = 1  # the view that it opens with
SURFACE, CONTOUR, POINT = "surface", "contour", "point"


def convert(document):
    """The drawing in a file: a surface with its contours, or a lot of points."""
    new = drawing.Drawing(PROGRAM, [], problem=document.problem, source=document)
    if document.degrees:
        new.note("unit-info: Its places are longitudes and latitudes, in degrees")
    if document.kind == POINTS:
        for number, (place, comment) in enumerate(document.points, 1):
            new.objects.append(drawing.Object(number, POINT, shapes=[Marker("point", [place])], name=comment))
        return new
    new.views[ABOVE] = drawing.View("From above", turn=Place())
    found = cells(document)
    if found:
        new.objects.append(drawing.Object(1, SURFACE, view=ABOVE, shapes=[mesh(document, found)]))
    used = {(column + a, row + b) for column, row in found for a in (0, 1) for b in (0, 1)}
    loose = [point for node, point in nodes(document).items() if node not in used]
    if loose:
        new.note("solid-lost: Some heights aren't drawn, as four next to each other have to be there", count=len(loose))
        item = drawing.Object(len(new.objects) + 1, POINT, view=ABOVE, shapes=[Marker("point", loose)])
        new.objects.append(item)
    if not found:
        return new
    heights = [height for column in document.columns for height in column if height is not None]
    size = max(document.across[-1] - document.across[0], document.up[-1] - document.up[0])
    written = []
    for level, bold in contours.levels(min(heights), max(heights)):
        lines = contours.trace(document, found, level)
        if lines:
            words, label = f"{level:.5g}", []
            if bold:
                places = contours.numbers(lines, size, written)
                written += places
                half = arial.width(words) * EM * size / 2, ROOM * EM * size / 2
                lines = [piece for line in lines for piece in contours.without(line, [(at[:2], half) for at in places])]
                label = [written_at(words, place, size) for place in places]
            shape = Lines(lines, Pen(THICK if bold else 1, colour=BLACK))
            # The file doesn't have them. The program makes them whenever it opens one.
            item = drawing.Object(
                len(new.objects) + 1, CONTOUR, view=ABOVE, drawn=[shape, *label], worked_out=True, name=f"{level:g}"
            )
            new.objects.append(item)
    return new


def written_at(words, place, size):
    """The height of a contour, in the middle of a place on it."""
    height = EM * CAPITAL * size
    at = place[0], place[1] - height / 2, place[2]
    length = arial.width(words) * EM * size
    return Text(at, words, "Arial", height, align="centre", length=length, pen=Pen(colour=BLACK))


def cells(document):
    """The column and row of every cell with a height at each of its corners, as the program leaves out the others."""
    found = []
    for column, (left, right) in enumerate(zip(document.columns, document.columns[1:], strict=False)):
        for row in range(len(left) - 1):
            if None not in (left[row], left[row + 1], right[row], right[row + 1]):
                found.append((column, row))
    return found


def nodes(document):
    """Where each height is, by its column and row, for the ones that are there."""
    return {
        (column, row): (document.across[column], document.up[row], height)
        for column, heights in enumerate(document.columns)
        for row, height in enumerate(heights)
        if height is not None
    }


def mesh(document, found):
    """A face for each cell."""
    around = [[(a, b), (a + 1, b), (a + 1, b + 1), (a, b + 1)] for a, b in found]
    used = {node for face in around for node in face}
    points, numbers = [], {}
    for node, point in nodes(document).items():
        if node in used:
            numbers[node] = len(points)
            points.append(point)
    return Mesh(points, [[numbers[node] for node in face] for face in around], Pen(colour=BLUE))
