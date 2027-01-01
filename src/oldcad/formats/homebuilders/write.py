"""Turns a general drawing into a Home Builders CAD project, which is four files.

Whatever hasn't changed since it was read keeps its rows, and something that was only moved does too, with new places in
them. Walls stay walls, with holes for their doors and windows. For anything else the program has lines, labels, floors
in orange and pavement in black dots, and a wall can be as thick as any black line.
"""

import itertools
import math
from dataclasses import dataclass, replace

from oldcad.errors import FormatError
from oldcad.formats.homebuilders import document as raw
from oldcad.formats.homebuilders import letters, tables
from oldcad.formats.homebuilders.convert import DOT_HIGH, DOT_WIDE, LETTER_HEIGHT, LETTER_WIDTH, PROGRAM, convert
from oldcad.formats.homebuilders.document import CUSTOM, INCH, TEXT, Document, Label, Record
from oldcad.model import drawing
from oldcad.model.buildings import Wall
from oldcad.model.shapes import Area, Dimension, Fill, Line, Pen, Place, Text
from oldcad.shared import curves, geometry
from oldcad.shared.dimensions import ALIGNED, ROTATED, measure_of
from oldcad.shared.simplify import Limits, at_real_size, simplify
from oldcad.shared.walls import with_doors

MOST = 450  # records. The program writes over its own memory if there are more
MOST_CORNERS = 200  # of areas that aren't level boxes, in all of a project. It leaves out the rest
MOST_IN_ONE = 60  # corners in an area, which is more than it lets anybody draw
MOST_LETTERS = 20
WIDEST = 900 * 12  # inches, that it can show at a time
FURTHEST = 10**7  # units
CORNER = 12  # inches from the top and the left that a new drawing starts
THINNEST = 0.5  # inches, for a line that's drawn as a wall
AWAY = -1  # in place of the number of what something is part of
WALL = "wall "  # and its number, for something that was a wall before it was simplified
HEIGHTS = {"floor": (600, -600, 0), "pavement": (240, -240, 0)}
FLAT = 100, AWAY, 0, 0, 0  # the rest of a line's row
SAME_SIZE = 0.1  # how much bigger or smaller than the program's a text can be without a note
CLOSE = 1e-6
WHOLE = 0.02  # inches that a length can be off, as the program only shows whole ones
OURS = "inches"  # the style of a dimension that the program can show with the same number

LIMITS = Limits(
    program=PROGRAM,
    unit="in",
    shapes=(Area, Line, Text),
    fills=(tables.PLAIN, Fill(tables.INK, cover=0.5), Fill(tables.INK), Fill(tables.PAPER)),
    palette=tables.PALETTE,
    paper=tables.WHITE,
    layers=1,
    layer_name=0,
    hides_layers=False,
    areas_on_top=True,
    text=MOST_LETTERS,
    letters="latin-1",
    aligns=("left",),
    length_of=letters.length,
    turned_text=False,
    wide_lines=True,
    furthest=FURTHEST / INCH,
    keeps=lambda thing: isinstance(thing, Dimension) and thing.style == OURS,
)


@dataclass(frozen=True)
class Saving:
    """Ways to have fewer records."""

    coarser: float  # times that a curve can be further out
    bare: bool = False  # areas aren't filled unless they're boxes


SAVINGS = Saving(1), Saving(4), Saving(16), Saving(16, bare=True)


def write(original):
    """The bytes of a project's main file, and notes on what it couldn't hold. `write_files` gives all of them."""
    files, notes = write_files(original)
    lost = [name for name in (CUSTOM, TEXT) if files[name]]
    if lost:
        notes = [*notes, drawing.Note(f"file-info: The {' and '.join(lost)} files of the project have the rest of it")]
    return files[raw.COORDINATES], notes


