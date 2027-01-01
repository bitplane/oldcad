"""Turns the records of a MiniCAD+ file into a general drawing."""

import math
import struct
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.minicad import document as raw
from oldcad.formats.minicad import tables, worksheet
from oldcad.model.drawing import DEEPEST, UNITS, Attribute, Drawing, Layer, Object, Step, View
from oldcad.model.shapes import Arc, Area, Bezier, Ellipse, Fill, Line, Marker, Pen, Place, Reference, Table, Text
from oldcad.model.solids import Extrusion, Mesh, Turned
from oldcad.shared import curves, parts

KINDS = {
    raw.LINE: "line",
    raw.RECTANGLE: "rectangle",
    raw.OVAL: "oval",
    raw.POLYGON: "polygon",
    raw.ARC: "arc",
    raw.LABEL: "dimension text",
    raw.FREEHAND: "freehand",
    raw.TEXT: "text",
    raw.GROUP: "group",
    raw.QUARTER: "quarter arc",
    raw.ROUNDED: "rounded rectangle",
    raw.PLACED: "symbol",
    raw.SYMBOL: "symbol",
    raw.LOCUS: "locus",
    raw.WORKSHEET: "worksheet",
    raw.PICTURE: "picture",
    raw.EXTRUSION: "extrusion",
    raw.SEVERAL: "multiple extrusion",
    raw.POLYGON_3D: "3D polygon",
    raw.SWEEP: "sweep",
    raw.MESH: "mesh",
}
SOLIDS = (raw.EXTRUSION, raw.SWEEP, raw.SEVERAL, raw.MESH, raw.POLYGON_3D)
SAVED, FLAT = 1, 2  # the numbers of the views
MOST_POINTS = 500000
MOST_CELLS = 100000


def convert(document, tolerant=False):
    maker = Maker(document, tolerant)
    drawing = maker.drawing
    for number, record in enumerate(document.layers):
        if number:
            maker.layer(number, record)
            continue
        # The first layer only has the symbols, which can be in groups that are folders.
        symbols = list(_symbols_in(record.children))
        maker.symbols = {symbol.number(14, "H"): index for index, symbol in enumerate(symbols, 1)}
        maker.records = {index: symbol for index, symbol in enumerate(symbols, 1)}
        maker.next, maker.in_symbol = len(symbols) + 1, True
        for index, symbol in maker.records.items():
            children = maker.objects(symbol.children)
            drawing.symbols.append(
                Object(index, "symbol", name=raw.letters(symbol.data, 56), children=children, source=symbol)
            )
        maker.in_symbol = False
    return drawing


def _symbols_in(records):
    for record in records:
        if record.kind == raw.SYMBOL:
            yield record
        elif record.kind == raw.GROUP:
            yield from _symbols_in(record.children)


def _without_copies(records):
    """What's in a symbol, without the copy of each rectangle as a polygon.

    The program adds one when the symbol is put somewhere turned or mirrored.
    """
    kept, before = [], None
    for record in records:
        if before is not None and record.kind == raw.POLYGON and record.number(44, "H") == 4:
            left, bottom, right, top = before.box
            corners = {(top, left), (top, right), (bottom, right), (bottom, left)}
            if len(record.data) >= 78 and set(zip(*[iter(record.numbers(46, 8))] * 2, strict=True)) == corners:
                before = None
                continue
        kept.append(record)
        before = record if record.kind == raw.RECTANGLE else None
    return kept


