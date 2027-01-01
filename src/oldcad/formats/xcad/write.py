"""Turns a general drawing into an X-CAD file.

A new one doesn't have the lines that X-CAD drew for each object, as the program makes them itself when it opens a
file without any.
"""

import itertools
import math
import struct
from collections import Counter
from dataclasses import replace

from oldcad.formats.xcad import document as raw
from oldcad.formats.xcad import tables
from oldcad.formats.xcad.convert import (
    DIMENSIONS,
    MARKS,
    PALETTE,
    SMALLEST,
    STYLES,
    UNITS,
    UNITS_IN_MM,
    convert,
    convert_symbol,
    dots_of,
)
from oldcad.formats.xcad.document import Document, Symbol
from oldcad.model import drawing
from oldcad.model.shapes import (
    Arc,
    Area,
    Dimension,
    Ellipse,
    Hatch,
    Line,
    Lines,
    Marker,
    Pen,
    Reference,
    Spline,
    Text,
)
from oldcad.shared import curves, dimensions, geometry
from oldcad.shared.colours import distance
from oldcad.shared.extent import around
from oldcad.shared.simplify import DOT, Limits, at_real_size, simplify

REVISION = 100  # what X-CAD Designer and X-CAD 2000 both save
ACROSS = 32767  # display units along the longer side of a sheet
SHOWN, DEPTH = 0x1000, 3 << 5  # what every object that's drawn has
WHITE = (255, 255, 255)
SHEETS = ((297, 210), (420, 297), (594, 420), (841, 594), (1189, 841))  # A4 to A0, on their sides
ROOM = 0.95  # how much of a sheet a drawing can take up
MOST_VIEWS = 32  # with the sheet
FONT = "STANDARD"
PROPORTION = 4 / 6  # how wide a letter is for its height, if nobody says
ROW = 1.5  # how far apart rows of a text usually are, in heights
FIGURES = 3  # millimetres, for the letters of a dimension that doesn't say
SPARSE = 0.5  # an area with less ink than this has lines on it and isn't filled
LEAST = 0.25  # how much of the smallest sheet a drawing has to take up to be there at its real size
STYLE_OF = {dots_of(number): number for number in reversed(range(len(STYLES)))}
ALIGN = {"left": -1, "centre": 0, "right": 1}
CLOSED = 4  # the sub-kind of the points of a closed spline
OUTLINED = 128  # in the flags of an area
WIDE, FILLED = 1, 32  # in the flags of a line
MIRRORED, EVEN_LETTERS = 4, 1  # in the flags of a text
PLAIN = 64  # in the flags of every copy of a symbol
# In the flags of a dimension
ALONG, LEVEL, NO_ZEROS = 0x20, 0x40, 0x8000
SIGNS = {raw.DIAMETRIC: "Ø", raw.RADIAL: "R"}


def _keeps(thing):
    if isinstance(thing, Reference):
        return thing.target is None and bool(thing.name)
    if isinstance(thing, (Arc, Ellipse, Spline, Hatch)):
        return bool(thing.pen)
    return isinstance(thing, Dimension) and _kind_of(thing) is not None