def write_files(original):
    """The bytes of each of the files by the end of its name, and notes on what they couldn't hold."""
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    if before and before == original:
        return source.to_files(), _missing(source)
    if source and (original.unit != before.unit or original.front or original.views):
        source = before = None
    kept = _kept(before, original) if before else {}
    same = {*kept, *(symbol.id for symbol in (before.symbols if before else ()) if symbol in original.symbols)}
    original = with_doors(original, lambda item: item.id not in kept and _is_wall(item))
    size = drawing.UNITS.get(original.unit, 1) / drawing.UNITS["in"]
    flat = at_real_size(original)
    walls = {item.id: item.trade for item in original.everything() if _is_wall(item) and item.id not in kept}
    off = 0.5 if original.program == PROGRAM else WHOLE
    flat = replace(flat, objects=[_ours(item, walls, size, off) for item in flat.objects])
    new = simplify(flat, LIMITS, same=same)
    fine = _size(new) / 5000
    for saving in SAVINGS:
        if saving.coarser > 1:
            new = simplify(flat, LIMITS, tolerance=max(fine, 1 / INCH) * saving.coarser, same=same)
        writer = _Writer(new, source, kept, walls, size, saving)
        document = writer.run()
        if len(document.records) <= MOST:
            break
    else:
        raise FormatError(f"That's too much for {PROGRAM}: {len(document.records)} parts, and it has room for {MOST}")
    return document.to_files(), [*new.notes, *(_missing(source) if source else ())]


def _missing(source):
    """Notes on what wasn't there when a project was read."""
    codes = {record.code for record in source.records}
    lost = {TEXT: source.labels is None and tables.LABEL in codes}
    lost[CUSTOM] = source.corners is None and not codes.isdisjoint(tables.FREE)
    return [
        drawing.Note(f"file-info: The {name} file is empty, as that wasn't there when this was read")
        for name, gone in lost.items()
        if gone
    ]


# What stays as it was.


def _kept(before, original):
    """The records of the objects that are as they were in the file, or have only been moved."""
    were, found = {item.id: item for item in before.objects}, {}
    symbols = {symbol.id: symbol for symbol in before.symbols}
    changed = {symbol.id for symbol in original.symbols if symbols.get(symbol.id) != symbol}
    for item in original.objects:
        old = were.get(item.id)
        if old is None or any(getattr(shape, "target", None) in changed for shape in item.shapes):
            continue
        records = _same(old, item)
        if records is not None:
            found[item.id] = records
    return found


def _same(old, item):
    """The records for an object and what's in it, or None if more than its place has changed."""
    if replace(item, place=None, children=old.children, layer=old.layer) != old:
        return None
    were = {child.id: child for child in old.children}
    # An opening can't be anywhere else in a wall, as that has a gap for it.
    if any(were.get(child.id) != child for child in item.children) or len(item.children) != len(old.children):
        return None
    across = down = 0
    if item.place is not None:
        x, y, height = item.place.origin
        if replace(item.place, origin=(0, 0, 0)) != Place() or height:
            return None
        across, down = round(x * INCH), round(-y * INCH)
        if max(abs(across - x * INCH), abs(down + y * INCH)) > 0.01:
            return None
    return [record.moved(across, down) for thing in (old, *old.children) for record in thing.source]


# Walls.


def _is_wall(item):
    return isinstance(item.trade, Wall) and bool(item.shapes) and item.trade.length > 0 and item.trade.thickness > 0


def _ours(item, walls, size, off):
    """An object with what the program has for a house: walls as single wide lines, and dimensions in whole inches."""
    children = [_ours(child, walls, size, off) for child in item.children]
    wall = walls.get(item.id)
    if wall:
        line = Line([wall.start[:2], wall.end[:2]], Pen(width=wall.thickness, colour=tables.INK))
        return replace(item, word=f"{WALL}{item.id}", shapes=[line], drawn=None, children=children)
    shapes = [replace(shape, style=OURS) if _is_ours(shape, size, off) else shape for shape in item.shapes]
    return replace(item, shapes=shapes, children=children)


def _is_ours(shape, size, off):
    """Whether a dimension is a length that the program would show with the same number."""
    measure = measure_of(shape) if isinstance(shape, Dimension) and not shape.text else None
    if not measure or measure.type not in (ALIGNED, ROTATED):
        return False
    inches = measure.value * size
    return inches > 1 and abs(inches - round(inches)) <= off