class Maker:
    def __init__(self, document, tolerant):
        self.tolerant = tolerant
        self.steps = document.steps
        if not self.steps or document.per_inch <= 0:
            raise FormatError("The settings don't say what the numbers are in")
        per_inch = document.per_inch
        unit = next((name for size, name in tables.UNITS.items() if math.isclose(size, per_inch, rel_tol=1e-6)), "")
        axes, middle = document.facing
        turn = Place(self.reals(middle), *axes)
        self.turned = turn != Place()
        self.classes, self.names = document.classes, document.names
        self.dots = tables.DOTS | document.patterns
        self.drawing = Drawing(
            "MiniCAD+",
            [],
            unit,
            # Only what's solid is turned. The rest stays flat on the screen.
            views={SAVED: View("saved", turn=turn), FLAT: View("flat")},
            palette=tables.COLOURS,
            problem=document.problem,
            source=document,
        )
        self.symbols, self.records = (
            {},
            {},
        )  # the numbers of the symbols by the number of their name, and what they're of
        self.next, self.in_symbol = 1, False
        self.scale = max([1, *(raw.extended(layer.data, 104) for layer in document.layers[1:2])])
        self.point = tables.POINT / UNITS.get(unit, 25.4 / per_inch)  # how long one is, at the scale of the layer

    def layer(self, number, record):
        data = record.data
        scale = raw.extended(data, 104)
        self.drawing.layers[number] = Layer(
            number,
            tables.colour(data[20]),
            raw.letters(data, 54),
            visible=data[76:78] != b"\xff\xff",
            was_visible=data[76:78] != b"\xff\xff",
            scale=scale if scale > 0 else None,
        )
        self.scale = scale if scale > 0 else 1
        items = self.objects(record.children, number)
        if self.turned:
            self.hide_rendering(items)
        self.drawing.objects += items

    def hide_rendering(self, items):
        """The program draws the solids into a flat group, which would only be right if it wasn't turned again."""
        solids = [item.source.box for item in items if item.source.kind in SOLIDS]
        if not solids:
            return
        lows, highs = (
            [min(box[side] for box in solids) for side in (0, 1)],
            [max(box[side] for box in solids) for side in (2, 3)],
        )
        for item in items:
            if item.word == "group" and item.source.box == (*lows, *highs):
                item.word, item.visible = "rendering", False
                self.drawing.note("solid-info: The program's own rendering isn't shown, as the solids that it's of are")

    def objects(self, records, layer=None):
        found = []
        records = _without_copies(records) if self.in_symbol else records
        for record in records:
            try:
                found.append(self.object(record, layer))
            except (FormatError, IndexError, struct.error) as error:
                if not self.tolerant:
                    raise FormatError(f"Can't make sense of a record: {error}") from error
                self.drawing.problem = self.drawing.problem or f"Can't make sense of a record: {error}"
        return found

    def object(self, record, layer):
        view = (SAVED if self.is_solid(record) else FLAT) if layer else None
        item = Object(self.next, KINDS.get(record.kind, f"kind {record.kind}"), layer, view, source=record)
        self.next += 1
        name, number = record.number(14, "H"), record.data[16]
        if 0 < name < len(self.names):
            item.name = self.names[name]
        if 0 < number < len(self.classes):
            item.attributes["class"] = Attribute(self.classes[number])
        if number < len(self.classes) and self.drawing.source.shown(number) == raw.HIDDEN:
            item.visible = False
        if record.kind in (raw.EXTRUSION, raw.SWEEP):
            self.solid(item, record)
        elif record.kind == raw.SEVERAL:
            item.place = self.turned_by(record)
            item.shapes = [self.wires(child, record, caps=True) for child in record.children if child.kind == raw.WIRES]
        elif record.kind == raw.GROUP:
            item.children = self.objects(record.children)
        elif record.kind == raw.PLACED:
            number = self.symbols.get(record.number(44, "H"))
            name = raw.letters(self.records[number].data, 56) if number else ""
            item.name = item.name or name
            item.shapes = [Reference(name, self.place(record, 50, 86), number)]
        elif record.kind == raw.MESH:
            item.shapes = [self.mesh(record)]
        elif record.kind == raw.PICTURE:
            self.drawing.note("picture-lost: A picture from another program isn't shown")
        elif record.kind in KINDS:
            item.shapes = self.flat(record)
        else:
            self.drawing.note(f"object-lost: Nobody knows what a {item.word} is, so it isn't shown")
        return item

    def is_solid(self, record, deep=0):
        """Whether there's anything solid in it."""
        if record.kind == raw.PLACED and deep < DEEPEST:
            number = self.symbols.get(record.number(44, "H"))
            return number is not None and self.is_solid(self.records[number], deep + 1)
        return record.kind in SOLIDS or any(self.is_solid(child, deep) for child in record.children)

    def reals(self, values):
        return tuple(value / self.steps for value in values)

    def place(self, record, axes, origin=None):
        rows = [tuple(value / (1 << 30) for value in record.numbers(axes + 12 * row, 3)) for row in range(3)]
        return Place(self.reals(record.numbers(origin, 3)) if origin else (0, 0, 0), *rows)

    def pen(self, record):
        pattern, weight = record.number(18, "b"), record.data[19]
        front, back = record.data[22:24]
        if pattern == tables.NOTHING:
            return None
        colour = tables.colour(back if pattern == tables.WHITE else front)
        width = 0 if weight <= tables.THIN else weight * tables.MIL
        dots = tables.STYLES[-pattern] if -len(tables.STYLES) < pattern < 0 else ()
        name = "" if pattern in (tables.WHITE, tables.BLACK) or dots else f"number {pattern}"
        return Pen(dots=dots, width=width, on_paper=bool(width), colour=colour, name=name)

    def fill(self, record):
        number = record.data[16]
        if number < len(self.classes) and self.drawing.source.shown(number) == raw.NOT_FILLED:
            return None
        return tables.fill(record.number(24, "H"), record.data[20], record.data[21], self.dots)

    def arrows(self, record):
        """What's on the ends of a line, and how long it is."""
        kind = record.data[43] >> 2
        name = tables.ENDS[kind] if kind < len(tables.ENDS) else ""
        length = record.data[42] * self.point * self.scale
        ends = tuple(name if length and record.data[43] & bit else "" for bit in (1, 2))
        return ends, tuple(length if end else 0 for end in ends)

    def ends(self, record, shape):
        """A line or an arc with what's on its ends, and the strokes of that if it's a slash or a cross."""
        ends, sizes = self.arrows(record)
        if isinstance(shape, Arc):
            # It goes clockwise.
            ends, sizes = ends[::-1], sizes[::-1]
            ways = [(shape.start, math.pi / 2), (shape.end, -math.pi / 2)]
            x, y = shape.centre
            spots = [
                ((x + shape.radius * math.cos(angle), y + shape.radius * math.sin(angle)), angle + turn)
                for angle, turn in ways
            ]
        else:
            start, end = shape.points
            way = math.atan2(end[1] - start[1], end[0] - start[0])
            spots = [(start, way), (end, way + math.pi)]
        if not {"slash", "cross"} & {*ends}:
            return [replace(shape, ends=ends, end_sizes=sizes)]
        found = [shape]
        pen = replace(shape.pen, dots=(), name="")
        for name, size, ((x, y), way) in zip(ends, sizes, spots, strict=True):
            # A slash turns with the line, and a cross doesn't.
            half = size / 2 if name == "slash" else size / math.sqrt(2)
            turns = [] if not name else [way - math.pi / 4] if name == "slash" else [math.pi / 4, -math.pi / 4]
            for turn in turns:
                across, up = half * math.cos(turn), half * math.sin(turn)
                found.append(Line([(x - across, y - up), (x + across, y + up)], pen))
        return found

    def flat(self, record):
        """The shapes for anything that isn't solid."""
        kind, data = record.kind, record.data
        pen, fill = self.pen(record), self.fill(record)
        if kind == raw.LOCUS:
            y, x = self.reals(record.numbers(26, 2))
            return [Marker("point", [(x, y)])]
        left, bottom, right, top = self.reals(record.box)
        if kind == raw.LINE:
            # The box has its first point in place of the top and left.
            return self.ends(record, Line([(left, top), (right, bottom)], pen)) if pen else []
        if kind in (raw.TEXT, raw.LABEL):
            return self.text(record, fill)
        corners = [(left, top), (right, top), (right, bottom), (left, bottom)]
        if kind == raw.WORKSHEET:
            return [Area([corners], fill or Fill(tables.colour(0)), None), self.worksheet(record, pen or Pen())]
        if kind == raw.POLYGON_3D:
            values = self.reals(record.numbers(74, 3 * record.number(44, "H")))
            corners = list(zip(values[::3], values[1::3], values[2::3], strict=True))
            return self.edge(corners, fill, pen, record.number(42, "H") & 1)
        middle, radii = ((left + right) / 2, (bottom + top) / 2), ((right - left) / 2, (top - bottom) / 2)
        if kind == raw.OVAL:
            return parts.closed(Ellipse(middle, radii, 0, 0, math.tau, pen), fill, pen)
        if kind == raw.QUARTER:
            quarter = (record.number(44, "H") - 1) % 4
            centre = left if quarter in (0, 3) else right, bottom if quarter < 2 else top
            size = right - left, top - bottom
            return _part_of(centre, size, quarter * math.pi / 2, math.pi / 2, fill, pen)
        if kind == raw.ARC:
            # It says how far clockwise it goes, from the top.
            start, sweep = (math.radians(record.number(place, "H")) for place in (44, 46))
            found = _part_of(middle, radii, math.pi / 2 - start - sweep, sweep, fill, pen)
            return found[:-1] + self.ends(record, found[-1]) if isinstance(found[-1], Arc) else found
        if kind == raw.ROUNDED:
            high, wide = self.reals(record.numbers(42, 2))
            return parts.closed(parts.rounded((left, bottom, right, top), wide / 2, high / 2, pen or Pen()), fill, pen)
        closed, smooth = True, 0
        if kind in (raw.POLYGON, raw.FREEHAND):
            count = record.number(44, "H")
            values = self.reals(record.numbers(46, 2 * count))
            corners = list(zip(values[1::2], values[::2], strict=True))
            closed, smooth = data[43] & 1, data[43] & raw.SMOOTH
        if smooth and len(corners) > 2:
            curve = Bezier((through if smooth == raw.SMOOTH else pulled)(corners, closed), pen or Pen(), 2)
            return parts.closed(curve, fill, pen) if closed or not fill else [Area([curve], fill, pen, open=True)]
        return self.edge(corners, fill, pen, closed)

    def edge(self, corners, fill, pen, closed):
        if closed:
            return parts.closed(corners, fill, pen)
        return [Area([corners], fill, pen, open=True)] if fill else [Line(corners, pen)] if pen else []

    def text(self, record, fill):
        """Some text, on a box of the colour that's behind it."""
        left, bottom, right, top = self.reals(record.box)
        text = record.text[: record.number(46, "H")].decode("mac_roman").replace("\r", "\n")
        size, font, face, _, _, _, align, flip = record.data[42:50]
        point = self.point * self.scale
        lines = text.split("\n")
        ascent, descent = tables.RISES.get(font, tables.RISE)
        # The box is around the text after it has been turned, and has no space after the last line.
        turn = math.radians(record.number(50, "H"))
        cos, sin = math.cos(turn), math.sin(turn)
        wide, high = right - left, top - bottom
        if abs(cos) < 1e-9:
            wide, high = high, wide
        elif abs(sin) > 1e-9:
            row = math.ceil((ascent + descent) * size + 1) * tables.SPACINGS.get(record.data[52], 1)
            high = min(row * len(lines) * point - point, high)
            wide = max(0, wide - high * abs(sin)) / abs(cos)
        row = (high + point) / len(lines)
        align = tables.ALIGNS.get(align, "left")
        along = {"left": -wide / 2, "centre": 0, "right": wide / 2}[align]
        up = high / 2 - ascent * size * point
        mirrored = bool(flip)
        if flip == tables.LEFT_TO_RIGHT:
            # Which is the same as upside down, and then turned round.
            turn, cos, sin = turn + math.pi, -cos, -sin
        up = -up if mirrored else up
        name = tables.FONTS.get(font, f"number {font}")
        words = Text(
            ((left + right) / 2 + along * cos - up * sin, (top + bottom) / 2 + along * sin + up * cos),
            text,
            f"{name} {size}",
            tables.CAPITALS * size * point,
            wide / max(1, *map(len, lines)),
            turn,
            tables.SLANT if face & tables.ITALIC else 0,
            align,
            line_spacing=row / (tables.CAPITALS * size * point) if size else 1,
            mirrored=mirrored,
            underlined=bool(face & tables.UNDERLINE),
            length=wide,
            bold=bool(face & tables.BOLD),
            pen=Pen(colour=tables.colour(record.data[22])),
        )
        if face & (tables.OUTLINE | tables.SHADOW):
            self.drawing.note("text-lost: A text with an outline or a shadow is shown without them")
        box = [(left, top), (right, top), (right, bottom), (left, bottom)]
        return [Area([box], fill, None), words] if fill else [words]

    def worksheet(self, record, pen):
        columns, rows = record.number(46, "H"), record.number(48, "H")
        if columns * rows > MOST_CELLS:
            raise FormatError("a worksheet has more cells than there's room for")
        cells = worksheet.cells(record.data, columns, rows)
        if worksheet.is_cut_short(record.data, columns, rows):
            self.drawing.note("place-changed: Some of a worksheet's cells are missing")
        left, bottom, right, top = self.reals(record.box)
        wide = worksheet.widths(record.data, columns)
        share = (right - left) / (sum(wide) or 1)
        high = (top - bottom) / max(1, rows)
        size = tables.CAPITALS * record.data[42] * self.point * self.scale
        return Table((left, top), [width * share for width in wide], [high] * rows, cells, pen, min(size, high))

    def mesh(self, record):
        """Faces that share their corners, which each face has the numbers of."""
        count = record.number(74, "H")
        if len(record.data) < 76 + 14 * count:
            raise FormatError("a mesh is cut short")
        points = [self.reals(record.numbers(76 + 14 * place, 3)) for place in range(count)]
        faces, pen, fill = [], self.pen(record), self.fill(record)
        for child in record.children:
            if child.kind == raw.FACE:
                if pen is None and fill is None:
                    pen, fill = self.pen(child), self.fill(child)
                corners = [child.number(74 + 2 * place, "H") - 1 for place in range(child.number(44, "H"))]
                if min(corners, default=-1) < 0 or max(corners) >= count:
                    raise FormatError("a face has a corner that there isn't")
                faces.append(corners)
        return Mesh(points, faces, pen, fill)

    def wires(self, record, look, caps=False):
        """The points go along the way that it was pushed or turned, for each corner of the outline."""
        corners, rings = record.number(28, "H"), record.number(30, "H")
        count = corners * rings
        if count > MOST_POINTS or len(record.data) < 32 + 12 * count:
            raise FormatError("a solid has more points than there's room for")
        values = self.reals(record.numbers(32, 3 * count))
        points = list(zip(values[::3], values[1::3], values[2::3], strict=True))
        if corners > 1 and points[:rings] == points[(corners - 1) * rings : count]:
            corners -= 1
        faces = []
        for corner in range(corners if corners > 2 else corners - 1):
            here, there = corner * rings, (corner + 1) % corners * rings
            for ring in range(rings - 1):
                face = [here + ring, there + ring, there + ring + 1, here + ring + 1]
                # The ones at the axis have no size.
                if len({points[place] for place in face}) > 2:
                    faces.append(face)
        if caps and corners > 2:
            faces.append([corner * rings for corner in range(corners)][::-1])
            faces.append([corner * rings + rings - 1 for corner in range(corners)])
        return Mesh(points, faces, self.pen(look), self.fill(look))

    def turned_by(self, record):
        place = self.place(record, 74, 110)
        return None if place == Place() else place

    def solid(self, item, record):
        """An outline that's pushed or turned, and the solid that the program made from each part of it."""
        item.place = self.turned_by(record)
        if record.kind == raw.EXTRUSION:
            low, high = self.reals(record.numbers(124, 2))
            item.recipe = [Step("extrude", values={"depth": high - low})]
            if low:
                item.recipe[0].values["start"] = low
        else:
            step, start, arc = (math.radians(raw.extended(record.data, place)) for place in (136, 146, 156))
            pitch = record.number(132, "i") / self.steps
            item.recipe = [Step("turn", values={"step": step, "start": start, "angle": arc})]
            if pitch:
                item.recipe[0].values["pitch"] = pitch
            # It turns about the left side of everything in it.
            sides = (child.box[side] for child in record.children if child.kind != raw.WIRES for side in (0, 2))
            axis = min(sides, default=0) / self.steps
        before = None
        for child in record.children:
            if child.kind == raw.WIRES:
                if before is not None:
                    before.drawn = [self.wires(child, before.source, record.kind == raw.EXTRUSION)]
                    before.source = [before.source, child]
                    if record.kind == raw.SWEEP and pitch:
                        before.shapes, before.drawn = before.drawn, None
                    before = None
                continue
            part = self.object(child, None)
            solids = []
            # What's on the ends of a line doesn't get any depth, and nor does anything that isn't an outline.
            for shape in part.shapes[:1] if child.kind == raw.LINE else part.shapes:
                if isinstance(shape, (Marker, Reference, Table, Text)):
                    continue
                pen, fill = self.pen(child), self.fill(child)
                if isinstance(shape, Area):
                    outline = shape.boundaries[0]
                    outline = Line(outline, pen or Pen(), not shape.open) if isinstance(outline, list) else outline
                else:
                    outline = shape
                if record.kind == raw.EXTRUSION:
                    if low:
                        outline = curves.moved(outline, Place((0, 0, low)), 0)
                    solids.append(Extrusion(outline, (0, 0, high - low), pen, fill))
                else:
                    first = start - math.pi / 2
                    solids.append(Turned(outline, (axis, 0, 0), (0, 1, 0), first, first + arc, step, pen, fill))
            part.shapes = solids if child.kind not in raw.HAS_LIST else part.shapes
            item.children.append(part)
            before = part