LIMITS = Limits(
    program="X-CAD",
    unit="",
    shapes=(Line, Arc, Ellipse, Spline, Area, Hatch, Text, Marker),
    dotted=tuple(STYLE_OF),
    weights=(1, 2, 3, 4, 5),
    palette=PALETTE,
    paper=WHITE,
    own_colours=False,
    layers=256,
    first_layer=0,
    layer_name=15,
    hides_layers=False,
    text=250,
    letters="latin-1",
    length_of=tables.length_of,
    line_spacing=True,
    slants=True,
    mirrored_text=True,
    wide_lines=True,
    hollow_lines=True,
    turned_arcs=True,
    dashes=16,
    real_dashes=True,
    holes=True,
    spacing=True,
    keeps=_keeps,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was.
    """
    if isinstance(original.source, Symbol):
        return _write_symbol(original, original.source)
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    if before and _alike(before, original):
        return source.to_bytes(), []
    usable = source and source.revision > raw.FLOATS and not source.problem
    if not usable or any(
        getattr(before, name) != getattr(original, name) for name in ("unit", "sheet", "views", "palette", "paper")
    ):
        source = None
    same = _unchanged(before, original) if source else set()
    # X-CAD won't open a file with something over the edge of its view, so that needs another one.
    for writer in (_Writer(original, source, same), _Writer(original), _Writer(original, views=False)):
        data = writer.run()
        if not writer.outside:
            break
    return data, writer.notes


def _alike(before, original):
    """Whether nothing has changed. The symbols don't count, as they're in other files."""
    return replace(before, symbols=[], objects=_loose(before)) == replace(
        original, symbols=[], objects=_loose(original), format=before.format
    )


def _loose(original):
    """The objects with nothing that says where a symbol was found."""
    return [_unfound(item) for item in original.objects]


def _unfound(item):
    if not any(isinstance(shape, Reference) for shape in item.shapes):
        return item
    shapes = [replace(shape, target=None) if isinstance(shape, Reference) else shape for shape in item.shapes]
    return replace(item, shapes=shapes)


def _unchanged(before, original):
    were = {item.id: item for item in before.objects}
    return {item.id for item in original.objects if item.source is not None and were.get(item.id) == _unfound(item)}


def _write_symbol(original, source):
    """The file of a symbol, which only has objects."""
    before = convert_symbol(source)
    if _alike(before, original):
        return source.to_bytes(), []
    same = _unchanged(before, original)
    plain = replace(original, objects=_loose(original), symbols=[])
    new = simplify(_with_dimensions(plain, same), LIMITS, same=same)
    maker = _Blocks(new, 1)
    found, number = [], max((entity.index for entity in source.entities), default=raw.FIRST - 1)
    x, y = source.handle
    for item in new.objects:
        if item.id in same:
            found.append(item.source)
            continue
        for shape in item.shapes:
            for kind, blocks in maker.of(curves.moved(shape, drawing.Place((x, y, 0)), 1e-6)):
                number += 1
                data = struct.pack(">HHHHI", number, _flags(kind, item, shape), SHOWN | DEPTH, len(blocks), 0)
                data += bytes(4).join(struct.pack(">BBI", *head, len(block)) + block for *head, block in blocks)
                found.append(raw.Entity(number, 0, 0, (), data=struct.pack(">HI", 1, len(data)) + data))
    return Symbol(source.header, found).to_bytes(), new.notes


def _flags(kind, item, shape):
    return kind | 64 | (shape.layer if shape.layer is not None else item.layer or 0) << 8


class _Writer:
    """Makes the objects of a file."""

    def __init__(self, original, source=None, same=(), views=True):
        self.source, self.same, self.views = source, same, views
        self.outside = False  # whether something is over the edge of its view
        self.palette = self.colours(original)
        self.parts, self.layers, self.found = [], {}, []
        self.number = max((entity.index for entity in source.entities), default=0) if source else 0
        self.number = max(self.number, raw.FIRST - 1)
        paper = self.palette[1 if not source or source.revision >= 100 else 0]
        self.limits = replace(LIMITS, palette=self.palette, paper=paper)
        if original.program == "X-CAD":
            # Its symbols stay in the files that they're in.
            original = replace(original, objects=_loose(original), symbols=[])
        self.original = _with_dimensions(original, same)

    def colours(self, original):
        """The drawing's own colours, in place of the usual ones that it doesn't have."""
        if self.source:
            return original.palette
        used = Counter()
        for found in original.walk():
            looks = getattr(found.shape, "pen", None), getattr(found.shape, "fill", None)
            used.update(original.rgb(look.colour, found.layer, found.colour) for look in looks if look)
        wanted = [_coarse(rgb) for rgb, _ in used.most_common() if rgb]
        wanted = [rgb for rgb in dict.fromkeys(wanted) if rgb not in (original.paper, WHITE, (0, 0, 0))][:6]
        palette = list(PALETTE)
        free = [number for number in range(2, 8) if palette[number] not in wanted]
        for rgb in wanted:
            if rgb not in palette:
                near = min(free, key=lambda number: distance(palette[number], rgb))
                free.remove(near)
                palette[near] = rgb
        return tuple(palette)

    def run(self):
        original = self.original
        if self.source or self.views and _can_keep_views(original):
            return self.with_views(original)
        flat = at_real_size(original)
        on_sheet = bool(flat.sheet and flat.views)
        unit = "mm" if on_sheet or flat.unit not in UNITS else ""
        new = self.fitted(flat, unit)
        sheet = flat.sheet if flat.sheet and flat.sheet.unit in UNITS and not _scale_of(flat) else None
        sheet, view = _paper_for(new, sheet, _scale_of(flat))
        size = (view.scale if view else 1) / drawing.UNITS.get(new.unit, 1)
        self.add(new, 1 if view else 0, size, None)
        return self.file(sheet, {1: view} if view else {})

    @property
    def notes(self):
        return list({note.text: note for part in self.parts for note in part.notes}.values())

    def fitted(self, part, unit):
        new = simplify(part, replace(self.limits, unit=unit), same=self.same)
        self.parts.append(new)
        self.layers |= {number: layer for number, layer in new.layers.items() if number not in self.layers}
        return new

    def with_views(self, original):
        """A drawing whose sheet has views with their own sizes, as X-CAD's do."""
        ours = self.source or original.program == "X-CAD"
        numbers = {number: number for number in original.views} if ours else _numbered(original)
        numbers[None] = 0
        layers = original.layers
        for number in dict.fromkeys(numbers.values()):
            view = next((view for old, view in original.views.items() if numbers[old] == number), None)
            unit = view.unit or original.unit if view else original.sheet.unit
            scale = view.scale if view and number else 1
            objects = [replace(item, view=None) for item in original.objects if numbers.get(item.view) == number]
            if not objects and (number or self.found):
                continue
            part = replace(
                original,
                objects=objects,
                views={},
                sheet=None,
                unit=unit,
                layers={key: replace(layer, scale=scale) for key, layer in layers.items()},
            )
            self.add(self.fitted(part, ""), number, scale / drawing.UNITS[unit], self.edges(original, view, number))
        if self.source:
            return self.changed()
        views = {numbers[old]: view for old, view in original.views.items()}
        views = {number: replace(view, unit=view.unit or original.unit) for number, view in views.items()}
        views.pop(0, None)
        return self.file(original.sheet, views)

    def edges(self, original, view, number):
        """The left, bottom, right and top of a view, in its own unit."""
        if self.source:
            port = self.source.viewports[number][1]
            (x, y), size = (port.x_origin, port.y_origin), (port.x_max / port.scale, port.y_max / port.scale)
        else:
            (x, y), size = (view.origin, view.size) if view and number else ((0, 0), original.sheet.size)
        return -x, -y, size[0] - x, size[1] - y

    def add(self, new, view, millimetre, edges):
        """Make the objects of one view, where a millimetre on paper is this long."""
        maker = _Blocks(new, millimetre)
        for item in new.objects:
            if item.id in self.same:
                self.found.append((item.source, None))
                continue
            for shape in item.shapes:
                self.outside |= bool(edges) and not _inside(_reach(shape), edges)
                for kind, blocks in maker.of(shape):
                    self.number += 1
                    if self.number > 0xFFFF:
                        raise raw.FormatError("X-CAD can't have this many objects")
                    flags = _flags(kind, item, shape), SHOWN | DEPTH | view
                    self.found.append((_entity(self.number, *flags, blocks), (shape, view, millimetre)))

    def file(self, sheet, views):
        """A new drawing."""
        colours = bytes(
            0x80 | self.layers[number].colour.number if number in self.layers else 0x80 for number in range(256)
        )
        blocks = [(2, 1, raw.LayerName(layer.name, number).to_bytes()) for number, layer in self.layers.items()]
        blocks = [block for block, layer in zip(blocks, self.layers.values(), strict=True) if layer.name]
        blocks += [(2, 4, colours), (2, 3, _palette(self.palette))]
        (wide, high), unit = sheet.size, UNITS.index(sheet.unit)
        size = ACROSS / max(wide, high)
        across, up = int(wide * size), int(high * size)
        whole = raw.Viewport("SHEET", wide, high, unit, 0, 0, size, 0, 0, across, up, 0, 0, across, up, 1, 0, 0)
        entities = [_entity(1, 0, 0, blocks), _entity(raw.SHEET, raw.VIEWPORT, 0, [(1, 0, whole.to_bytes())])]
        for number, view in sorted(views.items()):
            fields = _viewport(view, sheet, size, up)
            blocks = [(1, 0, fields.to_bytes()), (18, 0, struct.pack(">d", _ratio(view, sheet)))]
            entities.append(_entity(raw.SHEET + number, raw.VIEWPORT, 0, blocks))
        entities += [entity for entity, _ in self.found]
        return Document(REVISION, raw.NO_STROKES, entities, has_strokes=False).to_bytes()

    def changed(self):
        """The drawing that it came from, with other objects in it."""
        source = self.source
        settings = [entity for entity in source.entities if entity.index < 34 or entity.kind <= raw.ATTRIBUTE]
        # X-CAD needs other files to draw some things, so those keep the lines that they have, and then so must the rest.
        drawn = source.has_strokes and any(_needs_files(entity) for entity, new in self.found if not new)
        if not drawn:
            entities = self.settings(map(_without_strokes, settings))
            entities += [entity if new else _without_strokes(entity) for entity, new in self.found]
            return replace(source, entities=entities, has_strokes=False).to_bytes()
        ports = {number: viewport for number, (_, viewport) in source.viewports.items()}
        entities = [
            _with_strokes(entity, _strokes(shape, ports[view], size)) if new else entity
            for entity, new in self.found
            for shape, view, size in [new or (None, None, None)]
        ]
        return replace(source, entities=[*self.settings(settings), *entities]).to_bytes()

    def settings(self, entities):
        """The settings of the drawing, with the colours and names of any new layers."""
        return [self.with_layers(entity) if entity.index == 1 else entity for entity in entities]

    def with_layers(self, entity):
        was = convert(self.source).layers
        new = {number: layer for number, layer in self.layers.items() if _plain(was[number]) != _plain(layer)}
        if not new:
            return entity
        colours = bytearray(self.source.setting(4) or b"\x80" * 256)
        for number, layer in new.items():
            colours[number] = colours[number] & 0xF8 | layer.colour.number
        named = [(2, 1, raw.LayerName(layer.name, number).to_bytes()) for number, layer in new.items() if layer.name]
        old = [
            (block.kind, block.sub, block.data)
            for block in entity.blocks
            if (block.kind, block.sub) != (2, 4) and not (block.sub == 1 and block.value.layer in new)
        ]
        return _entity(1, entity.flags1, entity.flags2, [(2, 4, bytes(colours)), *old, *named])


def _plain(layer):
    return layer.name, layer.colour.number


def _coarse(rgb):
    """The nearest colour that the Amiga has."""
    return tuple(round(part / 17) * 17 for part in rgb[:3])


def _palette(colours):
    words = [sum(round(part / 17) << shift for part, shift in zip(rgb, (8, 4, 0), strict=True)) for rgb in colours]
    return struct.pack(">9H", *words, 0xF00)  # the last one is the pointer


def _numbered(original):
    """The place in the file for each view, where 0 is the sheet itself."""
    return {number: place for place, number in enumerate(original.views, 1)}


def _can_keep_views(original):
    """Whether the views are like X-CAD's, which are flat windows that have a size."""
    views = list(original.views.values())
    if not views or not original.sheet or len(views) >= MOST_VIEWS or original.sheet.unit not in UNITS:
        return False
    return (
        all(
            view.size
            and min(*view.size, view.scale) > SMALLEST
            and not view.turn
            and view.same_as is None
            and (view.unit or original.unit) in UNITS
            for view in views
        )
        and max(original.layers, default=0) < LIMITS.layers
    )


def _viewport(view, sheet, size, high):
    """A window on the sheet, which is `high` display units high, with `size` of them to each of its own units."""
    unit = UNITS.index(view.unit)
    scale = size * UNITS_IN_MM[unit] / (view.scale * drawing.UNITS[sheet.unit])
    wide, tall = (length * scale for length in view.size)
    left, top = view.corner[0] * size, high - view.corner[1] * size - tall
    left, top, across, up = (min(ACROSS, max(0, round(length))) for length in (left, top, wide, tall))
    window = 0, 0, across, up, int(view.open)
    return raw.Viewport(
        view.name[:21],
        *view.size,
        unit,
        *view.origin,
        scale,
        left,
        top,
        across,
        up,
        *window,
        *view.corner,
    )


def _ratio(view, sheet):
    return view.ratio if view.ratio != 1 else view.scale


def _scale_of(original):
    scales = {layer.scale for layer in original.layers.values() if layer.scale and layer.scale != 1}
    return scales.pop() if len(scales) == 1 else 0


def _reach(shape):
    """The left, bottom, right and top of everything that X-CAD will draw of a shape, or nothing if that's nothing."""
    more = 0
    if isinstance(shape, Text):
        if not shape.text.strip():
            return None
        rows = shape.text.splitlines()
        wide = max(map(tables.length_of, rows)) * (shape.width or shape.height * PROPORTION)
        away = {"left": 0, "centre": -wide / 2, "right": -wide}[shape.align]
        low = -((len(rows) - 1) * shape.line_spacing + 0.4) * shape.height
        lean, up = math.tan(shape.slant), -1 if shape.mirrored else 1
        (x, y), cos, sin = shape.position[:2], math.cos(shape.angle), math.sin(shape.angle)
        corners = [(along + high * lean, high * up) for along in (away, away + wide) for high in (low, shape.height)]
        points = [(x + along * cos - high * sin, y + along * sin + high * cos) for along, high in corners]
    elif isinstance(shape, Dimension):
        _, points, _, _, way = _kind_of(shape)
        measure, place, more = dimensions.measure_of(shape), points[-1], math.dist(*shape.points[-2:])
        half = tables.length_of(shape.text or f"{measure.value:.{shape.style.places}f}") * more * shape.style.ratio / 2
        away = half * math.cos(way), half * math.sin(way)
        points = [*points, *((place[0] + way * away[0], place[1] + way * away[1]) for way in (-1, 1))]
    elif isinstance(shape, (Area, Hatch)):
        points = [point for points in curves.boundaries(shape, math.inf) for point in points]
    elif isinstance(shape, (Arc, Ellipse)):
        points = curves.flatten(shape, 1e-4 * max(map(abs, getattr(shape, "radii", None) or [shape.radius])))
    elif isinstance(shape, Reference):
        points = [shape.place.origin]
    elif isinstance(shape, Spline):
        size = max(math.dist(shape.points[0][:2], point[:2]) for point in shape.points)
        points = curves.flatten(shape, 1e-3 * size or 1)
    else:
        points = shape.points
    if not points:
        return None
    more += getattr(getattr(shape, "pen", None), "width", 0) / 2
    xs, ys = ([point[axis] for point in points] for axis in (0, 1))
    return min(xs) - more, min(ys) - more, max(xs) + more, max(ys) + more


def _inside(box, edges):
    """Whether a box is inside another, give or take what X-CAD rounds off."""
    near = max(edges[2] - edges[0], edges[3] - edges[1]) / ACROSS
    return box is None or all(
        a >= b - near
        for a, b in zip((*box[:2], *(-far for far in box[2:])), (*edges[:2], *(-far for far in edges[2:])))
    )


def _paper_for(new, sheet, scale):
    """A sheet for a drawing, and a view on it at some scale unless everything's already on the paper."""
    boxes = [box for item in new.objects for shape in item.shapes if (box := _reach(shape))]
    edges = [*zip(*boxes, strict=True)] or [(0,)] * 4
    left, bottom, right, top = min(edges[0]), min(edges[1]), max(edges[2]), max(edges[3])
    unit, a = new.unit or "mm", drawing.UNITS.get(new.unit, 1)
    if sheet is None and not scale and max((right - left) / SHEETS[0][0], (top - bottom) / SHEETS[0][1]) * a > LEAST:
        fits = (size for size in SHEETS if right * a <= size[0] and top * a <= size[1])
        sheet = next((drawing.Sheet("SHEET", size, "mm") for size in fits), None)
    if sheet and not scale:
        size = tuple(length * drawing.UNITS[sheet.unit] / a for length in sheet.size)
        if _inside((left, bottom, right, top), (0, 0, *size)):
            return drawing.Sheet("SHEET", size, unit), None
    wide, high = (max(length * a, SMALLEST) for length in (right - left, top - bottom))
    steps = (step * 10**power for power in itertools.count(-6) for step in (1, 2, 5))
    most = [length * ROOM for length in SHEETS[1]]
    scale = scale or next(step for step in steps if wide <= most[0] * step and high <= most[1] * step)
    fits = (size for size in SHEETS if wide <= size[0] * ROOM * scale and high <= size[1] * ROOM * scale)
    paper = next(fits, None) or tuple(math.ceil(length / scale / ROOM / 10) * 10 for length in (wide, high))
    size = tuple(length * scale / a for length in paper)
    middle = (left + right) / 2, (bottom + top) / 2
    origin = tuple(length / 2 - place for length, place in zip(size, middle, strict=True))
    return drawing.Sheet("SHEET", paper, "mm"), drawing.View("DRAWING", size, unit, scale, origin)


def _entity(index, flags1, flags2, blocks):
    data = struct.pack(">HIHHIIHHHH", index, 1, flags1, flags2, 0, bool(blocks), 0, 0, 0, 0)
    for place, (kind, sub, block) in enumerate(blocks, 1):
        data += struct.pack(">IBBI", place < len(blocks), kind, sub, len(block)) + block
    return raw.Entity(index, flags1, flags2, (0, 0, 0, 0), data=data)


def _without_strokes(entity):
    size = 26 + sum(10 + len(block.data) for block in entity.blocks)
    return replace(entity, strokes=[], data=entity.data[:10] + bytes(4) + entity.data[14:size])


def _needs_files(entity):
    """Whether X-CAD draws something with a symbol, a font or a pattern, which is in a file of its own."""
    font, text = entity.one(4), entity.one(11)
    named = isinstance(font, raw.NamedFont) or isinstance(font, (raw.SoftFont, raw.PolygonFont)) and font.pattern
    return entity.kind == raw.SYMBOL or bool(named) or bool(text) and text.font != FONT


# The blocks of each shape.


def _points(points, sub=0):
    return 3, sub, struct.pack(f">{2 * len(points)}d", *(value for point in points for value in point[:2]))


def _said(text):
    data = text.encode("latin-1", "replace") + b"\0"
    return 12, 0, data + bytes(len(data) % 2)


def _ring(points):
    return points if points[0] == points[-1] else [*points, points[0]]


class _Blocks:
    """Says what each shape is in a file, as the kind of an object and its blocks."""

    def __init__(self, new, millimetre):
        self.new, self.millimetre = new, millimetre

    def of(self, shape):
        if isinstance(shape, Area):
            yield from self.area(shape)
        elif isinstance(shape, Dimension):
            yield from self.dimension(shape)
        elif isinstance(shape, Marker):
            for point in shape.points:
                yield raw.POINT, [_points([point])]
        else:
            blocks = self.blocks(shape)
            if blocks:
                kind, *blocks = blocks
                yield kind, blocks

    def font(self, pen, text=False):
        """The look of a line, or nothing if it's a plain one."""
        dashes = pen.dashes
        if dashes and pen.on_paper:
            dashes = tuple(length * self.millimetre for length in dashes)
        if (pen.width or any(dashes)) and not text:
            lengths = [*dashes, *[0] * (16 - len(dashes))]
            flags = (WIDE | FILLED * pen.filled) if pen.width else 0
            data = struct.pack(">BB16sBB12sBBfh16f", 1, 0, b"", flags, 0, b"", 1, 0, pen.width, len(dashes), *lengths)
            return [(4, 3, data)]
        weight, style = max(1, round(pen.weight)), STYLE_OF.get(pen.dots, 0)
        return [(4, 1, bytes((min(weight, 255), style)))] if (weight, style) != (1, 0) else []

    def blocks(self, shape):
        if isinstance(shape, Line):
            points = _ring(shape.points) if shape.closed else shape.points
            return raw.LINE if len(points) == 2 else raw.STRING, _points(points), *self.font(shape.pen)
        if isinstance(shape, Arc):
            size = struct.pack(">3d", shape.radius, *_above(shape.start, shape.end))
            return raw.ARC, _points([shape.centre]), (5, 0, size), *self.font(shape.pen)
        if isinstance(shape, Ellipse):
            size = struct.pack(">5d", *_directions(shape))
            return raw.ELLIPSE, _points([shape.centre]), (6, 0, size), *self.font(shape.pen)
        if isinstance(shape, Spline):
            points = _ring(shape.points) if shape.closed else shape.points
            return raw.SPLINE, _points(points, CLOSED if shape.closed else 0), *self.font(shape.pen)
        if isinstance(shape, Hatch):
            return self.hatch(curves.boundaries(shape, self.fine), shape.spacing, shape.angle, shape.pen)
        if isinstance(shape, Text):
            return self.text(shape)
        if isinstance(shape, Reference):
            return self.symbol(shape)
        return None

    @property
    def fine(self):
        return 0.02 * self.millimetre

    def edges(self, edges):
        found = [_ring([point[:2] for point in points]) for points in edges if len(points) > 2]
        return [_points(points, 3 if place else 2) for place, points in enumerate(found)]

    def hatch(self, edges, spacing, angle, pen):
        rings = self.edges(edges)
        if not rings or not spacing > 0:
            return None
        return raw.HATCH, *rings, (8, 0, struct.pack(">2d", spacing, angle)), *self.font(pen)

    def area(self, shape):
        fill, pen = shape.fill, shape.pen
        edges = curves.boundaries(shape, self.fine)
        edges = [points for points in edges if len(points) > 2]
        if not edges:
            return
        look = Pen(colour=fill.colour)
        spaces = [(angle, apart) for angle, apart in fill.lines if apart > 0]
        if not spaces and (fill.cover < SPARSE or fill.marks or fill.pattern or fill.shade):
            ink = fill.cover if fill.cover < 1 else SPARSE / 2
            spaces = [(math.pi / 4, fill.spacing or DOT / max(ink, 0.05))]
            self.new.note("fill-changed: A pattern became lines across the area")
        for angle, apart in spaces:
            if found := self.hatch(edges, apart * self.millimetre, angle, look):
                yield found[0], list(found[1:])
        plain = pen and not spaces and not self.font(pen) and not shape.open
        if not spaces:
            font = [(4, 4, struct.pack(">BxBB12s", 0, OUTLINED, 0, b""))] if plain else []
            yield raw.POLYGON, [*self.edges(edges), *font]
        for points in edges if pen and not plain else []:
            yield from self.of(Line(points, pen, not shape.open))

    def text(self, shape):
        if not shape.text.strip() or not shape.height:
            return None
        # A row of letters that are all as wide isn't closer together for that, so they only differ in the gaps.
        gap = shape.letter_spacing if self.new.program == "X-CAD" else tables.GAP
        style = raw.TextStyle(
            shape.font if self.new.program == "X-CAD" and shape.font else FONT,
            shape.height,
            shape.width or shape.height * PROPORTION,
            shape.angle,
            gap,
            shape.slant,
            ALIGN[shape.align],
            EVEN_LETTERS * (not shape.proportional and self.new.program == "X-CAD") | MIRRORED * shape.mirrored,
            shape.line_spacing if len(shape.text.splitlines()) > 1 else ROW,
        )
        said = "\n".join(shape.text.splitlines())
        if self.new.program != "X-CAD" and (plain := tables.known(said)) != said:
            self.new.note("text-changed: Some letters became the nearest ones that X-CAD's font has")
            said = plain
        said = _said(said)
        return raw.TEXT, _points([shape.position]), said, (11, 0, style.to_bytes()), *self.font(shape.pen, True)

    def symbol(self, shape):
        place = shape.place
        across, up = math.hypot(*place.x[:2]), math.hypot(*place.y[:2])
        mirrored = place.x[0] * place.y[1] < place.x[1] * place.y[0]
        found = raw.SymbolPlace(across, up, math.atan2(place.x[1], place.x[0]), PLAIN | mirrored)
        return raw.SYMBOL, _points([place.origin]), (16, 0, found.to_bytes()), _said(shape.name)

    def dimension(self, shape):
        """A dimension that the program works out again from its points."""
        kind, points, centre, radius, way = _kind_of(shape)
        look, (place, top) = shape.style, shape.points[-2:]
        height = math.dist(place, top)
        text = shape.text
        if text and _usual(text, kind, dimensions.measure_of(shape), look.places, look.zeros):
            text = ""
        upright = way if look.was else 0 if look.level else geometry.upright(way)
        was = look.was
        flags = (was.flags if was else LEVEL if look.level else ALONG) & ~NO_ZEROS | NO_ZEROS * (not look.zeros)
        gap, extension, arrow = look.sizes
        style = raw.DimensionStyle(
            flags,
            gap * height,
            extension * height,
            arrow * height,
            was.arrow_ratio if was else 2.5,
            was.scale if was else 1,
            was.fraction if was else 0,
            look.places,
            -1,
            was.tolerance_plus if was else 0,
            was.tolerance_minus if was else 0,
        )
        numbers = [value for point in points for value in point[:2]] + [0] * (10 - 2 * len(points))
        if kind in SIGNS:
            numbers[4:10] = *centre, 0, 0, radius, 0
        details = struct.pack(">BB11dBB", kind, 0, *numbers, radius, 0, len(points))
        letters = raw.TextStyle(look.font, height, height * look.ratio, upright, tables.GAP, look.slant, -1, 0, ROW)
        blocks = [(17, 0, style.to_bytes()), (19, 0, details), (11, 0, letters.to_bytes())]
        yield raw.DIMENSION, [*blocks, _said(text)] if text else blocks


def _directions(shape):
    """The fields of an ellipse, whose ends X-CAD has as directions from its middle, and whose first radius is longer."""
    (major, minor), turn = map(abs, shape.radii), shape.angle
    start, end = shape.start, shape.end
    if major < minor:
        major, minor, turn = minor, major, turn + math.pi / 2
        start, end = start - math.pi / 2, end - math.pi / 2
    whole = abs(end - start) >= math.tau * (1 - 1e-9)
    if whole:
        return major, minor, turn, 0, math.tau

    def way(angle):
        found = math.atan2(math.sin(angle) * minor, math.cos(angle) * major)
        return found + math.tau * round((angle - found) / math.tau)

    return major, minor, turn, *_above(way(start), way(end))


def _above(start, end):
    """The same angles, but not below 0, as X-CAD draws something else for those."""
    turns = max(0, math.ceil(-min(start, end) / math.tau)) * math.tau
    return start + turns, end + turns


# Dimensions.


class _Look:
    """How a dimension is written, with its sizes in heights of its letters."""

    def __init__(self, shape, drawn):
        was = shape.style if isinstance(shape.style, raw.DimensionStyle) else None
        letters = shape.text_style if was and isinstance(shape.text_style, raw.TextStyle) else None
        texts = [part for part in drawn if isinstance(part, Text)]
        text = texts[0] if len(texts) == 1 else None
        self.was, self.font = was, letters.font if letters else FONT
        self.height = letters.height if letters else text.height if text and not text.on_paper else 0
        self.ratio = letters.width / letters.height if letters and letters.height else PROPORTION
        self.slant = letters.slant if letters else 0
        self.angle = letters.angle if letters else 0
        size = self.height or 1
        self.sizes = (was.gap / size, was.extension / size, was.arrow_length / size) if was else (0.4, 0.7, 0.9)
        self.said = text.text if text else ""
        numbers = self.said.replace(",", ".").partition(".")[2]
        self.places = was.precision if was else len(list(itertools.takewhile(str.isdigit, numbers))) if self.said else 2
        self.zeros = not was.flags & NO_ZEROS if was else bool(self.said)
        self.level = bool(was.flags & LEVEL) if was else False
        self.place = None
        if text and not letters:
            length = text.length or tables.length_of(text.text) * (text.width or text.height * PROPORTION)
            along = {"left": 0.5, "centre": 0, "right": -0.5}[text.align] * length
            x, y = text.position[:2]
            self.place = x + along * math.cos(text.angle), y + along * math.sin(text.angle)
            self.level = abs(math.sin(text.angle)) < 1e-6


def _with_dimensions(original, same):
    """The drawing with the dimensions that X-CAD can have said the way that it says them."""

    def inside(item):
        if item.id in same:
            return item
        children = [inside(child) for child in item.children]
        alone = len(item.shapes) == 1 and isinstance(item.shapes[0], Dimension) and item.drawn != []
        if alone and (found := _as_ours(original, item, item.shapes[0])):
            return replace(item, shapes=[found], drawn=None, children=children)
        return replace(item, children=children) if children else item

    objects, symbols = ([inside(item) for item in some] for some in (original.objects, original.symbols))
    return replace(original, objects=objects, symbols=symbols)


def _as_ours(original, item, shape):
    """The same dimension with the place of its text and the top of that, or None if X-CAD can't have it."""
    measure = dimensions.measure_of(shape)
    if not measure or _numbers_in(item.drawn or ()) > 1:
        return None
    codes = {code: point[:2] for code, point in measure.points.items()}
    look = _Look(shape, item.drawn or ())
    if look.was and look.height:
        # It's already one of X-CAD's, so its own points are best.
        place = shape.points[-1][:2] if shape.kind not in ("diametric", "radial") else shape.points[0][:2]
        points, roles = [*shape.points, place, (place[0], place[1] + look.height)], (*shape.roles, "", "")
        return replace(shape, points=points, roles=roles, style=look)
    layer, view = original.layers.get(item.layer), original.views.get(item.view)
    scale = item.scale or layer and layer.scale or view and view.scale or 0
    if not scale:
        left, bottom, right, top = around(original)
        scale = max(1, max(right - left, top - bottom) / SHEETS[1][0])
    unit = drawing.UNITS.get(view and view.unit or original.unit, 1)
    height = look.height or FIGURES * scale / unit
    if measure.type in (dimensions.ROTATED, dimensions.ALIGNED):
        a, b = dimensions.line_of(measure)
        points, roles = [codes[13], codes[14], a, b], ("first", "second", "line", "line end")
        place = look.place or ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    elif measure.type in (dimensions.RADIUS, dimensions.DIAMETER):
        points = [codes[10], codes[15]]
        roles = ("centre", "edge") if measure.type == dimensions.RADIUS else ("far", "edge")
        place = look.place or codes[15]
    elif measure.type in (dimensions.ANGULAR, dimensions.THREE_POINT):
        middle, start, end = measure.arc
        on = codes[10] if measure.type == dimensions.THREE_POINT else codes.get(16, codes[14])
        radius = math.dist(middle, on)
        points = [(middle[0] + radius * math.cos(way), middle[1] + radius * math.sin(way)) for way in (start, end)]
        points, roles, place = [middle, *points, on], ("corner", "start", "end", "line"), on
    else:
        return None
    kind = "diameter" if measure.type == dimensions.DIAMETER else shape.kind if "centre" not in roles else "radius"
    points, roles = [*points, place, (place[0], place[1] + height)], (*roles, "", "")
    return Dimension(kind, points, 0, shape.text or look.said, shape.pen or Pen(), look, None, roles, layer=shape.layer)


def _numbers_in(drawn):
    return sum(isinstance(part, Text) for part in drawn)


def _kind_of(shape):
    """What kind X-CAD calls a dimension, its points, the middle and radius if it's round, and which way it goes."""
    if not isinstance(shape.style, _Look) or not (measure := dimensions.measure_of(shape)):
        return None
    codes, place = {code: point[:2] for code, point in measure.points.items()}, shape.points[-2][:2]
    if shape.style.was:
        kind, points = DIMENSIONS.index(shape.kind), shape.points[:-2]
        way = shape.style.angle
        return (kind, points[:1], points[1], shape.radius, way) if kind in SIGNS else (kind, points, None, 0, way)
    if measure.type in (dimensions.ROTATED, dimensions.ALIGNED):
        first, second = codes[13], codes[14]
        a, b = dimensions.line_of(measure)
        way = math.atan2(b[1] - a[1], b[0] - a[0])
        along = (place[0] - a[0]) * math.cos(way) + (place[1] - a[1]) * math.sin(way)
        on = a[0] + along * math.cos(way), a[1] + along * math.sin(way)
        across = math.atan2(second[1] - first[1], second[0] - first[0])
        for kind, size in ((raw.HORIZONTAL, math.sin(way)), (raw.VERTICAL, math.cos(way)), (raw.LINEAR, None)):
            if abs(math.sin(way - across) if size is None else size) < 1e-6:
                return kind, [first, second, on], None, 0, way
        return None
    if measure.type in (dimensions.RADIUS, dimensions.DIAMETER):
        one, edge = codes[10], codes[15]
        whole = measure.type == dimensions.DIAMETER
        centre = ((one[0] + edge[0]) / 2, (one[1] + edge[1]) / 2) if whole else one
        radius, way = math.dist(centre, edge), math.atan2(edge[1] - centre[1], edge[0] - centre[0])
        out = max(radius, math.dist(centre, place))
        end = centre[0] + out * math.cos(way), centre[1] + out * math.sin(way)
        return raw.DIAMETRIC if whole else raw.RADIAL, [end], centre, radius, way
    middle, start, end = measure.arc
    on = codes[10]
    radius = math.dist(middle, on)
    sides = [(middle[0] + radius * math.cos(way), middle[1] + radius * math.sin(way)) for way in (start, end)]
    return raw.ANGULAR, [middle, *sides, on], None, 0, math.atan2(on[1] - middle[1], on[0] - middle[0]) - math.pi / 2


def _usual(text, kind, measure, places, zeros):
    """Whether a text is only what X-CAD would write itself."""
    value = math.degrees(measure.value) if kind == raw.ANGULAR else measure.value
    said = f"{value:.{places}f}"
    said = said if zeros or "." not in said else said.rstrip("0").rstrip(".")
    plain = text.replace(",", ".").strip()
    return plain.removeprefix(SIGNS.get(kind, "")).strip().removesuffix("°" if kind == raw.ANGULAR else "") == said


# What X-CAD would have drawn, for new things in a drawing that has to keep that for the old ones.


def _strokes(shape, viewport, millimetre):
    """Lists of lines and areas in display units, each with its kind."""
    if isinstance(shape, (Marker, Reference)):
        points = shape.points if isinstance(shape, Marker) else [shape.place.origin]
        mark = next((number for number, name in MARKS.items() if name == getattr(shape, "kind", "")), 0)
        return [(raw.MARK, struct.pack(">2H", mark, len(points)) + _display(points, viewport))]
    if isinstance(shape, Area) and not (shape.fill.lines or shape.fill.marks or shape.fill.cover < SPARSE):
        edges = [_ring(points) for points in curves.boundaries(shape, 0.02 * millimetre) if len(points) > 2]
        return [(raw.FILLED, _lists(0, edges, viewport))] if edges else []
    if isinstance(shape, Dimension):
        height = math.dist(*shape.points[-2:])
        parts = dimensions.picture(dimensions.measure_of(shape), shape.text, height, shape.pen)
        return [found for part in parts for found in _strokes(part, viewport, millimetre)]
    if isinstance(shape, Area):
        shape = Lines(curves.boundaries(shape, 0.02 * millimetre), Pen())
    if isinstance(shape, Text):
        shape = tables.lines_of(shape)
    pen = shape.pen
    lines = curves.strokes(shape, 0.02 * millimetre)
    if any(pen.dashes):
        size = millimetre if pen.on_paper else 1
        lines = geometry.split_dashes(lines, [length * size for length in pen.dashes], geometry.MOST_CORNERS)
    style = max(1, round(pen.weight)) << 8 | STYLE_OF.get(pen.dots, 0)
    if pen.width and pen.filled:
        edges = [edge for points in lines if (edge := geometry.widen(points, pen.width))]
        return [(raw.FILLED, _lists(0, [edge], viewport)) for edge in edges]
    return [(raw.VECTORS, _lists(style, lines, viewport))] if lines else []


def _display(points, viewport):
    found = []
    for point in points:
        x = (point[0] + viewport.x_origin) * viewport.scale
        y = viewport.y_max - (point[1] + viewport.y_origin) * viewport.scale
        found += [min(0xFFFF, max(0, round(value) + 16384)) for value in (x, y)]
    return struct.pack(f">{len(found)}H", *found)


def _lists(style, lines, viewport):
    data = struct.pack(">3H", style, 0xFFFF, len(lines))
    for points in lines:
        shown = _display(points, viewport)
        length = sum(itertools.starmap(math.dist, itertools.pairwise(struct.iter_unpack(">2H", shown))))
        data += struct.pack(">2H", min(round(length), 0xFFFF), len(points) - 1) + shown
    return data


def _with_strokes(entity, strokes):
    if not strokes:
        return entity
    data = entity.data[:10] + struct.pack(">I", 1) + entity.data[14:] + struct.pack(">IBBI", 0, 0, 0, 1)
    for place, (kind, block) in enumerate(strokes, 1):
        data += struct.pack(">IBBI", place < len(strokes), kind, 0, len(block)) + block
    return replace(entity, data=data)
