"""Turns a DXF file into a general drawing."""

import itertools
import math
from dataclasses import replace

from oldcad.formats.dxf import hatches, layouts, looks, qcad, tables
from oldcad.formats.dxf import text as lettering
from oldcad.formats.dxf.document import real, whole
from oldcad.model.drawing import Attribute, Drawing, Layer, Object, Sheet, View
from oldcad.model.shapes import (
    BY_LAYER,
    BY_SYMBOL,
    Arc,
    Area,
    BSpline,
    Colour,
    Dimension,
    DimensionStyle,
    Ellipse,
    Fill,
    Line,
    Marker,
    Outline,
    Pen,
    Picture,
    Place,
    Reference,
    Rule,
    Spline,
    Text,
)
from oldcad.model.solids import SEAM, Extrusion, Mesh
from oldcad.shared import curves, dimensions, geometry, looking, one_sheet, styles, windows
from oldcad.shared.beside import NOT_HERE, linked
from oldcad.shared.facing import from_direction

PAPER = 0, 0, 0
MOST_COPIES = 10000  # of a symbol in one array
MOST_POINTS = 2000000
DOT = 0.35  # millimetres on paper for each dot of a line's weight
FURTHEST = 1e15
SILENT = {"VIEWPORT", "SEQEND", "VERTEX", "ENDBLK", "SECTION", "LIGHT", "SUN", "ACAD_PROXY_ENTITY_END", "ATTRIB"}
SPACES = "*MODEL_SPACE", "$MODEL_SPACE", "*PAPER_SPACE", "$PAPER_SPACE"
LINE_STEP = 5 / 3  # from one line of a text with several to the next, in heights
UNDER = 0.3  # how far some letters go under the line, in heights


def convert(document):
    return _Converter(document).run()


def _flat(points):
    """Points without their heights, if they're all at 0."""
    return [point[:2] for point in points] if not any(point[2] for point in points) else [tuple(p) for p in points]


def _axes(normal):
    """The place for things that were drawn on a tilted plane, by the rule that every DXF uses."""
    size = math.hypot(*normal)
    if not size:
        return None
    z = tuple(value / size for value in normal)
    if z[2] > 1 - 1e-12:
        return None
    x = (z[2], 0, -z[0]) if abs(z[0]) < 1 / 64 and abs(z[1]) < 1 / 64 else (-z[1], z[0], 0)
    size = math.hypot(*x)
    x = tuple(value / size for value in x)
    y = _cross(z, x)
    return Place((0, 0, 0), x, y, z)


def _cross(a, b):
    return a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]


