"""Turns a general drawing into a T-Square file.

The program has single lines, circles, parts of circles, texts, dimensions, hatching and wide lines. So a line with
corners becomes several, and an area is filled with lines that are close together.
"""

import itertools
import math
from dataclasses import replace

from oldcad.formats.tsquare import document as raw
from oldcad.formats.tsquare import letters, tables
from oldcad.formats.tsquare.convert import PROGRAM, Figures, convert
from oldcad.formats.tsquare.document import Document, Item, packed
from oldcad.model.shapes import Arc, Area, Line, Lines, Marker, Outline, Pen, Reference, Text
from oldcad.shared import curves, dimensions, geometry, native, ruling
from oldcad.shared.extent import around, millimetre
from oldcad.shared.paper import Paper
from oldcad.shared.ruling import Hatch
from oldcad.shared.simplify import DOT, Limits, at_real_size, nearest_style, simplify

PAPER = len(tables.PENS)  # the place of the colour of the paper, after those of the pens
A3 = 3
NAMES = "A0", "A1", "A2", "A3", "A4"
ROOM = 3445  # records in the version that anybody could try. The full one has room for twice that
MOST_LETTERS = 88  # in a text, as the program doesn't draw any more
MOST_EDGES = 180  # records for the edges of one hatching, as the program goes wrong with 200
NAME = 4  # letters in the name of a symbol
ROUGH = 0.03  # millimetres on paper that short lines can be from a curve
COARSEST = 0.3  # the same, for the edge of an area that has too many corners
SOLID = 0.5  # millimetres between the lines that fill an area, which the program draws with no gaps
WIDE, WIDEST = 0.4, 25.5  # millimetres, for lines that are drawn with their width
NOWHERE, DOTTED = 1e-3, 0.1  # millimetres that are too short for a line, and for one that's only a dot
LETTERS = 2.5  # millimetres on paper, for a dimension that doesn't say how tall its text is
FURTHEST = 1e5  # millimetres on paper, for the point that places are measured from
NUMBERED = {"arrow": 1, "filled": 7, "open": 5}  # the program's arrows that go the usual way. The next ones are turned
_STYLES = {dashes: number for dashes, number in tables.TYPES.items() if dashes}


def _keeps(shape):
    """The edges that an area can have."""
    return isinstance(shape, Outline) and all(isinstance(part, (Arc, Line)) for part in shape.parts)


def _keeps_own(shape):
    """The same, and the shapes that only the program's own drawings have."""
    if isinstance(shape, Reference):
        return shape.target is None and 0 < len(shape.name) <= NAME and shape.name.isascii()
    return isinstance(shape, Marker) or _keeps(shape)


