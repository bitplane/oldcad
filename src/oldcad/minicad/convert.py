"""Turns the records of a MiniCAD+ file into a general drawing."""

import itertools
import math
import struct

from oldcad.drawing import DEEPEST, Attribute, Drawing, Layer, Object, Step, View
from oldcad.errors import FormatError
from oldcad.minicad import document as raw
from oldcad.minicad import tables
from oldcad.shapes import Area, Cell, Ellipse, Fill, Line, Outline, Pen, Place, Reference, Table, Text
from oldcad.solids import Extrusion, Mesh, Turned

KINDS = {
    raw.LINE: "line",
    raw.RECTANGLE: "rectangle",
    raw.OVAL: "oval",
    raw.POLYGON: "polygon",
    raw.LABEL: "dimension text",
    raw.FREEHAND: "freehand",
    raw.TEXT: "text",
    raw.GROUP: "group",
    raw.QUARTER: "quarter arc",
    raw.ROUNDED: "rounded rectangle",
    raw.PLACED: "symbol",
    raw.SYMBOL: "symbol",
    raw.WORKSHEET: "worksheet",
    raw.EXTRUSION: "extrusion",
    raw.SWEEP: "sweep",
    raw.MESH: "mesh",
}
SOLIDS = (raw.EXTRUSION, raw.SWEEP)
SAVED, FLAT = 1, 2  # the numbers of the views
HEADINGS = 3  # rows of a worksheet that aren't cells
MOST_POINTS = 500000


def convert(document, tolerant=False):
    maker = Maker(document, tolerant)
    drawing = maker.drawing
    for number, record in enumerate(document.layers):
        if number == 0:
            # The first layer only has the symbols, and a number for each is what the copies go by.
            maker.symbols = [
                (index, raw.letters(symbol.data, 56))
                for index, symbol in enumerate(record.children, 1)
                if symbol.kind == raw.SYMBOL
            ]
            maker.next = len(record.children) + 1
            drawing.symbols = [
                Object(index, "symbol", name=name, children=maker.objects(symbol.children), source=symbol)
                for symbol, (index, name) in zip(
                    (symbol for symbol in record.children if symbol.kind == raw.SYMBOL), maker.symbols, strict=True
                )
            ]
            continue
        maker.layer(number, record)
    return drawing


