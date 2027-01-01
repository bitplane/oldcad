"""Turns a general drawing into an mCAD file.

All that the program has is lines, in groups. Whatever came from there and hasn't changed keeps its rows.
"""

import unicodedata
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.mcad import document as raw
from oldcad.formats.mcad import tables
from oldcad.formats.mcad.convert import PROGRAM, convert
from oldcad.formats.mcad.document import Document, Record
from oldcad.model.shapes import Line, Marker, Text
from oldcad.shared import curves, geometry, lettering
from oldcad.shared.simplify import Limits, at_real_size, simplify

MOST_POINTS = 255  # in one object. The program cuts up a longer one, with a gap, and the first part loses its colour
MOST_RECORDS = 10000  # which is what the program was tried with
FURTHEST = 2e6  # that a number can be from 0. The bigger they are, the longer the program takes to show anything
FINEST = 2.0**-24  # of a number, is as fine as the program's are
WIDEST = 1 / 150  # of a drawing, for a line that can be shown as a single one
LEAN = 1e-3  # of its height, for a drawing that has no width


def _length(text):
    """How long a text is, in widths of a letter."""
    return max(0, (len(text) - 1) * tables.STEP + tables.WIDTH) / tables.WIDTH


LIMITS = Limits(
    program=PROGRAM,
    unit="",
    says_unit=False,
    shapes=(Line, Marker, Text),
    styles=tables.STYLES,
    in_dots=True,
    # The second black and the colour of the grid aren't any use to other drawings.
    palette=tuple(tables.PAPER if number in (1, 2) else rgb for number, rgb in enumerate(tables.PENS)),
    paper=tables.PAPER,
    layers=65536,  # which only matter for their colours
    first_layer=0,
    layer_name=0,
    hides_layers=False,
    letters="latin-1",
    length_of=_length,
    points=MOST_POINTS,
    wide_lines=True,
    several=True,
    groups=True,
    furthest=FURTHEST,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    if before and before == original:
        return source.to_bytes(), []
    same = _unchanged(before.objects, original.objects) if before else set()
    limits = replace(LIMITS, palette=tables.PENS) if original.program == PROGRAM else LIMITS
    new = simplify(at_real_size(original), limits, same=same)
    return _Writer(original, new, same).run()


def _unchanged(before, objects):
    """The numbers of the objects that are as they were in the file, and of any in a group that's only lost some."""
    were = {item.id: item for item in before}
    same = set()
    for item in objects:
        old = were.get(item.id)
        if old == item:
            same.add(item.id)
        elif old and replace(old, children=[]) == replace(item, children=[]):
            same |= _unchanged(old.children, item.children)
    return same


class _Writer:
    def __init__(self, original, new, same):
        self.original, self.new, self.same = original, new, same
        self.across = 0

    def run(self):
        self.across = self.size()
        records = []
        for item in self.new.objects:
            if any(child.children for child in item.children):
                self.new.note("A group inside another one is part of that now")
            found = self.records(item, item.layer)
            for place, record in enumerate(found):
                joined = place < len(found) - 1
                # What's the same keeps its rows, unless it's joined to something else or nothing ends it.
                if record.joined != joined or not _ended(record.rows):
                    record = replace(record, joined=joined, rows=b"")
                records.append(record)
        if len(records) > MOST_RECORDS:
            raise FormatError(f"mCAD can only have {MOST_RECORDS} objects, and this needs {len(records)}")
        self.check(records)
        return Document(records).to_bytes(), self.new.notes

    def size(self):
        points = [point for item in self.new.everything() for shape in item.shapes for point in _places(shape)]
        if not points:
            return 0
        return max(max(values) - min(values) for values in zip(*(point[:2] for point in points), strict=True))

    def records(self, item, layer, same=False):
        """The records for an object and everything in it."""
        layer = layer if item.layer is None else item.layer
        same = same or item.id in self.same
        if same and not item.children:
            return [item.source]
        found = [record for shape in item.shapes for record in self.shape(shape, layer)]
        return found + [record for child in item.children for record in self.records(child, layer, same)]

    def shape(self, shape, layer):
        layer = layer if shape.layer is None else shape.layer
        if isinstance(shape, Marker):
            # They can't be seen, so only the program's own are any use.
            if self.original.program == PROGRAM and shape.kind == "point":
                return [Record([point[:2]]) for point in shape.points]
            self.new.note("A mark for the screen was left out")
            return []
        if isinstance(shape, Text):
            return self.text(shape, layer)
        return [self.line(part, layer) for part in self.thin(shape)]

    def thin(self, shape):
        """A line without a width, or both edges of one that's so wide that they'd show."""
        width = shape.pen.width
        if not width:
            return [shape]
        pen = replace(shape.pen, width=0)
        if width <= self.across * WIDEST:
            self.new.note("A wide line became a thin one")
            return [replace(shape, pen=pen)]
        self.new.note("A wide line became its edges")
        edges = [geometry.widen(points, width) for points in curves.strokes(shape, 0)]
        return [
            replace(shape, points=points[start : start + MOST_POINTS], closed=False, pen=pen)
            for points in edges
            if points
            for start in range(0, len(points) - 1, MOST_POINTS - 1)
        ]

    def line(self, shape, layer):
        points = [point[:2] for point in shape.points]
        if shape.closed and points[0] != points[-1]:
            points.append(points[0])
        colour = shape.pen.colour
        if colour.by:
            colour = self.new.layers[layer if layer in self.new.layers else min(self.new.layers)].colour
        style = tables.STYLES.index(shape.pen.dots) if shape.pen.dots in tables.STYLES else raw.SOLID
        pen = raw.USUAL_PEN if colour.number is None else colour.number
        return Record(points, style, pen)

    def text(self, shape, layer):
        """A text as the lines of its letters, which is all that the program makes of one too."""
        letters = lettering.KNOWN[tables.FONT].letters
        plain = "".join(_nearest(letter, letters) for letter in shape.text)
        if not plain.strip() or not shape.height:
            return []
        if plain != shape.text:
            self.new.note("Some of the letters became the nearest ones that there are")
        self.new.note("A text became lines, as mCAD has no others")
        lines = lettering.lines(replace(shape, text=plain, font=tables.FONT)).lines
        return [self.line(Line(points, replace(shape.pen, dots=())), layer) for points in lines]

    def check(self, records):
        """What the program can't take, or not as exactly as it is."""
        points = [point for record in records for point in record.points]
        if not points:
            self.new.note("mCAD can save an empty drawing, but it stops when it opens one")
            return
        furthest = max(abs(value) for point in points for value in point)
        error = max(furthest * FINEST, 5e-6)
        if self.across and error > self.across / 2000 and not self.same:
            self.new.note("The program's numbers aren't exact enough for something so small or far away", error)
        xs, ys = zip(*points, strict=True)
        if max(xs) - min(xs) > 2 * error:
            return
        # The program divides by the width of a drawing when it opens it.
        long = next((record for record in records if len(record.points) > 1), records[0])
        move = max((max(ys) - min(ys)) * LEAN, 4 * error)
        x, y = long.points[-1]
        where = records.index(long)
        records[where] = replace(long, points=[*long.points[:-1], (x + move, y)], rows=b"")
        self.new.note("A line leans a little, as mCAD stops when it opens a drawing without any width", move)


def _ended(rows):
    """Whether there's an empty row at the end, so that something else can come after."""
    return rows[len(rows.rstrip()) :].count(b"\n") > 1


def _places(shape):
    return [shape.position] if isinstance(shape, Text) else shape.points


def _nearest(letter, letters):
    """The same letter if there's one, or else without its accent, or a question mark."""
    plain = unicodedata.normalize("NFKD", letter)[0]
    return next((one for one in (letter, plain) if one in letters or one.isspace()), "?")