class _Converter:
    def __init__(self, document):
        self.document = document
        self.numbers = {}  # of the layers
        self.blocks = {}  # the numbers of the symbols
        self.drawing = Drawing("DXF", [], paper=PAPER, palette=tables.COLOURS, source=document)
        self.next = 1
        self.points = 0
        self.lines = {}  # the dashes of each style
        self.layer_lines = {}
        self.layer_weights = {}
        self.styles = {}
        self.in_block = False

    def run(self):
        document, drawing = self.document, self.drawing
        if document.from_qcad:
            drawing.paper, drawing.palette = qcad.PAPER, qcad.COLOURS
        drawing.unit = self.unit()
        drawing.problem = document.problem
        if document.odd_lines:
            drawing.note("line-changed: A line of the file was out of place", count=document.odd_lines)
        self.scale = self.setting("$LTSCALE", 1) or 1
        self.read_tables()
        blocks = {}
        for block in document.blocks:
            name = block.text(2).upper()
            if name.startswith(SPACES):
                continue
            blocks.setdefault(name, block)
        self.bases = {name: block.point(10) for name, block in blocks.items()}
        self.filled = {name for name, block in blocks.items() if block.parts}
        for name in blocks:
            self.blocks[name] = self.number()
        for name, block in blocks.items():
            self.in_block = True
            symbol = Object(self.blocks[name], "block", name=block.text(2))
            if block.whole(70) & 4:
                drawing.note("object-lost: A drawing that this one is linked to isn't in the file")
            symbol.children = self.objects(block.parts)
            drawing.symbols.append(symbol)
        self.in_block = False
        self.break_circles()
        paper = [entity for entity in document.entities if entity.whole(67)]
        model = [entity for entity in document.entities if not entity.whole(67)]
        drawing.objects = self.objects(model)
        self.sheets(paper)
        if not self.numbers:
            self.layer("0")
        self.look_at()
        return drawing

    def sheets(self, paper):
        """The paper, with windows on the drawing and what else is there."""
        drawing = self.drawing
        for layout in layouts.layouts(self.document, paper):
            low, size, unit = layouts.paper_of(self.document, layout)
            place = len(drawing.sheets)
            drawing.sheets.append(Sheet(layout.name, size, unit or windows.paper_unit(drawing.unit, size)))
            if layout.active and not int(self.setting("$TILEMODE", 1)):
                drawing.in_front = place
            elif not place:
                drawing.in_front = None
            itself = max(drawing.views, default=0) + 1
            origin = tuple(-edge for edge in low)
            drawing.views[itself] = View(unit=drawing.sheets[place].unit, origin=origin, sheet=place)
            for entity in layout.entities:
                found = layouts.window_of(entity, layout)
                if found and not found.itself and min(found.size) > 0:
                    drawing.objects.append(replace(self.frame(found), view=itself))
                    self.window(found, place, low)
            objects = self.objects([part for part in layout.entities if part.kind != "VIEWPORT"])
            drawing.objects += [replace(item, view=itself) for item in objects]
        if drawing.sheets and drawing.front is None and not drawing.has_model:
            drawing.in_front = 0
        elif drawing.front and one_sheet.shows_little(drawing):
            # TurboCAD writes what it has on one page as a drawing, with only its windows on the paper.
            drawing.in_front = None
            drawing.note("place-info: The paper only shows a little of the drawing, so that's in front")

    def frame(self, found):
        """The edge of a window, which is on a layer as any other line is."""
        entity = found.entity
        layer = self.layer(entity.text(8, "0") or "0")
        (x, y), (wide, high) = found.centre, (length / 2 for length in found.size)
        corners = [(x - wide, y - high), (x + wide, y - high), (x + wide, y + high), (x - wide, y + high)]
        return Object(self.number(), "viewport", layer, shapes=[Line(corners, self.pen(entity, layer), True)])

    def window(self, found, place, low):
        centre = tuple(at - edge for at, edge in zip(found.centre, low, strict=True))
        if not found.shown > 0:
            self.drawing.note(
                "view-lost: A window on the paper has nothing in it, as the file doesn't say what it shows"
            )
            return
        view = windows.window(
            self.drawing, place, centre, found.size, found.shown, found.middle, found.turn, open=found.open
        )
        self.drawing.views[max(self.drawing.views) + 1] = view
        if found.entity.has(331) or found.entity.has(341):
            self.drawing.note("view-changed: A layer that's only hidden in one window shows in it")

    def look_at(self):
        """The views with names, and what the first window showed."""
        for entity in self.document.tables.get("VIEW", []):
            if not entity.whole(70) & 1:  # or it's of the paper
                box = looking.round_middle(entity.point(10), (entity.number(41), entity.number(40)))
                self.seen(entity, entity.text(2), box, (11, 12, 50), False)
        for entity in self.document.tables.get("VPORT", []):
            if entity.text(2).upper() == "*ACTIVE":
                high = entity.number(40)
                box = looking.round_middle(entity.point(12), (high * entity.number(41, 1), high))
                self.seen(entity, "", box, (16, 17, 51), True)
                break

    def seen(self, entity, name, box, codes, last):
        direction, target, twist = codes
        towards, look = entity.point(direction), entity.point(target)
        turn = from_direction(towards if any(towards) else (0, 0, 1), math.radians(entity.number(twist)), look)
        places = zip((*turn.origin, *turn.x, *turn.y), (0, 0, 0, 1, 0, 0, 0, 1, 0), strict=True)
        flat = all(abs(a - b) < 1e-9 for a, b in places)
        looking.add(self.drawing, name, box, last, turn=None if flat else turn)

    def number(self):
        self.next += 1
        return self.next - 1

    def setting(self, name, default=0.0):
        return real(self.document.setting(name, default=default), default)

    def unit(self):
        found = tables.UNIT_NAMES.get(int(self.setting("$INSUNITS")), "")
        if not found and self.document.unit in tables.UNITS:
            return self.document.unit
        # Feet and inches are only ever written for a drawing in inches.
        return found or ("in" if int(self.setting("$LUNITS")) in (3, 4) else "")

    def read_tables(self):
        for entity in self.document.tables.get("LTYPE", ()):
            lengths = [value for value in map(real, _all(entity, 49))]
            self.lines[entity.text(2).upper()] = hatches.dashes(lengths)
        for entity in self.document.tables.get("STYLE", ()):
            self.styles[entity.text(2).upper()] = entity
        for entity in self.document.tables.get("LAYER", ()):
            if entity.kind != "LAYER":
                continue
            number = self.layer(entity.text(2))
            layer = self.drawing.layers[number]
            colour = entity.whole(62, tables.WHITE)
            layer.visible = layer.was_visible = colour >= 0 and not entity.whole(70) & 1
            layer.colour = self.colour(entity, abs(colour) if 0 < abs(colour) < 256 else tables.WHITE)
            if self.document.from_qcad:
                layer.colour = qcad.colour(colour if 0 <= colour < len(qcad.COLOURS) else 0)
            self.layer_lines[number] = self.lines.get(entity.text(6).upper(), ())
            self.layer_weights[number] = weight = entity.whole(370, -3)
            layer.locked = bool(entity.whole(70) & 4)
            layer.printed = entity.whole(290, 1) != 0
            dashes = tuple(abs(length * self.scale) for length in self.layer_lines[number])
            if dashes or weight > 0:
                layer.pen = Pen(_dots(weight), dashes=dashes)
        for entity in self.document.tables.get("DIMSTYLE", ()):
            if entity.kind == "DIMSTYLE":
                style = looks.style(entity, self.setting)
                self.drawing.dimension_styles[style.name] = style

    def layer(self, name):
        """The number of a layer, which doesn't need to be in the table."""
        key = name.upper()
        if key not in self.numbers:
            number = self.numbers[key] = len(self.numbers) + 1
            colour = Colour(tables.WHITE, tables.COLOURS[tables.WHITE])
            colour = qcad.colour(0) if self.document.from_qcad else colour
            self.drawing.layers[number] = Layer(number, colour, lettering.letters(name))
        return self.numbers[key]

    @staticmethod
    def colour(entity, number):
        if entity.has(420):
            rgb = entity.whole(420) & 0xFFFFFF
            return Colour(rgb=(rgb >> 16, rgb >> 8 & 255, rgb & 255))
        if number == tables.BY_BLOCK:
            return BY_SYMBOL
        return Colour(number, tables.COLOURS[number]) if 0 < number < 256 else BY_LAYER

    def pen(self, entity, layer):
        if self.document.from_qcad:
            return qcad.pen(entity)
        name = entity.text(6).upper()
        dashes = self.layer_lines.get(layer, ()) if name in ("", "BYLAYER") else self.lines.get(name, ())
        size = self.scale * (entity.number(48, 1) or 1)
        weight = entity.whole(370, -1)
        by_layer = weight == -1 and name in ("", "BYLAYER") and self.drawing.layers[layer].pen is not None
        weight = self.layer_weights.get(layer, -3) if weight == -1 else weight
        return Pen(
            _dots(weight),
            by_layer=by_layer,
            dashes=tuple(abs(length * size) for length in dashes),
            colour=self.colour(entity, abs(entity.whole(62, tables.BY_LAYER))),
        )

    def objects(self, entities):
        found, faces = [], []
        for entity in entities:
            if entity.kind == "3DFACE":
                look = entity.text(8).upper(), entity.whole(62, 256), entity.get(420)
                if faces and faces[0][0] != look:
                    found += self.faces([face for _, face in faces])
                    faces = []
                faces.append((look, entity))
                continue
            found += self.faces([face for _, face in faces])
            faces = []
            found += self.object(entity)
        return found + self.faces([face for _, face in faces])

    def object(self, entity):
        if entity.kind in SILENT:
            return []
        make = getattr(self, "read_" + KINDS.get(entity.kind, entity.kind.lower()), None)
        if not make or not entity.kind.isascii():
            self.drawing.note(f"object-lost: {entity.kind[:40]} isn't something that oldcad reads, so it was left out")
            return []
        layer = self.layer(entity.text(8, "0") or "0")
        item = Object(0, entity.kind.lower(), layer, visible=entity.whole(60) != 1)
        if self.in_block and (entity.text(8) or "0") == "0":
            item.layer = None  # which is the layer of whatever has the symbol
        pen = self.pen(entity, layer)
        try:
            shapes = make(entity, item, pen)
        except (IndexError, ValueError, ZeroDivisionError, OverflowError):
            shapes = None
        if not shapes or not _sound(shapes):
            self.drawing.note(f"object-lost: {entity.kind[:40]} with something wrong in it was left out")
            return []
        self.points += sum(len(getattr(shape, "points", ())) for shape in shapes)
        if self.points > MOST_POINTS:
            self.drawing.problem = self.drawing.problem or "There's too much in the file to read all of it"
            return []
        item.id = self.number()
        item.shapes = shapes
        return [item]

    def tilt(self, entity, item):
        item.place = _axes(entity.point(210, (0.0, 0.0, 1.0)))

    def height(self, entity):
        """How far something stands up from the paper."""
        return 0 if self.document.from_qcad else entity.number(39)

    def thick(self, entity, shapes):
        """Lines that stand up from the paper."""
        height = self.height(entity)
        if not height:
            return shapes
        return [Extrusion(shape, (0, 0, height), shape.pen, self.see_none()) for shape in shapes]

    @staticmethod
    def see_none():
        """A fill the colour of the paper, that hides what's behind it."""
        return Fill(Colour(rgb=PAPER))

    # Each of these gives the shapes for a kind of entity, or nothing if there's something wrong with it.

    def read_line(self, entity, item, pen):
        points = _flat([entity.point(10), entity.point(11, entity.point(10))])
        line = Line(points, pen)
        if height := self.height(entity):
            normal = entity.point(210, (0.0, 0.0, 1.0))
            size = math.hypot(*normal) or 1
            return [Extrusion(line, tuple(value / size * height for value in normal), pen, self.see_none())]
        return [line]

    def read_image(self, entity, item, pen):
        """A picture, whose file is in the list of those. Its own axes are as long as a pixel."""
        found = self.document.pictures.get(entity.text(340).strip().upper())
        name = found.text(1) if found else ""
        (wide, high), x, y = entity.point(13)[:2], entity.point(11), entity.point(12)
        if not (wide > 0 and high > 0 and any(x) and any(y)):
            return None
        if entity.whole(280) and len(entity.points(14)) > 2:
            self.drawing.note("picture-changed: A picture that was cut to a shape is whole")
        place = Place(entity.point(10), tuple(value * wide for value in x), tuple(value * high for value in y))
        data = linked(self.document.beside, name) or b""
        if not data:
            self.drawing.note(NOT_HERE)
        return [Picture(place, data, name)]

    def read_point(self, entity, item, pen):
        return [Marker("point", _flat([entity.point(10)]))]

    def read_circle(self, entity, item, pen):
        return self.round(entity, item, pen, 0, math.tau)

    def read_arc(self, entity, item, pen):
        start, end = (math.radians(entity.number(code) % 360) for code in (50, 51))
        return self.round(entity, item, pen, start, end if end > start else end + math.tau)

    def round(self, entity, item, pen, start, end):
        radius = abs(entity.number(40))
        if not radius:
            return None
        self.tilt(entity, item)
        (centre,) = _flat([entity.point(10)])
        return self.thick(entity, [Arc(centre, radius, start, end, pen)])

    def read_ellipse(self, entity, item, pen):
        centre, long, ratio = entity.point(10), entity.point(11), abs(entity.number(40, 1))
        start, end = entity.number(41), entity.number(42, math.tau)
        across = math.hypot(*long)
        if not across or not ratio:
            return None
        if end <= start:
            end += math.tau
        end = min(end, start + math.tau)
        radii, normal = (across, across * ratio), entity.point(210, (0.0, 0.0, 1.0))
        size = math.hypot(*normal) or 1
        z = tuple(value / size for value in normal)
        if not long[2] and z[2] > 1 - 1e-9:
            return [Ellipse(_flat([centre])[0], radii, math.atan2(long[1], long[0]), start, end, pen)]
        x = tuple(value / across for value in long)
        item.place = Place(centre, x, _cross(z, x), z)
        return [Ellipse((0, 0), radii, 0, start, end, pen)]

    def read_spline(self, entity, item, pen):
        points, fits = entity.points(10), entity.points(11)
        if len(points) < 2:
            if len(fits) < 2:
                return None
            return [Spline(_flat(fits), pen)] if not any(point[2] for point in fits) else [Line(fits, pen)]
        degree = min(max(1, entity.whole(71, 3)), len(points) - 1)
        knots, weights = (tuple(map(real, _all(entity, code))) for code in (40, 41))
        if len(knots) != len(points) + degree + 1 or any(b < a for a, b in itertools.pairwise(knots)):
            knots = (0,) * (degree + 1) + tuple(range(1, len(points) - degree)) + (len(points) - degree,) * (degree + 1)
        weights = weights if len(weights) == len(points) and min(weights) > 0 and len(set(weights)) > 1 else ()
        return [BSpline(_flat(points), pen, degree, knots, weights)]

    def read_lwpolyline(self, entity, item, pen):
        corners = []
        for code, value in entity.tags:
            if code == 10:
                corners.append({10: real(value)})
            elif corners and code in (20, 40, 41, 42):
                corners[-1][code] = real(value)
        height, width = entity.number(38), entity.number(43)
        corners = [
            ((corner[10], corner.get(20, 0.0), height), corner.get(42, 0), corner.get(40, width), corner.get(41, width))
            for corner in corners
        ]
        self.tilt(entity, item)
        return self.polyline(entity, corners, bool(entity.whole(70) & 1), pen)

    def read_polyline(self, entity, item, pen):
        flags, vertices = entity.whole(70), entity.parts
        if flags & 64:
            return self.polyface(vertices, pen)
        points = [vertex.point(10) for vertex in vertices]
        if flags & 16:
            return self.net(entity, vertices, points, flags, pen)
        # The corners that a smooth line was made from are beside the ones that it goes through.
        shown = [not vertex.whole(70) & 16 for vertex in vertices]
        if not any(shown):
            shown = [True] * len(vertices)
        if flags & 8:
            points = _flat([point for point, show in zip(points, shown, strict=True) if show])
            return [Line(points, pen, bool(flags & 1))] if len(points) > 1 else None
        height = entity.point(10)[2]
        first, last = entity.number(40), entity.number(41)
        corners = [
            ((x, y, z or height), vertex.number(42), vertex.number(40, first), vertex.number(41, last))
            for (x, y, z), vertex, show in zip(points, vertices, shown, strict=True)
            if show
        ]
        self.tilt(entity, item)
        return self.polyline(entity, corners, bool(flags & 1), pen)

    def polyline(self, entity, corners, closed, pen):
        """A line with corners that can bulge, and sides that can be wide or have a different width at each end."""
        if len(corners) < 2:
            return None
        points = _flat([corner[0] for corner in corners])
        corners = [(point, *corner[1:]) for point, corner in zip(points, corners, strict=True)]
        pairs = list(zip(corners, corners[1:] + corners[:1], strict=True))[: None if closed else -1]
        widths = {abs(width) for corner, _ in pairs for width in corner[2:]}
        if len(widths) == 1:
            pen = replace(pen, width=widths.pop())
            if not any(corner[1] for corner, _ in pairs):
                return self.thick(entity, [Line(points, pen, closed)])
            sides = [hatches.bulged(a[0], b[0], a[1], pen) for a, b in pairs if a[0] != b[0] or a[1]]
            shapes = sides if len(sides) == 1 else [Outline(sides, pen, closed)]
            return self.thick(entity, shapes) if sides else None
        found = []
        for (a, bulge, start, end), (b, *_) in pairs:
            start, end = abs(start), abs(end)
            side = hatches.bulged(a, b, bulge, replace(pen, width=start if start == end else 0))
            if start == end:
                found.append(side)
            elif edge := _tapered(side, start, end):
                found.append(Area([edge], Fill(pen.colour)))
        return found

    def net(self, entity, vertices, points, flags, pen):
        """A mesh whose corners are in rows."""
        rows, columns = entity.whole(71), entity.whole(72)
        if any(vertex.whole(70) & 8 for vertex in vertices) and entity.whole(73) and entity.whole(74):
            rows, columns = entity.whole(73), entity.whole(74)
            points = [point for point, vertex in zip(points, vertices, strict=True) if vertex.whole(70) & 8]
        if rows < 2 or columns < 1 or rows * columns > len(points):
            return None
        points = points[: rows * columns]
        faces = []
        for row in range(rows if flags & 1 else rows - 1):
            for column in range(columns if flags & 32 else columns - 1):
                along, up = (column + 1) % columns, (row + 1) % rows
                corners = (row, column), (row, along), (up, along), (up, column)
                faces.append([a * columns + b for a, b in corners])
        return self.mesh(points, faces, [], pen)

    def polyface(self, vertices, pen):
        points = [vertex.point(10) for vertex in vertices if vertex.whole(70) & 64]
        faces, hidden = [], False
        for vertex in vertices:
            if vertex.whole(70) & 64:
                continue
            corners = [vertex.whole(code) for code in (71, 72, 73, 74)]
            corners = [number for number in corners if number and abs(number) <= len(points)]
            hidden |= any(number < 0 for number in corners)
            faces.append([abs(number) - 1 for number in corners])
        return self.mesh(points, faces, hidden, pen)

    def mesh(self, points, faces, hidden, pen):
        """Faces that share corners. Any with the same corner twice have it once."""
        numbers, kept = {}, []
        for face in faces:
            corners = [numbers.setdefault(points[place], len(numbers)) for place in face]
            corners = [
                here for here, before in zip(corners, [corners[-1:] and corners[-1], *corners]) if here != before
            ]
            if len(corners) > 2:
                kept.append(corners)
        if not kept:
            return None
        pen = replace(pen, dashes=())
        if len({point[2] for point in numbers}) == 1:
            # It's flat, so it's a drawing and not a solid.
            corners = list(numbers)
            return [Line(_flat([corners[place] for place in face]), pen, True) for face in kept]
        return [Mesh(list(numbers), kept, pen, self.see_none(), SEAM if hidden else 0)]

    def faces(self, entities):
        """Faces that follow each other and look the same, as one object."""
        if not entities:
            return []
        points, faces, hidden, sides = [], [], False, []
        for entity in entities:
            corners = [entity.point(code) for code in (10, 11, 12)]
            corners.append(entity.point(13, corners[2]))
            flags = entity.whole(70)
            hidden |= bool(flags & 15)
            faces.append(range(len(points), len(points) + 4))
            sides += [[a, b] for place, (a, b) in enumerate(zip(corners, corners[1:] + corners[:1], strict=True))
                      if a != b and not flags >> place & 1]  # fmt: skip
            points += corners
        first = entities[0]
        layer = self.layer(first.text(8, "0") or "0")
        pen = self.pen(first, layer)
        if len({point[2] for point in points}) == 1 and hidden:
            shapes = [Line(_flat(side), replace(pen, dashes=())) for side in sides]
        else:
            shapes = self.mesh(points, faces, hidden, pen)
        if not shapes or not _sound(shapes):
            self.drawing.note("solid-lost: 3DFACE with something wrong in it was left out", count=len(entities))
            return []
        inherits = self.in_block and (first.text(8) or "0") == "0"
        return [Object(self.number(), "3dface", None if inherits else layer, shapes=shapes)]

    def read_solid(self, entity, item, pen):
        a, b, c = (entity.point(code) for code in (10, 11, 12))
        d = entity.point(13, c)
        self.tilt(entity, item)
        corners = [a, b, d, c]  # it zigzags
        corners = [point for point, before in zip(corners, [corners[-1], *corners]) if point != before]
        if len(corners) < 3:
            return [Line(_flat([a, max((b, c, d), key=lambda point: math.dist(a, point))]), pen)]
        if entity.number(39):
            return self.thick(entity, [Line(_flat(corners), replace(pen, dashes=()), True)])
        return [Area([_flat(corners)], Fill(pen.colour))]

    def read_text(self, entity, item, pen):
        if entity.kind == "ATTDEF":
            if self.in_block and not entity.whole(70) & 2:
                return [Marker("attribute", _flat([entity.point(10)]))]
            value = str(entity.get(1 if entity.whole(70) & 2 else 2, ""))
        else:
            value = str(entity.get(1, ""))
        self.tilt(entity, item)
        shape = self.text(entity, value, pen, 73 if entity.kind == "TEXT" else 74)
        # A text with nothing in it is no loss, and some programs write them.
        return [shape] if shape else [Marker("empty text", _flat([entity.point(10)]))]

    def text(self, entity, value, pen, up_code):
        text, underlined = lettering.plain(value)
        height = abs(entity.number(40)) or 1
        style = self.styles.get(entity.text(7).upper())
        size = abs(entity.number(41, style.number(41, 1) if style else 1)) or 1
        angle, across, up = math.radians(entity.number(50)), entity.whole(72), entity.whole(up_code)
        if not text.strip():
            return None
        start, end = entity.point(10), entity.point(11, entity.point(10))
        length = dimensions.length_of(text) * height * size
        position, align = start, "left"
        if across in (3, 5):
            if span := math.dist(start[:2], end[:2]):
                angle, length = math.atan2(end[1] - start[1], end[0] - start[0]), span
        elif across or up:
            position = end if entity.has(11) else start
            align = {1: "centre", 2: "right", 4: "centre"}.get(across, "left")
        down = 0.5 if across == 4 or up == 2 else 1 if up == 3 else -UNDER if up == 1 else 0
        mirrored, flags = False, entity.whole(71)
        if flags & 6:
            # Upside down and backwards is only turned round.
            mirrored = flags & 6 != 6
            angle += math.pi if flags & 2 else 0
            down = -down if flags & 4 else down
        down *= height
        x, y, z = position
        position = x + down * math.sin(angle), y - down * math.cos(angle), z
        slant = math.radians(entity.number(51))
        found = Text(
            _flat([position])[0],
            text,
            self.font(style),
            height,
            dimensions.LETTER * height * size,
            angle,
            slant if abs(slant) < 1.5 else 0,
            align,
            mirrored=mirrored,
            underlined=underlined,
            bold=bool(self.family(style)),
            pen=replace(pen, dashes=(), weight=1),
            length=length,
        )
        return qcad.styled(found, entity.text(7)) if self.document.from_qcad else found

    @staticmethod
    def family(style):
        """The name of the Windows font that AutoCAD adds to a style, if it's a bold one, or else nothing."""
        app, family = "", ""
        for code, value in style.tags if style else ():
            if code == 1001:
                app = str(value).upper()
            elif code == 1000 and app == tables.AUTOCAD:
                family = str(value)
            elif code == 1071 and app == tables.AUTOCAD and whole(value) & tables.BOLD:
                return family or tables.BOLD_FONT
        return ""

    def font(self, style):
        if not style:
            return ""
        if family := self.family(style):
            return family
        name = style.text(3).replace("\\", "/").rpartition("/")[2]
        name = name.rpartition(".")[0] or name
        if name.lower() not in ("", "txt"):
            return name
        return "" if style.text(2).upper() == "STANDARD" else style.text(2)

    def read_mtext(self, entity, item, pen):
        value = "".join(str(value) for code, value in entity.tags if code == 3) + str(entity.get(1, ""))
        found = lettering.paragraphs(value)
        if not found.text.strip():
            return [Marker("empty text", _flat([entity.point(10)]))]
        height = abs(entity.number(40)) or 1
        # A height without an x is a real one, and it's for all of the text if it's at the start.
        height = found.height or height
        style = self.styles.get(entity.text(7).upper())
        size = abs(style.number(41, 1)) or 1 if style else 1
        lines = _wrapped(found.text, abs(entity.number(41)) / (height * size))
        place = min(max(entity.whole(71, 1), 1), 9) - 1
        angle = math.radians(entity.number(50))
        for code, _ in entity.tags:
            if code == 11:
                way = entity.point(11)
                angle = math.atan2(way[1], way[0])
            elif code == 50:
                angle = math.radians(entity.number(50))
        step = LINE_STEP * (abs(entity.number(44, 1)) or 1)
        deep = (len(lines) - 1) * step
        down = (1, (1 - deep) / 2, -deep)[place // 3] * height
        x, y, z = entity.point(10)
        normal = entity.point(210, (0.0, 0.0, 1.0))
        if normal[2] <= 0 or any(normal[:2]):
            self.tilt(entity, item)
            if item.place:  # it's in the place of the drawing, unlike other texts
                x, y, z = (sum(a * b for a, b in zip((x, y, z), axis, strict=True))
                           for axis in (item.place.x, item.place.y, item.place.z))  # fmt: skip
        position = x + down * math.sin(angle), y - down * math.cos(angle), z
        length = max(map(dimensions.length_of, lines)) * height * size
        return [
            Text(
                _flat([position])[0],
                "\n".join(lines),
                found.font or self.font(style),
                height,
                dimensions.LETTER * height * size,
                angle,
                align=("left", "centre", "right")[place % 3],
                line_spacing=step,
                underlined=found.underlined,
                bold=found.bold if found.font else bool(self.family(style)),
                pen=replace(pen, dashes=(), weight=1),
                length=length,
            )
        ]

    def read_insert(self, entity, item, pen):
        name = entity.text(2)
        target = self.blocks.get(name.upper())
        x, y, z = entity.point(10)
        across, up, high = (entity.number(code, 1) or 1 for code in (41, 42, 43))
        angle = math.radians(entity.number(50))
        cos, sin = math.cos(angle), math.sin(angle)
        base = self.bases.get(name.upper(), (0, 0, 0))
        place = Place((x, y, z), (cos * across, sin * across, 0), (-sin * up, cos * up, 0), (0, 0, high))
        place = replace(place, origin=place.point(tuple(-value for value in base)))
        if tilt := _axes(entity.point(210, (0.0, 0.0, 1.0))):
            place = place.inside(tilt)
        if target is None:
            self.drawing.note("symbol-lost: A symbol isn't in the file")
        columns, rows = (max(1, entity.whole(code, 1)) for code in (70, 71))
        if columns * rows > MOST_COPIES:
            self.drawing.note("symbol-lost: Some of the copies of a symbol were left out")
            rows = max(1, MOST_COPIES // columns)
            columns = min(columns, MOST_COPIES)
        shapes = []
        for row in range(rows):
            for column in range(columns):
                step = column * entity.number(44), row * entity.number(45)
                step = step[0] * cos - step[1] * sin, step[0] * sin + step[1] * cos, 0
                step = tilt.direction(step) if tilt else step
                origin = tuple(a + b for a, b in zip(place.origin, step, strict=True))
                shapes.append(Reference(lettering.letters(name), replace(place, origin=origin), target, pen.colour))
        for part in entity.parts:
            if part.kind != "ATTRIB":
                continue
            value = str(part.get(1, ""))
            item.attributes[part.text(2)] = Attribute(lettering.plain(value)[0])
            layer = self.layer(part.text(8, "0") or "0")
            written = self.text(part, value, self.pen(part, layer), 74)
            if written and not part.whole(70) & 1:
                if turned := _axes(part.point(210, (0.0, 0.0, 1.0))):
                    written = curves.moved(written, turned, 1)
                shapes.append(replace(written, layer=layer))
        return shapes

    def read_hatch(self, entity, item, pen):
        if self.document.from_qcad:
            return self.qcad_hatch(entity, pen)
        edges, place = hatches.edges(entity, pen)
        if not edges:
            return None
        self.tilt(entity, item)
        height = entity.point(10)[2]
        if height:
            tilt = item.place or Place()
            item.place = replace(tilt, origin=tilt.point((0, 0, height)))
        thin = replace(pen, dashes=(), by_layer=False)
        lines = hatches.families(entity.tags[place:], thin)
        if entity.whole(70) or not lines and entity.whole(450):
            return [Area(edges, Fill(pen.colour))]
        if not lines:
            lines = [Rule(math.radians(entity.number(52)) + math.pi / 4, 0.125 * (entity.number(41) or 1), thin)]
            self.drawing.note("fill-lost: A hatch without its pattern has plain lines")
        return [Area(edges, Fill(pen.colour, rules=tuple(lines)))]

    def qcad_hatch(self, entity, pen):
        """One that has the name of its pattern but not its lines, and says that every arc is clockwise when none is."""
        tags = [(code, 1 if code == 73 else value) for code, value in entity.tags]
        edges, _ = hatches.edges(replace(entity, tags=tags), pen)
        if not edges:
            return None
        lines, known = qcad.hatch(entity, edges, replace(pen, dashes=()))
        if not known:
            self.drawing.note("fill-lost: A hatch without its pattern has plain lines")
        return [lines]

    def read_dimension(self, entity, item, pen):
        type_ = entity.whole(70)
        if type_ & 15 == 7 and entity.has(13) and entity.has(14):
            # Not a real kind, but the first QCad has it for an arrow.
            size = self.setting("$DIMASZ", 3) if self.document.from_qcad else 0
            points = _flat([entity.point(13), entity.point(14)])
            return [Line(points, pen, ends=("", "arrow"), end_sizes=(0, abs(size)))]
        measure = _measure(entity, type_)
        if self.document.from_qcad and measure:
            return self.qcad_dimension(entity, item, pen, measure)
        name = entity.text(2).upper()
        text, _ = lettering.plain(str(entity.get(1, "")).strip())
        text = "" if text == "<>" else lettering.paragraphs(text).text
        block = self.blocks.get(name)
        filled = name in self.filled
        if block is None or not filled:
            size = self.setting("$DIMTXT", 0.18) * (self.setting("$DIMSCALE", 1) or 1) or 1
            middle = entity.point(11)[:2] if entity.has(11) else None
            item.drawn = dimensions.picture(measure, text, size, pen, middle) if measure else []
            self.drawing.note("dimension-changed: The picture of a dimension isn't in the file, so it was made")
            item.worked_out = True
        else:
            item.drawn = [Reference(name, Place(), block, pen.colour)]
        if not measure:
            return item.drawn or None
        self.tilt(entity, item)
        if item.place and block is not None and filled:
            # The picture is where it's seen, and not on the plane that it was measured on.
            item.place = None
        return [self.dimension(entity, pen, measure, text)]

    def qcad_dimension(self, entity, item, pen, measure):
        """One that never has a picture in the file, and has its text in three parts."""
        end = None
        if measure.type == dimensions.RADIUS:
            end, measure = measure.points[15][:2], qcad.measured(entity, measure)
        value = str(entity.get(1, "")).strip()
        rounding, places = self.setting("$DIMRND", 0.01), int(self.setting("$DIMADEC", 2))
        label, upper, lower = qcad.wording(value, measure, rounding, places)
        sizes = [abs(self.setting(name, usual)) for name, usual in qcad.SIZES.items()]
        *lines, written = qcad.picture(measure, label, (sizes[0] or 5, *sizes[1:]), pen, end) or [None]
        item.drawn = [*lines, *qcad.with_tolerances(written, upper, lower)] if written else []
        item.worked_out = True
        text = f"{label} {'/'.join(filter(None, (upper, lower)))}" if upper or lower else label
        return [self.dimension(entity, pen, measure, text if value.strip(";") else "")]

    def dimension(self, entity, pen, measure, text):
        codes = list(measure.points)
        flat = replace(measure, points=dict(zip(codes, _flat(list(measure.points.values())), strict=True)))
        known, name = self.drawing.dimension_styles, lettering.letters(entity.text(3))
        style = known.get(name) or DimensionStyle(name, on_paper=False)
        return styles.dimension_of(flat, text, replace(pen, dashes=(), by_layer=False), style)

    def read_leader(self, entity, item, pen):
        points = _flat(entity.points(10))
        if len(points) < 2:
            return None
        if entity.whole(72) == 1 and len(points) > 2 and len(points[0]) == 2:
            line = Spline(points, pen)
            return [line, Line(points[:2][::-1], replace(pen, dashes=()), ends=("", "arrow"))]
        return [Line(points, pen, ends=("arrow" if entity.whole(71, 1) else "", ""))]

    def read_acad_table(self, entity, item, pen):
        return self.read_insert(entity, item, pen)

    def break_circles(self):
        """Leave out any symbol that has itself inside it."""
        known = {symbol.id: symbol for symbol in self.drawing.symbols}
        done, doing = set(), set()
        for start in known:
            stack = [(start, None)]
            while stack:
                number, inside = stack.pop()
                if inside == "done":
                    doing.discard(number)
                    done.add(number)
                    continue
                if number in done:
                    continue
                doing.add(number)
                stack.append((number, "done"))
                for item in known[number].children:
                    for shapes in (item.shapes, item.drawn or []):
                        for shape in list(shapes):
                            if isinstance(shape, Reference) and shape.target in doing:
                                shapes.remove(shape)
                                self.drawing.note("symbol-lost: A symbol that has itself in it was left out")
                            elif isinstance(shape, Reference) and shape.target in known:
                                stack.append((shape.target, None))


KINDS = {"3DLINE": "line", "TRACE": "solid", "ATTDEF": "text"}


def _all(entity, code):
    return [value for found, value in entity.tags if found == code]


def _sound(shapes):
    """Whether everything is somewhere sensible."""
    for shape in shapes:
        numbers = []
        for point in shape.places if isinstance(shape, Dimension) else getattr(shape, "points", ()):
            numbers += point
        for name in ("centre", "position"):
            numbers += getattr(shape, name, None) or ()
        numbers += [getattr(shape, name, 0) for name in ("radius", "height", "width", "length")]
        if isinstance(shape, (Picture, Reference)):
            numbers += [*shape.place.origin, *shape.place.x, *shape.place.y]
        if not all(abs(value) < FURTHEST for value in numbers):
            return False
    return True


def _tapered(side, start, end):
    """The outline of a line that's wider at one end, or None if it doesn't go anywhere."""
    if isinstance(side, Arc):
        turn = side.end - side.start
        steps = max(2, math.ceil(abs(turn) / 0.1))
        points = geometry.flatten_ellipse(
            side.centre[:2], (side.radius,) * 2, 0, side.start, side.end, side.radius / 1e4
        )
        steps = len(points) - 1
    else:
        points, steps = [point[:2] for point in side.points], 1
    points = [points[0], *(b for a, b in itertools.pairwise(points) if a != b)]
    steps = len(points) - 1
    if not steps:
        return None
    left, right = [], []
    unit = geometry.offset(points, 1)
    for place, (point, out) in enumerate(zip(points, unit, strict=True)):
        half = (start + (end - start) * place / steps) / 2
        x, y = (out[0] - point[0]) * half, (out[1] - point[1]) * half
        left.append((point[0] + x, point[1] + y))
        right.append((point[0] - x, point[1] - y))
    return [*left, *reversed(right)]


def _wrapped(text, width):
    """Lines that are broken where they'd be too long."""
    found = []
    for line in text.split("\n"):
        if width <= 0 or dimensions.length_of(line) <= 1.3 * width:
            found.append(line)
            continue
        current = ""
        for word in line.split(" "):
            longer = f"{current} {word}" if current else word
            if current and dimensions.length_of(longer) > width:
                found.append(current)
                longer = word
            current = longer
        found.append(current)
    return found


def _dots(weight):
    """How many dots across a line is, from hundredths of a millimetre."""
    return max(1, round(weight / 100 / DOT)) if weight > 0 else 1


def _measure(entity, type_):
    """What a dimension measures, or None if some of its points aren't there."""
    kind, points = type_ & 7, {}
    needed = {0: (13, 14, 10), 1: (13, 14, 10), 2: (13, 14, 15, 10, 16), 3: (10, 15), 4: (10, 15),
              5: (13, 14, 15, 10), 6: (13, 14, 10)}.get(kind, ())  # fmt: skip
    for code in needed:
        if not entity.has(code):
            return None
        points[code] = entity.point(code)
    if not needed:
        return None
    found = dimensions.Measure(kind, points, math.radians(entity.number(50)), bool(type_ & 64))
    return found if found.value > 0 else None
