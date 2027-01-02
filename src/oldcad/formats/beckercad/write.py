"""Turns a general drawing into a BeckerCAD file, with everything on a sheet of its paper."""

import itertools
import math
from dataclasses import replace

from oldcad.formats.beckercad import document as raw
from oldcad.formats.beckercad import figures, letters, own, tables
from oldcad.formats.beckercad.convert import PROGRAM, Ours, Scale, convert, setting_of, sheet_of
from oldcad.formats.beckercad.document import Document
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Arc, Area, Dimension, Ellipse, Line, Pen, Text
from oldcad.shared import curves, geometry, native, ruling
from oldcad.shared.black_and_white import INK, PALETTE, PAPER, in_black_and_white, is_plain
from oldcad.shared.paper import Paper
from oldcad.shared.simplify import Limits, at_real_size, simplify

FINE = 0.02  # millimetres on paper that short lines can be from a curve
ROUGHER = FINE, 0.1, 0.4, 1
WHOLE = 0.02  # degrees that the end of an arc can be from a whole one
DENSE = 0.6  # millimetres from one line to the next in an area that's all black
CLOSEST = 0.5  # and the least in any other
WIDEST = 4  # the number of the widest pen
SHEETS = {
    (number, standing): ("", size[::-1] if standing else size)
    for number, size in enumerate(tables.SHEETS)
    for standing in (False, True)
}
EDGE = Pen(colour=INK)  # round an area that's all black and has no other line
USUAL = (4, True), (4, False)  # A4
TITLE = '"BCAD V1.2"'
SPACING = 0.6, 1  # the most that letters can be closer together or further apart than usual, in letters
STROKES = {"freehand": raw.STROKE, "crosshatch": raw.HATCH}  # the words for the lines of these


def _keeps(shape):
    return isinstance(shape, Dimension) and isinstance(shape.style, Ours)


