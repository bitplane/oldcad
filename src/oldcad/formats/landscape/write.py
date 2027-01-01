"""Turns a general drawing into a 3D Landscape file.

Whatever hasn't changed since it was read keeps its item, and something that was only moved does too, with new places in
it. Anything else becomes what comes nearest to it in a garden: lines are low edging, walls are garden walls, areas are
the kind of ground with the nearest colour, and texts are notes.
"""

import math
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.landscape import document as raw
from oldcad.formats.landscape import tables
from oldcad.formats.landscape.convert import BASELINE, DOT, GRID, PLOT, PROGRAM, convert, plot_of
from oldcad.formats.landscape.document import Block, Document, plain, point_text, points_text
from oldcad.model.buildings import Wall
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Arc, Area, Ellipse, Fill, Line, Pen, Place, Text
from oldcad.shared.arial import width  # of the letters of Arial
from oldcad.shared.simplify import Limits, at_real_size, simplify

MOST_POINTS = 200  # in an item of ours, which the program is known to open
MOST_WORDS = 200
WALL = "wall "  # and its number, for something that was a wall before it was simplified
MARGIN = 0.05  # of the drawing's size, that's left free round it
SMALLEST = 1  # feet, across a plot of ours
THIN = 400  # times longer than a line of no width that a small plot is
NOTE = 13 * DOT  # feet, that a note is high when 100 by 80 feet fill the program's window
CLOSE = 1e-6
PLACES = "POSITION", "START", "STOP"
SHAPES = "BOUNDSPOLYGON", "POLYGON", "POLYLINE"


def _whole(curve):
    return abs(curve.end - curve.start) >= math.tau - 1e-9


def keeps(thing):
    """Whether something odd can stay: a whole circle, or an ellipse that isn't turned."""
    level = isinstance(thing, Ellipse) and abs(math.sin(2 * thing.angle)) < CLOSE
    return (isinstance(thing, Arc) or level) and _whole(thing)