LIMITS = Limits(
    program=PROGRAM,
    unit="mm",
    shapes=(Line, Lines, Arc, Area, Hatch, Text),
    styles=None,
    dashes=1000,
    palette=(*tables.PENS, tables.BLACK),
    paper=tables.BLACK,
    layers=raw.LEVELS,
    layer_name=0,
    hides_layers=False,
    text=MOST_LETTERS,
    aligns=("left",),
    length_of=len,
    slants=True,
    wide_pens=True,
    wide_lines=True,
    spacing=True,
    holes=True,
    several=True,
    keeps=_keeps,
    keeps_fill=lambda fill: True,
    furthest=raw.FURTHEST,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was.
    """
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    original = native.given_back(original, Document)
    if before and _alike(before, original):
        return source.to_bytes(), []
    return _Writer(original, source, before).run()


def _alike(before, original):
    """Whether nothing has changed. The symbols don't count, as they're in other files."""
    objects = [[_unfound(item) for item in one.objects] for one in (before, original)]
    return objects[0] == objects[1] and replace(before, symbols=[], objects=[], notes=[]) == replace(
        original, symbols=[], objects=[], notes=[], format=before.format
    )


def _unfound(item):
    """An object with nothing that says where a symbol was found."""
    if not any(isinstance(shape, Reference) for shape in item.shapes):
        return item
    shapes = [replace(shape, target=None) if isinstance(shape, Reference) else shape for shape in item.shapes]
    return replace(item, shapes=shapes, drawn=None, worked_out=False)


class _Writer:
    def __init__(self, original, source, before):
        self.source, self.same = source, {}
        self.symbol = bool(source and source.symbol)
        self.sheet, self.notes = A3, []
        if self.symbol:
            self.scale, self.offset = 1, source.origin
        else:
            paper = Paper(original, PROGRAM, _sheets(), 1, (A3, A3))
            self.sheet, self.scale, self.offset, self.notes = paper.number, paper.scale, paper.offset, paper.notes
            original = paper.scaled(original)
        if source and not self.symbol and (before.sheets, before.views) == (original.sheets, original.views):
            self.scale, self.offset = source.scale, source.origin
        self.datum = self.offset if max(map(abs, self.offset)) < FURTHEST else (0, 0)
        self.boxes = {}
        if before and (before.unit, before.sheets, before.views) == (original.unit, original.sheets, original.views):
            were = {item.id: item for item in before.objects}
            self.same = {
                item.id: item.source for item in original.objects if item.source and were.get(item.id) == _unfound(item)
            }
        self.limits = LIMITS
        if original.program == PROGRAM:
            # Its symbols stay in the files that they're in.
            self.limits = replace(LIMITS, shapes=(*LIMITS.shapes, Marker), keeps=_keeps_own)
            self.boxes = self.with_boxes(original)
            original = replace(original, objects=[_unfound(item) for item in original.objects], symbols=[])
        self.original = original

    def with_boxes(self, original):
        """The corners of each copy of a symbol, on the paper."""
        found = {}
        for item in original.objects:
            if item.id in self.same or not any(isinstance(shape, Reference) for shape in item.shapes):
                continue
            left, bottom, right, top = around(
                replace(original, objects=[replace(item, view=None)], views={}, sheets=[])
            )
            found[item.id] = *self.at((left, bottom)), *self.at((right, top))
        return found

    def run(self):
        usual = LETTERS * millimetre(self.original)
        plain = dimensions.remade(self.original, self.same, lambda item: _dimension(self.original, item, usual))
        self.new = simplify(at_real_size(plain), self.limits, ROUGH * self.scale, same=self.same)
        for note in self.notes:
            self.new.note(note)
        self.items = []
        for item in self.new.objects:
            self.item(item)
        # A kind is all in one place, and otherwise everything is in the order that it's drawn in.
        items = self.items if self.symbol else sorted(self.items, key=lambda item: item.kind)
        records = raw.FIRST - 1 + sum(len(item.data) // raw.RECORD for item in items)
        if records > ROOM:
            self.new.note(f"file-info: It has {records} records, and the version to try out only opens {ROOM}")
        head = self.symbol_head(records) if self.symbol else self.head(items, records)
        return Document(head, items, self.symbol).to_bytes(), self.new.notes

    def head(self, items, records):
        """The numbers that a drawing starts with."""
        head = list(self.source.head) if self.source else [0.0] * raw.NUMBERS
        if not self.source:
            for place, value in tables.HEAD.items():
                head[place] = value
            head[38] = 5 / self.scale
            head[25] = head[26] = 1 / self.scale
        head[raw.NEXT] = head[raw.AGAIN] = records + 1
        head[raw.SHEET], head[raw.SCALE] = self.sheet, self.scale
        head[raw.ACROSS] = head[raw.UP] = 1 / self.scale
        for place, value in zip(raw.ORIGIN, self.datum, strict=True):
            head[place] = value
        starts, place = {}, raw.FIRST
        for item in items:
            starts.setdefault(item.kind, place)
            place += len(item.data) // raw.RECORD
        for kind in raw.STARTS:
            head[kind] = starts.get(kind, 0)
        return head

    def symbol_head(self, records):
        """The numbers that a symbol starts with, which have the box that it's in."""
        head = list(self.source.head)
        left, bottom, right, top = around(self.new)
        for place, value in zip(raw.BOX, (*self.at((left, bottom)), *self.at((right, top))), strict=True):
            head[place] = value
        for place in raw.LAST:
            head[place] = records
        return head

    def at(self, point):
        """A place on the paper."""
        return tuple(value / self.scale + start for value, start in zip(point[:2], self.offset, strict=True))

    # Objects.

    def item(self, item):
        if item.id in self.same:
            source = self.same[item.id]
            lines = [line for line in reversed(getattr(source, "lines", ())) if line]
            self.items += [*lines, getattr(source, "item", source)]
            return
        shapes = item.shapes
        if item.word.startswith(MEASURED):
            arrow, lines = map(int, item.word.removeprefix(MEASURED).split())
            if self.dimension(shapes[0], shapes[1], shapes[2 : 2 + lines], arrow, item.layer):
                shapes = shapes[2 + lines :]
        for shape in shapes:
            self.shape(shape, item)

    def add(self, kind, layer, second, third, records):
        """One thing, from the numbers of its records. The ones after the first can start with their own four bytes."""
        level = layer if layer in self.new.layers and 1 <= layer <= raw.LEVELS else 1
        data = b""
        for place, record in enumerate(records):
            if isinstance(record, bytes):
                data += record  # which is only letters
                continue
            start, record = (record[0], record[1:]) if isinstance(record[0], bytes) else (bytes(4), record)
            if not place:
                start = bytes((kind * raw.LEVELS + level, second, third, len(records)))
            if not all(abs(value) <= raw.FURTHEST for value in record):
                self.new.note("object-lost: Something was too far away for T-Square, and was left out")
                return None
            data += start + b"".join(map(packed, record))
        found = Item(data)
        self.items.append(found)
        return found

    def shape(self, shape, item):
        layer = item.layer if shape.layer is None else shape.layer
        if isinstance(shape, Reference):
            self.reference(shape, layer, self.boxes.get(item.id))
        elif isinstance(shape, Marker):
            points = [self.at(point) for point in shape.places]
            for places in (points[index : index + 2] for index in range(0, len(points), 2)):
                self.add(raw.NODE, layer, raw.PENS + 1, 0, [(*places[0], *(places[1] if len(places) > 1 else (0, 0)))])
        elif isinstance(shape, Area):
            self.area(shape, layer)
        elif self.ink(shape.pen.colour, layer) is None:
            self.new.note("colour-lost: Something black was left out, as the paper is black")
        elif isinstance(shape, Hatch):
            pen = shape.pen
            self.hatch(shape.boundaries, shape.spacing / self.scale, shape.angle, self.look(pen, layer), layer)
        elif isinstance(shape, Text):
            self.text(shape, layer)
        elif isinstance(shape, Arc):
            self.arc(shape, layer)
        elif isinstance(shape, Outline):
            self.edge_lines(shape, shape.pen, layer)
        else:
            lines = shape.lines if isinstance(shape, Lines) else [shape.places]
            for points in lines:
                points = [tuple(point[:2]) for point in points]
                closed = isinstance(shape, Line) and shape.closed and len(points) > 2
                self.line([*points, points[0]] if closed else points, shape.pen, layer)

    # How things look.

    def ink(self, colour, layer):
        """The number of the pen for a colour, or None for the paper's."""
        if colour.by and layer in self.new.layers:
            colour = self.new.layers[layer].colour
        number = colour.number if colour.number in range(PAPER + 1) else 0
        return None if number == PAPER else number + 1

    def look(self, pen, layer):
        """The byte that has the type of line and the pen."""
        dashes, style = pen.dashes or tuple(DOT * dots for dots in pen.dots), 1
        if any(dashes):
            if pen.dashes and not pen.on_paper:
                dashes = tuple(length / self.scale for length in dashes)
            near = nearest_style(dashes, _STYLES, sized=True)
            if len(near) != len(dashes) or any(abs(a - b) > 0.01 for a, b in zip(near, dashes, strict=True)):
                self.new.note("dash-changed: A line has the nearest style there is")
            style = _STYLES[near]
        return style * raw.PENS + (self.ink(pen.colour, layer) or 1)

    def width(self, pen):
        """How wide a line is, in tenths of a millimetre on paper, or 0 for a plain one."""
        wide = pen.width if pen.on_paper else pen.width / self.scale
        if wide < WIDE:
            return 0
        if wide > WIDEST:
            self.new.note(f"width-changed: A line is only {WIDEST} mm wide")
        return round(min(wide, WIDEST) * 10)

    # Shapes.

    def line(self, points, pen, layer):
        wide, look = self.width(pen), self.look(pen, layer)
        if wide and look // raw.PENS > 1:
            self.new.note("dash-lost: A wide line has no dashes")
            look = raw.PENS + (look - 1) % raw.PENS + 1
        pairs = list(itertools.pairwise(map(self.at, points)))
        # The program throws away what goes nowhere.
        pairs = [pair for pair in pairs if math.dist(*pair) > NOWHERE] or [
            (a, (a[0] + DOTTED, a[1])) for a, _ in pairs[:1]
        ]
        for start, end in pairs:
            self.add(raw.THICK if wide else raw.LINE, layer, look, wide, [(*start, *end)])

    def arc(self, shape, layer):
        if self.width(shape.pen):
            self.line(curves.flatten(shape, ROUGH * self.scale), shape.pen, layer)
            return
        records = self.arc_records(shape)
        if records:
            self.add(_arc_kind(shape), layer, self.look(shape.pen, layer), 0, records)

    def arc_records(self, shape):
        """The two records of a circle, or of a part of one that goes anticlockwise."""
        begin, finish = sorted((shape.start, shape.end))
        if finish == begin or not shape.radius:
            return None
        centre, radius = self.at(shape.centre), shape.radius / self.scale
        if _is_whole(shape):
            edge = centre[0] + radius, centre[1]
            return [(*edge, *edge), (bytes((0, 0, 36, 0)), *centre, centre[0] - radius, centre[1])]
        start, end = (
            (centre[0] + radius * math.cos(angle), centre[1] + radius * math.sin(angle)) for angle in (begin, finish)
        )
        angles = [round(math.degrees(angle) * 10) % 3600 for angle in (begin, finish)]
        angles[1] = angles[1] or 3600
        places = bytes(part for angle in angles for part in divmod(angle, 100))
        return [(*start, *end), (places, *centre, *start)]

    def hatch(self, boundaries, spacing, angle, look, layer):
        """Lines all over an area."""
        edges = [edge for edge in boundaries if not isinstance(edge, list) or len(edge) > 2]
        records = self.edges(edges, ROUGH)
        fine = ROUGH
        while len(records) > MOST_EDGES and fine < COARSEST:
            fine *= 1.6
            records = self.edges(edges, fine)
        several = [records]
        if len(records) > MOST_EDGES:
            corners = curves.boundaries(Area(edges, None), fine * self.scale)
            joined = geometry.join_holes([[point[:2] for point in edge] for edge in corners])
            several = [self.edges([part], 0) for part in geometry.cut_up(joined, MOST_EDGES - 2)]
            self.new.note("fill-changed: The lines in an area with many corners don't meet everywhere")
        for records in several:
            if not records:
                continue
            xs, ys = (
                [record[place] for record in records for place in (1, 3)],
                [record[place] for record in records for place in (2, 4)],
            )
            last = b"\0\0\x80\x81", *records[0][1:3], max(spacing, 0.01), math.degrees(angle) % 360
            self.add(raw.HATCH, layer, look, 0, [(min(xs), min(ys), max(xs), max(ys)), *records, last])

    def edges(self, boundaries, fine):
        """The records of the edges of an area, which have four bytes and then two points."""
        found, first = [], None
        jump = bytes((raw.JUMP, raw.JUMP, 0, 1))
        for edge in boundaries:
            part = self.edge(edge, fine)
            if not part:
                continue
            start = part[0][1:3]
            first = first or start
            if found:
                # There and back again, as if it was cut open.
                found += [(jump, *first, *start), *part, (jump, *start, *first)]
            else:
                found = part
        return found

    def edge(self, edge, fine):
        plain = bytes((raw.LEVELS + 1, raw.PENS + 1, raw.PICKED, 1))
        if isinstance(edge, Arc) and _is_whole(edge):
            return self.round_edge(edge)
        parts = edge.parts if isinstance(edge, Outline) else []
        if any(isinstance(part, Arc) for part in parts) and all(isinstance(part, (Arc, Line)) for part in parts):
            found = []
            for part in parts:
                if isinstance(part, Arc):
                    found += self.round_edge(part)
                else:
                    points = [self.at(point) for point in part.points]
                    found += [(plain, *a, *b) for a, b in itertools.pairwise(points)]
            return found
        corners = [self.at(point) for point in curves.flatten(edge, max(fine, 1e-3) * self.scale)]
        corners = _straighter(corners, fine) if fine > ROUGH else corners
        corners = [a for a, b in zip(corners, [None, *corners], strict=False) if a != b]
        if corners and corners[0] == corners[-1]:
            corners.pop()
        if len(corners) < 3:
            return []
        return [(plain, *a, *b) for a, b in itertools.pairwise([*corners, corners[0]])]

    def round_edge(self, arc):
        records = self.arc_records(arc)
        if not records:
            return []
        return [(bytes((_arc_kind(arc) * raw.LEVELS + 1, raw.PENS + 1, raw.PICKED, 2)), *records[0]), records[1]]

    def area(self, shape, layer):
        """An area, as the lines that fill it and the ones round it."""
        fill = shape.fill
        ink = self.ink(fill.colour, layer)
        if ink is None:
            self.new.note("fill-info: Black areas don't hide what's behind them")
        else:
            self.fill(shape, fill, raw.PENS + ink, layer)
        solid = ink is not None and not ruling.is_ruled(fill)
        pen = shape.pen or (Pen(colour=fill.colour) if solid else None)
        if not pen or self.ink(pen.colour, layer) is None:
            return
        for edge in shape.boundaries:
            self.edge_lines(edge, pen, layer, shape.open)

    def edge_lines(self, edge, pen, layer, is_open=False):
        """The lines and arcs along the edge of an area."""
        if isinstance(edge, Arc):
            self.arc(replace(edge, pen=pen), layer)
        elif isinstance(edge, Outline) and _keeps(edge):
            for part in edge.parts:
                self.edge_lines(part.points if isinstance(part, Line) else part, pen, layer, True)
        else:
            points = [tuple(point[:2]) for point in curves.flatten(edge, ROUGH * self.scale)]
            self.line(edge if is_open and isinstance(edge, list) else points, pen, layer)

    def fill(self, shape, fill, look, layer):
        if ruling.marks(fill) and not ruling.pairs(fill):
            edges = [[point[:2] for point in edge] for edge in curves.boundaries(shape, ROUGH * self.scale)]
            self.new.note("fill-changed: A pattern became lines")
            for points in geometry.repeated_marks(edges, ruling.marks(fill), self.scale, geometry.MOST_CORNERS):
                for start, end in itertools.pairwise(map(self.at, points)):
                    if math.dist(start, end) > NOWHERE:
                        self.add(raw.LINE, layer, look, 0, [(*start, *end)])
            return
        cover = fill.cover * (0.5 if fill.shade else 1)
        if not ruling.pairs(fill):
            self.new.note("fill-changed: A filled area has lines that are close together")
        rules = ruling.pairs(fill) or [(0, SOLID / max(cover, 0.05))]
        for angle, spacing in rules:
            self.hatch(shape.boundaries, spacing, angle, look, layer)

    def text(self, shape, layer):
        records = self.text_records(shape)
        if records:
            self.add(raw.TEXT, layer, self.font(shape, layer), len(shape.text), records)

    def font(self, shape, layer):
        font = letters.FONTS.index(shape.font) + 1 if shape.font in letters.FONTS else 1
        return font * raw.PENS + (self.ink(shape.pen.colour, layer) or 1)

    def text_records(self, shape):
        """A text, which has the corners of its box and then its letters."""
        said = shape.text
        if not said.strip() or not shape.height or shape.height <= 0:
            return None
        high = shape.height / letters.CAPITAL / self.scale
        wide = shape.length / len(said) / self.scale if shape.length else (shape.width or shape.height) / self.scale
        cos, sin = math.cos(shape.angle), math.sin(shape.angle)
        lean = high * math.tan(shape.slant)
        up = lean * cos - high * sin, lean * sin + high * cos
        along = wide * len(said) * cos, wide * len(said) * sin
        x, y = self.at(shape.position)
        x, y = x - up[0] * letters.UNDER, y - up[1] * letters.UNDER
        codes = packed(high) + said.encode("cp437", "replace")
        return [
            (x, y, x + along[0], y + along[1]),
            (packed(wide), x + up[0], y + up[1], x + up[0] + along[0], y + up[1] + along[1]),
            *(codes[place : place + raw.RECORD].ljust(raw.RECORD, b"\0") for place in range(0, len(codes), raw.RECORD)),
        ]

    def dimension(self, line, text, lines, arrow, layer):
        """A dimension and the lines that go up to it, which the program knows by a byte."""
        if not isinstance(line, Line) or not isinstance(text, Text) or len(line.points) != 2:
            return False
        ink = self.ink(line.pen.colour, layer)
        records = self.text_records(text)
        if ink is None or not records or self.ink(text.pen.colour, layer) is None:
            return False
        layer = line.layer or layer
        look = raw.PENS + ink
        tips = [self.at(point) for point in line.points]
        level = layer if layer in self.new.layers and 1 <= layer <= raw.LEVELS else 1
        for start, tip in zip(lines[::-1], tips[::-1], strict=True):
            foot = self.at(start.points[0])
            long = math.dist(foot, tip)
            if long < 1e-3:
                continue
            way = [(b - a) / long for a, b in zip(foot, tip, strict=True)]
            near = [a + tables.GAP * step for a, step in zip(foot, way, strict=True)]
            far = [b + tables.BEYOND * step for b, step in zip(tip, way, strict=True)]
            self.add(raw.LINE, layer, look, raw.EXTENSION, [(*near, *far)])
        first = bytes((raw.DIMENSION * raw.LEVELS + level, self.font(text, layer), len(text.text), len(records)))
        records[0] = first, *records[0]
        self.add(raw.DIMENSION, layer, look, arrow, [(*tips[0], *tips[1]), *records])
        return True

    def reference(self, shape, layer, box):
        place = shape.place
        x, y = self.at(place.origin)
        across, up = (value / self.scale for value in place.scale)
        turn = round(math.degrees(place.angle) * 10) % 3600
        if place.mirrored:
            # One that's the wrong way round has a size under 0.
            up = -up
            turn = turn or 3600
        name = shape.name.encode("ascii", "replace").ljust(NAME)
        level = layer if layer in self.new.layers and 1 <= layer <= raw.LEVELS else 1
        records = [(x, y, across, up), (name, *(box or (x, y, x, y))), (name, x, y, x, y)]
        data = bytes((raw.SYMBOL * raw.LEVELS + level, *divmod(turn, 100), len(records)))
        for place, record in enumerate(records):
            numbers = record if not place else record[1:]
            data += (b"" if not place else record[0]) + b"".join(map(packed, numbers))
        self.items.append(Item(data))


MEASURED = "its own dimension: "  # which no other program calls an object


def _dimension(original, item, usual):
    """The line, the text and what's measured of a dimension, and then what else is drawn of it. None for one that isn't
    straight, as the program only has those, or that has another size on the sheet than it says."""
    if at_real_size(original) is original and dimensions.has_another_size(original, item):
        return None
    look = dimensions.look_of(item, usual)
    if not look or look.measure.type not in (dimensions.ROTATED, dimensions.ALIGNED):
        return None
    measure, shape = look.measure, item.shapes[0]
    drawn = dimensions.picture(measure, shape.text, usual, shape.pen or Pen()) if item.drawn is None else item.drawn
    texts = [part for part in drawn if isinstance(part, Text) and not part.along and part.text.strip()]
    text = texts[0]
    if len(text.text) > MOST_LETTERS or "\n" in text.text:
        return None
    near, tips = text.height / 5, [tip[:2] for tip in measure.tips]
    starts = [measure.points[code][:2] for code in (13, 14)]
    others = [part for shape in drawn if shape is not text for part in _taken_apart(shape)]
    found = [_head(others, tip, measure, near) for tip in tips]
    arrow = 0
    if isinstance(item.source, Figures):
        arrow, others = item.source.item.extra, []
    elif all(found) and found[0][0] == found[1][0]:
        arrow = found[0][0]
        used = [part for _, parts in found for part in parts]
        others = [part for part in others if not any(part is one for one in used)]
    pen = next((part.pen for part in others if _is_on(part, tips, near / 4)), shape.pen or Pen())
    ways = [tips, *zip(starts, tips, strict=True)]
    others = [part for part in others if not any(_is_on(part, way, near) for way in ways)]
    lines = [Line([start, tip], pen) for start, tip in zip(starts, tips, strict=True)]
    word = f"{MEASURED}{arrow} {len(lines)}"
    return replace(item, shapes=[Line(tips, pen), text, *lines, *others], drawn=None, word=word)


def _taken_apart(shape):
    """Lines as single ones."""
    if isinstance(shape, Lines):
        return [Line(points, shape.pen, layer=shape.layer) for points in shape.lines]
    return [shape]


def _is_on(shape, way, near):
    """Whether something is a line that goes from one point to another, or is a part of that. It can go a bit further."""
    if not isinstance(shape, Line) or len(shape.places) != 2:
        return False
    (x, y), (a, b) = way
    long = math.dist(*way)
    if long < near:
        return False
    cos, sin = (a - x) / long, (b - y) / long
    places = [((p[0] - x) * cos + (p[1] - y) * sin, (p[1] - y) * cos - (p[0] - x) * sin) for p in shape.places]
    middle = (places[0][0] + places[1][0]) / 2
    return all(abs(off) < near / 4 for _, off in places) and 0 < middle < long


def _head(shapes, tip, measure, near):
    """The number of the arrow that's most like the one at the end of a dimension, and what was drawn of that. None if
    it's something else."""
    kind, size = dimensions.head_at(shapes, tip, measure, near)
    if kind not in ("arrow", "open"):
        return None
    drawn, far = [], []
    for shape in shapes:
        edges = shape.boundaries if isinstance(shape, Area) else [shape.places] if isinstance(shape, Line) else []
        points = [point[:2] for edge in edges if isinstance(edge, list) for point in edge]
        away = [math.dist(point, tip) for point in points]
        if not points or min(away) > near or max(away) > size * 1.5 + near:
            continue
        if isinstance(shape, Area) or len(points) > 2 or not dimensions.is_along(measure, tip, *points):
            drawn.append(shape)
            far += [point for point, long in zip(points, away, strict=True) if long > size / 2]
    if not far:
        return None
    number = NUMBERED["filled" if any(isinstance(shape, Area) for shape in drawn) else kind]
    other = next(end for end in measure.tips if math.dist(end[:2], tip) > 0)
    ahead = sum((x - tip[0]) * (other[0] - tip[0]) + (y - tip[1]) * (other[1] - tip[1]) for x, y in far)
    return number if ahead > 0 else number + 1, drawn


def _sheets():
    return {number: (name, size) for number, (name, size) in enumerate(zip(NAMES, raw.SHEETS, strict=True))}


def _is_whole(arc):
    return abs(arc.end - arc.start) >= math.tau * (1 - 1e-9)


def _arc_kind(arc):
    return raw.CIRCLE if _is_whole(arc) else raw.PART


def _straighter(points, near):
    """Fewer corners for a line, with none of them left out that are far from it."""
    kept, left = {0, len(points) - 1}, [(0, len(points) - 1)]
    while left:
        first, last = left.pop()
        a, b = points[first], points[last]
        far = [(_off(points[place], a, b), place) for place in range(first + 1, last)]
        if far and max(far)[0] > near:
            middle = max(far)[1]
            kept.add(middle)
            left += [(first, middle), (middle, last)]
    return [points[place] for place in sorted(kept)]


def _off(point, a, b):
    """How far a point is from a line between two others."""
    long = math.dist(a, b)
    if not long:
        return math.dist(point, a)
    return abs((b[0] - a[0]) * (point[1] - a[1]) - (b[1] - a[1]) * (point[0] - a[0])) / long
