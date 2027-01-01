"""Turns what's in a QuikGrid file into the general model."""

from oldcad import drawing
from oldcad.quikgrid import contours
from oldcad.quikgrid.document import POINTS
from oldcad.shapes import Colour, Lines, Marker, Pen, Place
from oldcad.solids import Mesh

PROGRAM = "QuikGrid"
BLUE = Colour(rgb=(0, 0, 255))  # of its grid
BLACK = Colour(rgb=(0, 0, 0))
THICK = 2  # dots across a bold contour
ABOVE = 1  # the view that it opens with
SURFACE, CONTOUR, POINT = "surface", "contour", "point"


def convert(document):
    """The drawing in a file: a surface with its contours, or a lot of points."""
    new = drawing.Drawing(PROGRAM, [], problem=document.problem, source=document)
    if document.degrees:
        new.note("Its places are longitudes and latitudes, in degrees")
    if document.kind == POINTS:
        for number, (place, comment) in enumerate(document.points, 1):
            new.objects.append(drawing.Object(number, POINT, shapes=[Marker("point", [place])], name=comment))
        return new
    surface = mesh(document)
    new.views[ABOVE] = drawing.View("From above", turn=Place())
    new.objects.append(drawing.Object(1, SURFACE, view=ABOVE, shapes=[surface]))
    found = cells(document)
    if not found:
        new.note("None of its grid is drawn, as no four heights next to each other are all there")
        return new
    heights = [height for column in document.columns for height in column if height is not None]
    for level, bold in contours.levels(min(heights), max(heights)):
        lines = contours.trace(document, found, level)
        if lines:
            shape = Lines(lines, Pen(THICK if bold else 1, colour=BLACK))
            # The file doesn't have them. The program makes them whenever it opens one.
            item = drawing.Object(
                len(new.objects) + 1, CONTOUR, view=ABOVE, drawn=[shape], worked_out=True, name=f"{level:g}"
            )
            new.objects.append(item)
    return new


def cells(document):
    """The column and row of every cell with a height at each of its corners, as the program leaves out the others."""
    found = []
    for column, (left, right) in enumerate(zip(document.columns, document.columns[1:], strict=False)):
        for row in range(len(left) - 1):
            if None not in (left[row], left[row + 1], right[row], right[row + 1]):
                found.append((column, row))
    return found


def mesh(document):
    """A face for each cell. A height that isn't next to enough others is there without one."""
    points, numbers = [], {}
    for column, heights in enumerate(document.columns):
        for row, height in enumerate(heights):
            if height is not None:
                numbers[column, row] = len(points)
                points.append((document.across[column], document.up[row], height))
    faces = [
        [numbers[column, row], numbers[column + 1, row], numbers[column + 1, row + 1], numbers[column, row + 1]]
        for column, row in cells(document)
    ]
    return Mesh(points, faces, Pen(colour=BLUE))
