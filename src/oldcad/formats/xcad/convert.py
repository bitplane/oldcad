"""Turns what X-CAD keeps into a general drawing."""

import math

from oldcad.formats.xcad import document as xcad
from oldcad.model import drawing
from oldcad.model.shapes import (
    BY_LAYER,
    Arc,
    Area,
    Colour,
    Dimension,
    Ellipse,
    Fill,
    Hatch,
    Line,
    Lines,
    Marker,
    Pen,
    Place,
    Reference,
    Spline,
    Text,
)
from oldcad.shared import curves, geometry

UNITS = ("mm", "cm", "m", "km", "in", "ft", "mi")
UNITS_IN_MM = tuple(drawing.UNITS[unit] for unit in UNITS)
# X-CAD 2000's own colours, for a file without any.
PALETTE = ((0, 0, 0), (255, 255, 255), (170, 0, 0), (0, 136, 238), (153, 153, 170), (238, 0, 238), (238, 136, 136))
PALETTE += ((0, 136, 0),)
# Which dots of 16 to draw for each line style, starting from the highest bit.
STYLES = (0xFFFF, 0xAAAA, 0xCCCC, 0xF0F0, 0xFF00, 0xF6F6, 0xFAFA, 0xFFCC)
STYLES += (0xEAEA, 0xFCCC, 0xFFF0, 0x8888, 0xC0C0, 0xFF08, 0xF000, 0xAA00)
ALIGN = {-1: "left", 0: "centre"}  # anything else is right
MARKS = {0: "plus", 1: "triangle", 2: "diamond"}
DIMENSIONS = ("horizontal", "vertical", "linear", "point", "angular", "diametric", "radial")
RELATIONS = {13: "children", 14: "equals", 15: "parents"}
LIGHT_PAPER = 100  # the first revision from programs that draw on colour 1 and not colour 0
SMALLEST = 1e-9  # size that a viewport could be
CLOSE = 2.5  # display units that rounding can move a point by


def convert(document):
    palette = document.setting(3) or document.setting(6) or ()
    palette = tuple(palette[:8]) + PALETTE[len(palette) :]
    views = {
        number: _view(entity, viewport, document.sheet) for number, (entity, viewport) in document.viewports.items()
    }
    names = {entity.index: entity.one(12) for entity in document.entities if entity.kind == xcad.ATTRIBUTE}
    maker = _Maker(document, palette, names)
    lists = [block.value for block in document.settings if (block.kind, block.sub) == (2, 2)]
    return drawing.Drawing(
        program="X-CAD",
        paper=palette[1 if document.revision >= LIGHT_PAPER else 0],
        layers=_layers(document, palette),
        layer_lists={choice.name: choice.layers for choice in lists},
        unit=next(iter(views.values())).unit,
        sheet=_sheet(document.sheet),
        views=views,
        objects=[
            maker.object(entity) for entity in document.entities if entity.index >= 34 and entity.kind > xcad.ATTRIBUTE
        ],
        palette=palette,
        problem=document.problem,
        source=document,
    )


def _colour(palette, number):
    return Colour(number & 7, palette[number & 7])


def _sheet(sheet):
    return drawing.Sheet(sheet.name, (sheet.width, sheet.height), UNITS[sheet.units])


def _layers(document, palette):
    # A layer's colour has a high bit to say if it was showing. X-CAD shows them all again.
    colours = (document.setting(4) or b"").ljust(256, b"\x80")
    names = {block.value.layer: block.value.name for block in document.settings if (block.kind, block.sub) == (2, 1)}
    return {
        number: drawing.Layer(number, _colour(palette, colour), names.get(number, ""), was_visible=bool(colour & 128))
        for number, colour in enumerate(colours[:256])
    }


def _view(entity, viewport, sheet):
    for value in (viewport.width, viewport.height, viewport.scale, sheet.scale):
        if not value > SMALLEST:
            raise xcad.FormatError("A viewport in the X-CAD drawing has no size")
    if not 0 <= viewport.units < len(UNITS):
        raise xcad.FormatError(f"X-CAD drawings don't have units number {viewport.units}")
    return drawing.View(
        name=viewport.name,
        size=(viewport.width, viewport.height),
        unit=UNITS[viewport.units],
        scale=UNITS_IN_MM[viewport.units] * sheet.scale / (viewport.scale * UNITS_IN_MM[sheet.units]),
        origin=(viewport.x_origin, viewport.y_origin),
        corner=(viewport.sheet_x, viewport.sheet_y),
        ratio=entity.one(18) or 1.0,
        open=bool(viewport.open),
    )


