"""The shapes in a drawing, and how they look.

These are plain descriptions, with curves kept as curves. A point is (x, y), or (x, y, z)
when the file gives it a height, with y going up and z towards you. Places and sizes are
real ones, in the drawing's unit, however small they are on paper. The few that belong to
the paper say so, and are in millimetres. Angles are in radians, anticlockwise from the
x axis.
"""

import math
from dataclasses import dataclass, field, replace

USUAL_WIDTH = 0.8  # of a letter, for each of its height


@dataclass(frozen=True)
class Colour:
    """The program's own number for a colour, or its red, green and blue, or both."""

    number: int | None = None
    rgb: tuple | None = None
    by: str = ""  # "layer" or "symbol" if it depends on where the shape is


BY_LAYER = Colour(by="layer")
BY_SYMBOL = Colour(by="symbol")  # the colour of the reference that puts it in the drawing


@dataclass
class Pen:
    """How a line looks. It has either a weight or a width."""

    weight: float = 1  # in dots, which are the same size whatever the scale is. Less than 1 is fainter
    dots: tuple = ()  # lengths of dashes and gaps, in dots
    width: float = 0
    dashes: tuple = ()  # lengths of dashes and gaps
    on_paper: bool = False  # the width and dashes are in millimetres on the paper
    filled: bool = True  # or just the outline of a wide line
    round: bool = False  # and has round ends, not square ones, if it has a width
    inside: bool = False  # all of its weight is inside a closed line, and not half of it
    colour: Colour = BY_LAYER
    name: str = ""  # of a style that isn't in the file
    repeat: "Repeat | None" = None  # a symbol that's drawn along the line
    by_layer: bool = False  # the file says to take all but its colour from its layer, and these are copies of that


@dataclass(frozen=True)
class Repeat:
    """A symbol that's put along a line over and over, turned the way that the line goes."""

    target: int  # the number of the symbol
    step: float  # how far it is from one to the next
    start: float = 0  # and from the start of the line to the first
    scale: float = 1
    alone: bool = False  # the line itself isn't drawn


@dataclass(frozen=True)
class Rule:
    """Lines all over an area that are as far apart as each other."""

    angle: float
    spacing: float
    pen: Pen | None = None  # or nothing for a thin line in the colour of the fill
    dashes: tuple = ()  # lengths of dashes and gaps
    shift: float = 0  # how far the dashes of each line are along from those of the one before
    origin: tuple | None = None  # where a dash of one of them starts, or None for the lowest corner of the area
    on_paper: bool = False  # all of its lengths are in millimetres on paper, from the bottom left corner


@dataclass(frozen=True)
class Mark:
    """A short line that's repeated over an area, in millimetres on paper from its bottom left corner."""

    start: tuple
    end: tuple
    step: tuple  # how far it is to the next one
    row: tuple  # and to the next row of them


@dataclass(frozen=True)
class Texture:
    """A picture that covers something, over and over.

    On an area it starts at the top left of that, and each dot of it is a dot of the screen. On a solid it's wherever
    the mesh says.
    """

    data: bytes = field(default=b"", repr=False)  # a whole file, such as a PNG or a BMP, or empty if it isn't there
    name: str = ""  # of the file that it's from, just as the drawing has it, which can be a whole path


@dataclass
class Fill:
    colour: Colour = BY_LAYER
    pattern: str = ""  # the name of one that isn't in the file
    shade: str = ""  # "half-tone" or "shadow", which let some of what's behind show through
    cover: float = 1  # how much of the area gets the colour, or how much of what's behind a solid it hides
    back: Colour | None = None  # what goes on the rest of it, if it isn't see-through
    lines: tuple = ()  # pairs of an angle and a spacing on paper, to rule it with and not fill it
    marks: tuple = ()  # to draw on it, and not fill it
    dots: tuple = ()  # 8 rows of 8 bits from the top left, or 16 rows of two bytes, in dots of the screen
    shine: float | None = None  # how much paler the face of a solid is where it looks at you, up to 1. Its inside
    # is darker. With 0 it's the same colour all over, and without any it's darker where it's turned from the light
    texture: Texture | None = None  # a picture to fill it with. The colour tints that, and white leaves it as it is
    rules: tuple = ()  # each a `Rule`, to draw on it and not fill it
    material: str = ""  # the name of one in `Drawing.materials`, which this is a copy of

    @property
    def spacing(self):
        """How far apart its lines or marks are, or 0 if it has none."""
        return self.lines[0][1] if self.lines else math.hypot(*self.marks[0].step) if self.marks else 0

    def spaced(self, spacing):
        """The same with its lines and marks closer together or further apart."""
        size = spacing / self.spacing if self.spacing else 1
        lines = tuple((angle, round(apart * size, 9)) for angle, apart in self.lines)
        ends = [(mark.start, mark.end, mark.step, mark.row) for mark in self.marks]
        marks = (Mark(*(tuple(round(value * size, 9) for value in pair) for pair in mark)) for mark in ends)
        return replace(self, lines=lines, marks=tuple(marks))


