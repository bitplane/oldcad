"""Turns a general drawing into a CADKEY part.

Anything round has to be flat in one of the part's views, so a drawing with depth is sorted by the way that its parts
face, and there's a view for each way. Lines have their places in space.
"""

import itertools
import math
import struct
from collections import Counter
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.cadkey import conics, figures, letters, own, start, tables
from oldcad.formats.cadkey import document as raw
from oldcad.formats.cadkey.convert import PROGRAM, axes, convert
from oldcad.formats.cadkey.document import Document, Record
from oldcad.model import drawing
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Arc, Area, Bezier, Dimension, Ellipse, Line, Lines, Marker, Pen, Place, Text
from oldcad.model.solids import Mesh
from oldcad.shared import curves, dimensions, geometry, native, ruling, triangles
from oldcad.shared.colours import apart, distance
from oldcad.shared.extent import around
from oldcad.shared.facing import has_depth
from oldcad.shared.ruling import Hatch
from oldcad.shared.simplify import Limits, at_real_size, simplify

MOST_LETTERS = 250
MOST_CORNERS = 8  # of a polygon. The program draws the rest of them from somewhere else
MOST_SIDES = 1000  # of a line with corners, and pieces of a curve
MOST_WAYS = 60  # that things can face
MOST_LEAN = 30  # degrees
THIN = 0.25  # millimetres on paper that a line is wide for each of its dots
GREY = 64  # a colour with less than this between its parts is a kind of grey, and others don't become grey
ROOM = 1.1  # how much bigger than the drawing the window is
WIDE = 219.525 / 172.386  # how wide it is, compared with how high
ISOMETRIC = 7  # the number of the view that shows depth the best
SIZES = {"km": "m", "mi": "yd"}  # the nearest units there are
PAGE = 270  # millimetres that a drawing is taken to be across, to say how big something on paper is
FITS = 1.35  # how wide a letter of another font is, with the space round it
HATCHED = 8  # lines that go the same way are hatching, if there are this many
KEPT = "The groups were left out", "Its saved views were left out"  # what the simplifier says, but this does those
STYLES = {
    (): tables.SOLID,
    (6, 6): 2,
    (30, 6, 6, 6): 3,
    (16, 12, 8, 12, 8, 8): 4,
}


def _keeps(shape):
    if isinstance(shape, Dimension):
        return isinstance(shape.style, own.Made)
    return isinstance(shape, Bezier) and shape.degree == 3 and len(shape.places) % 3 == 1


LIMITS = Limits(
    program=PROGRAM,
    unit="",
    shapes=(Line, Lines, Arc, Ellipse, Bezier, Area, Hatch, Text, Marker),
    styles=(*STYLES, *filter(None, tables.STYLES.values())),
    in_dots=True,
    weights=tables.WIDTHS,
    paper=tables.BLACK,
    layers=raw.LEVELS - 1,  # as the program loses what's on the last one
    layer_name=31,
    text=MOST_LETTERS,
    letters="utf-8",
    aligns=("left",),
    length_of=letters.length,
    line_spacing=True,
    slants=True,
    underlines=True,
    bold=True,
    wide_pens=True,
    degree=3,
    heights=True,
    spacing=True,
    holes=True,
    several=True,
    groups=True,
    keeps=_keeps,
    keeps_fill=lambda fill: True,
)


def write(original):
    """The bytes of a part, and notes on what it couldn't hold.

    Whatever was read from a part and hasn't changed is written just as it was.
    """
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    original = native.given_back(original, Document)
    if before and before == replace(original, format=before.format):
        return source.to_bytes(), []
    if source and (source.is_pattern or source.rest or before.unit != original.unit or original.sheets):
        source = before = None
    return _Writer(original, source, before).run()


