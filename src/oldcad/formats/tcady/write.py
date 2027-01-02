"""Draws a general drawing on one of T-CAD-Y's sheets, which is a picture in black and white.

What came from a sheet and hasn't changed stays as it was, to the pixel. Everything else is put at the scale of
one of the program's grids, if it fits in one of them and isn't tiny on it, so that the program can measure it.
"""

import math
from dataclasses import replace

from oldcad.formats.tcady.canvas import Canvas, dotted, grey, is_thin
from oldcad.formats.tcady.convert import BLACK, EDGE, ORIGIN, PALETTE, PROGRAM, TALL, WHITE, convert, point_of
from oldcad.formats.tcady.document import MOST_POINTS, SHEET, Picture, Polygon, blank
from oldcad.model import drawing
from oldcad.model.shapes import Area, Fill, Line, Lines, Text
from oldcad.shared import curves, geometry, lettering, ruling
from oldcad.shared.fonts import mcad
from oldcad.shared.lettering import nearest
from oldcad.shared.simplify import Limits, at_real_size, simplify

VERSIONS = {"sheet": "sheet", "part": "part"}
MARGIN = 8  # pixels from the edge of the sheet, for a drawing that's made to fit
# How many inches a pixel is wide on each grid, with what the menu calls it in feet and in metres.
GRIDS = (
    (1 / 5, "09.0*06.0", "2.75*1.95"),
    (1 / 4, "11.0*08.0", "3.40*2.40"),
    (1 / 3, "15.0*10.0", "4.60*3.30"),
    (1 / 2, "22.0*16.0", "6.90*4.90"),
    (1, "45.0*32.0", "13.9*9.80"),
    (2, "91.0*65.0", "27.6*19.6"),
    (4, "91.0*65.0 and *2", "27.6*19.6 and *2"),
    (6, "91.0*65.0 and *3", "27.6*19.6 and *3"),
    (8, "91.0*65.0 and *4", "27.6*19.6 and *4"),
)
SMALL = 0.25  # of the sheet, for a drawing that has to be made bigger than it is on any grid
PIXEL = 0.5  # millimetres on paper, for the lines and marks that fill an area
CLOSEST = 3  # pixels from one of those to the next
PALEST = 0.2  # how dark something is at least, if it's not white
MOST_DASHES = 20000
FURTHEST = 1e5  # pixels from the sheet
_FONT = lettering.KNOWN[mcad.FONT]

LIMITS = Limits(
    program=PROGRAM,
    unit="",
    shapes=(Line, Lines, Area, Text),
    styles=None,
    weights=tuple(range(1, 11)),
    fills=(Fill(),),
    paper=PALETTE[WHITE],
    layers=65536,  # which only matter for their colours
    layer_name=0,
    hides_layers=False,
    letters="latin-1",
    length_of=lambda text: max(0, (len(text) - 1) * mcad.STEP + mcad.WIDTH) / mcad.WIDTH,
    slants=True,
    mirrored_text=True,
    underlines=True,
    wide_lines=True,
    several=True,
    groups=True,
    holes=True,
    keeps_fill=lambda fill: True,
)


def write(original, version=None):
    """The bytes of a file, and notes on what it couldn't hold. A "part" is only as big as what's in it."""
    source = original.source if isinstance(original.source, (Picture, Polygon)) else None
    before = convert(original.source) if original.program == PROGRAM and original.source else None
    if before and before == original and version in (None, _version(original.source)):
        return original.source.to_bytes(), []
    if isinstance(source, Polygon) and version is None:
        polygon = _polygon(original, source)
        if polygon:
            return polygon.to_bytes(), []
    picture = source if isinstance(source, Picture) else None
    return _Writer(original, before if picture else None, picture, version or _version(source)).run()


def _version(source):
    """Which of the two kinds of picture a file is, or None if it's something else."""
    if source is None or isinstance(source, Picture):
        return "sheet" if source is None or source.is_sheet else "part"
    return None


def _polygon(original, source):
    """The polygon that's left in a drawing that came from one, if it's still only that."""
    if len(original.objects) != 1 or original.objects[0].children or original.objects[0].place:
        return None
    shapes = original.objects[0].shapes
    if len(shapes) != 1 or not isinstance(shapes[0], Line) or not 0 < len(shapes[0].points) < MOST_POINTS:
        return None
    line = shapes[0]
    points = [*line.points, line.points[0]] if line.closed else line.points
    corners = [
        (math.floor(point[0]) + ORIGIN[0], math.floor(SHEET[1] - point[1] / TALL) + ORIGIN[1]) for point in points
    ]
    near = [math.dist(point_of(corner), point) for corner, point in zip(corners, points, strict=True)]
    if max(near) > 0.01 or not all(0 <= value <= 999 for corner in corners for value in corner):
        return None
    if corners == source.corners:
        return replace(source, problem="")
    # Nobody pressed the right button anywhere, so that's taken to be at the end.
    return Polygon(len(corners) + 1, [corners[0], *corners, corners[-1], (0, 0)])