def _dots(style):
    """The lengths of the dashes and gaps in a line style."""
    bits = f"{STYLES[style & 15]:016b}"
    if "0" not in bits:
        return ()
    lengths = [0]
    ink = "1"
    for bit in bits:
        if bit != ink:
            lengths.append(0)
            ink = bit
        lengths[-1] += 1
    return tuple(lengths)


def _hard_pen(weight, style):
    return Pen(weight=max(1, weight), dots=_dots(style))


def _parameter(angle, major, minor):
    """X-CAD measures where an ellipse starts and ends as a direction from its middle."""
    found = math.atan2(math.sin(angle) * abs(major), math.cos(angle) * abs(minor))
    return found + math.tau * round((angle - found) / math.tau)


class _Maker:
    def __init__(self, document, palette, names):
        self.palette = palette
        self.viewports = document.viewports
        self.has_strokes = document.has_strokes
        self.names = names

    def object(self, entity):
        shapes = _shapes(entity, self.pen(entity), *self.fill(entity))
        viewport = self.viewports.get(entity.viewport, (None, None))[1]
        drawn = None
        if self.has_strokes:
            drawn = [self.drawn(entity, strokes, viewport) for strokes in entity.strokes if strokes.lists and viewport]
        elif entity.kind == xcad.LINE and shapes and shapes[0].pen.width and len(set(shapes[0].points)) == 1:
            drawn = []  # as a wide line that goes nowhere doesn't show
        return drawing.Object(
            id=entity.index,
            word=xcad.KINDS.get(entity.kind, f"unknown {entity.kind}"),
            layer=entity.layer,
            view=entity.viewport,
            shapes=shapes,
            drawn=drawn,
            exact=bool(drawn) and _same(shapes, drawn, CLOSE / viewport.scale),
            visible=entity.visible,
            depth=entity.depth,
            attributes={
                self.names.get(value.attribute) or str(value.attribute): value.value
                for value in entity.all(22)
                if value
            },
            relations=[
                drawing.Relation(RELATIONS[block.kind], block.sub, block.value)
                for block in entity.blocks
                if block.kind in RELATIONS
            ],
            source=entity,
        )

    def pen(self, entity):
        font = entity.one(4)
        if isinstance(font, xcad.HardFont):
            return _hard_pen(font.weight, font.style)
        if isinstance(font, xcad.NamedFont):
            return Pen(name=font.name)
        if isinstance(font, xcad.SoftFont):
            pen = _hard_pen(font.weight, font.style)
            pen.width = font.width if font.flags & 1 else 0
            pen.dashes = tuple(abs(dash) for dash in font.dashes)
            pen.filled = bool(font.flags & 32)
            pen.colour = _colour(self.palette, font.colour) if font.flags & 64 else BY_LAYER
            pen.name = font.name
            return pen
        return Pen()

    def fill(self, entity):
        """How an area is filled, and the pen for its outline."""
        font = entity.one(4)
        if not isinstance(font, xcad.PolygonFont):
            return Fill(), None
        fill = Fill(
            colour=_colour(self.palette, font.colour) if font.flags & 64 else BY_LAYER,
            pattern=font.pattern if font.type & 8 else "",
            shade="shadow" if font.type & 32 else "half-tone" if font.flags & 8 else "",
        )
        return fill, Pen() if font.flags & 128 else None

    def drawn(self, entity, strokes, viewport):
        """What X-CAD drew, in the viewport's own units."""
        lists = [
            [
                (x / viewport.scale - viewport.x_origin, (viewport.y_max - y) / viewport.scale - viewport.y_origin)
                for x, y in points
            ]
            for points in strokes.lists
        ]
        style = strokes.style
        if strokes.kind == xcad.VECTORS:
            shape = Lines(lists, _hard_pen(style >> 8, style & 255))
        elif strokes.kind == xcad.MARK:
            shape = Marker(MARKS.get(style, "dot"), lists[0])
        else:
            fill = Fill(
                colour=_colour(self.palette, style) if style & 16 else BY_LAYER,
                pattern=strokes.pattern,
                shade="shadow" if style & 512 else "half-tone" if style & 256 else "",
            )
            shape = Area(lists, fill, Pen() if style & 32 else None)
        if strokes.layer_offset:
            shape.layer = (entity.layer + strokes.layer_offset) % 256
        return shape