@dataclass(frozen=True)
class Place:
    """Where something goes, which way it faces and what size it is.

    A point goes to `origin`, plus its x, y and z along each of the three axes. If there's an `eye`,
    which is where somebody looks from, it then goes towards that or away from it, to where it's seen
    on the plane at 0. Things further off get smaller, and their heights still say what's in front.
    """

    origin: tuple = (0, 0, 0)
    x: tuple = (1, 0, 0)
    y: tuple = (0, 1, 0)
    z: tuple = (0, 0, 1)
    eye: tuple | None = None

    @classmethod
    def at(cls, position, scale=(1, 1), angle=0, mirrored=False):
        """A place on the flat. Something mirrored is put upside down, before it's turned."""
        cos, sin = math.cos(angle), math.sin(angle)
        across, up = scale
        up = -up if mirrored else up
        origin = (*position, 0) if len(position) == 2 else tuple(position)
        return cls(origin, (cos * across, sin * across, 0), (-sin * up, cos * up, 0))

    @property
    def level(self):
        """Whether what's flat stays level, though it may be higher up."""
        return not (self.x[2] or self.y[2])

    @property
    def flat(self):
        """Whether what's flat stays where it is on the paper."""
        return self.level and not self.origin[2]

    @property
    def angle(self):
        return math.atan2(self.x[1], self.x[0])

    @property
    def scale(self):
        """How much wider and taller things on the flat get."""
        return math.hypot(*self.x), math.hypot(*self.y)

    @property
    def mirrored(self):
        return self.x[0] * self.y[1] - self.x[1] * self.y[0] < 0

    @property
    def square(self):
        """Whether what was upright on the flat still is, so it's only been moved, turned, stretched or mirrored."""
        slope = sum(a * b for a, b in zip(self.x, self.y, strict=True))
        return abs(slope) <= 1e-9 * math.prod(self.scale)

    @property
    def even(self):
        """Whether circles stay round."""
        across, up = self.scale
        return self.square and math.isclose(across, up, rel_tol=1e-9)

    def point(self, point):
        """Where a point goes. It only gets a height if it had one, or if the place isn't flat."""
        moved = self._put(point)
        if self.eye:
            size = self._nearness(moved[2])
            moved = tuple(eye + (value - eye) * size for value, eye in zip(moved, (*self.eye[:2], 0), strict=True))
        return moved[:2] if len(point) == 2 and self.flat else moved

    def _put(self, point):
        x, y, z = point if len(point) == 3 else (*point, 0)
        return tuple(
            origin + x * a + y * b + z * c for origin, a, b, c in zip(self.origin, self.x, self.y, self.z, strict=True)
        )

    def _nearness(self, height):
        """How many times bigger something looks than it would at 0. What's behind the eye is taken to be close to it."""
        away = self.eye[2]
        return away / max(away - height, away / 1000)

    def seen_at(self, point):
        """The place without its eye, for something flat that's all as far away as this point is."""
        height = self._put(point)[2]
        size = self._nearness(height)
        left, low = self.eye[:2]
        axes = ((a * size, b * size, c) for a, b, c in (self.x, self.y, self.z))
        x, y, z = self.origin
        return Place((left + (x - left) * size, low + (y - low) * size, z), *axes)

    def direction(self, point):
        """Which way and how far something points, wherever it is."""
        x, y, z = point if len(point) == 3 else (*point, 0)
        return tuple(x * a + y * b + z * c for a, b, c in zip(self.x, self.y, self.z, strict=True))

    def inside(self, outer):
        """This place, when it's in something that has a place of its own."""
        eye = outer.eye or self.eye and outer.point(self.eye)
        return Place(outer._put(self.origin), *(outer.direction(axis) for axis in (self.x, self.y, self.z)), eye)


@dataclass
class Shape:
    layer: int | None = field(default=None, kw_only=True)  # if it's not the object's own

    @property
    def places(self):
        """The points of any shape that has them, in their order."""
        return self.points


@dataclass
class Line(Shape):
    points: list
    pen: Pen = field(default_factory=Pen)
    closed: bool = False
    hidden: list = field(default_factory=list)  # pairs of points on it, with a gap between each two
    ends: tuple = ("", "")  # what's on each end: "arrow" or "bullet"
    end_sizes: tuple = (0, 0)  # how long each of those is, or 0 for the usual size on paper


@dataclass
class Lines(Shape):
    """Several lines with the same pen."""

    lines: list
    pen: Pen = field(default_factory=Pen)