class _Writer:
    def __init__(self, original, before, source, version):
        known = original.unit in drawing.UNITS or original.front and original.views
        self.original, self.source, self.version = original, source, version
        self.metric = original.unit in ("mm", "cm", "m", "km")
        self.real = known and not source
        self.same = {}
        if before and (before.front, before.views, before.layers) == (original.front, original.views, original.layers):
            were = {item.id: item for item in before.objects}
            self.same = {item.id for item in original.objects if were.get(item.id) == item}
        limits = replace(LIMITS, unit="in") if self.real else LIMITS
        self.new = simplify(at_real_size(original), limits, same=self.same)
        self.size, self.left, self.top = 1, 0, 0  # pixels to each of the drawing's units, and where the corner is

    def run(self):
        parts = [part for item in self.new.objects for part in self.parts(item, item.layer)]
        size = self.place([point for shape, _ in parts for point in _points(shape)])
        picture = blank(*size)
        if self.source:
            # What's after the end of each row isn't part of the picture, but it's kept.
            extra = [row[self.source.width :] for row in self.source.rows]
            picture.rows = [row[: self.source.width] + more for row, more in zip(picture.rows, extra, strict=True)]
            picture.end = self.source.end if not self.source.problem else picture.end
        self.canvas = Canvas(picture)
        if not self.source and size == SHEET:
            for x, y in EDGE:
                self.canvas.dot(x, y, BLACK)
        empty = list(map(bytes, self.canvas.rows))
        for shape, layer in parts:
            self.draw(shape, layer)
        picture.rows = list(map(bytes, self.canvas.rows))
        if picture.rows == empty:
            self.new.note("object-info: There's nothing in it that can be seen")
        return picture.to_bytes(), self.new.notes

    # What's in each object, before it's made to fit.

    def parts(self, item, layer):
        layer = layer if item.layer is None else item.layer
        found = []
        for shape in item.shapes:
            on = layer if shape.layer is None else shape.layer
            if isinstance(shape, Text):
                shape = self.text(shape)
            if isinstance(shape, Area) and shape.pen:
                edges = curves.strokes(shape, 0)
                edges = [edge if shape.open else [*edge, edge[0]] for edge in edges if edge]
                found += [(replace(shape, pen=None), on), (Lines(edges, shape.pen), on)]
            elif shape:
                found.append((shape, on))
        return found + [part for child in item.children for part in self.parts(child, layer)]

    def text(self, shape):
        plain = "".join(map(_nearest, shape.text))
        if not plain.strip() or not shape.height:
            return None
        if plain != shape.text:
            self.new.note("text-changed: Some of the letters became the nearest ones that there are lines for")
        width = shape.width or shape.height * _FONT.width / _FONT.height
        return lettering.lines(replace(shape, text=plain, font=mcad.FONT, width=width))

    def place(self, points):
        """Work out where everything goes, and give the size of the picture in pixels."""
        if self.source:
            self.top = self.source.height
            return self.source.width, self.source.height
        if not points:
            return SHEET
        sides = list(zip(*((point[0], point[1]) for point in points), strict=True))
        (left, low), (right, top) = ([way(side) for side in sides] for way in (min, max))
        room = SHEET[0] - 2 * MARGIN, SHEET[1] - 2 * MARGIN
        full = max((right - left) / room[0], (top - low) / TALL / room[1])  # of its units in a pixel
        across = self.grid(full) if self.real else None
        if across is None:
            across = full or 1
            if full:
                self.new.note(
                    "scale-changed: It was made to fit the sheet, so the sizes that T-CAD-Y shows aren't its own"
                )
        self.size = 1 / across
        middle = (left + right) / 2 * self.size, (low + top) / 2 * self.size / TALL
        if self.version == "part":
            size = [
                math.ceil((high - low) * self.size / tall - 1e-6) + 3
                for low, high, tall in ((left, right, 1), (low, top, TALL))
            ]
        else:
            size = SHEET
        # Whole pixels, so that a place on the grid is at the same place in each of them.
        self.left = round(size[0] / 2 - middle[0])
        self.top = round(size[1] / 2 + middle[1])
        return tuple(size)

    def grid(self, full):
        """How many inches a pixel is on the finest of the program's grids that's big enough, if there is one."""
        if not full or full < GRIDS[0][0] * SMALL:
            return None
        found = next((grid for grid in GRIDS if grid[0] >= full * (1 - 1e-9)), None)
        if not found:
            return None
        across, feet, metres = found
        name = f"{metres} (after mm)" if self.metric else feet
        self.new.note(f"file-info: Its sizes are right if GRID is set to {name} before it's loaded")
        return across

    def put(self, point):
        """Where a point goes, in pixels from the top left."""
        x, y = (max(-FURTHEST, min(FURTHEST, value * self.size)) for value in point[:2])
        return x + self.left, self.top - y / TALL

    # How each shape is drawn.

    def draw(self, shape, layer):
        if isinstance(shape, Area):
            self.area(shape, layer)
            return
        pen = shape.pen
        lines = shape.lines if isinstance(shape, Lines) else curves.strokes(shape, 0)
        if pen.dashes and sum(pen.dashes) > 0:
            dashes = [*pen.dashes, *pen.dashes] if len(pen.dashes) % 2 else pen.dashes
            dashes = [max(length * self.size, 1) for length in dashes]
            # Both ends of a dash have a whole pixel, which would make the gaps smaller. One of no length is a dot.
            pairs = zip(dashes[::2], dashes[1::2], strict=True)
            dashes = [
                length / self.size for on, off in pairs for length in (max(on - 1, 0.01), off + min(on - 0.01, 1))
            ]
            lines = geometry.split_dashes([[point[:2] for point in line] for line in lines], dashes, MOST_DASHES)
        rgb = self.new.rgb(pen.colour, layer)
        colour = WHITE if rgb == PALETTE[WHITE] else self.own(rgb) or BLACK
        if colour == BLACK and rgb not in (None, PALETTE[BLACK]):
            self.new.note("colour-changed: A line became black")
        for line in lines:
            if line:
                self.canvas.line([self.put(point) for point in line], colour, max(pen.weight, pen.width * self.size))

    def own(self, rgb):
        """The number of a colour that's already in the file, or None. The program itself only draws in black."""
        if self.source and rgb in PALETTE and any(PALETTE.index(rgb) in row for row in self.source.rows):
            return PALETTE.index(rgb)
        return None

    def area(self, shape, layer):
        edges = [[self.put(point) for point in edge] for edge in curves.boundaries(shape, 0) if len(edge) > 2]
        if not edges:
            return
        fill = shape.fill
        if fill.back:
            self.canvas.area(edges, self.ink(self.new.rgb(fill.back, layer)))
        rgb = self.new.rgb(fill.colour, layer)
        if ruling.is_ruled(fill):
            for line in self.ruled(edges, fill):
                self.canvas.line(line, WHITE if rgb == PALETTE[WHITE] else BLACK)
            return
        if fill.dots:
            ink = dotted(fill.dots)
            self.canvas.area(edges, ink if rgb != PALETTE[WHITE] else lambda x, y: WHITE if ink(x, y) else None)
            return
        cover = 0.5 if fill.shade else fill.cover
        self.canvas.area(edges, self.ink(rgb, cover))
        if is_thin(edges) and rgb != PALETTE[WHITE]:
            for edge in edges:
                self.canvas.line([*edge, edge[0]], BLACK)

    def ink(self, rgb, cover=1):
        """How to fill something with a colour, which is a pattern of dots if it isn't black or white."""
        colour = self.own(rgb)
        if colour is not None and cover >= 1:
            return lambda x, y: colour
        if rgb == PALETTE[WHITE]:
            inside = grey(cover, None)
            return lambda x, y: WHITE if inside(x, y) == BLACK else None
        dark = 1 if rgb is None else max(PALEST, 1 - (0.299 * rgb[0] + 0.587 * rgb[1] + 0.114 * rgb[2]) / 255)
        if dark * cover < 1:
            self.new.note("fill-changed: An area became a pattern of dots that's about as dark")
        return grey(dark * cover, WHITE if cover >= 1 else None)

    def ruled(self, edges, fill):
        """The lines and marks inside an area, which are as far apart as they'd be on paper."""
        spacing = ruling.spacing(fill) / PIXEL
        if spacing < CLOSEST:
            fill = ruling.spaced(fill, CLOSEST * PIXEL)
        # They're worked out with y going up and as it looks on the screen.
        flat = [[(x, -y * TALL) for x, y in edge] for edge in edges]
        lines = []
        for angle, apart in ruling.pairs(fill):
            lines += geometry.hatch_lines(flat, apart / PIXEL, angle, geometry.MOST_CORNERS)
        if ruling.marks(fill):
            lines += geometry.repeated_marks(flat, ruling.marks(fill), 1 / PIXEL, geometry.MOST_CORNERS)
        return [[(x, -y / TALL) for x, y in line] for line in lines]


def _points(shape):
    """Every point of a shape that's in the parts of an object."""
    if isinstance(shape, Area):
        return [point for edge in curves.boundaries(shape, 0) for point in edge]
    lines = shape.lines if isinstance(shape, Lines) else curves.strokes(shape, 0)
    return [point for line in lines for point in line]


def _nearest(letter):
    """The nearest letter that there are lines for. A pound is an L."""
    letter = "L" if letter == "£" else letter
    return nearest(letter, _FONT.letters)