def _size(new):
    points = [point for item in new.objects for shape in item.shapes for point in _points(shape)]
    if not points:
        return 0
    return max(max(values) - min(values) for values in zip(*(point[:2] for point in points), strict=True))


def _points(shape):
    """About how far something goes."""
    if isinstance(shape, Text):
        x, y = shape.position[:2]
        return [(x, y), (x + shape.length, y + shape.height)]
    if isinstance(shape, Area):
        return [point[:2] for edge in shape.boundaries for point in curves.flatten(edge, 1)]
    if isinstance(shape, Dimension):
        return _ends(shape)
    half = shape.pen.width / 2 if isinstance(shape, Line) else 0
    return [(x + a, y + b) for x, y, *_ in getattr(shape, "points", ()) for a, b in ((-half, -half), (half, half))]


def _ends(shape):
    """The ends of the line of a dimension."""
    measure = measure_of(shape)
    first, second, line = (measure.points[code][:2] for code in (13, 14, 10))
    angle = measure.angle
    if measure.type == ALIGNED:
        angle = math.atan2(second[1] - first[1], second[0] - first[0])
    way = math.cos(angle), math.sin(angle)
    far = [(x - line[0]) * way[0] + (y - line[1]) * way[1] for x, y in (first, second)]
    return [(line[0] + along * way[0], line[1] + along * way[1]) for along in far]


def _box(points):
    """The left, top, right and bottom of a level box, or None if it's another shape."""
    if len(points) != 4:
        return None
    (left, top), (right, bottom) = (tuple(way(values) for values in zip(*points, strict=True)) for way in (min, max))
    sides = {(left, top), (right, top), (right, bottom), (left, bottom)}
    level = all(a[0] == b[0] or a[1] == b[1] for a, b in itertools.pairwise(points))
    return (left, top, right, bottom) if level and set(points) == sides and len(sides) == 4 else None