class _Writer:
    def __init__(self, original, source, before):
        self.source, self.same, self.notes = source, {}, []
        self.pairs = {}  # the record that says what hatching is round, by the number of that
        self.original = original
        flat = at_real_size(original)
        unit = flat.front.unit if flat.front and flat.views else flat.unit
        self.sized = bool(flat.front and flat.views)  # everything has the size that it has on the paper
        self.unit = unit if unit in tables.UNITS else SIZES.get(unit, "mm")
        if source:
            were = {item.id: item for item in before.objects}
            self.same = {item.id: item.source for item in original.objects if item.source and were.get(item.id) == item}
            self.settings = [record for record in source.records if record.kind[0] not in raw.OBJECTS]
            self.pairs = {record.read(64, "I")[0]: record for record in source.of(raw.HATCHED)}
        else:
            self.settings = start.new_part(tables.UNITS.index(self.unit))
        self.views = {view.word(12): axes(view) for view in self.settings if view.kind == raw.VIEW}
        self.number = max((record.number for record in source.objects), default=8) if source else 8
        self.records, self.fills, self.group = [], {}, 0
        for record in self.settings:
            if record.kind == raw.COLOURS:
                self.colours = tables.palette(record)

    def run(self):
        plain = self.with_dimensions(self.original)
        flat = at_real_size(plain)
        box = around(flat)
        self.box = box if all(map(math.isfinite, box)) else (0, 0, 0, 0)
        self.real = self.millimetre(flat)
        self.choose_colours(flat)
        self.saved_views(flat)
        groups = self.groups_of(flat)
        found, shown = {}, {}
        for way, part in self.ways(flat):
            new = simplify(part, replace(LIMITS, unit=self.unit), same=self.same)
            self.notes += [note for note in new.notes if note.text not in KEPT]
            shown.update(new.layers)
            for item in new.objects:
                found.setdefault(item.id, []).append((way, new, item))
        # Everything goes back into the order that it was in.
        order = {item.id: place for place, item in enumerate(flat.objects)}
        for number in sorted(found, key=lambda number: order.get(number, math.inf)):
            self.group = groups.get(number, 0)
            for way, new, item in found[number]:
                self.view, self.new = way, new
                self.object(item, groups)
        self.layers(shown)
        self.window(flat)
        head = self.source.head if self.source else start.HEAD
        self.finish_colours()
        return Document(head, self.settings + self.records).to_bytes(), _together(self.notes)

    def note(self, text):
        self.notes.append(drawing.Note(text))

    def millimetre(self, flat):
        """How long one on paper is, in the unit of the part."""
        scales = {layer.scale for layer in flat.layers.values() if layer.scale}
        size = 1 / UNITS[self.unit]
        if len(scales) == 1:
            return scales.pop() * size
        if self.sized or flat.front:
            return size
        left, bottom, right, top = self.box
        return max(1, max(right - left, top - bottom) / PAGE) * size

    # Dimensions.

    def with_dimensions(self, original):
        """A drawing with the program's own dimensions."""
        millimetre = self.usual(original)

        def make(item):
            look = dimensions.look_of(item, 3 * millimetre)
            view = original.views.get(item.view) if self.sized else None
            return look and own.made(item, look, view.scale or 1 if view else 1)

        return dimensions.remade(original, self.same, make, placed=False)

    def usual(self, original):
        left, bottom, right, top = around(original)
        long = max(right - left, top - bottom)
        return max(1, long / PAGE if math.isfinite(long) else 1) / UNITS.get(original.unit, 1)

    # Which way things face.

    def ways(self, flat):
        """The drawing in parts that each belong to a view: first what's level, and then what's flat in some other way."""
        level, others = [], {}
        for item in flat.objects:
            rows = self.same.get(item.id) is None and self.way_of(item, flat)
            number = rows and self.view_for(rows)
            if not number:
                level.append(item)
                continue
            others.setdefault(number, []).append(replace(item, place=self.turned(item.place, number)))
        yield 1, replace(flat, objects=level) if others else flat
        for number, items in others.items():
            yield number, replace(flat, objects=items, symbols=[], groups=[], saved_views=[])

    def way_of(self, item, flat):
        """The axes of the plane that an object is in, if it has something round or written that isn't level."""
        place = item.place
        if not place or place.level or place.eye or item.children or item.view in flat.views:
            return None
        kinds = Arc, Ellipse, Bezier, Text, Hatch, Dimension, Area, Lines
        if not any(isinstance(shape, kinds) for shape in item.picture):
            return None
        across, up = triangles.unit(place.x), triangles.unit(place.y)
        if not across or not up or abs(triangles.dot(across, up)) > 1e-9:
            return None
        z = tuple(a * d - b * c for a, b, c, d in _crossed(across, up))
        return tuple(zip(across, up, z, strict=True))

    def view_for(self, rows):
        """The number of a view that looks at a plane from straight above, which can be a new one."""
        normal = [row[2] for row in rows]
        for number, known in self.views.items():
            if all(abs(row[2] - value) < 1e-9 for row, value in zip(known, normal, strict=True)):
                return number
        if len(self.views) >= MOST_WAYS:
            return None
        return self.add_view(rows, b"System View")

    def saved_views(self, flat):
        """Keep which way the saved views look. The program has no places for what they show of it."""
        known = {view.body[146:] for view in self.settings if view.kind == raw.VIEW}
        for saved in flat.saved_views:
            turn = saved.turn or Place()
            if turn.eye or len(self.views) >= MOST_WAYS:
                self.note("view-lost: A saved view was left out")
                continue
            name = letters.packed(saved.name)[:31]
            if name + b"\0" in known:
                continue
            rows = tuple(triangles.unit(axis) for axis in (turn.x, turn.y, turn.z))
            if None in rows:
                continue
            if saved.box and not self.source:
                self.note("view-changed: A saved view only says which way to look")
            self.add_view(rows, name)

    def add_view(self, rows, name):
        number = max(self.views, default=0) + 1
        self.views[number] = rows
        place = max(n for n, record in enumerate(self.settings) if record.kind == raw.VIEW) + 1
        self.settings.insert(place, start.view(number, rows, name))
        return number

    def turned(self, place, number):
        """Where something goes in a view, with no more height anywhere than its plane has."""
        found = place.inside(Place((0, 0, 0), *self.views[number]))
        size = max(map(abs, (*found.x, *found.y)))

        def clean(axis):
            return tuple(0 if abs(value) < 1e-9 * size else value for value in axis)

        return Place(found.origin, clean(found.x), clean(found.y), clean(found.z))

    # What goes before the objects.

    def put(self, kind, place, form, *values):
        """Change something in the first record of a kind."""
        for number, record in enumerate(self.settings):
            if record.kind == kind:
                data = bytearray(record.data)
                struct.pack_into("<" + form, data, raw.RECORD + place, *values)
                self.settings[number] = Record(bytes(data))
                return

    def layers(self, shown):
        """The names of the levels, and which of them show."""
        mask, names = int(not self.source) * ((1 << raw.LEVELS) - 1), []
        for record in self.settings:
            if self.source and record.kind == raw.SETTINGS:
                mask = int.from_bytes(record.body[10:42], "little")
        for level, layer in sorted(shown.items()):
            bit = 1 << (level - 1)
            mask = mask | bit if layer.visible else mask & ~bit
            if layer.name and layer.name != str(level):
                name = letters.packed(layer.name.replace("\n", " "))[:31].ljust(32, b"\0")
                names.append(Record.of(raw.LEVEL, struct.pack("<IH", start.SPECIAL + 32 + level, level) + name))
        kept = [record.body[4:] for record in self.settings if record.kind == raw.LEVEL]
        if kept != [record.body[4:] for record in names]:
            self.settings = [record for record in self.settings if record.kind != raw.LEVEL] + names
        self.put(raw.SETTINGS, 10, "32s", mask.to_bytes(32, "little"))
        if not self.source:
            self.put(raw.SETTINGS, 4, "H", min((level for level, layer in shown.items() if layer.visible), default=1))

    def window(self, flat):
        """Show all of it, or what was shown when it was saved if that's known."""
        if self.source:
            return
        written = Counter(record.view for record in self.records if record.kind in raw.WORDED | {raw.NOTE})
        last, number = flat.last_view, 1
        if written:
            number = max(written, key=lambda view: (written[view], -view))
        elif any(map(has_depth, flat.walk())):
            number = ISOMETRIC
        if last and not (last.turn and last.turn.eye):
            turn = last.turn or Place()
            rows = turn.x, turn.y, turn.z
            number = next((key for key, known in self.views.items() if _alike(known, rows)), number)
        if set(written) - {number}:
            self.note(f"text-info: {PROGRAM} only shows a text to somebody who looks straight at it")
        box = self.seen_from(number)
        if not all(map(math.isfinite, box)):
            box = [0, 0, 0, 0]
        left, bottom, right, top = box
        wide = max(right - left, (top - bottom) * WIDE) * ROOM or 200 / UNITS[self.unit]
        x, y = (left + right) / 2, (bottom + top) / 2
        ends = x - wide / 2, y - wide / WIDE / 2, 0, x + wide / 2, y + wide / WIDE / 2, 0
        self.put(raw.WINDOW, 4, "H", number)
        self.put(raw.WINDOW, 8, "6d", *ends)
        self.put(raw.WINDOW, 88, "9d", *itertools.chain(*self.views[number]))
        self.put(raw.OTHER_WINDOW, 8, "6d", *ends)
        self.put(raw.OTHER_WINDOW, 58, "6d", *ends)

    def seen_from(self, number):
        """The edges of everything that's in the records, for somebody who looks through a view."""
        turn = Place((0, 0, 0), *self.views[number])
        points = []
        for item in convert(Document(start.HEAD, self.settings + self.records)).walk():
            shape = item.shape
            if isinstance(shape, (Marker, Dimension)):
                continue
            rough = (
                self.size_of(shape) / 50
                if isinstance(shape, (Area, Hatch))
                else getattr(shape, "radius", self.real) or 1
            )
            ends = [shape.position] if isinstance(shape, Text) else [
                point for stroke in curves.strokes(shape, rough) for point in stroke
            ]  # fmt: skip
            points += [turn.point((*(item.place or Place()).point(point), 0)[:3]) for point in ends]
        if not points:
            return [0, 0, 0, 0]
        xs, ys, _ = zip(*points, strict=True)
        return [min(xs), min(ys), max(xs), max(ys)]

    # Groups.

    def groups_of(self, flat):
        """The number of a group for each object, and their names in the settings."""
        found, names, used = {}, {}, set()
        kept = {number: record.group for number, record in self.same.items() if record.group}
        wanted = [(group.name, group.members) for group in flat.groups]
        wanted += [(item.name, [item.id]) for item in flat.objects if item.children]
        for name, members in wanted:
            members = [number for number in members if number not in found]
            if not members:
                continue
            number = next((kept[member] for member in members if member in kept), None)
            if number is None or number in used:
                taken = used | set(kept.values())
                number = next((free for free in range(1, raw.GROUP_COUNT + 1) if free not in taken), None)
            if number is None:
                self.note(f"group-lost: {PROGRAM} only has {raw.GROUP_COUNT} groups")
                break
            used.add(number)
            short = letters.packed(name or f"GROUP{number}")[: raw.GROUP - 1]
            names[number] = short
            found.update(dict.fromkeys(members, number))
        for number, name in names.items():
            self.put(raw.SETTINGS, raw.GROUPS + raw.GROUP * (number - 1), f"{raw.GROUP}s", name)
            self.put(raw.SETTINGS, raw.GROUP_PARTS + 32 * (number - 1), "B", 1)
        if names and not self.source:
            mask = sum(1 << (number - 1) for number in names)
            self.put(raw.SETTINGS, raw.GROUPS_USED, "16s", mask.to_bytes(16, "little"))
        return found

    # Colours.

    def choose_colours(self, flat):
        """Keep the colours that most of the filled areas have, as a part has room for that many of its own."""
        found = Counter()
        for seen in flat.walk():
            if isinstance(seen.shape, Area) and (rgb := flat.rgb(seen.shape.fill.colour, seen.layer, seen.colour)):
                found[tuple(rgb)] += 1
        fixed = {rgb: number for number, rgb in tables.COLOURS.items()}
        self.fills = {rgb: fixed[rgb] for rgb in found if rgb in fixed}
        if self.source:
            known = {rgb: number for number, rgb in reversed(self.colours.items())}
            self.fills |= {rgb: known[rgb] for rgb in found if rgb in known and rgb not in self.fills}
            return
        most = [rgb for rgb, _ in found.most_common() if rgb not in fixed]
        self.fills |= {rgb: len(tables.COLOURS) + place for place, rgb in enumerate(most[: 256 - len(tables.COLOURS)])}

    def finish_colours(self):
        if self.source:
            return
        colours = dict(tables.COLOURS)
        colours |= {number: rgb for rgb, number in self.fills.items()}
        data = b"".join(bytes((number, *colours.get(number, (number,) * 3))) for number in range(256))
        self.put(raw.COLOURS, 4, f"{len(data)}s", data)

    def ink(self, colour, layer):
        """The number for the colour of a line."""
        rgb = self.new.rgb(colour, layer) or tables.COLOURS[tables.USUAL]
        hue = max(rgb) - min(rgb) >= GREY
        known = {number: known for number, known in tables.COLOURS.items() if number and (len({*known}) > 1 or not hue)}
        number = min(known, key=lambda number: apart(known[number], rgb))
        if rgb == tables.BLACK:
            return 0
        if tables.COLOURS[number] != tuple(rgb):
            self.note("colour-changed: A line has the nearest of the 15 colours that there are for them")
        return number

    def paint(self, fill, layer):
        """The number for the colour of an area."""
        rgb = tuple(self.new.rgb(fill.colour, layer) or tables.COLOURS[tables.USUAL])
        cover = fill.cover * (0.5 if fill.shade else 1)
        if cover < 1:
            self.note("fill-changed: An area that's only partly covered has a darker colour all over")
            rgb = tuple(round(value * cover) for value in rgb)
        if rgb in self.fills:
            return self.fills[rgb]
        room = 256 - len(tables.COLOURS)
        if not self.source and len([number for number in self.fills.values() if number >= len(tables.COLOURS)]) < room:
            number = max((number for number in self.fills.values()), default=0) + 1
            self.fills[rgb] = max(number, len(tables.COLOURS))
            return self.fills[rgb]
        known = self.colours if self.source else {number: rgb for rgb, number in self.fills.items()} | tables.COLOURS
        number = min(known, key=lambda number: distance(known[number], rgb))
        if known[number] != rgb:
            self.note("colour-changed: An area has the nearest colour that there's room for")
        return number

    # Shapes.

    def object(self, item, groups):
        if item.id in self.same:
            record = self.same[item.id]
            if record.group != self.group:
                data = bytearray(record.data)
                struct.pack_into("<2H", data, raw.RECORD + 8, self.group, int(self.group > 0))
                record = Record(bytes(data))
            self.records.append(record)
            if record.kind == raw.HATCH and record.number in self.pairs:
                self.records.append(self.pairs[record.number])
            return
        self.group = groups.get(item.id, self.group)
        for shape in item.shapes:
            self.shape(shape, item.layer if shape.layer is None else shape.layer)
        for child in item.children:
            self.object(child, groups)

    def add(self, kind, body, layer, colour, style=tables.SOLID, width=1, sub=1, more=0, flat=True):
        """One thing, after the 64 bytes that everything starts with."""
        self.number += 1
        level = layer if layer is not None and 0 < layer < raw.LEVELS else 1
        group = (self.group, int(self.group > 0))
        head = struct.pack("<I10H", self.number, sub, more, *group, colour, style, width, 1, 0, 0)
        head += struct.pack("<H14x8sH14x", self.view if flat else 0, b"\xff" * 8, level)
        self.records.append(Record.of(kind, head + body))

    def shape(self, shape, layer):
        if isinstance(shape, Area):
            self.area(shape, layer)
        elif isinstance(shape, Mesh):
            pen = shape.pen or Pen(colour=shape.fill.colour)
            for edge in shape.edges:
                self.line([shape.places[place] if isinstance(place, int) else place for place in edge], pen, layer)
        elif isinstance(shape, Marker):
            for point in shape.places:
                self.add(raw.POINT, struct.pack("<3d", *self.space(point)), layer, tables.USUAL, flat=False)
        elif isinstance(shape, Hatch):
            self.hatch(shape.boundaries, shape.spacing, shape.angle, shape.pen, layer)
        elif isinstance(shape, Text):
            self.text(shape, layer)
        elif isinstance(shape, Dimension):
            self.dimension(shape, layer)
        elif isinstance(shape, Arc):
            self.arc(shape, layer)
        elif isinstance(shape, Ellipse):
            self.ellipse(shape, layer)
        elif isinstance(shape, Bezier):
            self.curve(shape, layer)
        elif isinstance(shape, Lines):
            if _is_hatching(shape.lines):
                self.rules([(*a[:2], *b[:2]) for a, b in shape.lines], (*shape.lines[0][0], 0)[2], shape.pen, layer)
                return
            for points in shape.lines:
                self.line(points, shape.pen, layer)
        else:
            points = [*shape.places, shape.places[0]] if shape.closed and len(shape.places) > 2 else shape.places
            self.line(points, shape.pen, layer)

    def look(self, pen, layer):
        """The colour, type and width of a line."""
        style = STYLES.get(pen.dots)
        if style is None:
            style = next((number for number, dots in tables.STYLES.items() if dots == pen.dots), tables.SOLID)
        wide = pen.width / THIN if pen.on_paper and pen.width else pen.weight
        return self.ink(pen.colour, layer), style, min(reversed(tables.WIDTHS), key=lambda width: abs(width - wide))

    def space(self, point):
        """Where a point of the view is in space."""
        point = (*point, 0)[:3]
        found = Place((0, 0, 0), *zip(*self.views[self.view], strict=True)).point(point) if self.view != 1 else point
        if not all(map(math.isfinite, found)):
            raise FormatError("There's a place that isn't a number")
        return found

    def line(self, points, pen, layer):
        look = self.look(pen, layer)
        points = [self.space(point) for point in points]
        points = [a for a, b in itertools.pairwise([*points, None]) if a != b]
        if len(points) == 1:
            points *= 2  # which is a dot
        if len(points) == 2:
            self.add(raw.LINE, struct.pack("<6d", *points[0], *points[1]), layer, *look, flat=False)
            return
        for first in range(0, len(points) - 1, MOST_SIDES):
            part = points[first : first + MOST_SIDES + 1]
            closed = len(part) > 3 and part[0] == part[-1]
            body = struct.pack("<4BId", closed, 0, 0, 4, len(part), 0.01)
            # Each block of points starts with the last one of the block before it.
            blocks = range(0, max(1, len(part) - 1), raw.BLOCK - 1)
            part = [*itertools.chain(*(part[place : place + raw.BLOCK] for place in blocks))]
            body += struct.pack(f"<{3 * len(part)}d", *itertools.chain(*part))
            self.add(raw.POLYLINE, body + bytes(24 * (-len(part) % raw.BLOCK)), layer, *look)

    def arc(self, shape, layer):
        begin, end = sorted((shape.start, shape.end))
        if not shape.radius > 0 or begin == end:
            return
        sweep = math.tau if end - begin >= math.tau * (1 - 1e-9) else end - begin
        begin = 0 if sweep == math.tau else begin % math.tau
        body = struct.pack("<6d", *(*shape.centre, 0)[:3], shape.radius, begin, sweep)
        self.add(raw.ARC, body, layer, *self.look(shape.pen, layer))

    def ellipse(self, shape, layer):
        begin, end = sorted((shape.start, shape.end))
        if min(shape.radii) <= 0 or begin == end:
            rough = max(map(abs, shape.radii)) / 1000 or 1
            self.line(curves.flatten(shape, rough), shape.pen, layer)
            return
        body = conics.packed(shape, begin, min(end, begin + math.tau))
        self.add(raw.CONIC, body, layer, *self.look(shape.pen, layer), sub=2)

    def curve(self, shape, layer):
        """Bézier curves, as pieces with how much of each power of a number they have."""
        points = [(*point, 0)[:3] for point in shape.places]
        heights = {point[2] for point in points}
        deep = len(heights) > 1
        if deep:
            points = [self.space(point) for point in points]
        look = self.look(shape.pen, layer)
        count = (len(points) - 1) // 3
        for first in range(0, count, MOST_SIDES):
            part = points[3 * first : 3 * min(first + MOST_SIDES, count) + 1]
            numbers = []
            for place in range(0, len(part) - 1, 3):
                for axis in range(3 if deep else 2):
                    a, b, c, d = (point[axis] for point in part[place : place + 4])
                    numbers += [d - 3 * c + 3 * b - a, 3 * (c - 2 * b + a), 3 * (b - a), a]
            closed = part[0] == part[-1]
            body = struct.pack("<6d", *part[0], *part[-1])
            body += struct.pack("<2B3H", closed, deep, len(numbers), 1, (len(part) - 1) // 3)
            body += struct.pack("<3d", 0 if deep else part[0][2], 0, 1)
            self.add(raw.SPLINE, body + struct.pack(f"<{len(numbers)}d", *numbers), layer, *look)

    # Texts.

    def text(self, shape, layer):
        if not shape.text.strip() or not shape.height or shape.height <= 0:
            return
        ours = shape.font in letters.FONTS
        wide = shape.width if shape.length or ours else shape.width * FITS
        lean = min(MOST_LEAN, max(-MOST_LEAN, round(-math.degrees(shape.slant))))
        height = shape.height / math.cos(math.radians(lean))
        moved, up, tall = figures.leaning(math.radians(lean), wide, height) if lean else (0, 0, height)
        cos, sin = math.cos(shape.angle), math.sin(shape.angle)
        x, y, *depth = shape.position
        place = x - moved * cos + up * sin, y - moved * sin - up * cos, *(depth or [0])
        if letters.said(letters.packed(shape.text)) != letters.plain(shape.text):
            self.note(f"text-lost: {PROGRAM} doesn't have some of the letters")
        bold = shape.bold or shape.font == letters.BOLD
        body = struct.pack("<7d", *place, height, wide / height, shape.angle % math.tau, 0)
        space = shape.line_spacing * tall / height - 1
        body = body[:-8] + struct.pack("<d", space if "\n" in shape.text else tables.BETWEEN)
        body += bytes((0, 0, 0, 0, shape.bold, shape.underlined, 0, 0, 0, 1, figures.UPRIGHT + lean))
        said = letters.packed(shape.text) + b"\n\0"
        colour, _, width = self.look(shape.pen, layer)
        self.add(raw.NOTE, body + struct.pack("<H", len(said)) + said, layer, colour, int(bold), width, more=8)

    def dimension(self, shape, layer):
        """One of the program's dimensions, whose points say where everything is."""
        made, points = shape.style, [point[:2] for point in shape.places]
        depth = (*shape.places[0], 0)[2]
        measured = points[: made.measured]
        corner, top, right, *rest = points[made.measured :]
        height = math.dist(corner, top)
        wide = own.letters_wide(made.said, math.dist(corner, right), height)
        angle = dimensions.way_to(corner, right) % math.tau
        said = letters.packed(made.said) + b"\0"
        if letters.said(said[:-1]) != letters.plain(made.said):
            self.note(f"text-lost: {PROGRAM} doesn't have some of the letters")
        number = dimensions.NUMBER.search(made.said)
        decimals = min(9, dimensions.places_of(number[0])) if number else 0
        body = struct.pack("<7d", *corner, depth, height, wide, angle, tables.BETWEEN)
        body += bytes((1, 0, 0, 0, 0, 0, 0, 1, 1, 1, figures.UPRIGHT)) + struct.pack("<H", len(said)) + said
        body += struct.pack("<B9BH3xB19x", ord("."), 0, 1, 0, 1, 0, 0, 0, 1, 0, decimals, min(255, len(said) - 1))
        line = self.ink(shape.pen.colour, layer)

        def look(shown, number):
            return struct.pack("<6B", tables.SOLID, 1, 1, line, shown, number)

        def ends(count):
            """That many of the points that are left, as numbers."""
            return [value for _ in range(count) for value in rest.pop(0)]

        def stroke(number):
            pair = ends(2)
            return struct.pack("<4d", *pair) + look(pair[:2] != pair[2:], number)

        def heads():
            found = []
            for number, kind in enumerate(made.heads):
                tip, end = rest.pop(0), rest.pop(0)
                found.append(
                    struct.pack("<I4d", kind or 0, *tip, dimensions.way_to(tip, end), math.dist(tip, end))
                    + look(kind is not None, number)
                )
            return found

        unit = tables.UNITS.index(self.unit)
        if made.kind == raw.LENGTH:
            first, second = measured
            body += struct.pack("<4H", 1, made.sides, made.lines, 0)
            body += struct.pack("<6d", *first, depth, *second, depth)
            for number in range(made.sides):
                body += struct.pack("<4d", *ends(2)) + look(1, number)
            lines = [stroke(number) for number in range(made.lines)]
            tips = [rest[0], rest[2]]
            body += self.strokes(lines, heads(), look)
            turn = dimensions.way_to(*tips) % math.tau
            value = abs((second[0] - first[0]) * math.cos(turn) + (second[1] - first[1]) * math.sin(turn))
            body += start.ending(unit, 89, made.factor) + struct.pack("<2dH", value * made.factor, turn, 0)
        elif made.kind == raw.ANGLE:
            centre, one, other = measured
            radius, turn = math.dist(centre, one), dimensions.way_to(centre, one)
            body += struct.pack("<5H", 2, 1, 0, 2, 0)
            for point in (other, centre, one, centre, centre):
                body += struct.pack("<3d", *point, depth)
            body += struct.pack("<3d", radius, turn, made.value)
            for number, ((away, sweep), head) in enumerate(zip(made.arcs, heads(), strict=True)):
                body += struct.pack("<5d", *centre, radius, turn + away, sweep) + look(1, number) + head
            body += start.ending(unit, 91) + struct.pack("<d", math.degrees(made.value))
        else:
            centre, edge = measured
            radius = math.dist(centre, edge)
            body += struct.pack("<H2I6d", 1, 0, made.lines, *centre, depth, radius, 0, math.tau)
            lines = [stroke(number) for number in range(made.lines)]
            # The arrow of a radius is with its last line, as the program has it.
            body += self.strokes(lines, [None] * (made.kind == raw.RADIUS) + heads(), look)
            body += start.ending(unit, 91, made.factor)
            body += struct.pack("<d", made.factor * radius * (1 + (made.kind == raw.DIAMETER)))
        self.add(made.kind, body, layer, line, 0, sub=made.way, more=0 if made.kind == raw.ANGLE else 8)

    def strokes(self, lines, heads, look):
        """The lines of a dimension, each with its arrow or with one that doesn't show."""
        found = b""
        for number, (line, head) in enumerate(itertools.zip_longest(lines, heads)):
            found += line + (head or struct.pack("<I4d", 0, 0, 0, 0, 1) + look(0, number))
        return found

    # Areas.

    def area(self, shape, layer):
        """An area, in pieces that have few enough corners, and the lines round it."""
        fill = shape.fill
        rough = self.size_of(shape) / 2000
        if ruling.pairs(fill):
            for angle, spacing in ruling.pairs(fill):
                self.hatch(shape.boundaries, spacing * self.real, angle, Pen(colour=fill.colour), layer)
        elif ruling.marks(fill):
            self.note("fill-changed: A pattern became lines")
            edges = [[point[:2] for point in edge] for edge in curves.boundaries(shape, rough)]
            for points in geometry.repeated_marks(edges, ruling.marks(fill), self.real, geometry.MOST_CORNERS):
                self.line(points, Pen(colour=fill.colour), layer)
        else:
            self.solid(shape, fill, rough, layer)
        if shape.pen is None:
            return
        for boundary in shape.boundaries:
            if isinstance(boundary, (Arc, Ellipse)):
                self.shape(replace(boundary, pen=shape.pen), layer)
                continue
            points = curves.flatten(boundary, rough)
            self.line(points if shape.open else [*points, points[0]], shape.pen, layer)

    def size_of(self, shape):
        points = [point for edge in curves.boundaries(shape, self.real) for point in edge]
        if not points:
            return 1
        return max(max(values) - min(values) for values in zip(*(point[:2] for point in points), strict=True)) or 1

    def solid(self, shape, fill, rough, layer):
        edges = [list(edge) for edge in curves.boundaries(shape, rough) if len(edge) > 2]
        heights = {(*point, 0)[2] for edge in edges for point in edge}
        pieces = edges
        if len(edges) != 1 or len(edges[0]) > MOST_CORNERS:
            if len(heights) == 1:
                (height,) = heights
                found = triangles.area([[point[:2] for point in edge] for edge in edges])
                pieces = [[(*point, height) for point in piece] for piece in found or ()]
            elif len(edges) == 1:
                (edge,) = edges
                pieces = [
                    [edge[place] for place in corners] for corners, _ in triangles.fan(edge, triangles.normal(edge))
                ]
            else:
                pieces = []
            if not pieces:
                self.note("fill-lost: An area isn't filled any more, as it has too many corners")
        number = self.paint(fill, layer)
        for piece in pieces:
            body = struct.pack("<2BHH", 1, 4, 0, number)
            body += b"".join(struct.pack("<3d", *self.space(point)) for point in piece)
            self.add(raw.POLYGON, body, layer, min(number, 15) if number < 16 else tables.USUAL, flat=False)

    def hatch(self, boundaries, spacing, angle, pen, layer):
        """Lines all over an area, in one piece."""
        area = Area(boundaries, None)
        rough = self.size_of(area) / 2000
        edges = [list(edge) for edge in curves.boundaries(area, rough) if len(edge) > 2]
        if not edges or not spacing > 0:
            return
        depth = (*edges[0][0], 0)[2]
        lines = geometry.hatch_lines(
            [[point[:2] for point in edge] for edge in edges], spacing, angle, geometry.MOST_CORNERS
        )
        self.rules([(*a, *b) for a, b in lines], depth, pen, layer)

    def rules(self, lines, depth, pen, layer):
        """The lines of hatching, which is flat."""
        colour, style, width = self.look(pen, layer)
        for first in range(0, len(lines), tables.MOST_RULES):
            part = lines[first : first + tables.MOST_RULES]
            if depth:
                # There's no height in the record of hatching.
                for x, y, a, b in part:
                    self.line([(x, y, depth), (a, b, depth)], pen, layer)
                continue
            body = struct.pack("<3H6x", 1, 2, len(part)) + struct.pack("<8d", *part[0], *part[-1])
            body += b"".join(struct.pack("<4dH", *line, style) for line in part)
            self.add(raw.HATCH, body, layer, colour, 0, width)


def _crossed(a, b):
    """What the numbers of a way at right angles to two others are made from."""
    for one, other in ((1, 2), (2, 0), (0, 1)):
        yield a[one], a[other], b[one], b[other]


def _is_hatching(lines):
    """Whether all of some lines go the same way, at the same height."""
    if len(lines) < HATCHED or any(len(line) != 2 for line in lines):
        return False
    if len({(*point, 0)[2] for line in lines for point in line}) > 1:
        return False
    ways = [dimensions.way_to(*(point[:2] for point in line)) for line in lines]
    return all(abs(math.sin(way - ways[0])) < 1e-4 for way in ways)


def _alike(rows, others):
    return all(
        abs(a - b) < 1e-6 for row, other in zip(rows, others, strict=True) for a, b in zip(row, other, strict=True)
    )


def _together(notes):
    """The notes with the same ones counted."""
    found = {}
    for note in notes:
        key = note.code, note.text
        if key in found:
            found[key] = replace(
                found[key], count=found[key].count + note.count, error=max(found[key].error, note.error)
            )
        else:
            found[key] = note
    return list(found.values())