LIMITS = Limits(
    program=PROGRAM,
    unit="ft",
    shapes=(Area, Line, Text),
    fills=(Fill(),),
    paper=tables.WHITE,
    layers=1,
    layer_name=0,
    hides_layers=False,
    text=MOST_WORDS,
    letters="cp1252",
    aligns=("left",),
    length_of=lambda text: width(text, True) / 0.5,
    bold=True,
    turned_text=False,
    wide_lines=True,
    points=MOST_POINTS,
    furthest=1e5,
    keeps=keeps,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    if before and before == original:
        return source.to_bytes(), []
    if source and original.unit != before.unit:
        source = before = None
    kept = _kept(before, original) if before else {}
    walls = {item.id: item.trade for item in original.everything() if isinstance(item.trade, Wall)}
    flat = at_real_size(original)
    flat = replace(flat, objects=[_with_walls(item, kept) for item in flat.objects])
    new = simplify(flat, LIMITS, same=kept)
    return _Writer(original, new, source, kept, walls).run(), new.notes


def _with_walls(item, kept):
    """An object whose walls are lines down the middle of them, with gaps for the doors."""
    if item.id in kept:
        return item
    children = [_with_walls(child, kept) for child in item.children]
    wall = item.trade
    if not isinstance(wall, Wall) or not wall.length or not item.shapes:
        return replace(item, children=children) if children else item
    lines, along = [], 0
    for hole in sorted(wall.openings, key=lambda hole: hole.along):
        if not hole.sill:
            lines.append((along, max(along, hole.along)))
            along = max(along, hole.along + hole.width)
    lines.append((along, wall.length))

    def at(length):
        share = length / wall.length
        return tuple(a + (b - a) * share for a, b in zip(wall.start[:2], wall.end[:2], strict=True))

    pen = next((shape.pen for shape in item.shapes if getattr(shape, "pen", None)), None) or Pen()
    pen = Pen(width=wall.thickness, colour=pen.colour)
    shapes = [Line([at(a), at(b)], pen) for a, b in lines if b - a > CLOSE]
    return replace(item, word=f"{WALL}{item.id}", shapes=shapes, drawn=None, children=children)


def _kept(before, original):
    """The items of the objects that are as they were in the file, or have only been moved."""
    found = {}
    for old, item in _pairs(before.objects, original.objects):
        if old.source is None:
            if item == old:
                found[item.id] = None  # the plot or the grid
            continue
        same = _same(old, item)
        if same is not None:
            found[item.id] = same
    return found


def _pairs(before, after):
    were = {item.id: item for item in before}
    return [(were.get(item.id), item) for item in after if item.id in were]


def _same(old, item, outer=(0, 0)):
    """The item for an object, with everything in it. It's None if more than its place has changed."""
    across, up = outer
    if item.place is not None:
        if replace(item.place, origin=(0, 0, 0)) != Place() or item.place.origin[2]:
            return None
        across, up = across + item.place.origin[0], up + item.place.origin[1]
    if replace(item, place=None, children=old.children) != old:
        return None
    pairs = _pairs(old.children, item.children)
    if len(pairs) != len(item.children):
        return None
    inner = [_same(was, now, (across, up)) for was, now in pairs]
    if None in inner:
        return None
    block = _moved(old.source, across, up)
    if len(inner) != len(block.items):
        block = block.changed(NUMATTACHMENTS=str(len(inner)))
    return Block(block.number, block.kind, block.lines, inner)


def _moved(block, across, up):
    if not across and not up:
        return block
    values = {}
    for name in PLACES:
        point = block.numbers(name, 2)
        if point:
            x, y = point[0] + across, point[1] + up
            values[name] = f"{plain(x)}\t{plain(y)}" if name == "POSITION" else point_text((x, y))
    for name in SHAPES:
        points = block.points(name)
        if points:
            values[name] = points_text([(x + across, y + up) for x, y in points])
    return block.changed(**values)


class _Writer:
    def __init__(self, original, new, source, kept, walls):
        self.original, self.new, self.source = original, new, source
        self.kept, self.walls = kept, walls
        self.move = 0, 0
        self.box = [0, 0, 0, 0]
        self.layer = 0  # of what's highest so far. The program draws by that first, and then in the order of the file

    def run(self):
        objects = [item for item in self.new.objects if self.kept.get(item.id, True) is not None]
        objects = [item for item in objects if self.original.program != PROGRAM or item.word not in (PLOT, GRID)]
        if self.source:
            settings = self.source.settings
            self.box = plot_of(self.source)
        elif self.original.program == PROGRAM and (plot := self.old_plot()):
            self.box = plot
            settings = self.settings()
        else:
            self.place(objects)
            settings = self.settings()
        self.size = max(self.box[2] - self.box[0], self.box[3] - self.box[1], SMALLEST)
        items = []
        for item in objects:
            if item.id in self.kept:
                items.append(self.kept[item.id])
                self.layer = max(self.layer, int(items[-1].number_of("LAYER")))
                continue
            for shape in item.shapes:
                items += self.shape(shape, item.word)
        if len(items) > raw.MOST_ITEMS:
            raise FormatError(f"That's too many items for {PROGRAM}: {len(items)}")
        count = 0
        numbered = []
        for block in items:
            block, count = _numbered(block, count)
            numbered.append(block)
        return Document(settings, numbered, self.source.newline if self.source else "\n").to_bytes()

    # The plot.

    def old_plot(self):
        """The plot that a drawing from the program has, if nothing else is left of its file."""
        for item in self.original.objects:
            if item.word == PLOT and item.shapes and isinstance(item.shapes[0], Line):
                xs, ys = zip(*item.shapes[0].points, strict=True)
                return [min(xs), min(ys), max(xs), max(ys)]
        return None

    def place(self, objects):
        """Make a plot that everything fits on, which starts at 0."""
        points = [point for item in objects for shape in item.shapes for point in _points(shape)]
        if not points:
            self.box = [0, 0, 100, 80]
            return
        xs, ys = zip(*points, strict=True)
        left, low, right, high = min(xs), min(ys), max(xs), max(ys)
        size = max(right - left, high - low)
        free = max(size * MARGIN, 1 / 16)
        move = [0, 0]
        for axis, least in enumerate((left, low)):
            if least < 0 or least > size:
                move[axis] = free - least
        if any(move):
            self.new.note("place-changed: Everything was moved to the corner of a plot")
        self.move = tuple(move)
        self.box = [
            0,
            0,
            *(max(SMALLEST, math.ceil(most + by + free)) for most, by in zip((right, high), move, strict=True)),
        ]

    def settings(self):
        size = ", ".join(map(plain, self.box[2:]))
        step = max(1, round(max(self.box[2:]) / 20))
        view = [("PAINTMASK", "65471"), ("GRIDSPACING", str(step)), ("GRIDON", "0")]
        site = [("BOUNDS", f"<{point_text(self.box[:2])}, <{size}>>"), ("LATITUDE", "38")]
        site += [(name, "0") for name in ("HARDINESSRATING", "SOILPH", "SOILTYPE", "SOILATTRIB")]
        site.append(("NORTHVECTOR", "<0, 1>"))
        return [Block(lines=view), Block(lines=site), Block(lines=[("FLAT", "1"), ("HEIGHT", "0")])]

    def at(self, point):
        return point[0] + self.move[0], point[1] + self.move[1]

    # Items.

    def shape(self, shape, kind):
        match shape:
            case Line():
                return self.line(shape, kind)
            case Arc() | Ellipse():
                return self.bubble(shape)
            case Area():
                return self.area(shape, kind)
            case Text():
                return self.text(shape)
        self.new.note(f"object-lost: A {type(shape).__name__.lower()} was left out")
        return []

    def rgb(self, colour):
        return self.new.rgb(colour, next(iter(self.new.layers))) or tables.BLACK

    def line(self, line, kind):
        points = [self.at(point) for point in line.points]
        points += points[:1] if line.closed else []
        points = [
            point for place, point in enumerate(points) if not place or math.dist(point, points[place - 1]) > CLOSE
        ]
        if len(points) < 2:
            self.new.note("line-lost: A line too short for the program was left out")
            return []
        wall = self.walls.get(int(kind.removeprefix(WALL))) if kind.startswith(WALL) else None
        if wall:
            self.new.note("building-changed: The walls are garden walls")
            name, height, type_number = "Garden Wall", wall.height * UNITS.get(self.original.unit, 1) / UNITS["ft"], 0
        else:
            self.new.note("colour-changed: Lines are edging, which has one colour")
            name, height, type_number = "Edging", 0.25, 2
        wide = line.pen.width or min(DOT, self.size / THIN) * max(1, line.pen.weight)
        middles = _with_middles(points, False)
        own = [
            ("POLYLINE", points_text(middles)),
            ("THICKNESS", "8"),
            ("HEIGHT", plain(height or 0.25)),
            ("WIDTH", plain(max(wide, 1 / raw.STEPS))),
            ("TYPE", str(type_number)),
        ]
        return [_item(name, self.layer, _around(middles, wide), own)]

    def bubble(self, curve):
        self.new.note("colour-changed: Circles and ellipses are bubbles, which have one colour")
        radii = (curve.radius, curve.radius) if isinstance(curve, Arc) else curve.radii
        if isinstance(curve, Ellipse) and abs(math.sin(curve.angle)) > 0.5:
            radii = radii[::-1]
        x, y = self.at(curve.centre)
        box = [(x - radii[0], y - radii[1]), (x + radii[0], y + radii[1])]
        return [_item("Bubble", self.layer, box, [("STRING", "")], bounds=False, circular=True)]

    def area(self, area, kind):
        (edge,) = area.boundaries
        if self.rgb(area.fill.colour) == tables.WHITE:
            self.new.note("fill-info: White areas don't hide what's behind them")
            around = Line(edge, area.pen, not area.open) if area.pen and isinstance(edge, list) else edge
            return self.shape(around, kind) if area.pen else []
        if not isinstance(edge, list):
            edge = _round_corners(edge)
        points = _with_middles([self.at(point) for point in edge], True)
        rgb = self.rgb(area.fill.colour)
        near = min(tables.GROUND, key=lambda name: math.dist(tables.GROUND[name], rgb))
        self.new.note("fill-changed: Areas are the kind of ground with the nearest colour, and its own line round it")
        own = [("POLYGON", points_text(points)), ("HEIGHT", "0" if near in tables.WET else "0.01001")]
        return [_item(near, self.layer, points, own)]

    def text(self, text):
        words = text.text.replace("\t", " ").strip()
        if not words or not text.height:
            return []
        self.new.note("text-changed: Texts are notes, which are black and bold and have one size on the screen")
        tall = NOTE
        x, y = self.at(text.position)
        top = y + BASELINE * tall
        box = [(x, top - tall), (x + width(words, True) * tall, top)]
        return [_item("Note", self.layer, box, [("STRING", words)], bounds=False, sizeable=False)]


def _points(shape):
    if isinstance(shape, Text):
        return [shape.position[:2]]
    if isinstance(shape, (Arc, Ellipse)):
        radius = shape.radius if isinstance(shape, Arc) else max(shape.radii)
        x, y = shape.centre[:2]
        return [(x - radius, y - radius), (x + radius, y + radius)]
    edges = shape.boundaries if isinstance(shape, Area) else [shape.points]
    return [point[:2] for edge in edges for point in (edge if isinstance(edge, list) else _points(edge))]


def _round_corners(curve, count=64):
    radii = (curve.radius, curve.radius) if isinstance(curve, Arc) else curve.radii
    turn = 0 if isinstance(curve, Arc) else curve.angle
    cos, sin = math.cos(turn), math.sin(turn)
    x, y = curve.centre[:2]
    found = []
    for number in range(count):
        a, b = radii[0] * math.cos(number * math.tau / count), radii[1] * math.sin(number * math.tau / count)
        found.append((x + a * cos - b * sin, y + a * sin + b * cos))
    return found


def _with_middles(points, closed):
    """The corners of a shape with the middle of each side between them, as the program has them."""
    found = []
    for place, point in enumerate(points):
        found.append(tuple(point[:2]))
        if closed or place < len(points) - 1:
            after = points[(place + 1) % len(points)]
            found.append(((point[0] + after[0]) / 2, (point[1] + after[1]) / 2))
    return found


def _around(points, wide):
    """Both sides of a line, there and back."""
    sides = [], []
    for place, (x, y) in enumerate(points):
        before, after = points[max(0, place - 1)], points[min(len(points) - 1, place + 1)]
        across, up = after[0] - before[0], after[1] - before[1]
        long = math.hypot(across, up) or 1
        for side, way in zip(sides, (0.5, -0.5), strict=True):
            side.append((x - up / long * wide * way, y + across / long * wide * way))
    return sides[0] + sides[1][::-1]


def _item(kind, layer, points, own, bounds=True, circular=False, sizeable=True):
    """An item with the lines that all of them have, and then its own."""
    xs, ys = zip(*points, strict=True)
    left, top = min(xs), max(ys)
    mask = tables.TOOLS if kind in ("Bubble", "Note") else tables.THINGS
    lines = [
        ("POSITION", f"{plain(left)}\t{plain(top)}"),
        ("HEIGHTOFFGROUND", "0"),
        ("SIZE", f"{plain(max(xs) - left)}\t{plain(top - min(ys))}\t0.01001"),
        ("EXISTING", "0"),
        ("SQUARE", "0"),
        ("CIRCULAR", str(int(circular))),
        ("NOTRESIZEABLE", str(int(not sizeable))),
        ("MOVEABLE", "1"),
        *((name, "-1") for name in ("MINWIDTH", "MINLENGTH", "MAXWIDTH", "MAXLENGTH")),
        ("SCALEZ", "0"),
        ("LAYER", str(layer)),
        ("MASK", str(mask)),
        ("OURPRICE", "0"),
        ("YOURPRICE", "0"),
        ("NOTES", ""),
    ]
    lines += [("BOUNDSPOLYGON", points_text(points))] if bounds else []
    return Block(0, kind, lines + own)


def _numbered(block, count):
    """An item with its number, which goes on through what's attached to it, and the next one."""
    number, items = count, []
    count += 1
    for item in block.items:
        item, count = _numbered(item, count)
        items.append(item)
    return Block(number, block.kind, block.lines, items), count
