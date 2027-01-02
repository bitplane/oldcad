"""Makes a drawing out of what's in a DesignCAD file."""

import itertools
import math
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.designcad import dimensions, tables, walls
from oldcad.formats.designcad import document as raw
from oldcad.model.drawing import UNITS, Attribute, Drawing, Group, Layer, Object, Sheet, View
from oldcad.model.shapes import (
    Arc,
    Area,
    Bezier,
    Colour,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Lines,
    Pen,
    Place,
    Reference,
    Text,
    named,
)
from oldcad.model.solids import Mesh
from oldcad.shared import geometry, windows
from oldcad.shared.hatching import Family, rule_of, strokes
from oldcad.shared.parts import LETTER

CLOSE = 1e-6  # of the file's units, which are eight to one of the drawing's or so
BOLD = 600  # how heavy a bold font is, at least
ROUND = 2  # points that a closed curve goes on for
FINENESS = 2000  # how many times smaller than a curve the errors of its lines are
KINDS = {
    0: "handle",
    1: "line",
    2: "ellipse",
    3: "text",
    4: "curve",
    5: "arc",
    7: "arc",
    12: "curve",
    13: "text",
    raw.ATTRIBUTE: "attribute",
    16: "arc",
    raw.HATCH: "hatch",
    raw.ON_ARC: "text",
    24: "arrow",
    raw.SYMBOL: "symbol",
    31: "face",
    raw.MESH: "surface",
    70: "mark",
    raw.WINDOW: "window",
    walls.LINE: "double line",
    walls.ARC: "double line",
    **dict.fromkeys(raw.DIMENSIONS, "dimension"),
}
FLATTEST = 1e-9  # how far from level an arc can be, next to its size
NOTHING = ("handle",)
# The numbers of a window on the paper.
TYPED, STRENGTH, PARALLEL, DOWN, ACROSS, ROLLED, OUTLINED = 4049, 1093, 6034, 1056, 1057, 1058, 4042
CLOSER = 1.18  # how much bigger perspective makes a drawing than the scale that was typed, as measured


def convert(document, tolerant=False):
    """The drawing in a file. Every object has the records that it came from."""
    return _Maker(document).run()