LIMITS = Limits(
    program=PROGRAM,
    unit="",
    shapes=(Line, Arc, Ellipse, Area, Text),
    styles=tables.DASHES,
    in_dots=True,
    palette=PALETTE,
    paper=PAPER.rgb,
    layers=300,
    layer_name=0,
    hides_layers=False,
    letters="utf-8",
    length_of=letters.length_of,
    turned_text=tuple(range(360)),
    slants=(0, letters.SLANT),
    mirrored_text=True,
    underlines=True,
    bold=True,
    wide_pens=True,
    spacing=True,
    holes=True,
    several=True,
    aligns=("left",),
    keeps_fill=lambda fill: True,
    keeps=_keeps,
    furthest=1e9,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was. A symbol becomes a drawing.
    """
    source = original.source if isinstance(original.source, Document) and not original.source.is_symbol else None
    before = convert(source) if source else None
    original = native.given_back(original, Document)
    if before and before == replace(original, format=before.format, notes=before.notes):
        return source.to_bytes(), []
    usable = before and before.unit == original.unit and before.sheets == original.sheets
    if not usable or before.views != original.views:
        source = before = None
    were = {item.id: item for item in before.objects} if before else {}
    same = {item.id for item in original.objects if were.get(item.id) == item}
    writer = _Writer(original, source, same)
    return writer.run(), writer.new.notes


class _Writer:
    def __init__(self, original, source, same):
        self.source, self.same, self.old_groups = source, same, original.groups
        self.groups = itertools.count(1)
        notes = []
        if source:
            self.scale = Scale.of(source)
            self.size = self.scale.size  # of the drawing's units in a step on the paper
            self.setting = setting_of(source, self.scale)
            self.up = (sheet_of(source) or (0, 0))[1] * tables.MILLIMETRES
            self.fonts = [letters.name_of(source.word(line)) for line in (raw.FONT, raw.FONT2)]
            plain = at_real_size(original)
        else:
            self.paper = Paper(original, PROGRAM, SHEETS, 1, USUAL)
            self.real = UNITS.get(original.unit, 1)  # millimetres in one of the drawing's units
            self.size = self.paper.scale / self.real / tables.MILLIMETRES
            self.setting, notes = None, self.paper.notes
            plain = self.paper.scaled(at_real_size(original))
            self.fonts = _fonts(original)
        plain, coloured = in_black_and_white(plain, same)
        plain, self.setting = own.remade(plain, same, self.size * tables.MILLIMETRES, self.setting)
        plain = replace(plain, groups=[], objects=[_spaced(item) for item in plain.objects])
        self.new = simplify(plain, LIMITS, tolerance=FINE * tables.MILLIMETRES * self.size / 4, same=same)
        if coloured:
            self.new.note("colour-changed: Its colours are black and white, as the Atari's screen was")
        for text in notes:
            self.new.note(text)

    def run(self):
        new = self.new
        if self.source:
            taken = {row[raw.GROUP] for item in new.objects if item.id in self.same for row in item.source}
            self.groups = itertools.count(max(taken, default=0) + 1)
        group_of = self.grouped()
        found = []  # the rows of each thing, and if they're only the filling of it
        for self.fine in ROUGHER:
            found = [
                (rows, filling) for item in new.objects for rows, filling in self.item(item, group_of.get(item.id))
            ]
            if sum(len(rows) for rows, filling in found if not filling) <= raw.MOST_OBJECTS:
                break
        if self.fine != FINE:
            self.once("curve-changed: Curves are rougher, as the program only has room for 32500 objects")
        rows = self.chosen(found)
        return self.document(rows).to_bytes()

    def once(self, text):
        """A note that doesn't say how often, as everything can be looked at more than once."""
        if all(not text.endswith(note.text) for note in self.new.notes):
            self.new.note(text)

    def grouped(self):
        """The number for each object that's in a group. It can only be in one."""
        found = {}
        for group in self.old_groups:
            number = next(self.groups)
            for member in group.members:
                found.setdefault(member, number)
        return found

    def chosen(self, found):
        """All the rows, or as many as there's room for. The lines that fill an area are the first to go."""
        room = raw.MOST_OBJECTS - sum(len(rows) for rows, filling in found if not filling)
        kept = set()
        for count, place in sorted((len(rows), place) for place, (rows, filling) in enumerate(found) if filling):
            if count <= room:
                room -= count
                kept.add(place)
            else:
                self.once("fill-lost: An area isn't filled, as the program only has room for 32500 objects")
        rows = [row for place, (rows, filling) in enumerate(found) if not filling or place in kept for row in rows]
        if len(rows) > raw.MOST_OBJECTS:
            self.new.note(
                "object-lost: The program only has room for 32500 objects", count=len(rows) - raw.MOST_OBJECTS
            )
        return rows[: raw.MOST_OBJECTS]

    # The start of the file.

    def document(self, rows):
        layers = max([1, *(row[raw.LAYER] for row in rows)])
        if self.source:
            lines = list(self.source.lines)
            lines[raw.LAYERS] = str(max(layers, int(self.source.number(raw.LAYERS, 1))))
            return Document(lines, rows, self.source.memory or [0] * 12, self.source.rest)
        number, standing = self.paper.number
        name, per_metre = self.unit()
        files = [f'"CADFONTS\\{letters.FILES[font]}.FNT"' if font else '""' for font in self.fonts]
        step = f"{tables.STEP * self.paper.scale:.6E}"
        digits, power = step.split("E")
        digits = digits.rstrip("0")
        lines = [
            TITLE,
            *files,
            str(number),
            str(int(standing)),
            "0",
            "1",
            str(layers),
            str(self.setting.precision),
            f"{digits}{'0' * digits.endswith('.')}E{power}",
            f'" {name}"',
            f"{per_metre:g}",
            str(self.setting.ends),
            "0" if self.setting.unit else "1",
            "212",
            "0",
        ]
        return Document(lines, rows, [0] * 12)

    def unit(self):
        """The program's name for the drawing's unit, and how many of those there are in a metre.

        If that's what it would write itself, its dimensions have fractions, and decimals if it's closer.
        """
        for name, (known, ours, times) in tables.UNITS.items():
            if ours == self.new.unit and times == 1:
                return name, known if self.setting.fractions else float(f"{1000 / UNITS[ours]:.6g}")
        return "mm", 1000

    # What's in it.

    def at(self, point):
        """Where a point is on the paper, in steps from the top left."""
        if self.source:
            return _whole(point[0] / self.size), _whole(self.up - point[1] / self.size)
        x, y = self.paper.at([value * self.real for value in point[:2]])
        return _whole(x * tables.MILLIMETRES), _whole(y * tables.MILLIMETRES)

    def item(self, item, group):
        """The rows for each part of an object, and whether they only fill an area."""
        if item.id in self.same:
            yield [list(row) for row in item.source], False
            return
        for shape in item.shapes:
            layer = item.layer if shape.layer is None else shape.layer
            self.layer, self.kind = layer or 1, STROKES.get(item.word, raw.LINE)
            if isinstance(shape, Area):
                yield self.filling(shape, group), True
                pen = shape.pen or (EDGE if is_plain(shape.fill) and shape.fill.colour == INK else None)
                if pen and pen.colour != PAPER:
                    for edge in shape.boundaries:
                        line = Line(edge, pen, not shape.open or not shape.pen) if isinstance(edge, list) else edge
                        yield self.strokes(line, pen, group), False
                continue
            pen = getattr(shape, "pen", None)
            if pen and pen.colour == PAPER:
                self.once("colour-lost: Something white was left out")
                continue
            if isinstance(shape, Text):
                yield self.text(shape), False
            elif isinstance(shape, Dimension):
                yield self.dimension(shape, group), False
            else:
                yield self.strokes(shape, shape.pen, group), False

    def row(self, kind, *values, group=None):
        """One record, or none if a number in it is too big for the file."""
        row = [kind, *values]
        row += [0] * (raw.GROUP - len(row)) + [group or 0, self.layer, 0]
        if max(map(abs, row)) > raw.MOST:
            self.once("object-lost: Something was too far away for the paper, and was left out")
            return []
        return [row]

    def pen(self, pen):
        """The number of the width and the dashes."""
        wide = pen.width if pen.on_paper else pen.width / self.size / tables.MILLIMETRES
        if not wide and pen.weight > 1:
            wide = tables.WIDTHS[tables.USUAL] * pen.weight
        width = min(range(len(tables.WIDTHS)), key=lambda number: abs(tables.WIDTHS[number] - wide))
        return (tables.DASHES.index(pen.dots) if pen.dots in tables.DASHES else 0) * tables.STYLES + width

    def strokes(self, shape, pen, group):
        """The rows for a line or a curve. Arcs have whole degrees, so a short line makes up for what's left."""
        number = self.pen(pen)
        if isinstance(shape, (Arc, Ellipse)) and (round_one := self.round(shape, number, group)):
            return round_one
        points = curves.flatten(shape, self.fine * tables.MILLIMETRES * self.size)
        if getattr(shape, "closed", False) and points and points[0] != points[-1]:
            points = [*points, points[0]]
        return self.lines(points, number, group)

    def lines(self, points, number, group, kind=None):
        points = [point for point, _ in itertools.groupby(map(self.at, points))]
        points = points * 2 if len(points) == 1 else points
        pairs = itertools.pairwise(points)
        return [row for a, b in pairs for row in self.row(kind or self.kind, *a, *b, 0, 0, number, group=group)]

    def round(self, shape, number, group):
        """An arc or a level ellipse, or None if it has to be short lines."""
        across, up = (shape.radius,) * 2 if isinstance(shape, Arc) else shape.radii
        turn = 0 if isinstance(shape, Arc) else shape.angle
        if abs(math.sin(2 * turn)) > 1e-6:
            return None
        start, end = sorted((shape.start, shape.end))
        if abs(math.sin(turn)) > 0.5:
            across, up = up, across
            start, end = start + math.pi / 2, end + math.pi / 2
        if math.cos(turn) + math.sin(turn) < 0:
            start, end = start + math.pi, end + math.pi
        sizes = _whole(across / self.size), _whole(up / self.size)
        if min(sizes) < 1:
            return None
        place = self.at(shape.centre)

        def made(first, last):
            return self.row(raw.ROUND, *place, *sizes, first, last, number, group=group)

        if end - start >= math.tau - 1e-9:
            return made(0, 360)
        # They go round the other way in the file.
        first, last = -math.degrees(end), -math.degrees(start)
        low, high = math.ceil(first - WHOLE), math.floor(last + WHOLE)
        if high <= low:
            return None

        def point(degrees):
            way = -math.radians(degrees)
            return shape.centre[0] + across * math.cos(way), shape.centre[1] + up * math.sin(way)

        times = low // 360 * 360
        rows = made(low - times, high - times)
        for a, b in ((first, low), (high, last)):
            if b - a > WHOLE:
                rows += self.lines([point(a), point(b)], number, group)
        return rows

    def filling(self, shape, group):
        """The lines of a hatch, or those close together that make an area black."""
        fill, millimetre = shape.fill, tables.MILLIMETRES * self.size
        if fill.colour == PAPER and is_plain(fill):
            self.once("fill-info: White areas don't hide what's behind them")
            return []
        if ruling.pairs(fill):
            spacings = [(angle, max(CLOSEST, spacing)) for angle, spacing in ruling.pairs(fill)]
            number = self.pen(shape.pen) if shape.pen else 1
            number %= tables.STYLES
        elif ruling.marks(fill):
            spacings, number = [(math.pi / 4, max(CLOSEST, ruling.spacing(fill)))], 1
        else:
            cover = max(fill.cover * (0.5 if fill.shade else 1), 0.05)
            dark = cover > 0.9
            number = WIDEST if dark else 1
            spacings = [(0 if dark else math.pi / 4, DENSE if dark else max(CLOSEST, tables.WIDTHS[1] / cover))]
            self.once("fill-changed: A filled area has lines that are close together")
        edges = [
            [tuple(point[:2]) for point in edge]
            for edge in curves.boundaries(shape, self.fine * tables.MILLIMETRES * self.size)
        ]
        rows, inner = [], group or next(self.groups)
        for angle, spacing in spacings:
            lines = geometry.hatch_lines(edges, spacing * millimetre, angle, geometry.MOST_CORNERS)
            for line in lines:
                rows += self.lines(line, number, inner, raw.HATCH)
        return rows

    def text(self, shape):
        """A row for each letter. They have the same group, which makes them one line of text."""
        said = shape.text
        if not said.strip():
            return []
        place = 1 if shape.font and letters.base_of(shape.font) == self.fonts[1] else 0
        font = letters.Font(self.fonts[place] or letters.STANDARD, shape.proportional)
        known = font.known(said)
        if known != said:
            self.once("text-lost: The program doesn't have some of the letters")
        mirrored, size = shape.mirrored, shape.height / letters.HEIGHT
        natural = font.length(known) * size
        wanted = shape.length or letters.length_of(said) * shape.width
        wide = min(max(round(2 * wanted / natural), 1), 5) if natural else tables.NORMAL
        across = size * wide / 2
        extra = (wanted - natural * wide / 2) / (len(known) - 1) if len(known) > 1 else 0
        if shape.letter_spacing:
            wide = min(max(round(2 * shape.width / size / letters.WIDTH), 1), 5)
            across, extra = size * wide / 2, shape.letter_spacing * shape.width
        letter = letters.STEP * across
        extra = min(max(extra, -SPACING[0] * letter), SPACING[1] * letter)
        look = tables.ITALIC * bool(shape.slant) | tables.UNDERLINED * shape.underlined | tables.MIRRORED * mirrored
        look |= tables.BOLD * self.bold(shape) | tables.PROPORTIONAL * font.proportional
        angle = shape.angle - math.pi * mirrored
        turn = round(math.degrees(angle))
        cos, sin = math.cos(math.radians(turn)), math.sin(math.radians(turn))
        way = -1 if mirrored else 1
        tall, group, rows = _whole(shape.height / self.size), next(self.groups), []
        along = -font.left(known[0]) * across - letters.UNDER * math.tan(letters.SLANT * bool(shape.slant)) * size
        down = letters.BASE * size
        for number, one in enumerate(known):
            x, y = (
                shape.position[0] + way * along * cos - down * sin,
                shape.position[1] + way * along * sin + down * cos,
            )
            code = font.code(one)
            rows += self.row(raw.LETTER, *self.at((x, y)), tall, code, look, 180 + turn % 360, wide, place, group=group)
            if number + 1 < len(known):
                along += font.step(one, known[number + 1]) * across + extra
        return rows

    def bold(self, shape):
        """Whether a text needs the wider pen, which is all that bold letters have."""
        pen = shape.pen
        return (
            shape.bold or pen.on_paper and pen.width > (tables.WIDTHS[tables.USUAL] + tables.WIDTHS[tables.BOLDER]) / 2
        )

    def dimension(self, shape, group):
        ours = shape.style
        places = shape.places[: 3 if ours.mode in figures.THREE else 2]
        a, b, *more = map(self.at, places)
        corner = more[0] if more else (0, 0)
        reach = _whole(ours.reach / self.size) if ours.mode == figures.ANGLE else _whole(math.dist(a, b))
        return self.row(raw.DIMENSION, *a, *b, ours.mode, *corner, reach, group=group)


def _spaced(item):
    """An object whose texts only say how far apart their letters are, if they do, and not how long they are too."""
    if not any(isinstance(shape, Text) and shape.letter_spacing and shape.length for shape in item.shapes):
        return item
    shapes = [replace(one, length=0) if isinstance(one, Text) and one.letter_spacing else one for one in item.shapes]
    return replace(item, shapes=shapes)


def _whole(value):
    return math.floor(value + 0.5)


def _fonts(original):
    """The two of the program's fonts that a drawing has."""
    found = {}
    for item in original.everything():
        for shape in item.shapes:
            if isinstance(shape, Text) and (name := letters.base_of(shape.font)) in letters.FILES:
                found.setdefault(name)
    return [*found, None, None][:2] if found else [letters.STANDARD, None]