def _shapes(entity, pen, fill, outline):
    """What an entity is, from its coordinates. This is empty if any of them are missing."""
    kind = entity.kind
    boundaries = [points for points in entity.all(3) if points]
    if kind == xcad.DIMENSION:
        details = entity.one(19)
        if details is None:
            return []
        name = DIMENSIONS[details.type] if details.type < len(DIMENSIONS) else "unknown"
        return [
            Dimension(
                name,
                details.points,
                details.radius,
                entity.one(12) or "",
                style=entity.one(17),
                text_style=entity.one(11),
            )
        ]
    if not boundaries:
        return []
    points = boundaries[0]
    if kind in (xcad.LINE, xcad.STRING, xcad.NETLINE):
        ends = [tuple(end) for end in entity.one(20) or []]
        return [Line(points, pen, points[0] == points[-1] and len(points) > 2, list(zip(ends[::2], ends[1::2])))]
    if kind == xcad.ARC and (size := entity.one(5)):
        return [Arc(points[0], size.radius, size.start, size.end, pen)]
    if kind == xcad.ELLIPSE and (size := entity.one(6)):
        start, end = (_parameter(angle, size.major, size.minor) for angle in (size.start, size.end))
        return [Ellipse(points[0], (size.major, size.minor), size.angle, start, end, pen)]
    if kind == xcad.SPLINE:
        closed = any(block.kind == 3 and block.sub == 4 for block in entity.blocks)
        return [Spline(points, pen, closed)]
    if kind == xcad.POLYGON:
        return [Area(boundaries, fill, outline)]
    if kind == xcad.HATCH and (lines := entity.one(8)):
        return [Hatch(boundaries, lines.spacing, lines.angle, pen)]
    if kind == xcad.TEXT and (style := entity.one(11)):
        return [
            Text(
                position=points[0],
                text=entity.one(12) or "",
                font=style.font,
                height=style.height,
                width=style.width,
                angle=style.angle,
                slant=style.slant,
                align=ALIGN.get(style.align, "right"),
                letter_spacing=style.spacing,
                line_spacing=style.line_spacing,
                proportional=not style.flags & 1,
                mirrored=bool(style.flags & 4),
                pen=pen,
            )
        ]
    if kind == xcad.SYMBOL and (place := entity.one(16)):
        scale = place.x_scale, place.y_scale
        return [Reference(entity.one(12) or "", Place.at(points[0], scale, place.angle, bool(place.flags & 1)))]
    if kind in (xcad.POINT, xcad.TEXT_NODE, xcad.TERMINAL):
        return [Marker(xcad.KINDS[kind], points)]
    return []


def _same(shapes, drawn, tolerance):
    """Whether a shape and what X-CAD drew for it are the same thing."""
    if len(shapes) != 1 or len(drawn) != 1 or drawn[0].layer is not None:
        return False
    shape, strokes = shapes[0], drawn[0]
    if isinstance(shape, Area) and isinstance(strokes, Area):
        same = shape.fill == strokes.fill and shape.pen == strokes.pen
        return same and _match(shape.boundaries, strokes.boundaries, tolerance)
    if not isinstance(strokes, Lines) or len(strokes.lines) != 1:
        return False
    if getattr(shape, "pen", None) != strokes.pen:
        return False
    line = strokes.lines[0]
    if isinstance(shape, Line):
        return not shape.hidden and _match([shape.points], [line], tolerance)
    if not isinstance(shape, (Arc, Ellipse, Spline)):
        return False
    return geometry.follows(line, curves.flatten(shape, tolerance), 2 * tolerance)


def _match(ours, theirs, tolerance):
    """Whether two sets of lines have the same points."""
    return [len(points) for points in ours] == [len(points) for points in theirs] and all(
        math.dist(a, b) <= tolerance
        for points, others in zip(ours, theirs, strict=True)
        for a, b in zip(points, others, strict=True)
    )