class _Maker:
    def __init__(self, document):
        self.document = document
        self.unit = document.unit or 1
        self.new = Drawing("DesignCAD", [], up="y", problem=document.problem, source=document)
        self.next = 0
        self.symbols = {}  # the numbers of the objects for them, by their keys

    def run(self):
        document, new = self.document, self.new
        for number, layer in document.layers.items():
            colour = Colour(rgb=layer.rgb or (0, 0, 0))
            new.layers[number] = Layer(number, colour, layer.name, layer.visible)
        for key in document.symbols:
            self.symbols[key] = self.number()
        for key, symbol in document.symbols.items():
            self.unit = symbol.unit
            inside = self.objects(symbol.records, [])
            new.symbols.append(Object(self.symbols[key], "symbol", name=symbol.name, children=inside, source=symbol))
        self.unit = document.unit or 1
        groups = {}
        new.objects = self.objects(document.records, groups)
        new.groups = [Group("", members) for members in groups.values() if len(members) > 1]
        self.sheets(groups)
        used = {item.layer for item in new.everything() if item.layer is not None}
        for number in sorted(used - {*new.layers}):
            new.layers[number] = Layer(number, Colour(rgb=(0, 0, 0)))
        if not document.unit:
            new.note("scale-info: The file doesn't say how big a unit is, so its sizes are the numbers in it")
        return new

    def sheets(self, groups):
        """Each has a view for what's on the paper, and one for every window."""
        document, new = self.document, self.new
        extent = new.extent() if document.layouts else None
        for place, layout in enumerate(document.layouts):
            unit = next((name for name, size in UNITS.items() if abs(size * layout.inch / UNITS["in"] - 1) < CLOSE), "")
            per = 1 if unit else layout.inch  # of its units in one of the sheet's, which is inches if it has no name
            size = tuple(length * layout.inch / per for length in layout.size)
            new.sheets.append(Sheet(layout.name, size, unit or "in"))
            paper = max(new.views, default=0) + 1
            new.views[paper] = View(unit=unit or "in", sheet=place)
            self.unit = layout.unit * per
            for item in self.objects(layout.records, groups):
                item.view = paper
                new.objects.append(item)
                for record in item.source:
                    if record.kind == raw.WINDOW and len(record.points) > 5:
                        new.views[max(new.views) + 1] = self.window(record, place, extent, per)
        if document.layouts:
            current = next((place for place, layout in enumerate(document.layouts) if layout.current), 0)
            new.in_front = current if document.on_paper else None

    def window(self, record, place, extent, per):
        """What a window on the paper shows. `per` is how many of the units of its scale there are in the sheet's."""
        look, points = record.window, [self.flat(point) for point in record.points]
        low, high = (tuple(map(pick, zip(*points[:4], strict=True))) for pick in (min, max))
        size = tuple(b - a for a, b in zip(low, high, strict=True))
        closed = View(unit=self.new.sheets[place].unit, size=size, corner=low, open=False, sheet=place, of_drawing=True)
        turn, strength = _facing(look), look.get(STRENGTH, 1)
        if not extent or min(size) <= 0:
            return closed
        if look.get(ROLLED) or not 0 < strength <= raw.FURTHEST:
            self.new.note("view-lost: What a window on the paper shows isn't drawn, as it's turned on its side")
            return closed
        ends = [(*point, 0)[:3] for point in extent]
        corners = [turn.point(point) if turn else point for point in itertools.product(*zip(*ends, strict=True))]
        left, right = ([pick(point[axis] for point in corners) for axis in (0, 1)] for pick in (min, max))
        if look.get(TYPED):
            written = scale = per / strength
            if not look.get(PARALLEL, 1):
                scale /= CLOSER
        else:
            # It's as big as fits, times this.
            scale = max((b - a) / room for a, b, room in zip(left, right, size, strict=True)) / strength
            written = scale
        if not scale:
            return closed
        if not look.get(PARALLEL, 1) and ends[0][2] != ends[1][2]:
            self.new.note("view-changed: A window in perspective shows its solids without it")
        centre = tuple((a + b) / 2 for a, b in zip(low, high, strict=True))
        # After the outline comes where the middle of the drawing is.
        middle = tuple(
            (a + b) / 2 + (c - at) * scale for a, b, c, at in zip(left, right, centre, points[5], strict=True)
        )
        made = windows.window(self.new, place, centre, size, size[1] * scale, middle, turn)
        return replace(made, ratio=made.scale * written / scale)

    def _window(self, item, record):
        """The frame of a window on the paper."""
        if record.window.get(OUTLINED, 1):
            item.shapes = [Line(self.points(record)[:4], self.pen(record), True)]

    def number(self):
        self.next += 1
        return self.next

    def objects(self, records, groups):
        found = []
        # The faces of a solid come one after another.
        for solid, run in itertools.groupby(
            records, lambda r: r.kind in (31, raw.MESH) and (r.solid, r.layer, r.group)
        ):
            run = list(run)
            parts = [run] if solid and solid[0] else [[record] for record in run]
            for part in parts:
                item = self.item(part)
                found.append(item)
                if part[0].group:
                    groups.setdefault(part[0].group, []).append(item.id)
        return found

    def item(self, records):
        first = records[0]
        kind = KINDS.get(first.kind, "")
        item = Object(self.number(), kind or "unknown", first.layer, source=records)
        try:
            if first.kind in (31, raw.MESH):
                self.solid(item, records)
            elif first.kind in raw.DIMENSIONS:
                self.dimension(item, first)
            elif kind and kind not in NOTHING:
                getattr(self, "_" + {"double line": "wall"}.get(kind, kind))(item, first)
        except (IndexError, ZeroDivisionError):
            item.shapes, item.drawn = [], None
            self.new.note(f"object-lost: One {item.word} has too few points, so it isn't drawn")
        if not kind:
            self.new.note(f"object-lost: Nobody knows what an object of kind {first.kind} is, so it isn't drawn")
        if first.material and first.material != tables.GENERAL:
            known = first.material < len(tables.MATERIALS)
            name = tables.MATERIALS[first.material] if known else first.material
            item.attributes["material"] = Attribute(name)
        return item

    # What a record looks like.

    def point(self, point):
        return (
            tuple(value / self.unit for value in point)
            if len(point) == 3 and abs(point[2]) > CLOSE
            else self.flat(point)
        )

    def flat(self, point):
        return point[0] / self.unit, point[1] / self.unit

    def points(self, record):
        """Its points in the drawing's unit, with heights only if any of them has one."""
        deep = any(len(point) == 3 and abs(point[2]) > CLOSE for point in record.points)
        return [tuple(value / self.unit for value in point) if deep else self.flat(point) for point in record.points]

    def colour(self, record):
        rgb = record.rgb
        if rgb is None and record.number is not None:
            rgb = tables.COLOURS[record.number % len(tables.COLOURS)]
        return Colour(rgb=rgb or (0, 0, 0))

    def pen(self, record, styled=True):
        pen = Pen(colour=self.colour(record))
        if styled:
            pen.width, pen.filled = max(0, record.width / self.unit), record.filled
            number = record.style
            if record.style_name:
                known = record.style_name in tables.STYLE_NAMES
                number = tables.STYLE_NAMES.index(record.style_name) if known else 0
                if not known:
                    self.new.note(
                        f"dash-changed: The line style {record.style_name} isn't in the file, so its lines are plain"
                    )
            if 0 < number < len(tables.STYLES) and record.scale > 0:
                style = tables.STYLES[number]
                size = record.scale / self.unit / sum(style)
                pen.dashes = tuple(length * size for length in style)
        return pen

    # Each kind of object.

    def _line(self, item, record):
        points = self.points(record)
        closed = len(points) > 3 and points[0] == points[-1]
        item.shapes.append(Line(points[:-1] if closed else points, self.pen(record), closed))

    def _ellipse(self, item, record):
        centre, one, other = self.points(record)[:3]
        item.shapes.append(oval(centre, one, other, 0, math.tau, self.pen(record)))

    def _arc(self, item, record):
        points, pen = self.points(record), self.pen(record)
        if record.kind == 16:
            item.shapes.append(self.circle(points, pen))
            if points[1] == points[2]:
                item.word = "circle"
            return
        centre, start, end = points[:3]
        if len(points) == 7:
            one, other = points[5:7]
        else:
            one, other = start, (centre[0] + centre[1] - start[1], centre[1] + start[0] - centre[0])
        first, last = _turn(centre, one, other, start), _turn(centre, one, other, end)
        if record.kind == 7:
            last = first + ((last - first) % math.tau or math.tau)
            item.shapes.append(oval(centre, one, other, first, last, pen))
            return
        # The older kind goes the other way, and two more points are the corners of a box round it.
        last = first - ((first - last) % math.tau or math.tau)
        item.shapes.append(oval(centre, one, other, last, first, pen))

    def circle(self, points, pen):
        """An arc, anticlockwise from one point to another. In the old files the rest is a box round it."""
        if len(points) < (4 if len(points[0]) == 3 else 3):
            raise FormatError("An arc has too few points")
        centre, start, end = points[:3]
        radius = math.dist(centre, start)
        if len(centre) == 3 and max(abs(p[2] - centre[2]) for p in points[:4]) > radius * FLATTEST + CLOSE:
            self.new.note("curve-changed: A circle that isn't level is made of short lines")
            return Line(_leaning(centre, start, end, points[3], radius / FINENESS), pen)
        first = math.atan2(start[1] - centre[1], start[0] - centre[0])
        last = math.atan2(end[1] - centre[1], end[0] - centre[0])
        turn = (last - first) % math.tau
        if turn < 1e-7 or math.tau - turn < 1e-7:
            turn = math.tau
        return Arc(centre, radius, first, first + turn, pen)

    def _curve(self, item, record):
        points, pen = self.points(record), self.pen(record)
        if record.kind == 4:
            item.shapes.append(natural(points, pen))
            return
        # Points and controls in turn. Every control after the first is on the far side of its point.
        points = points[: len(points) // 2 * 2]
        found = points[:2]
        for place in range(2, len(points), 2):
            point, control = points[place : place + 2]
            mirror = tuple(2 * a - b for a, b in zip(point, control, strict=True))
            found += [mirror, point, control]
        item.shapes.append(Bezier(found[:-1], pen) if len(points) > 2 else Line(found[:1], pen))

    def _text(self, item, record):
        points = self.points(record)
        pen = self.pen(record, styled=False)
        if record.kind == raw.ON_ARC:
            self.on_arc(item, record, points, pen)
            return
        left, right, top = points[:3]
        angle, align = math.atan2(right[1] - left[1], right[0] - left[0]), "left"
        place = left
        if self.document.form != "old":
            align = {1: "centre", 2: "right"}.get(record.style, "left")
        if record.kind == raw.FLAT_TEXT and align != "left":
            place = tuple(a + (b - a) * record.style / 2 for a, b in zip(left, right, strict=True))
        elif record.kind != raw.FLAT_TEXT:
            # The box is level and starts at the place, and what it's turned by has a number of its own.
            angle += math.radians(record.scale)
        item.shapes.append(self.words(record, place, math.dist(left, top), angle, align, math.dist(left, right), pen))

    def words(self, record, position, height, angle, align, length, pen):
        look = record.look
        return Text(
            position,
            record.text,
            record.strokes or record.font,
            height,
            height * 0.75,
            math.remainder(angle, math.tau),
            math.radians(12) if look[3:4] == "1" else 0,
            align,
            bold=look[:3].isdigit() and int(look[:3]) >= BOLD,
            pen=pen,
            length=length,
        )

    def on_arc(self, item, record, points, pen):
        """The points are the middle of the circle, and where the text starts and ends."""
        centre, start, end = (point[:2] for point in points[:3])
        radius = math.dist(centre, start)
        first, last = (math.atan2(p[1] - centre[1], p[0] - centre[0]) for p in (start, end))
        middle = tuple((a + b) / 2 for a, b in zip(start, end, strict=True))
        # Text that hangs under its middle is read from left to right too.
        under = (middle[1] - centre[1]) < 0
        last = first + ((last - first) % math.tau if under else -((first - last) % math.tau))
        length = radius * abs(last - first)
        # The letters are as tall as they are when it's that long.
        height = length / (tables.length_of(record.text, bool(record.strokes)) or 1)
        text = self.words(record, start, height, 0, "left", 0, pen)
        text.width = length / max(1, len(record.text)) / LETTER
        text.along = Arc(centre, radius, first, last, pen)
        item.shapes.append(text)

    def _attribute(self, item, record):
        """Something written on the drawing that the program hides, unless it's told not to."""
        height = record.scale / self.unit
        [position, *_] = self.points(record)
        item.shapes.append(self.words(record, position, height, 0, "left", 0, self.pen(record, styled=False)))
        item.name, item.visible = record.text, False

    def _hatch(self, item, record):
        *points, last, to = self.points(record)
        loops = []
        loop = []
        for point in [*points, last]:
            loop.append(point)
            if len(loop) > 1 and _same(point, loop[0]):
                loops.append(loop[:-1])
                loop = []
        loops = [loop for loop in loops if len(loop) > 2]
        if not loops:
            raise IndexError
        turn = math.atan2(to[1] - last[1], to[0] - last[0])
        colour = self.colour(record)
        name, pen = record.text, Pen(colour=colour)
        families = families_of(self.document.patterns, name, turn, record.scale)
        level = [[point[:2] for point in loop] for loop in loops]
        rules = tuple(rule_of(family) for family in families if family.step[1])
        if rules:
            item.shapes.append(Area(loops, Fill(colour, rules=rules)))
        else:
            item.shapes.append(Area(loops, Fill(colour, pattern=name)))
        found = strokes(level, families) if families else None
        item.drawn, item.worked_out = [], True
        if found:
            height = last[2:]
            item.drawn.append(Lines([[(*point, *height) for point in line] for line in found], pen))
        elif not families:
            self.new.note(f"fill-lost: The lines of the hatch {name} aren't in the file, so they aren't drawn")
        elif found is None:
            self.new.note("fill-lost: A hatch is too fine to draw")

    def _arrow(self, item, record):
        *points, tip, across = self.points(record)
        size = math.dist(tip, across)
        pen = self.pen(replace(record, style=0, style_name=""))
        headless = record.style == tables.NO_HEAD
        item.shapes.append(Line(points, pen, ends=("", "" if headless else "arrow"), end_sizes=(0, size)))
        before = next((point for point in reversed(points) if math.dist(point, tip) > 1e-9), None)
        if before:
            head = self.head(record.style, tip, dimensions.way(before, tip), size, pen)
            item.drawn, item.worked_out = [Line(points, pen), *head], True

    def head(self, number, tip, angle, size, pen):
        head = tables.HEADS.get(number)
        if head is None:
            self.new.note(f"line-changed: Arrowhead {number} isn't known, so it's a plain one")
            head = tables.HEADS[tables.ARROW]
        if head.radius:
            circle = Arc(tip, head.radius * size, 0, math.tau, pen)
            return [Area([circle], Fill(pen.colour), pen) if head.filled else circle]
        cos, sin = math.cos(angle) * size, math.sin(angle) * size
        points = [(tip[0] + x * cos - y * sin, tip[1] + x * sin + y * cos, *tip[2:]) for x, y in head.points]
        if head.filled:
            return [Area([points], Fill(pen.colour), pen)]
        return [Line(points, pen, head.closed)] if points else []

    def _mark(self, item, record):
        middle, *rest = self.points(record)
        size = math.dist(middle, rest[-1]) or record.scale / self.unit
        pen = Pen(colour=self.colour(record))
        x, y, *z = middle
        half = size / 2
        cross = [[(x - half, y, *z), (x + half, y, *z)], [(x, y - half, *z), (x, y + half, *z)]]
        item.shapes.append(Lines(cross, pen))
        half *= tables.MARK_SIDE
        if record.style in (2, 4):
            corners = [(x + a * half, y + b * half, *z) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            item.shapes.append(Line(corners, pen, True))
        if record.style in (3, 4):
            item.shapes.append(Arc(middle, half, 0, math.tau, pen))

    def _symbol(self, item, record):
        target = self.symbols.get(record.text)
        info = self.document.symbols.get(record.text)
        origin, across, up = (self.point(point) for point in record.points[:3])
        if info is None or len(info.corners) < 2:
            self.new.note("symbol-lost: A symbol isn't in the file, so it isn't drawn")
            item.shapes.append(Reference(record.text, Place(_deep(origin))))
            return
        # The three points are where three corners of the symbol go. If it only has two, the last is square to them.
        first, *others = ([value / info.unit for value in _deep(point)] for point in info.corners[:3])
        a, b = others[0][0] - first[0], others[0][1] - first[1]
        c, d = (others[1][0] - first[0], others[1][1] - first[1]) if len(others) > 1 else (-b, a)
        size = a * d - b * c
        ways = [[p - q for p, q in zip(_deep(to), _deep(origin), strict=True)] for to in (across, up)]
        x = tuple((d * p - b * q) / size for p, q in zip(*ways, strict=True))
        y = tuple((a * q - c * p) / size for p, q in zip(*ways, strict=True))
        wide, tall = math.hypot(*x), math.hypot(*y)
        normal = raw.cross(x, y)
        factors = record.factors or (1, 1, 1)
        deep = wide * factors[2] / factors[0] / (wide * tall)
        z = tuple(value * deep for value in normal)
        turned = Place((0, 0, 0), x, y, z).direction(first)
        place = Place(tuple(a - b for a, b in zip(_deep(origin), turned, strict=True)), x, y, z)
        item.shapes.append(Reference(info.name, place, target))

    def _wall(self, item, record):
        pen = self.pen(record)
        width, pen.width = pen.width, 0
        outline = walls.outline(record, self.points(record), width)
        others = [other for other in self.trimmers() if other[0] is not record]
        if record.filled:
            item.shapes.append(Area(outline.areas, Fill(pen.colour), pen))
        else:
            item.shapes += [Line(line, pen) for line in outline.lines]
        if record.ends & walls.TRIMMED and not record.filled:
            cut = walls.without(outline.lines, [area for _, areas in others for area in areas])
            if cut != outline.lines:
                item.drawn, item.worked_out = [Lines(cut, pen)], True

    def trimmers(self):
        """The areas of every double line that others are cut off by."""
        if not hasattr(self, "found"):
            self.found = []
            for record in self.document.records:
                if record.kind in (walls.LINE, walls.ARC) and record.ends & walls.TRIMMED:
                    found = walls.outline(record, self.points(record), record.width / self.unit)
                    self.found.append((record, found.areas))
        return self.found

    # Things with several parts.

    def solid(self, item, records):
        """All the faces that share a number, with their corners put together. Each colour is a mesh."""
        if len(records) > 1:
            item.word = "solid"
        colours = {}
        for record in records:
            colours.setdefault(self.colour(record), []).append(record)
        for colour, some in colours.items():
            item.shapes += self.faces(some, Pen(colour=colour))

    def faces(self, records, pen):
        points, places, faces = [], {}, []

        def add(corners):
            face = []
            for corner in corners:
                key = tuple(round(value / CLOSE / 10) for value in _deep(corner))
                if key not in places:
                    places[key] = len(points)
                    points.append(tuple(value / self.unit for value in _deep(corner)))
                if not face or face[-1] != places[key]:
                    face.append(places[key])
            while len(face) > 1 and face[0] == face[-1]:
                face.pop()
            if len(face) > 2:
                faces.append(face)

        for record in records:
            if record.kind == 31:
                add(record.points)
                continue
            for one, other in itertools.pairwise(row.points for row in record.rows):
                for (a, b), (c, d) in zip(itertools.pairwise(one), itertools.pairwise(other), strict=False):
                    add((a, b, d, c))
        if len(faces) == 1 and not any(point[2] for point in points):
            return [Line([points[place][:2] for place in faces[0]], pen, True)]
        return [Mesh(points, faces, pen)] if faces else []

    def dimension(self, item, record):
        points = [point[:2] for point in self.points(record)]
        if len(points) < dimensions.SIZES[record.kind]:
            raise IndexError
        style = dimensions.Style.parse(record.text)
        size = record.scale * math.dist(*points[-2:])
        pen = self.pen(record, styled=False)
        found = dimensions.picture(record.kind, points, size)
        item.shapes.append(Dimension(found.kind, named(found.roles, found.points), pen=pen, style=style))
        item.drawn, item.worked_out = [], True
        if found.lines:
            item.drawn.append(Lines([list(line) for line in found.lines], pen))
        item.drawn += [Arc(centre, radius, start, end, pen) for centre, radius, start, end in found.arcs]
        item.drawn += [Arc(centre, size / 2, 0, math.tau, pen) for centre in found.circles]
        for tip, angle in found.heads:
            item.drawn += self.head(style.head, tip, angle, size, pen)
        self.measure(item, record, found, style, pen)

    def measure(self, item, record, found, style, pen):
        """The number, and anything that goes with it."""
        height = math.dist(found.bottom, found.top)
        angle = dimensions.way(found.bottom, found.top) - math.pi / 2
        degrees = "°" if record.kind == dimensions.ANGLE else ""
        text = style.before + style.write(found.value) + degrees + style.after
        both = style.below if not style.above else ""
        text += f" {both}" if both else ""
        wide, small = tables.length_of(text) * height * dimensions.SPREAD, height * dimensions.SMALL
        limits = [style.above, style.below] if style.above else []
        more = max((tables.length_of(limit) * small * dimensions.SPREAD for limit in limits), default=0)
        start = {"left": 0, "centre": -(wide + more) / 2, "right": -wide - more}[style.align]
        cos, sin = math.cos(angle), math.sin(angle)

        def put(words, along, up, tall, align):
            x, y = found.bottom
            up += height * dimensions.RAISED
            position = x + along * cos - up * sin, y + along * sin + up * cos
            length = tables.length_of(words) * tall * dimensions.SPREAD
            shape = self.words(record, position, tall, angle, align, length, pen)
            item.drawn.append(replace(shape, text=words))

        if limits:
            put(text, start, 0, height, "left")
            put(style.above, start + wide, small * 1.1, small, "left")
            put(style.below, start + wide, -small * 0.1, small, "left")
        else:
            put(text, 0, 0, height, style.align)


def _deep(point):
    """A point with a height, which is 0 if it's only a rounding error."""
    height = point[2] if len(point) == 3 and abs(point[2]) > CLOSE else 0
    return (*point[:2], height)


def _same(a, b):
    return math.dist(a, b) <= CLOSE


def _put(point, angle):
    """A point, when what it's on is turned."""
    (x, y), cos, sin = point, math.cos(angle), math.sin(angle)
    return x * cos - y * sin, x * sin + y * cos


def families_of(patterns, name, turn=0, scale=1):
    """The sets of lines in a pattern, which is one of the file's or comes with the program."""
    if lines := patterns.get(name):
        places = [(angle, *_put(start, angle), step, dashes) for angle, start, step, *dashes in lines]
    else:
        found = tables.HATCHES.get(name, ())
        places = [(math.radians(angle), *start, step, dashes) for angle, start, *step, dashes in found]
    return [_family(*place, turn, scale) for place in places]


def _family(angle, x, y, step, dashes, turn, scale):
    return Family(
        angle + turn,
        _put((x * scale, y * scale), turn),
        tuple(value * scale for value in step),
        tuple(value * scale for value in dashes),
    )


def _turn(centre, one, other, point):
    """How far round an ellipse a point is, from the end of one axis towards the end of the other."""
    ax, ay, bx, by = one[0] - centre[0], one[1] - centre[1], other[0] - centre[0], other[1] - centre[1]
    x, y = point[0] - centre[0], point[1] - centre[1]
    across = ax * by - ay * bx
    return math.atan2((ax * y - ay * x) / across, (x * by - y * bx) / across)


def oval(centre, one, other, start, end, pen):
    """Part of an ellipse, given the ends of two of its axes and how far round it goes from the first."""
    axes = [tuple(a - b for a, b in zip(point, centre, strict=True)) for point in (one, other)]
    radii = tuple(math.hypot(*axis) for axis in axes)
    if len(centre) == 3 and any(abs(axis[2]) > FLATTEST * max(radii) for axis in axes):
        steps = geometry.turn_steps(max(radii), end - start, max(radii) / FINENESS)
        turns = (start + (end - start) * step / steps for step in range(steps + 1))
        ways = ((math.cos(turn), math.sin(turn)) for turn in turns)
        points = [tuple(c + a * x + b * y for c, a, b in zip(centre, *axes, strict=True)) for x, y in ways]
        return Line(points, pen)
    angle = math.atan2(axes[0][1], axes[0][0])
    if axes[0][0] * axes[1][1] - axes[0][1] * axes[1][0] < 0:
        start, end = -end, -start  # as the second axis is to the right of the first
    if math.isclose(*radii, rel_tol=1e-7):
        return Arc(centre, radii[0], start + angle, end + angle, pen)
    return Ellipse(centre, radii, angle, start, end, pen)


def _leaning(centre, start, end, quarter, tolerance):
    """An arc that isn't level, as points. The last point is on it, a quarter of the way along."""
    one = [a - b for a, b in zip(start, centre, strict=True)]
    radius = math.hypot(*one)
    other = [a - b for a, b in zip(quarter, centre, strict=True)]
    along = sum(a * b for a, b in zip(one, other, strict=True)) / radius**2
    other = [b - a * along for a, b in zip(one, other, strict=True)]
    size = math.hypot(*other)
    other = [value * radius / size for value in other]
    to = [a - b for a, b in zip(end, centre, strict=True)]
    turn = math.atan2(*(sum(a * b for a, b in zip(axis, to, strict=True)) for axis in (other, one))) % math.tau
    turn = math.tau if turn < 1e-6 else turn
    steps = geometry.turn_steps(radius, turn, tolerance)
    ways = ((math.cos(turn * step / steps), math.sin(turn * step / steps)) for step in range(steps + 1))
    return [tuple(c + a * x + b * y for c, a, b in zip(centre, one, other, strict=True)) for x, y in ways]


def natural(points, pen):
    """A curve through every point that's as smooth as it can be, by how far apart they are.

    It's straight at its ends. If it's closed they don't quite meet smoothly, and the program's don't either.
    """
    points = [point for point, before in zip(points, [None, *points], strict=False) if point != before]
    if len(points) < 3:
        return Line(points, pen)
    if points[0] == points[-1]:
        # It goes on for two more points at each end, and then only the middle of it is kept.
        around = [*points[-ROUND - 1 : -1], *points, *points[1 : ROUND + 1]]
        slopes = _slopes(around)[ROUND:-ROUND]
    else:
        slopes = _slopes(points)
    lengths = [math.dist(a, b) for a, b in itertools.pairwise(points)]
    found = [points[0]]
    for (a, b), (start, end), length in zip(
        itertools.pairwise(points), itertools.pairwise(slopes), lengths, strict=True
    ):
        found.append(tuple(p + s * length / 3 for p, s in zip(a, start, strict=True)))
        found.append(tuple(p - s * length / 3 for p, s in zip(b, end, strict=True)))
        found.append(b)
    return Bezier(found, pen)


def _solve(rows, right):
    """The answers to equations that each have the one before, itself and the one after."""
    rows, right = [list(row) for row in rows], [list(value) for value in right]
    for place in range(1, len(rows)):
        part = rows[place][0] / rows[place - 1][1]
        rows[place][1] -= part * rows[place - 1][2]
        right[place] = [a - part * b for a, b in zip(right[place], right[place - 1], strict=True)]
    found = [[value / rows[-1][1] for value in right[-1]]]
    for (_, middle, after), values in zip(rows[-2::-1], right[-2::-1], strict=True):
        found.append([(value - after * last) / middle for value, last in zip(values, found[-1], strict=True)])
    return found[::-1]


def _slopes(points):
    """Which way the curve goes at each of its points, for every unit along it."""
    lengths = [math.dist(a, b) for a, b in itertools.pairwise(points)]
    steps = [
        [(q - p) / length for p, q in zip(a, b, strict=True)]
        for (a, b), length in zip(itertools.pairwise(points), lengths, strict=True)
    ]
    rows, right = [(0, 2, 1)], [[3 * value for value in steps[0]]]
    for (before, after), (one, other) in zip(itertools.pairwise(lengths), itertools.pairwise(steps), strict=True):
        rows.append((after, 2 * (before + after), before))
        right.append([3 * (after * a + before * b) for a, b in zip(one, other, strict=True)])
    rows.append((1, 2, 0))
    right.append([3 * value for value in steps[-1]])
    return _solve(rows, right)


def _facing(look):
    """Which way a window looks, from two angles, or None if it's from the front."""
    down, round_ = look.get(DOWN, 0), look.get(ACROSS, 0)
    if not down and not round_:
        return None
    cos, sin, across, up = math.cos(round_), math.sin(round_), math.cos(down), math.sin(down)
    return Place((0, 0, 0), (cos, sin * up, -sin * across), (0, across, up), (sin, -cos * up, cos * across))