class Maker:
    def __init__(self, document, tolerant):
        self.tolerant = tolerant
        self.steps = document.steps
        if not self.steps:
            raise FormatError("The settings don't say what the numbers are in")
        per_inch = document.per_inch
        unit = next((name for size, name in tables.UNITS.items() if math.isclose(size, per_inch, rel_tol=1e-6)), "")
        turn = Place((0, 0, 0), *document.facing)
        self.turned = turn != Place()
        self.classes = document.classes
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
        self.symbols = []
        self.next = 1
        if len(self.classes) > 2:
            self.drawing.note("A class may have been hidden, but nobody knows where the file says so")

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
            if item.kind == "group" and item.source.box == (*lows, *highs):
                item.kind, item.visible = "rendering", False
                self.drawing.note("The program's own rendering isn't shown, as the solids that it's of are")

    def objects(self, records, layer=None):
        found = []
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
        if record.data[16] and record.data[16] < len(self.classes):
            item.attributes["class"] = Attribute(self.classes[record.data[16]])
        if record.kind in SOLIDS:
            self.solid(item, record)
        elif record.kind == raw.GROUP:
            item.children = self.objects(record.children)
        elif record.kind == raw.PLACED:
            number = record.number(44, "H")
            name = next((name for index, name in self.symbols if index == number), "")
            item.name = name
            item.shapes = [Reference(name, self.place(record, 50, 86), number if name else None)]
        elif record.kind == raw.MESH:
            item.shapes = [self.mesh(record)]
        elif record.kind in KINDS:
            item.shapes = self.flat(record)
        else:
            self.drawing.note(f"Nobody knows what a {item.kind} is, so it isn't shown")
        return item

    def is_solid(self, record, deep=0):
        """Whether there's anything solid in it."""
        if record.kind == raw.PLACED and deep < DEEPEST:
            symbols = self.drawing.source.layers[0].children
            number = record.number(44, "H")
            return 0 < number <= len(symbols) and self.is_solid(symbols[number - 1], deep + 1)
        return record.kind in (*SOLIDS, raw.MESH) or any(self.is_solid(child, deep) for child in record.children)

    def reals(self, values):
        return tuple(value / self.steps for value in values)

    def place(self, record, axes, origin=None):
        rows = [tuple(value / (1 << 30) for value in record.numbers(axes + 12 * row, 3)) for row in range(3)]
        return Place(self.reals(record.numbers(origin, 3)) if origin else (0, 0, 0), *rows)

    def pen(self, record):
        pattern, weight = record.data[18:20]
        front, back = record.data[22:24]
        if pattern == tables.NOTHING:
            return None
        colour = tables.colour(back if pattern == tables.WHITE else front)
        width = 0 if weight <= tables.THIN else weight * tables.MIL
        name = "" if pattern in (tables.WHITE, tables.BLACK) else f"number {pattern}"
        return Pen(width=width, on_paper=bool(width), colour=colour, name=name)

    def fill(self, record):
        return tables.fill(record.number(24, "H"), record.data[20], record.data[21])

    def flat(self, record):
        """The shapes for anything that isn't solid."""
        kind, data = record.kind, record.data
        pen, fill = self.pen(record), self.fill(record)
        left, bottom, right, top = self.reals(record.box)
        if kind == raw.LINE:
            # The box has its first point in place of the top and left.
            ends = tuple("arrow" if data[43] & bit else "" for bit in (1, 2))
            return [Line([(left, top), (right, bottom)], pen, ends=ends)] if pen else []
        if kind in (raw.TEXT, raw.LABEL):
            return self.text(record, fill)
        corners = [(left, top), (right, top), (right, bottom), (left, bottom)]
        if kind == raw.WORKSHEET:
            return [Area([corners], fill or Fill(tables.colour(0)), None), self.worksheet(record, pen or Pen())]
        middle, radii = ((left + right) / 2, (bottom + top) / 2), ((right - left) / 2, (top - bottom) / 2)
        if kind == raw.OVAL:
            return _closed(Ellipse(middle, radii, 0, 0, math.tau, pen), fill, pen)
        if kind == raw.QUARTER:
            quarter = record.number(44) - 1
            if quarter:
                self.drawing.note("A quarter of an oval may be the wrong one, as only the first is known")
            quarter %= 4
            centre = left if quarter in (0, 3) else right, bottom if quarter < 2 else top
            size = right - left, top - bottom
            arc = Ellipse(centre, size, 0, quarter * math.pi / 2, (quarter + 1) * math.pi / 2, pen)
            return [*([Area([_wedge(arc)], fill, None)] if fill else []), *([arc] if pen else [])]
        if kind == raw.ROUNDED:
            high, wide = self.reals(record.numbers(42, 2))
            return _closed(_rounded((left, bottom, right, top), wide / 2, high / 2, pen or Pen()), fill, pen)
        closed = True
        if kind in (raw.POLYGON, raw.FREEHAND):
            count = record.number(44, "H")
            values = self.reals(record.numbers(46, 2 * count))
            corners = list(zip(values[1::2], values[::2], strict=True))
            closed = bool(record.number(42, "H") & 1)
        if closed:
            return _closed(corners, fill, pen)
        return [Line(corners, pen)] if not fill and pen else [Area([corners], fill, pen, open=True)] if fill else []

    def text(self, record, fill):
        """Some text, on a box of the colour that's behind it."""
        left, bottom, right, top = self.reals(record.box)
        text = record.text[: record.number(46, "H")].decode("mac_roman").replace("\r", "\n")
        size, font = record.data[42], record.data[43]
        lines = text.split("\n")
        # The sizes are on the paper, but the box is in the drawing.
        high = (top - bottom) / len(lines)
        first = top - high * 0.8
        capital = high * 0.6
        width = (right - left) / max(1, *map(len, lines))
        name = tables.FONTS.get(font, f"number {font}")
        words = Text(
            (left, first),
            text,
            f"{name} {size}",
            capital,
            width,
            line_spacing=high / capital if capital else 1,
            length=right - left,
            pen=Pen(colour=tables.colour(record.data[22])),
        )
        box = [(left, top), (right, top), (right, bottom), (left, bottom)]
        return [Area([box], fill, None), words] if fill else [words]

    def worksheet(self, record, pen):
        data = record.data
        columns, rows = record.number(46, "H"), record.number(48, "H")
        first = record.number(50, "I")
        count = columns * (rows + HEADINGS)
        if first < 50 + 4 * (count + 1) or first > len(data):
            count = max(0, (min(first, len(data)) - 50) // 4 - 1)
            self.drawing.note("Some of a worksheet's cells are missing")
        ends = struct.unpack_from(f">{count + 1}I", data, 50)
        cells = {}
        for place, (start, end) in enumerate(itertools.pairwise(ends)):
            cell = data[start:end]
            if len(cell) < 42 or place + 1 < columns * (HEADINGS + 1):
                continue
            row, column = divmod(place + 1, columns)
            formula = "?" if cell[28] == 1 else ""
            if cell[30]:
                cells[row - HEADINGS - 1, column] = Cell(None, formula, "error")
            else:
                cells[row - HEADINGS - 1, column] = Cell(raw.extended(cell, 32), formula)
            if formula:
                self.drawing.note("The formulas of a worksheet can't be read yet, only what they came to")
        left, bottom, right, top = self.reals(record.box)
        wide, high = (right - left) / max(1, columns), (top - bottom) / max(1, rows)
        return Table((left, top), [wide] * columns, [high] * rows, cells, pen, 0.6 * high)

    def mesh(self, record, outline=None, caps=False):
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
        look = outline or record
        return Mesh(points, faces, self.pen(look), self.fill(look))

    def solid(self, item, record):
        """An outline that's pushed or turned, and the solid that the program made from each part of it."""
        item.place = self.place(record, 74)
        if item.place == Place():
            item.place = None
        if record.kind == raw.EXTRUSION:
            depth = record.number(58, "i") / self.steps
            item.recipe = [Step("extrude", values={"depth": depth})]
        else:
            step, start, arc = (math.radians(raw.extended(record.data, place)) for place in (136, 146, 156))
            axis = record.number(62, "i") + record.number(50, "i")
            item.recipe = [Step("turn", values={"step": step, "start": start, "angle": arc})]
        before = None
        for child in record.children:
            if child.kind == raw.MESH and before is not None:
                before.drawn = [self.mesh(child, before.source, record.kind == raw.EXTRUSION)]
                before.source = [before.source, child]
                before = None
                continue
            part = self.object(child, None)
            pen, fill = self.pen(child), self.fill(child)
            solids = []
            for shape in part.shapes:
                if isinstance(shape, Area):
                    outline = shape.boundaries[0]
                    outline = Line(outline, pen or Pen(), not shape.open) if isinstance(outline, list) else outline
                else:
                    outline = shape
                if record.kind == raw.EXTRUSION:
                    solids.append(Extrusion(outline, (0, 0, depth), pen, fill))
                else:
                    solids.append(
                        Turned(outline, (axis / self.steps, 0, 0), (0, 1, 0), start, start + arc, step, pen, fill)
                    )
            part.shapes = solids if child.kind not in raw.HAS_LIST else part.shapes
            item.children.append(part)
            before = part


def _closed(edge, fill, pen):
    if fill:
        return [Area([edge], fill, pen)]
    if not pen:
        return []
    return [Line(edge, pen, True) if isinstance(edge, list) else edge]


def _wedge(arc):
    """The part of an ellipse between an arc and its centre."""
    x, y = arc.centre
    ends = [(x + arc.radii[0] * math.cos(angle), y + arc.radii[1] * math.sin(angle)) for angle in (arc.start, arc.end)]
    pen = arc.pen or Pen()
    return Outline([Line([arc.centre, ends[0]], pen), arc, Line([ends[1], arc.centre], pen)], pen, True)


def _rounded(box, across, up, pen):
    left, bottom, right, top = box
    across, up = min(across, (right - left) / 2), min(up, (top - bottom) / 2)
    parts, last = [], None
    corners = (
        (right - across, top - up),
        (left + across, top - up),
        (left + across, bottom + up),
        (right - across, bottom + up),
    )
    for quarter, centre in enumerate(corners):
        start = quarter * math.pi / 2
        first = centre[0] + across * round(math.cos(start)), centre[1] + up * round(math.sin(start))
        if last:
            parts.append(Line([last, first], pen))
        parts.append(Ellipse(centre, (across, up), 0, start, start + math.pi / 2, pen))
        start += math.pi / 2
        last = centre[0] + across * round(math.cos(start)), centre[1] + up * round(math.sin(start))
    parts.append(Line([last, (right, top - up)], pen))
    return Outline(parts, pen, True)
