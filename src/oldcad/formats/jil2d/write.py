"""Turns a general drawing into a JIL2D file.

The program has lines with straight parts and arcs, texts, dimensions, and copies of the figures in its libraries. Each
line has one of 7 styles, and everything is black. The sheet's size isn't in the file, and its scale is a text buffer.
"""

import itertools
import math
import statistics
import struct
from dataclasses import replace

from oldcad.errors import CannotWrite
from oldcad.formats.jil2d import document as raw
from oldcad.formats.jil2d import figures, letters, own
from oldcad.formats.jil2d.convert import CONSTRUCTION, PROGRAM, STYLES, convert, scale_of
from oldcad.formats.jil2d.document import Copy, Document, Record
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Arc, Area, Dimension, Line, Lines, Marker, Pen, Reference, Text
from oldcad.shared import atari, curves, dimensions, geometry, lettering, native, parts, ruling
from oldcad.shared.ruling import Hatch
from oldcad.shared.scales import paper_for
from oldcad.shared.simplify import DOT, Limits, at_real_size, nearest_style, simplify

SHEETS = (279.4, 215.9), (431.8, 279.4), (558.8, 431.8), (863.6, 558.8), (1117.6, 863.6)  # in millimetres
INCH = UNITS["in"]
LETTERS = figures.HEIGHT * INCH  # millimetres that a text usually is high on paper
ROUGH = 0.03  # millimetres on paper that short lines can be from a curve
SOLID = 0.35  # millimetres between the lines of a filled area
MOST_RULES = 300  # of those in one area
MOST_POINTS = 300  # in one line, as the program takes longer and longer for each of them
MOST_SAVED = 400  # lines that the shareware saves. It opens and shows more
LAST_LAYER = 31999
PLAIN, WIDE = 1, 3  # line styles
WIDEST = 0.5  # millimetres that a line is wide at least to be a wide one here
# How many times as big as the program's own the numbers of dimensions can be, before the scale has to be another.
LEAST, MOST = 0.7, 1.45
LEAST_KNOWN = 0.5  # the same if the drawing says what scale it's at
SMALLEST = 0.6  # times smaller that letters can be to fit in the same space
# What the program does when the scale changes, first for the one in the file and afterwards as usual.
USE, SHOW = b".draw-scale $DWGSCALE", b"print-title"
LIMITS = Limits(
    program=PROGRAM,
    unit="in",
    shapes=(Line, Lines, Arc, Area, Hatch, Text, Reference),
    styles=tuple(STYLES.values()),
    in_dots=True,
    weights=(1, WIDE),
    paper=atari.WHITE,
    layers=LAST_LAYER + 1,
    first_layer=0,
    layer_name=0,
    hides_layers=False,
    text=255,
    letters="utf-8",
    length_of=len,
    line_spacing=figures.ROW,
    slants=True,
    mirrored_text=True,
    even=True,
    nested=False,
    wide_pens=True,
    wide_lines=True,
    spacing=True,
    ends=True,
    holes=True,
    several=True,
    keeps=lambda shape: isinstance(shape, Dimension) and isinstance(shape.style, own.Made),
    keeps_fill=lambda fill: True,
    keeps_copy=lambda symbol, place: False,
)


def write(original):
    """The bytes of a drawing, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was.
    """
    source = original.source if isinstance(original.source, Document) else None
    before = _before(original, source) if source else None
    original = native.given_back(original, Document)
    if before and before == replace(original, format=before.format):
        return source.data, []
    return _Writer(original, source, before).run()


def _before(original, source):
    """What was read from a file, with the figures that were beside it."""
    figures = {item.source.name: item.source for item in original.symbols if isinstance(item.source, raw.Figure)}
    data = struct.pack(">3H", raw.LIBRARY, raw.FIRST, len(figures)) + b"".join(
        figure.name + b"\0" + struct.pack(">H", len(figure.records)) + b"".join(map(Record.to_bytes, figure.records))
        for figure in figures.values()
    )
    return convert(source, {"standard.lib": data}.get)