class _Writer:
    def __init__(self, new, source, kept, walls, size, saving):
        self.new, self.source, self.kept, self.walls, self.saving = new, source, kept, walls, saving
        self.size = size  # inches in the unit that the walls' sizes are in
        self.lost = {}
        self.corners, self.labels = [], []
        self.move = 0, 0
        self.item = None

    def lose(self, text, error=0):
        self.lost[text] = max(error, self.lost.get(text, 0))

    def run(self):
        records = [record for group in self.kept.values() for record in group]
        self.keep(records)
        self.place()
        self.next = max((record.number for record in records), default=-1) + 1
        self.key = max((record.code for record in self.corners), default=0) + 1
        found = []
        for item in self.new.objects:
            if item.id in self.kept:
                continue
            self.item = item
            for shape in item.shapes:
                found += self.shape(shape)
        for text, error in self.lost.items():
            self.new.note(text, error)
        # What was there stays in the order that it was in.
        records = [*sorted(records, key=lambda record: record.number), *found]
        corners = self.corners if self.corners or not self.source else self.source.corners and []
        types = self.source.types if self.source else None
        return Document(records, corners, self.labels, types)

    def keep(self, records):
        """Find the corners and the words of the records that stay."""
        if not self.source:
            return
        keys = {record.turn for record in records if record.code in tables.FREE}
        numbers = {record.number for record in records if record.code == tables.LABEL}
        self.corners = [record for record in self.source.corners or () if record.code in keys]
        self.labels = [label for label in self.source.labels or () if label.number in numbers]

    def place(self):
        """Move a new drawing to where the program starts, as the plan goes down and to the right from there."""
        if self.source:
            return
        points = [point for item in self.new.objects for shape in item.shapes for point in _points(shape)]
        if not points:
            return
        xs, ys = zip(*points, strict=True)
        self.move = CORNER - min(xs), -CORNER - max(ys)
        if max(max(xs) - min(xs), max(ys) - min(ys)) > WIDEST:
            self.lose("scale-info: The program can only show 900 feet at a time, and this is bigger")

    # Rows.

    def at(self, point):
        """A place in the units of the file."""
        exact = (point[0] + self.move[0]) * INCH, -(point[1] + self.move[1]) * INCH
        near = tuple(map(round, exact))
        error = math.dist(exact, near) / INCH
        if error > 1e-3:
            self.lose("unit-changed: Everything is at the nearest sixtieth of an inch", error)
        return near

    def record(self, code, start, end, size, host=AWAY, turn=0, low=0, high=0):
        if max(map(abs, (*start, *end, size, low, high))) > FURTHEST:
            raise FormatError(f"Something is too far away for {PROGRAM}")
        self.next += 1
        return Record((code, *start, *end, size, host, turn, low, high, self.next - 1))

    # Shapes.

    def shape(self, shape):
        match shape:
            case Line():
                return self.line(shape)
            case Area():
                return self.area(shape)
            case Text():
                return self.text(shape)
            case Dimension():
                return self.dimension(shape)
        self.lose(f"object-lost: A {type(shape).__name__.lower()} was left out")
        return []

    def rgb(self, colour):
        return self.new.rgb(colour, self.item.layer)

    def line(self, line):
        points = [point[:2] for point in line.points]
        points += points[:1] if line.closed else []
        points = [point for point, _ in itertools.groupby(points)]
        rgb, width = self.rgb(line.pen.colour), line.pen.width
        kind = self.item.word
        wall = self.walls.get(int(kind.removeprefix(WALL))) if kind.startswith(WALL) else None
        if wall and len(points) > 1:
            return self.wall(wall, *points)
        if rgb == tables.WHITE:
            self.lose("line-lost: White lines were left out")
            return []
        if line.pen.dots or line.pen.dashes:
            self.lose("dash-changed: Lines with dashes became plain ones")
        if width >= THINNEST and rgb == tables.BLACK:
            return self.thick(points, width, line.closed)
        if width >= THINNEST:
            edges = [geometry.widen(part, width) for part in itertools.pairwise(points)]
            return [record for edge in edges if edge for record in self.area(Area([edge[:4]], Fill(line.pen.colour)))]
        code = next((code for code, (_, ink) in tables.LINES.items() if ink.rgb == rgb), tables.LINE)
        places = [place for place, _ in itertools.groupby(map(self.at, points))]
        if len(places) < 2:
            places = places * 2
        return [self.record(code, a, b, *FLAT) for a, b in itertools.pairwise(places)]

    def thick(self, points, width, closed):
        """Walls for a thick line, which overlap where it turns."""
        found = []
        pairs = [pair for pair in itertools.pairwise(points) if math.dist(*pair) > CLOSE]
        for place, (a, b) in enumerate(pairs):
            long = math.dist(a, b)
            way = (b[0] - a[0]) / long * width / 2, (b[1] - a[1]) / long * width / 2
            if place or closed:
                a = a[0] - way[0], a[1] - way[1]
            if place < len(pairs) - 1 or closed:
                b = b[0] + way[0], b[1] + way[1]
            found.append(self.bar(a, b, width))
        if found:
            self.lose("building-changed: Thick black lines and areas are walls")
        return found

    def bar(self, a, b, width, low=0, high=5850):
        """A wall with its middle on a line."""
        (ax, ay), (bx, by) = a, b
        long, half = math.dist(a, b), width / 2
        size = max(1, round(width * INCH))
        if abs(ay - by) * INCH < 0.5:
            (ax, ay), (bx, by) = sorted(((ax, ay), (bx, by)))
            start, end = self.at((ax, ay + half)), self.at((bx, by + half))
            return self.record(tables.LEVEL_WALL, start, (end[0], start[1]), size, AWAY, 0, low, high)
        if abs(ax - bx) * INCH < 0.5:
            top, bottom = max(ay, by), min(ay, by)
            start, end = self.at((ax - half, top)), self.at((ax - half, bottom))
            return self.record(tables.UPRIGHT_WALL, start, (start[0], end[1]), size, AWAY, 0, low, high)
        if ax > bx:
            (ax, ay), (bx, by) = (bx, by), (ax, ay)
        # The thickness is on the right of its line.
        out = -(by - ay) / long * half, (bx - ax) / long * half
        start, end = (self.at((x + out[0], y + out[1])) for x, y in ((ax, ay), (bx, by)))
        turn = int(math.degrees(math.atan2(start[1] - end[1], end[0] - start[0]))) % 360
        return self.record(tables.ANGLED_WALL, start, end, size, AWAY, turn, low, high)

    def wall(self, wall, a, b):
        """A wall, and the holes in it."""
        long, size = math.dist(a, b), self.size
        scale = long / wall.length
        high = max(1, round(wall.height * size * INCH)) if wall.height else 5850
        found = [self.bar(a, b, wall.thickness * scale, 0, high)]
        host = found[0]
        for hole in wall.openings:
            left, right = max(0, hole.along) * scale, min(wall.length, hole.along + hole.width) * scale
            if right - left < CLOSE:
                continue
            ends = [tuple(p + (q - p) * far / long for p, q in zip(a, b, strict=True)) for far in (left, right)]
            bar = self.bar(*ends, wall.thickness * scale)
            self.next -= 1
            low = max(0, round(hole.sill * size * INCH))
            top = low + max(1, round(hole.height * size * INCH)) if hole.height else max(low + 1, high)
            self.lose("building-changed: The openings in walls hide the lines that are in them")
            found.append(self.record(tables.CUT, bar.start, bar.end, bar.size, host.number, bar.turn, low, top))
            if hole.opens in ("sliding", "folding", "garage"):
                self.lose("building-changed: Sliding, folding and garage doors are only openings")
            elif hole.kind == "door" and hole.swing and hole.swing.hinges:
                found += self.leaves(hole.swing, *ends, wall.thickness * scale, host.number, low, top)
        return found

    def leaves(self, swing, near, far, thick, host, low, top):
        """The leaves of a door, each half open from a corner of its doorway, as the program has them."""
        wide = math.dist(near, far)
        way = [(b - a) / wide for a, b in zip(near, far, strict=True)]
        out = (way[1], -way[0]) if swing.right else (-way[1], way[0])
        long = wide / len(swing.hinges)
        code = min(tables.DOOR_WIDTHS, key=lambda code: abs(tables.DOOR_WIDTHS[code] - long))
        found = []
        for last in swing.hinges:
            corner, back = (far, -1) if last else (near, 1)
            hinge = [at + side * thick / 2 for at, side in zip(corner, out, strict=True)]
            tip = [
                at + (along * back + side) * long * math.sqrt(0.5)
                for at, along, side in zip(hinge, way, out, strict=True)
            ]
            (ax, ay), (bx, by) = sorted((hinge, tip), key=lambda point: (round(point[0] * INCH), point[1]))
            start, end = self.at((ax, ay)), self.at((bx, by))
            turn = round(math.degrees(math.atan2(start[1] - end[1], end[0] - start[0]))) % 360
            found.append(self.record(code, start, end, tables.LEAF, host, turn, low, top))
        return found

    def area(self, area):
        edges = [curves.flatten(edge, 1 / INCH) if not isinstance(edge, list) else edge for edge in area.boundaries]
        rgb = self.rgb(area.fill.colour)
        found = []
        for edge in edges:
            found += self.filled([point[:2] for point in edge], rgb, area.fill)
        if area.pen:
            for edge in edges:
                found += self.line(Line(list(edge), area.pen, not area.open))
        return found

    def filled(self, edge, rgb, fill):
        places = [place for place, _ in itertools.groupby(map(self.at, edge))]
        if len(places) > 1 and places[0] == places[-1]:
            places.pop()
        if len(places) < 3:
            return []
        box = _box(places)
        if rgb == tables.WHITE:
            if not box:
                self.lose("fill-info: White areas that aren't level boxes don't hide what's behind them")
                return []
            # An opening clears whatever is behind it.
            left, top, right, bottom = box
            return [self.record(tables.CUT, (left, top), (right, top), bottom - top, AWAY, 0, 0, 1)]
        if rgb == tables.BLACK and fill.cover == 1 and len(edge) == 4 and (bar := self.as_bar(edge)):
            self.lose("building-changed: Thick black lines and areas are walls")
            return [bar]
        name = "floor" if rgb == tables.ORANGE else "pavement"
        if name == "pavement" and (rgb != tables.BLACK or fill.cover == 1):
            self.lose("fill-changed: Areas that are black or grey are pavement, which is black dots")
        code, free = (200, 201) if name == "floor" else (600, 601)
        size, low, high = HEIGHTS[name]
        if box:
            return [self.record(code, box[:2], box[2:], size, AWAY, 0, low, high)]
        parts = geometry.cut_up(places, MOST_IN_ONE)
        if self.saving.bare or len(self.corners) + sum(map(len, parts)) > MOST_CORNERS:
            self.lose("fill-changed: Some areas are only their edges, as there isn't room for more corners")
            pairs = zip(places, [*places[1:], places[0]], strict=True)
            return [self.record(tables.LINE, a, b, *FLAT) for a, b in pairs]
        found = []
        for part in parts:
            found += self.free(free, [tuple(map(round, place)) for place in part], size, low, high)
        return found

    def free(self, code, places, size, low, high):
        """An area with any corners. They're in another file, and its first side is there twice."""
        (x, y), second, third, *_ = places
        first = self.record(code, (x, y), (x, y), size, AWAY, self.key, low, high)
        other = self.record(code + 1, second, third, size, first.number, 0, low, high)
        offsets = [(right - x, down - y) for right, down in places]
        rows = [(self.key, 0, 0, *offsets[1], 0, 0, 0, low, high, 4)]
        rows += [(self.key, *offset, 0, 0, 0, 0, 0, low, high, 5) for offset in offsets[1:]]
        self.corners += map(Record, rows)
        self.key += 1
        return [first, other]

    def as_bar(self, edge):
        """A wall that fills a box at any angle, or None if it's another shape."""
        a, b, c, d = edge
        if math.dist(a, c) < CLOSE or math.dist((a[0] + c[0], a[1] + c[1]), (b[0] + d[0], b[1] + d[1])) > 2 / INCH:
            return None
        if abs(math.dist(a, c) - math.dist(b, d)) > 2 / INCH:
            return None
        if math.dist(a, b) < math.dist(b, c):
            a, b, c, d = b, c, d, a
        wide = math.dist(b, c)
        if wide * INCH < 1:
            return None
        return self.bar(*(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2) for p, q in ((a, d), (b, c))), wide)

    def dimension(self, shape):
        """A line, and a length that starts in the middle of it."""
        a, b = map(self.at, _ends(shape))
        line = self.record(tables.DIMENSION_LINE, a, b, *FLAT)
        middle = (a[0] + b[0]) // 2, (a[1] + b[1]) // 2
        inches = round(measure_of(shape).value)
        self.lose("dimension-changed: Dimensions are lines with a length in feet and inches, without arrows")
        return [line, self.record(tables.DIMENSION, middle, middle, inches, line.number, 60)]

    def text(self, text):
        words = text.text.rstrip()
        if not words.strip() or not text.height:
            return []
        if abs(text.height / LETTER_HEIGHT - 1) > SAME_SIZE or abs(text.width / LETTER_WIDTH - 1) > SAME_SIZE:
            self.lose("text-changed: All the labels have letters of one size on the screen")
        if self.rgb(text.pen.colour) != tables.GREY:
            self.lose("colour-changed: All the labels are grey")
        place = self.at((text.position[0] - DOT_WIDE / 2, text.position[1] - DOT_HIGH / 2))
        record = self.record(tables.LABEL, place, place, 100, AWAY, 60, 2, 12)
        self.labels.append(Label(record.number, words.encode("latin-1", "replace")))
        return [record]


__all__ = ["LIMITS", "write", "write_files"]
