"""What a drawing is made of, whichever program it came from.

These are plain descriptions, with curves kept as curves. Nothing here is in pixels.
Places and sizes are in the units of the view that the object is in, with y going up.
Angles are in radians, anticlockwise from the x axis.
"""

from dataclasses import dataclass, field

UNITS = {"mm": 1, "cm": 10, "m": 1000, "km": 1e6, "in": 25.4, "ft": 304.8, "mi": 1609344}  # in millimetres


@dataclass
class Pen:
    """How a line looks. It has either a weight or a width."""

    weight: float = 1  # in dots, which are the same size whatever the view's scale is
    dots: tuple = ()  # lengths of dashes and gaps, in dots
    width: float = 0  # in the view's units
    dashes: tuple = ()  # lengths of dashes and gaps, in the view's units
    filled: bool = True  # or just the outline of a wide line
    colour: tuple | None = None  # None is the layer's colour
    name: str = ""  # of a style that isn't in the file


@dataclass
class Fill:
    colour: tuple | None = None  # None is the layer's colour
    outlined: bool = False  # in the layer's colour
    pattern: str = ""  # the name of one that isn't in the file
    shade: str = ""  # "half-tone" or "shadow", which let some of what's behind show through


@dataclass
class Shape:
    layer: int | None = field(default=None, kw_only=True)  # if it's not the object's own


@dataclass
class Line(Shape):
    points: list
    pen: Pen
    closed: bool = False
    hidden: list = field(default_factory=list)  # pairs of points on it, with a gap between each two


@dataclass
class Lines(Shape):
    """Several lines with the same pen."""

    lines: list
    pen: Pen


@dataclass
class Arc(Shape):
    centre: tuple
    radius: float
    start: float
    end: float
    pen: Pen


@dataclass
class Ellipse(Shape):
    centre: tuple
    radii: tuple
    angle: float
    start: float
    end: float
    pen: Pen


@dataclass
class Spline(Shape):
    """A curve through every point, mixed from the circles through each three of them."""

    points: list
    pen: Pen
    closed: bool = False


@dataclass
class Area(Shape):
    """A filled area. Where its boundaries overlap, there's a hole."""

    boundaries: list
    fill: Fill


@dataclass
class Hatch(Shape):
    """Parallel lines across an area."""

    boundaries: list
    spacing: float
    angle: float
    pen: Pen


@dataclass
class Text(Shape):
    position: tuple  # of the left, middle or right of the first line, at the bottom of its capitals
    text: str
    font: str
    height: float  # of a capital
    width: float  # of a letter
    angle: float = 0
    slant: float = 0
    align: str = "left"
    letter_spacing: float = 0  # in widths
    line_spacing: float = 1  # in heights
    proportional: bool = True
    mirrored: bool = False  # upside down, over its first baseline, before it's turned
    pen: Pen = field(default_factory=Pen)


@dataclass
class Reference(Shape):
    """A copy of a symbol, which may not be in the file."""

    name: str
    position: tuple
    scale: tuple = (1, 1)
    angle: float = 0
    mirrored: bool = False  # upside down, before it's turned


@dataclass
class Marker(Shape):
    """A sign for a place, which shows on the screen at one size and isn't printed."""

    kind: str
    points: list


@dataclass
class Dimension(Shape):
    """A measurement. How it's written is up to the program."""

    kind: str
    points: list
    radius: float = 0  # which only means something if it measures a circle
    text: str = ""  # to use in place of the measurement
    style: object = None  # the program's own settings
    text_style: object = None


@dataclass
class Object:
    """Something in the drawing.

    `shapes` is what it is, and `drawn` is the lines and areas that the program made
    from that and kept in the file. It's None if the file was saved without them, and
    empty if the program had nothing to draw. `exact` says that the shapes alone give
    the same picture as `drawn` does, only smoother.
    """

    id: int
    kind: str
    layer: int
    view: int
    shapes: list
    drawn: list | None = None
    exact: bool = False
    visible: bool = True
    depth: int = 0
    attributes: dict = field(default_factory=dict)
    relations: list = field(default_factory=list)
    source: object = field(default=None, repr=False)  # what the program's own reader gave

    @property
    def picture(self):
        """The shapes to draw it from."""
        return self.shapes if self.exact or self.drawn is None else self.drawn


@dataclass
class Relation:
    """Other objects that this one belongs with."""

    kind: str  # "children", "equals" or "parents"
    number: int  # what the program calls the reason for it
    ids: list


@dataclass
class Layer:
    number: int
    colour: tuple
    name: str = ""
    visible: bool = True  # when the program opens the drawing
    was_visible: bool = True  # when it was saved


@dataclass
class View:
    """An area of the sheet with a scale and units of its own. The first one is the whole sheet."""

    name: str
    size: tuple
    unit: str
    zoom: float = 1  # the sheet's units in each of the view's units
    origin: tuple = (0, 0)  # where (0, 0) is, from the bottom left corner
    corner: tuple = (0, 0)  # where the bottom left corner is on the sheet
    ratio: float = 1  # the scale as it's written, so 100 is 1:100
    open: bool = True

    def place(self, point):
        """Where a point is on the sheet."""
        return tuple(
            (place + origin) * self.zoom + corner
            for place, origin, corner in zip(point, self.origin, self.corner, strict=True)
        )

    @property
    def box(self):
        """The left, bottom, right and top of the area on the sheet."""
        (left, bottom), (width, height) = self.corner, self.size
        return left, bottom, left + width * self.zoom, bottom + height * self.zoom


@dataclass
class Drawing:
    program: str
    paper: tuple  # its colour
    layers: dict
    layer_lists: dict  # names for choices of layers, with their numbers
    views: dict
    objects: list  # in the order to draw them
    palette: tuple = ()
    problem: str = ""  # why some of it is missing, if the file was damaged
    source: object = field(default=None, repr=False)

    @property
    def sheet(self):
        return self.views[0]

    @property
    def millimetres(self):
        """The size of the sheet in millimetres."""
        return tuple(length * UNITS[self.sheet.unit] for length in self.sheet.size)