@dataclass
class Arc(Shape):
    """Part of a circle. It's clockwise if the end is less than the start, and a whole circle if neither is given."""

    centre: tuple
    radius: float
    start: float = 0
    end: float = math.tau
    pen: Pen = field(default_factory=Pen)
    ends: tuple = ("", "")  # the same as for a line
    end_sizes: tuple = (0, 0)


@dataclass
class Ellipse(Shape):
    centre: tuple
    radii: tuple
    angle: float = 0
    start: float = 0
    end: float = math.tau
    pen: Pen = field(default_factory=Pen)


@dataclass
class Spline(Shape):
    """A curve through every point, mixed from the circles through each three of them."""

    points: list
    pen: Pen = field(default_factory=Pen)
    closed: bool = False


@dataclass
class Bezier(Shape):
    """Bézier curves that follow on from each other, each starting at the last point of the one before."""

    points: list
    pen: Pen = field(default_factory=Pen)
    degree: int = 3


@dataclass
class BSpline(Shape):
    """A curve that's pulled towards its points."""

    points: list
    pen: Pen = field(default_factory=Pen)
    degree: int = 3
    knots: tuple = ()  # one more than the points and the degree together. Without any, they're evenly spaced
    weights: tuple = ()  # one for each point, if some pull harder


@dataclass
class Conic(Shape):
    """Part of an ellipse, parabola or hyperbola, that leaves for a corner and arrives from it."""

    start: tuple
    corner: tuple
    end: tuple
    weight: float  # less than 1 is an ellipse, 1 a parabola and more a hyperbola
    pen: Pen = field(default_factory=Pen)


@dataclass
class Outline(Shape):
    """Lines and curves joined end to end. Their own pens don't count."""

    parts: list
    pen: Pen = field(default_factory=Pen)
    closed: bool = False


@dataclass
class Area(Shape):
    """A filled area. Each boundary is a list of points, or one of the shapes above."""

    boundaries: list
    fill: Fill = field(default_factory=Fill)
    pen: Pen | None = None  # for its outline
    rule: str = "overlaps"  # are holes. Or "windings", or "first" if all the others are holes in the first
    open: bool = False  # the pen leaves out the line that closes each boundary


@dataclass
class Hatch(Shape):
    """Parallel lines across an area."""

    boundaries: list
    spacing: float
    angle: float = 0
    pen: Pen = field(default_factory=Pen)


@dataclass
class Text(Shape):
    position: tuple  # of the left, middle or right of the first line, at the bottom of its capitals
    text: str
    font: str = ""
    height: float | None = None  # of a capital, which has to be given
    width: float | None = None  # of a letter, or the usual one for its height
    angle: float = 0
    slant: float = 0
    align: str = "left"
    letter_spacing: float = 0  # in widths. If there's a length too, it's the space that fills it and not wider letters
    line_spacing: float = 1  # in heights
    proportional: bool = True
    mirrored: bool = False  # upside down, over its first baseline, before it's turned
    underlined: bool = False
    bold: bool = False  # its font is only the name of the family, where the file says it apart from that
    pen: Pen = field(default_factory=Pen)
    on_paper: bool = False  # the height and width are in millimetres on the paper
    length: float = 0  # of its longest line, if the program says. The letters are made to fit it
    along: Shape | None = None  # a curve for it to follow, from its start, and not a straight line

    def __post_init__(self):
        if self.height is None:
            raise TypeError("A text needs a height")
        if self.width is None:
            self.width = self.height * USUAL_WIDTH


@dataclass
class Cell:
    value: object = None  # a number or some text, as the program last worked it out
    formula: str = ""
    problem: str = ""  # why there's no value


@dataclass
class Table(Shape):
    """Rows of cells, from the top left."""

    position: tuple  # of the top left corner
    widths: list  # of its columns
    heights: list  # of its rows
    cells: dict  # by row and column, from 0
    pen: Pen = field(default_factory=Pen)
    text_height: float = 0


@dataclass
class Picture(Shape):
    """A flat picture made of dots, such as a photo or a map to draw over.

    The place is where a square that's 1 by 1 goes, with the picture's bottom left corner at its origin. So
    `Place.at(corner, (width, height), angle, mirrored)` is all that most of them need. What's behind it shows
    where the data has see-through dots, as a PNG can.
    """

    place: Place
    data: bytes = field(default=b"", repr=False)  # a whole file, such as a PNG or a BMP, or empty if it isn't there
    name: str = ""  # of the file that it's from, just as the drawing has it, which can be a whole path

    @property
    def corners(self):
        """Where its bottom left, bottom right, top right and top left corners go."""
        return [self.place.point(corner) for corner in ((0, 0), (1, 0), (1, 1), (0, 1))]

    @property
    def frame(self):
        """A line round it, to show where it goes."""
        return Line(self.corners, closed=True, layer=self.layer)


