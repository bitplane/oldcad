"""Makes a DC3 or DC2 file from any drawing, or puts changes to one with the rest of what it came from."""

import cmath
import itertools
import math
from dataclasses import replace

from oldcad.formats.designcad import dimensions, tables, walls
from oldcad.formats.designcad import document as raw
from oldcad.formats.designcad.convert import convert, families_of
from oldcad.formats.designcad.document import Document, Record
from oldcad.model.shapes import Arc, Area, Bezier, Dimension, Ellipse, Fill, Line, Pen, Text
from oldcad.model.solids import Mesh
from oldcad.shared import curves, extent, native, ruling
from oldcad.shared.dimensions import has_another_size, remade
from oldcad.shared.hatching import rule_of
from oldcad.shared.simplify import Limits, simplify

DEFAULT = "dc3"
VERSIONS = {"dc3": 3, "dc2": 2}  # how many numbers a point has
UNIT = 8  # of the file's in one of the drawing's
SMALLEST = 1e-4  # that a number in the file can be, as the program only writes four places
LAYERS = 255
FILLED = 1000  # lines across a drawing to fill something in with
SLANT = 12  # degrees that the program's italics lean, more or less
LETTERS = 2.5  # millimetres on paper, for a dimension that doesn't say how tall its text is
LETTER = 0.75  # how wide a letter is next to its height
PLAIN = "4000001034"  # how an ordinary font looks
HEAVY = "700"  # what a bold one starts with
UNSEEN = (76, 77, 80, 81)  # dimensions that DesignCAD 3D MAX 12 doesn't draw all of when it opens them from a text file
SETTINGS = {
    3: """42 20 0 0 0 0
{unit}
{unit}, 0.100000
{unit}
3
16.000000
0.000000
0.000000
1.000000
0
0
1
SIMPLEX2.VFN
0.00000000 0.00000000 0.00000000 0.00000000
0.00000000 0.00000000 0.00000000 0.00000000
0.00000000 0.00000000 0.00000000 0.00000000
0.00000000 0.00000000 0.00000000 0.00000000
1 0 0 0 0 0 0 0
1.00000000 1.00000000 1.00000000 1.00000000
1.00000000 1.00000000 1.00000000 1.00000000
; Made with oldcad""",
    2: """20 0 0 0 0 0
{unit}, 0.100000
{unit}
*""",
}

LIMITS = Limits(
    program="DesignCAD",
    unit="",  # it's whatever the drawing has
    paper=(255, 255, 255),
    shapes=(Line, Arc, Ellipse, Bezier, Area, Text, Mesh),
    styles=tuple(tuple(map(float, style)) for style in tables.STYLES),
    fills=(Fill(),),
    keeps_fill=lambda fill: ruling.is_ruled(fill) and not (ruling.is_on_paper(fill) and ruling.marks(fill)),
    rules=True,
    layers=LAYERS,
    layer_name=31,
    hides_layers=False,
    letters="cp1252",
    length_of=lambda text: tables.length_of(text) / LETTER,
    degree=3,
    slants=(0, math.radians(SLANT)),
    bold=True,
    wide_lines=True,
    heights=True,
    holes=True,
    keeps=lambda shape: (
        isinstance(shape, Bezier)
        and shape.degree == 3
        or isinstance(shape, Dimension)
        and isinstance(shape.style, dimensions.Made)
    ),
)


def write(original, version=None):
    """The bytes of a text file, and notes on what it couldn't hold.

    A text file that hasn't changed is written just as it was. Anything else, and every DCD file, is
    made into a new one, with the objects that haven't changed as they were. Without a version it's
    the same kind as it came from, or a DC3.
    """
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source, tolerant=True) if source else None
    original = native.given_back(original, Document)
    form = source.form if source else ""
    if before == original and form in ("old", *VERSIONS) and version in (None, form):
        return source.data, []
    version = version or (form if form in VERSIONS else DEFAULT)
    return _Writer(original, before, VERSIONS[version]).run()