def _part_of(centre, radii, start, sweep, fill, pen):
    """Part of an oval, with what's between it and the centre if that's filled."""
    look, end = pen or Pen(), start + sweep
    round_one = math.isclose(*radii, rel_tol=1e-9)
    arc = Arc(centre, radii[0], start, end, look) if round_one else Ellipse(centre, radii, 0, start, end, look)
    if sweep >= math.tau:
        return parts.closed(Ellipse(centre, radii, 0, 0, math.tau, look), fill, pen)
    found = [arc] if pen else []
    if fill:
        found.insert(0, Area([parts.wedge(Ellipse(centre, radii, 0, start, end, look))], fill, None))
    return found


def _middle(a, b):
    return tuple((p + q) / 2 for p, q in zip(a, b, strict=True))


def pulled(corners, closed):
    """The points of the curves that are pulled towards some corners, and go through the middle of each side."""
    if closed:
        sides = [_middle(a, b) for a, b in zip(corners, [*corners[1:], corners[0]], strict=True)]
        return [sides[-1], *(point for pair in zip(corners, sides, strict=True) for point in pair)]
    found = [corners[0]]
    for place in range(1, len(corners) - 2):
        found += [corners[place], _middle(corners[place], corners[place + 1])]
    return [*found, corners[-2], corners[-1]]


def through(corners, closed):
    """The points of the curves that go through some corners. There are two from each to the next."""
    count = len(corners)

    def near(place):
        return corners[place % count] if closed else corners[min(max(place, 0), count - 1)]

    def ways(place):
        return [(after - before) / 6 for before, after in zip(near(place - 1), near(place + 1), strict=True)]

    found = [corners[0]]
    for place in range(count if closed else count - 1):
        here, there = near(place), near(place + 1)
        leaving = tuple(value + way for value, way in zip(here, ways(place), strict=True))
        arriving = tuple(value - way for value, way in zip(there, ways(place + 1), strict=True))
        found += [leaving, _middle(leaving, arriving), arriving, there]
    return found