@dataclass
class Reference(Shape):
    """A copy of a symbol or an object, which stays where it is in the tree. A symbol may not be in the file."""

    name: str
    place: Place = Place()
    target: int | None = None  # the number of the object, if it's in the file
    colour: Colour = BY_LAYER  # for the shapes that take it from here


@dataclass
class Marker(Shape):
    """A sign for a place, which shows on the screen at one size and isn't printed."""

    kind: str
    points: list


@dataclass
class Guide(Shape):
    """A line or circle to draw by, which isn't a part of the drawing and is never printed.

    A "line" goes on for ever through its two points. A "circle" has its middle and a point on it, and an "ellipse"
    its middle and the ends of its two radii.
    """

    points: list
    kind: str = "line"
    colour: Colour = BY_LAYER


@dataclass(frozen=True)
class Numbers:
    """How sizes are written."""

    unit: str = ""  # that they're in, or "" for the drawing's. "ft in" is feet and inches
    decimals: int | None = None  # how many, or None for as many as it needs
    zeros: bool = False  # it has all of its decimals, even if they're 0
    fraction: int = 0  # the most parts that a whole is cut into, such as 16, and not decimals
    point: str = "."  # or a comma
    before: str = ""
    after: str = ""
    more: float = 0  # how much bigger than that it can be, and how much smaller
    less: float = 0
    times: float = 1  # what it's multiplied by before it's written


@dataclass(frozen=True)
class DimensionStyle:
    """How dimensions look."""

    name: str = ""
    arrows: tuple = ("arrow", "arrow")  # at its two ends: "arrow", "open", "slash", "dot", "circle" or ""
    arrow_size: float = 2.5  # how long one is
    arrow_width: float = 1 / 3  # compared with that
    outside: bool = False  # the arrows point in from the outside
    font: str = ""
    height: float = 3.5  # of its text
    text: str = "above"  # the line, or "in line" with it, or "below"
    level: bool = False  # the text never turns
    gap: float = 1  # between the text and the line
    offset: float = 1  # from what's measured to the start of the line from there
    past: float = 2  # how far that goes past the line with the arrows
    sides: tuple = (True, True)  # whether there's a line from each thing that's measured
    on_paper: bool = True  # its sizes are in millimetres on paper
    numbers: Numbers = Numbers()


# The points of a new dimension, by its kind and how many there are. Those with only a number are of any length.
USUAL = {
    2: ("first", "second"),
    3: ("first", "second", "line"),
    ("radius", 2): ("centre", "edge"),
    ("radius", 3): ("centre", "edge"),
    ("radial", 2): ("centre", "edge"),
    ("diameter", 2): ("far", "edge"),
    ("diameter", 3): ("centre", "edge"),
    ("diametric", 2): ("far", "edge"),
    ("angle", 3): ("corner", "first", "second"),
    ("angle", 4): ("corner", "first", "second", "line"),
    ("angle", 5): ("first", "second end", "second", "first end", "line"),
}


def named(names, points):
    """The points of a `Dimension` by what each of them is. What has no name is called "other" and its place."""
    names = (*names, *[""] * (len(points) - len(names)))
    return {name or f"other {place}": point for place, (name, point) in enumerate(zip(names, points, strict=True))}


@dataclass
class Dimension(Shape):
    """A measurement.

    Its `points` have names for what they are:

    - "first" and "second" are what a length is between, "line" is on the line with the arrows, and that goes
      towards "way" from "first", or towards "line end" from "line". Without those the kind says which way it is.
    - "centre" and "edge" are of a circle, and "far" is the other end of a diameter. The measurement can point
      "towards" somewhere instead, if the shape has a radius.
    - "corner" is of an angle, with "first" and "second" on its sides and "line" on the arc, or "start" and "end"
      if it always goes anticlockwise. It can be between two lines, from "first" to "first end" and from "second"
      to "second end".
    - "text" is the middle of what it says, if that isn't in its usual place.

    A new one can have a list in the usual order, such as first, second and line, and its points get their names.
    """

    kind: str
    points: dict
    radius: float = 0  # which only means something if it measures a circle
    text: str = ""  # to use in place of the measurement, where "<>" is that
    pen: Pen = field(default_factory=Pen)
    style: object = None  # a `DimensionStyle`, or the program's own settings
    text_style: object = None

    def __post_init__(self):
        if not isinstance(self.points, dict):
            self.points = named(USUAL.get((self.kind, len(self.points)), USUAL.get(len(self.points), ())), self.points)

    @property
    def places(self):
        """All of its points, in their order."""
        return list(self.points.values())