class _Writer:
    def __init__(self, original, before, axes):
        self.original = original
        self.axes = axes
        self.source = before.source if before else None
        self.patterns = self.source.patterns if self.source else {}
        self.millimetre = extent.millimetre(original)
        self.records = []
        self.solids = 0
        self.unit = self.source.unit if self.source and self.source.unit else UNIT
        self.same = self.unchanged(before) if before else set()
        self.groups = {}

    def unchanged(self, before):
        """The numbers of the objects whose records can be used again."""
        if self.original.unit != before.unit or self.source.form == "old":
            return set()
        were = {item.id: item for item in before.objects}
        layers = {number for number, layer in self.original.layers.items() if layer.visible and 0 < number <= LAYERS}
        odd = (walls.LINE, walls.ARC, raw.SYMBOL, raw.WINDOW, 0)
        if self.source.form not in ("dc2", "dc3"):
            odd += UNSEEN
        flat = self.axes == 2
        return {
            item.id
            for item in self.original.objects
            if item.layer in layers
            and were.get(item.id) == item
            and not any(record.kind in odd for record in item.source)
            and not (flat and any(_deep(record) for record in item.source))
        }

    def run(self):
        limits = replace(LIMITS, heights=self.axes == 3)
        usual = LETTERS * extent.millimetre(self.original)

        def make(item):
            return None if has_another_size(self.original, item) else dimensions.as_ours(item, usual)

        original = remade(self.original, self.same, make, placed=False)
        new = simplify(original, limits, same=self.same)
        if new.unit:
            new.note("unit-lost: The file doesn't say what unit its numbers are in")
        for item in self.original.objects:
            if item.visible and item.shapes and not item.picture and item.id not in self.same:
                new.note("object-lost: Something that couldn't be drawn was left out")
        self.new = new
        for number, group in enumerate(self.original.groups, 1):
            for member in group.members:
                if member in self.groups:
                    new.note("group-changed: An object in two groups is only in one of them")
                self.groups[member] = number
        written = set()
        kept = [record for item in new.objects if item.id in self.same for record in item.source]
        self.solids = max((record.solid for record in kept), default=0)
        points = [point[:2] for item in new.objects for point in _points(item)]
        across = max((max(values) - min(values) for values in zip(*points, strict=True)), default=0)
        self.across = across or 1
        if not kept:
            self.unit = _unit_for(self.across)
        for item in new.objects:
            written.add(item.id)
            group = self.groups.get(item.id, 0)
            layer = next(iter(new.layers)) if item.layer is None else item.layer
            if item.id in self.same:
                self.records += [replace(record, group=group) for record in item.source]
                continue
            for shape in item.shapes:
                for record in self.shape(shape, layer):
                    record.layer, record.group = layer, group
                    self.records.append(record)
        if self.groups.keys() <= written:
            new.notes = [note for note in new.notes if note.text != "The groups were left out"]
        return self.packed(), new.notes

    # The records for each shape, with their points in the file's unit.

    def shape(self, shape, layer):
        make = {
            Line: self.line,
            Arc: self.arc,
            Ellipse: self.ellipse,
            Bezier: self.bezier,
            Area: self.area,
            Text: self.text,
            Mesh: self.mesh,
            Dimension: self.dimension,
        }[type(shape)]
        self.layer = layer
        return make(shape)

    def looks(self, pen):
        """What a pen is in a record."""
        rgb = self.new.rgb(pen.colour, self.layer) or (0, 0, 0)
        looks = {"rgb": rgb, "width": pen.width * self.unit, "filled": pen.filled}
        looks["scale"] = tables.USUAL_SCALE * self.unit
        if pen.dashes:
            size = sum(pen.dashes)
            shares = [length / size for length in pen.dashes]
            looks["style"] = min(range(1, len(tables.STYLES)), key=lambda number: _apart(shares, tables.STYLES[number]))
            looks["scale"] = size * self.unit
        return looks

    def at(self, *points):
        return [tuple(value * self.unit for value in point) for point in points]

    def line(self, shape):
        points = [*shape.places, shape.places[0]] if shape.closed else shape.places
        if len(points) == 1:
            points = points * 2
        yield Record(1, self.at(*points), **self.looks(shape.pen))

    def arc(self, shape):
        """The middle, the start and the end, which is anticlockwise from there, and a point a quarter of the way."""
        start, end = sorted((shape.start, shape.end))
        x, y, *z = shape.centre
        whole = end - start >= math.tau - 1e-9
        end = start + math.tau if whole else end
        ways = start, start if whole else end, start + (end - start) / 4
        points = [(x + shape.radius * math.cos(way), y + shape.radius * math.sin(way), *z) for way in ways]
        yield Record(16, self.at(shape.centre, *points), **self.looks(shape.pen))

    def ellipse(self, shape):
        x, y, *z = shape.centre
        wide, tall = shape.radii
        cos, sin = math.cos(shape.angle), math.sin(shape.angle)

        def on(turn):
            along, up = wide * math.cos(turn), tall * math.sin(turn)
            return x + along * cos - up * sin, y + along * sin + up * cos, *z

        start, end = sorted((shape.start, shape.end))
        axes = on(0), on(math.pi / 2)
        nothing = (0, 0, *(0 for _ in z))
        looks = self.looks(shape.pen)
        if end - start >= math.tau - 1e-9:
            yield Record(2, self.at(shape.centre, *axes, nothing, nothing, *axes), **looks)
        else:
            yield Record(7, self.at(shape.centre, on(start), on(end), nothing, nothing, *axes), **looks)

    def bezier(self, shape):
        """Points and controls in turn. A control is for both sides of its point, so a corner ends the curve."""
        size = self.across * 1e-7
        points = shape.places
        run = [points[0], points[1]]
        for place in range(1, len(points) - 2, 3):
            before, point = points[place + 1 : place + 3]
            across = tuple(2 * a - b for a, b in zip(point, before, strict=True))
            run += [point, across]
            after = points[place + 3 : place + 4]
            if not after or math.dist(across, after[0]) > size:
                yield Record(12, self.at(*run), **self.looks(shape.pen))
                run = [point, *after]

    def area(self, shape):
        """There's nothing solid but wide lines, so it's a hatch whose lines are close together."""
        if shape.fill.rules:
            yield from self.pattern(shape)
            return
        self.new.note("fill-lost: DesignCAD doesn't fill areas, so they have a very close hatch")
        pen = Pen(colour=shape.fill.colour)
        loops = curves.boundaries(shape, self.across / FILLED / 10)
        yield from self.hatched(loops, self.across / FILLED / tables.LINES_APART, 0, pen)
        if shape.pen:
            for loop in loops:
                yield from self.line(Line(loop, shape.pen, not shape.open))

    def pattern(self, shape):
        """Some of the program's own or the file's, or the lines that it's made of."""
        loops = curves.boundaries(shape, self.across / FILLED / 10)
        flat = [[point[:2] for point in loop] for loop in loops if len(loop) > 2]
        rules = [
            ruling.at_real_size(rule, flat, self.millimetre) for rule in shape.fill.rules if flat and rule.spacing > 0
        ]
        pens = [ruling.pen_of(rule, shape.fill) for rule in shape.fill.rules]
        if shape.fill.back:
            self.new.note("colour-changed: The background of a pattern was left out")
        names = {"LINES": None, **tables.HATCHES, **self.patterns} if all(pen == pens[0] for pen in pens) else ()
        for name in names:
            known = [rule_of(family) for family in families_of(self.patterns, name) if family.step[1]]
            if found := ruling.same_as(rules, known):
                turn, size = found
                yield from self.hatched(loops, size, turn, pens[0], name)
                break
        else:
            for rule in rules:
                pen = ruling.pen_of(rule, shape.fill)
                if not rule.dashes:
                    yield from self.hatched(loops, rule.spacing / tables.LINES_APART, rule.angle, pen)
                    continue
                self.new.note("fill-changed: A pattern became lines")
                for line in ruling.lines(flat, rule, 1):
                    yield from self.line(Line(list(line), pen))
        if shape.pen:
            for loop in loops:
                yield from self.line(Line(loop, shape.pen, not shape.open))

    def hatched(self, loops, size, angle, pen, name="LINES"):
        """A hatch with a pattern, that's this many times its usual size."""
        points = []
        for loop in loops:
            loop = loop[:-1] if len(loop) > 1 and loop[0] == loop[-1] else loop
            if len(loop) > 2:
                points += [*loop, loop[0]]
        if not points:
            return
        x, y, *z = first = points[0]
        points = self.at(*points, *([first] if len(loops) > 1 else []))
        way = math.cos(angle) + x * self.unit, math.sin(angle) + y * self.unit
        points.append((*way, *(value * self.unit for value in z)))
        looks = self.looks(pen) | {"scale": size}
        yield Record(raw.HATCH, points, text=name, **looks)

    def text(self, shape):
        """A level box round the text, which is turned round the place that it's lined up on."""
        length = shape.length or tables.length_of(shape.text) * shape.width / LETTER
        x, y, *z = shape.position
        corners = (0, 0), (length, 0), (0, shape.height), (length, shape.height)
        look = f"{HEAVY if shape.bold else PLAIN[:3]}{int(shape.slant != 0)}{PLAIN[4:]}"
        record = Record(raw.TEXT, self.at(*((x + a, y + b, *z) for a, b in corners)))
        record.rgb = self.new.rgb(shape.pen.colour, self.layer) or (0, 0, 0)
        record.scale, record.width = math.degrees(shape.angle) % 360, 1
        record.style = {"left": 0, "centre": 1, "right": 2}[shape.align]
        strokes = shape.font.lower().endswith(".vfn")
        record.text, record.look = shape.text, look
        record.font = "Arial" if strokes or not shape.font else shape.font
        record.strokes = shape.font if strokes else ""
        yield record

    def dimension(self, shape):
        made, looks = shape.style, self.looks(shape.pen)
        looks |= {"scale": made.head / math.dist(*shape.places[-2:]) * shape.radius, "width": 0}
        yield Record(made.kind, self.at(*shape.places), text=made.text, look=PLAIN, font="Arial", **looks)

    def mesh(self, shape):
        self.solids += 1
        look = shape.pen or Pen(colour=shape.fill.colour)
        for face in shape.faces:
            corners = [shape.places[place] for place in [*face, face[0]]]
            yield Record(31, self.at(*corners), solid=self.solids, **self.looks(look))

    # The file itself.

    def packed(self):
        rows = [part for record in self.records for part in (record, *record.rows)]
        points = [(*point, 0)[:3] for record in rows for point in record.points]
        low = [min(values) for values in zip(*points, strict=True)] or [0, 0, 0]
        size = [max(values) - least for values, least in zip(zip(*points, strict=True), low, strict=False)] or [0, 0, 0]
        depth = f"{low[2]:.4f} {size[2]:.4f}" if self.axes == 3 else "0 0"
        lines = [f"{low[0]:.4f} {low[1]:.4f} {size[0]:.4f} {size[1]:.4f} 0 {depth}"]
        lines += SETTINGS[self.axes].format(unit=f"{self.unit:.6f}").split("\n")
        names = {number: layer.name for number, layer in self.new.layers.items() if layer.name}
        if names:
            lines.append(f"23 {max(names) + 1} 0 0 0 0")
            lines += [_plain(names.get(number, "")) for number in range(max(names) + 1)]
        for layer, some in itertools.groupby(self.records, lambda record: record.layer):
            lines.append(f"21 {layer} 0 0 0 0")
            for record in some:
                for part in (record, *record.rows):
                    self.record(part, lines)
        return "".join(f"{line}\r\n" for line in lines).encode("cp1252", "replace")

    def record(self, record, lines):
        if record.kind in (raw.FLAT_TEXT, raw.TEXT):
            record = _boxed(record, raw.TEXT if self.axes == 3 else raw.FLAT_TEXT)
        kind = record.kind
        rgb = record.rgb or tables.COLOURS[(record.number or 1) % len(tables.COLOURS)]
        style = record.style
        if record.style_name in tables.STYLE_NAMES[1:]:
            style = tables.STYLE_NAMES.index(record.style_name)
        count = len(record.rows) if kind == raw.MESH else len(record.points)
        numbers = [kind, count, _short(record.scale), _short(record.width), style, tables.nearest(rgb), record.solid]
        numbers += [int(record.filled or kind not in (1, 2, 4, 7, 12, 16)), record.group, *rgb]
        if self.axes == 3:
            numbers += [record.material or tables.GENERAL, 1]
        lines.append(" ".join(map(str, numbers)))
        lines += [" ".join(map(_short, (*point, 0, 0)[: self.axes])) for point in record.points]
        if kind in raw.WITH_TEXT:
            text = raw.counted(record.text, -1) if kind in raw.DIMENSIONS and len(record.text) > 2 else record.text
            if record.font:
                text += f"\0{record.look}{record.font}"
            if record.strokes:
                text += f"\x15{record.strokes}"
            lines.append(_plain(text))