class _Writer:
    def __init__(self, original, source, before):
        self.original, self.same, self.notes, self.symbols = original, {}, [], {}
        self.source = source if before and source.figures is None else None
        self.paper = paper_for(original, SHEETS, SHEETS[0], LETTERS)
        unit = original.front.unit if self.paper.whole else original.unit
        self.unit = "in" if unit in ("in", "ft", "yd", "mi") or not unit and self.source else "mm"
        size = UNITS[self.unit] / INCH
        scale = self.scale()
        if self.source and before.unit == original.unit == self.unit:
            were = {item.id: item for item in before.objects}
            self.same = {item.id: item.source for item in original.objects if were.get(item.id) == item}
            old = {item.id: item for item in before.symbols}
            self.symbols = {item.id for item in original.symbols if old.get(item.id) == item}
            self.inch = scale_of(source) or 1
        else:
            self.source = None
            self.inch = scale / size  # how long an inch on paper is in the file's unit
            if scale != 1:
                self.notes.append(f"scale-changed: It's at 1:{scale:g} on paper")
        self.size = 1 / self.inch  # inches on paper for one in the file
        self.records, self.copies = [], []

    def scale(self):
        """How many times smaller things are on paper.

        The program's dimensions have one size there. If those of the drawing are very different, they say what it is,
        or else their numbers would be on top of other things.
        """
        usual, original = self.paper.scale, self.original
        items = [item for item in original.everything() if any(isinstance(shape, Dimension) for shape in item.shapes)]
        high = [
            shape.height * size * UNITS.get(unit, 1) / LETTERS
            for item in items
            for unit, size in [self.size_of(item)]
            for shape in item.drawn or ()
            if isinstance(shape, Text) and shape.height
        ]
        if not high:
            return usual
        needed = statistics.median(high)
        known = original.front or any(layer.scale for layer in original.layers.values())
        least, scales = (LEAST_KNOWN, (usual,)) if known else (LEAST, (1, usual))
        near = (scale for scale in scales if least < needed / scale < MOST)
        return next(near, float(f"{needed:.2g}"))

    def size_of(self, item):
        """The unit that something is in, and how many times bigger it is in the file than in the drawing."""
        view = self.original.views.get(item.view) if self.paper.whole else None
        return (view.unit or self.original.unit, 1 / (view.scale or 1)) if view else (self.original.unit, 1)

    def run(self):
        plain = at_real_size(self.with_dimensions(self.original))
        limits = replace(LIMITS, unit=self.unit, keeps=self.keeps, keeps_copy=self.keeps_copy)
        self.rough = ROUGH / INCH * self.inch
        self.new = simplify(plain, limits, self.rough, same=self.same)
        for note in self.notes:
            self.new.note(note)
        self.own_layers = False
        for item in self.new.objects:
            if item.id in self.same:
                self.add(self.same[item.id])
            else:
                self.object(item)
        if self.own_layers:
            self.new.note("layer-changed: Texts, dimensions and hatching are on layers of their own")
        if max(len(self.records), len(self.copies)) > raw.MOST:
            raise CannotWrite(f"It has {len(self.records)} lines, which is more than JIL2D has room for")
        if len(self.records) > MOST_SAVED:
            self.new.note(f"file-info: The shareware can open and show it, but only saves {MOST_SAVED} lines")
        made = Document(self.records, self.copies, self.buffers(), promised=self.source.promised if self.source else 1)
        return made.to_bytes(), self.new.notes

    def add(self, record):
        (self.copies if isinstance(record, Copy) else self.records).append(record)

    def buffers(self):
        """What the program has to know besides the lines."""
        if self.source:
            return self.source.buffers
        found = []
        if abs(self.size - 1) > 1e-9:
            # Each command is for the next time that it changes, so it's 1 before it's what it should be.
            name = raw.SCALE.encode()
            found += [(name, b"1", USE), (name, f"{self.size:.7g}".encode(), SHOW)]
        if self.unit != "in":
            found.append((raw.UNIT.encode(), self.unit.encode(), b""))
        return found

    def keeps(self, shape):
        """Whether something stays as it is: a dimension of the program, or a copy of a figure that isn't here."""
        if isinstance(shape, Reference):
            place = shape.place
            return bool(self.source) and place.flat and place.even and not place.mirrored
        return LIMITS.keeps(shape)

    def keeps_copy(self, symbol, place):
        return symbol.id in self.symbols and not place.mirrored

    # Dimensions.

    def with_dimensions(self, original):
        """A drawing with the program's own dimensions, which are always level or upright, or go along what they measure."""

        def make(item):
            unit, size = self.size_of(item)
            times = UNITS.get(unit, 1) / UNITS[self.unit] * size
            times = 1 if abs(times - 1) < 1e-9 else times
            scale = self.inch / times  # an inch on paper, in the unit that it's in
            return own.made(item, figures.HEIGHT * scale, times, scale, self.notes.append)

        return dimensions.remade(original, self.same, make, placed=False)

    # Objects.

    def object(self, item):
        pen, chain, self.construction = None, [], item.word == CONSTRUCTION
        for shape in item.shapes:
            layer = item.layer if shape.layer is None else shape.layer
            if isinstance(shape, Line | Arc):
                if self.unseen(shape.pen.colour, layer):
                    continue
                self.ends(shape, layer)
                # What goes on from the one before is the same line, if it looks like it.
                look = self.style(shape.pen), layer
                part = _part(shape)
                if not part:
                    continue
                if chain and look == pen and math.dist(_end(chain[-1]), _start(part)) < 1e-6 * self.inch:
                    chain.append(part)
                    continue
                self.chain(chain, pen)
                chain, pen = [part], look
                continue
            self.chain(chain, pen)
            chain = []
            self.shape(shape, layer)
        self.chain(chain, pen)

    def shape(self, shape, layer):
        if isinstance(shape, Area):
            self.area(shape, layer)
        elif isinstance(shape, Text):
            self.text(shape, layer)
        elif isinstance(shape, Dimension):
            self.dimension(shape, layer)
        elif isinstance(shape, Hatch):
            self.rule(shape.boundaries, [(shape.angle, shape.spacing)], shape.pen, layer)
        elif isinstance(shape, Lines):
            self.lines(shape, layer)
        elif isinstance(shape, Reference):
            place = shape.place
            self.copies.append(Copy(letters.encode(shape.name), tuple(place.origin[:2]), place.angle, place.scale[0]))
        elif not isinstance(shape, Marker):
            part = _part(shape)
            self.chain([part] if part else [], (self.style(shape.pen), layer))

    def unseen(self, colour, layer):
        """Whether something has the colour of the paper, as everything here is black."""
        rgb = self.new.rgb(colour, layer)
        if rgb is None or tuple(rgb) == atari.BLACK:
            return False
        if tuple(rgb) == atari.WHITE:
            self.new.note("object-info: What has the colour of the paper was left out, as it would be black")
            return True
        self.new.note("colour-changed: Everything is black")
        return False

    def style(self, pen):
        """The number of a line style."""
        width = pen.width * (1 if pen.on_paper else self.size * INCH) or max(0, pen.weight - 1) * DOT
        wide = width >= WIDEST
        if width and not 0.8 < width / (WIDE * DOT if wide else DOT) < 1.25:
            self.new.note("width-changed: Lines are thin, or about a millimetre wide")
        if any(pen.dots):
            near = nearest_style(pen.dots, [*STYLES.values()])
            if wide:
                self.new.note("width-changed: Lines with dashes are thin")
            return next(number for number, dots in STYLES.items() if dots == near)
        return WIDE if wide else PLAIN

    def look(self, style):
        return style << raw.STYLE | raw.CONSTRUCTION * self.construction

    def ends(self, shape, layer):
        """Arrows, as what they're made of."""
        if any(getattr(shape, "ends", ())):
            for part in parts.line_ends(shape, self.inch / INCH):
                self.shape(part, layer)

    def chain(self, chain, look):
        """Lines and arcs that go on from each other, as one line of the program. Long ones are several."""
        if not chain:
            return
        style, layer = look
        points, closed = [[*_start(chain[0]), 0]], False
        for part in chain:
            if isinstance(part, list):
                points += ([*point, raw.DRAWN] for point in part[1:])
                continue
            centre, *_, turn = part
            points[-1][2] |= raw.ON_ARC
            points.append([*centre, raw.DRAWN | raw.ON_ARC | raw.CENTRE | (raw.CLOCKWISE if turn < 0 else 0)])
            points.append([*_end(part), raw.ON_ARC])
        if len(chain) == 1 and not isinstance(chain[0], list) and abs(chain[0][4]) >= math.tau * (1 - 1e-9):
            # The program's own circles start and end in the middle.
            centre = [*chain[0][0], 0]
            points = [centre, points[0], points[1], [*points[0]], centre]
        elif len(points) > 3 and points[-1][:2] == points[0][:2] and points[-1][2] == raw.DRAWN:
            points[0][2] |= raw.DRAWN
            closed = True
            points.pop()
        if len(points) > MOST_POINTS:
            if closed:
                points.append([*points[0][:2], raw.DRAWN])
                points[0][2] &= ~raw.DRAWN
            self.new.note(f"line-changed: Lines with more than {MOST_POINTS} points are several, as it would be slow")
        while len(points) > MOST_POINTS:
            last = MOST_POINTS - 1
            while points[last][2] & raw.CENTRE or last + 1 < len(points) and points[last + 1][2] & raw.CENTRE:
                last -= 1
            self.line(points[: last + 1], layer, self.look(style))
            points = [[*points[last][:2], 0], *points[last + 1 :]]
        self.line(points, layer, self.look(style))

    def line(self, points, layer, look):
        layer = min(max(layer or 0, 0), LAST_LAYER) if layer != raw.HATCHES else layer
        self.records.append(Record(layer, look, tuple(map(tuple, points))))

    def lines(self, shape, layer):
        if self.unseen(shape.pen.colour, layer):
            return
        if self.hatched(layer, shape.lines):
            self.hatching(shape.lines, shape.pen)
            return
        for points in shape.lines:
            if part := _part(Line(points, shape.pen)):
                self.chain([part], (self.style(shape.pen), layer))

    @staticmethod
    def hatched(layer, lines):
        return layer == raw.HATCHES and all(len(line) == 2 for line in lines)

    # Texts.

    def text(self, shape, layer):
        rows = [row.rstrip() for row in shape.text.split("\n")]
        if not any(rows) or not shape.height or shape.height <= 0 or self.unseen(shape.pen.colour, layer):
            return
        said = [letters.known(row) for row in rows]
        if said != [row.translate(letters.LOOKS) for row in rows]:
            self.new.note("text-changed: Some of the letters became the nearest ones that the program has")
        if abs(shape.slant) > math.radians(1) or shape.mirrored:
            drawn = lettering.drawn(replace(shape, text="\n".join(said)), letters.FONT, self.new.note)
            for points in drawn.lines if drawn else ():
                if part := _part(Line(points, drawn.pen)):
                    self.chain([part], (PLAIN, layer))
            return
        longest, high = max(map(len, said)), shape.height
        gap = 1 - letters.WIDTH / letters.HEIGHT  # after the last letter, in heights
        length = shape.length or longest * (shape.width or high)
        fits = length / (longest - gap) / high
        if fits < 0.97:
            self.new.note("text-changed: The letters of some texts are smaller, as they're wider in the program")
            high *= max(fits, SMALLEST)
        elif fits > 1.03 and longest > 1:
            self.new.note("text-changed: Some texts are shorter, as the letters are always as wide as they're high")
        side = {"left": -1, "centre": 0, "right": 1}[shape.align]
        angle = math.remainder(shape.angle, math.tau)
        cos, sin = math.cos(angle), math.sin(angle)
        step = shape.line_spacing * shape.height
        together = len(said) > 1 and side < 0 and abs(step / high - figures.ROW) < 0.05
        rows = [("\n".join(said), len(said) - 1)] if together else [(row, place) for place, row in enumerate(said)]
        for text, row in rows:
            if not text.strip():
                continue
            along, down = (side + 1) / 2 * gap * high, row * step
            place = shape.position[0] + along * cos + down * sin, shape.position[1] + along * sin - down * cos
            look = PLAIN << raw.STYLE | raw.IS_TEXT
            point, said = (*place, 0), letters.encode(text)
            self.own_layers |= layer != raw.TEXTS
            self.records.append(
                Record(raw.TEXTS, look, (point,), said, 0, (side, -1), angle, high * self.size, self.inch)
            )

    def dimension(self, shape, layer):
        if self.unseen(shape.pen.colour, layer):
            return
        points = [(*point[:2], raw.DRAWN if place else 0) for place, point in enumerate(shape.places)]
        self.own_layers |= layer != raw.DIMENSIONS
        look = PLAIN << raw.STYLE | raw.IS_DIMENSION
        kind, words = shape.style.kind, letters.encode(shape.style.words)
        self.records.append(Record(raw.DIMENSIONS, look, tuple(points), words, kind))

    # Areas.

    def area(self, shape, layer):
        """An area, as a hatching with close lines, and the lines round it."""
        fill = shape.fill
        if ruling.marks(fill) and not ruling.pairs(fill):
            self.new.note("fill-changed: A pattern became lines")
            if edges := self.edges(shape.boundaries):
                lines = geometry.repeated_marks(edges, ruling.marks(fill), self.inch / INCH, geometry.MOST_CORNERS)
                self.ruled(lines, Pen(colour=fill.colour), layer)
        elif ruling.pairs(fill):
            lines = [(angle, spacing * self.inch / INCH) for angle, spacing in ruling.pairs(fill)]
            self.rule(shape.boundaries, lines, Pen(colour=fill.colour), layer)
        else:
            self.solid(shape, layer)
        if not shape.pen or self.unseen(shape.pen.colour, layer):
            return
        look = self.style(shape.pen), layer
        for boundary in shape.boundaries:
            if isinstance(boundary, Arc):
                self.chain([_part(boundary)], look)
                continue
            points = [point[:2] for point in curves.flatten(boundary, self.rough)]
            if part := _part(Line(points, shape.pen, not shape.open)):
                self.chain([part], look)

    def solid(self, shape, layer):
        rgb, fill = self.new.rgb(shape.fill.colour, layer), shape.fill
        if rgb is not None and tuple(rgb) == atari.WHITE:
            self.new.note("fill-info: An area that's the colour of the paper doesn't hide what's behind it")
            return
        edges = self.edges(shape.boundaries)
        if not edges:
            return
        self.new.note("fill-changed: A filled area has lines that are close together")
        across, up = (max(values) - min(values) for values in zip(*itertools.chain(*edges), strict=True))
        cover = fill.cover * (0.5 if fill.shade else 1)
        if fill.dots:
            cover = sum(byte.bit_count() for byte in fill.dots) / (8 * len(fill.dots))
        spacing = max(SOLID / INCH * self.inch / max(0.05, cover), min(across, up) / MOST_RULES)
        self.rule(shape.boundaries, [(0 if across >= up else math.pi / 2, spacing)], Pen(colour=fill.colour), layer)

    def edges(self, boundaries):
        edges = [[point[:2] for point in edge] for edge in curves.boundaries(Area(boundaries, None), self.rough)]
        return [edge for edge in edges if len(edge) > 2]

    def rule(self, boundaries, ways, pen, layer):
        """Lines all over an area, for angles and how far they're apart."""
        if edges := self.edges(boundaries):
            lines = [geometry.hatch_lines(edges, spacing, angle, geometry.MOST_CORNERS) for angle, spacing in ways]
            self.ruled(itertools.chain(*lines), pen, layer)

    def ruled(self, lines, pen, layer):
        if not self.unseen(pen.colour, layer):
            self.own_layers |= layer != raw.HATCHES
            self.hatching(lines, pen)

    def hatching(self, lines, pen):
        """Lines that don't go on from each other, as the program keeps its own hatching."""
        points = []
        for line in lines:
            points += ((*point[:2], raw.DRAWN if place else 0) for place, point in enumerate(line))
        look = self.look(self.style(pen))
        for start in range(0, len(points), MOST_POINTS):
            self.line(points[start : start + MOST_POINTS], raw.HATCHES, look)


def _part(shape):
    """A line as its points, or an arc as its centre, radius, start, end and turn. None if it has no size."""
    if isinstance(shape, Arc):
        turn = max(min(shape.end - shape.start, math.tau), -math.tau)
        return (
            (tuple(shape.centre[:2]), shape.radius, shape.start, shape.end, turn) if shape.radius > 0 and turn else None
        )
    points = [tuple(point[:2]) for point in shape.places]
    if shape.closed and len(points) > 2:
        points.append(points[0])
    points = [point for place, point in enumerate(points) if not place or point != points[place - 1]]
    if not points:
        return None
    return points if len(points) > 1 else points * 2


def _start(part):
    return part[0] if isinstance(part, list) else dimensions.towards(part[0], part[2], part[1])


def _end(part):
    return part[-1] if isinstance(part, list) else dimensions.towards(part[0], part[2] + part[4], part[1])