def _boxed(record, kind):
    """The same text with its corners where another kind of record has them."""
    if record.kind == kind or len(record.points) < 4:
        return record
    left, right, top = (complex(*point[:2]) for point in record.points[:3])
    height = record.points[0][2:]
    along, up = abs(right - left), abs(top - left)
    way = cmath.rect(1, math.radians(record.scale))
    share = record.style / 2 if record.style in (1, 2) else 0
    if kind == raw.TEXT:
        left, way = left + (right - left) * share, 1
    else:
        left -= along * share * way
    corners = (left + a * way + b * way * 1j for b in (0, up) for a in (0, along))
    return replace(record, kind=kind, points=[(corner.real, corner.imag, *height) for corner in corners])


def _plain(text):
    """A text that stays on one line."""
    return text.replace("\r", " ").replace("\n", " ").replace("\x1a", " ")


def _short(value):
    """A number with only the decimals that it needs."""
    return f"{round(value, 6) + 0:.6f}".rstrip("0").rstrip(".")


def _deep(record):
    return record.kind in (31, raw.MESH) or any(abs(point[2]) > 1e-6 for point in record.points if len(point) == 3)


def _points(item):
    for shape in item.shapes:
        yield from shape.places if hasattr(shape, "points") else ()
        yield from (point for loop in getattr(shape, "boundaries", ()) if isinstance(loop, list) for point in loop)
        if hasattr(shape, "centre"):
            size = max(getattr(shape, "radii", ()) or (shape.radius,))
            yield from ((shape.centre[0] + way * size, shape.centre[1] + way * size) for way in (-1, 1))


def _apart(shares, style):
    """How unlike each other two sets of dashes are."""
    if len(shares) != len(style):
        return 10 + abs(len(shares) - len(style))
    return max(abs(share - length / sum(style)) for share, length in zip(shares, style, strict=True))


def _unit_for(across):
    """The usual one, or a bigger one if the drawing is so small that its numbers would be rounded."""
    unit = UNIT
    while across * unit < SMALLEST * 1e6:
        unit *= 10
    return unit
