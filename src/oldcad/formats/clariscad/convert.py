"""Turns the records of a Claris CAD file into a general drawing.

Places in a file are on the paper, in points from its top left corner with y going down.
Here they're the real ones, by the ruler that's in use, from the bottom left corner. An
object can have another ruler than the drawing, and then it has its own scale.
"""

import itertools
import math
import struct

from oldcad.errors import FormatError
from oldcad.formats.clariscad import document as raw
from oldcad.formats.clariscad import tables
from oldcad.model.buildings import Wall
from oldcad.model.drawing import UNITS, Attribute, Drawing, Group, Layer, Object, Sheet
from oldcad.model.shapes import Arc, Area, Bezier, Dimension, Ellipse, Fill, Line, Lines, Marker, Pen, Text, named
from oldcad.shared import curves, parts

KINDS = {
    raw.TEXT: "text",
    raw.LINE: "line",
    raw.RECTANGLE: "rectangle",
    raw.ROUNDED: "rounded rectangle",
    raw.OVAL: "oval",
    raw.ARC: "arc",
    raw.FREEHAND: "freehand",
    raw.POLYGON: "polygon",
    raw.WALL: "wall",
    raw.POINT: "point",
}
CURVES = "arc", "polygon", "freehand"  # that the arc of an angle can be
DEEPEST = 50
CROSS = 2  # points that the cross for a point goes to each side
CORNER = 4096  # parts of a point, for the size of a rounded corner


def convert(document, tolerant=False):
    return Maker(document, tolerant).drawing


class Ruler:
    """How the numbers on the paper become real ones."""

    def __init__(self, row):
        _, step, _, count, flags = struct.unpack(">IddHH", row)
        points = step * count  # to one of its units
        unit = flags & 15
        if not (1e-12 < points < 1e12) or unit >= len(tables.UNITS):
            raise FormatError("A ruler has a size or a unit that can't be right")
        self.unit = tables.UNITS[unit]
        self.scale = float(f"{UNITS[self.unit] / (points * tables.POINT):.9g}")


class Maker:
    def __init__(self, document, tolerant):
        self.tolerant = tolerant
        self.document = document
        resources = document.file.resources
        self.colours = tables.colours(resources)
        self.dots = tables.dots(resources)
        self.pens = [struct.unpack_from(">I", row, 4)[0] / 65536 for row in document.rows(raw.PENS, 12)]
        self.dashes = [tables.dash(row) for row in document.rows(raw.DASHES, 28)]
        self.styles = [struct.unpack(">HhhHBBHHHH", row) for row in document.rows(raw.STYLES, 18)]
        about = resources.get((b"Dinf", 256), b"")
        known = len(about) >= 62
        rulers = document.rows(raw.RULERS, 24)
        number = struct.unpack_from(">H", about, 16)[0] if known else 1
        if not rulers:
            raise FormatError("The drawing has no rulers, so nobody knows what its numbers are in")
        self.rulers = [None, *(self.ruler(row) for row in rulers)]
        if len(self.colours) < 2:
            raise FormatError("The drawing has too few colours")
        self.ruler_used = (number < len(self.rulers) and self.rulers[number]) or self.rulers[1]
        if self.ruler_used is None:
            raise FormatError("The ruler of the drawing can't be right")
        self.width, self.height = self.paper(about if known else b"")
        self.drawing = Drawing(
            "Claris CAD",
            [],
            self.ruler_used.unit,
            sheets=[Sheet("", (self.width / 72, self.height / 72), "in")],
            palette=self.colours,
            problem=document.problem,
            source=document,
        )
        if not known and document.file.header:
            self.drawing.note(
                "scale-info: Some of the settings are missing, so the size of the sheet and its ruler are guesses"
            )
        self.next = 1
        self.members = {}  # the numbers of the objects, by layer and place, for the library
        for number, layer in enumerate(document.layers, 1):
            self.layer(number, layer)
        self.library()

    def ruler(self, row):
        try:
            return Ruler(row)
        except FormatError:
            if not self.tolerant:
                raise
            self.document.problem = self.document.problem or "A ruler can't be right"
            return None

    def paper(self, about):
        """The width and height of the sheet in points, or of one page if nobody knows how many there are."""
        if about:
            width, height = (round(value / 65536, 3) for value in struct.unpack_from(">2I", about, 54))
        else:
            up, across, _, _, bottom, right = struct.unpack_from(">6h", self.document.header, 12)
            width, height = (length * 72 / (dots or 72) for length, dots in ((right, across), (bottom, up)))
        return (width, height) if 0 < width < 65536 and 0 < height < 65536 else (576, 763.2)

    def layer(self, number, layer):
        self.drawing.layers[number] = Layer(
            number,
            tables.Colour(1, self.colours[1]),
            layer.name,
            visible=not layer.hidden,
            was_visible=not layer.hidden,
            scale=self.ruler_used.scale,
        )
        groups = [self.drawing.objects]
        starts = []
        for place, record in enumerate(layer.records, 1):
            if record.flags & raw.DELETED:
                continue
            if record.kind == raw.END:
                if starts:
                    self.group(starts.pop(), record, groups.pop())
                continue
            if len(starts) >= DEEPEST:
                raise FormatError("There are too many groups inside each other")
            item = Object(self.next, KINDS.get(record.kind, f"kind {record.kind}"), source=record)
            item.layer = None if starts else number
            self.next += 1
            self.members[number, place] = item.id
            groups[-1].append(item)
            if record.kind == raw.START:
                starts.append(item)
                groups.append(item.children)
                continue
            self.fill_in(item, record)
        if starts:
            if not self.tolerant:
                raise FormatError("A group has no end")
            self.drawing.problem = self.drawing.problem or "A group has no end"
            while starts:
                self.group(starts.pop(), None, groups.pop())

    def fill_in(self, item, record):
        try:
            ruler = self.rulers[record.ruler] if record.ruler < len(self.rulers) else None
            ruler = ruler or self.ruler_used
            if ruler.scale != self.ruler_used.scale:
                item.scale = ruler.scale
            shapes = Shapes(self, record, ruler)
            item.shapes, item.drawn = shapes.make()
            item.trade = shapes.trade
        except (FormatError, IndexError, struct.error, ZeroDivisionError) as error:
            if not self.tolerant:
                raise FormatError(f"Can't make sense of an object: {error}") from error
            self.drawing.problem = self.drawing.problem or f"Can't make sense of an object: {error}"
        if record.flags & raw.HAS_ID and record.number:
            item.attributes["ID"] = Attribute(record.number)
        if record.kind not in KINDS:
            self.drawing.note(f"object-lost: Nobody knows what a {item.word} is, so it isn't shown")

    def group(self, item, end, children):
        """A group, whose last number says if the program made it from something else."""
        start = item.source
        records = [start]
        for child in children:
            records += child.source if isinstance(child.source, list) else [child.source]
        item.source = [*records, end] if end else records
        item.word = tables.GROUPS.get(start.number, "group" if not start.number else "dimension")
        if item.word not in tables.DIMENSIONS and item.word != "dimension":
            return
        # A dimension is one thing, and its lines and text are only how it was drawn.
        shapes = [shape for child in children for shape in child.picture]
        scales = {child.scale for child in children}
        item.scale = scales.pop() if len(scales) == 1 else None
        lines = [shape for child in children for shape in child.shapes if isinstance(shape, Line)]
        texts = [shape.text for shape in shapes if isinstance(shape, Text)]
        points, roles = self.measured(item.word, children, lines)
        points = points or [point for line in lines[:1] for point in line.points]
        pen = lines[0].pen if lines else Pen()
        item.shapes = [Dimension(item.word, named(roles, points), text=" ".join(texts), pen=pen)]
        item.drawn = shapes
        item.children = []

    def measured(self, word, children, lines):
        """The points of a dimension and what they are. An angle or a circle has lines first that it's of, and which are
        only seen if they're drawn."""
        if word in ("linear dimension", "dimension"):
            return _measured(lines)
        found = []
        for child in children:
            if (record := child.source) and not isinstance(record, list) and record.kind == raw.LINE:
                ruler = self.rulers[record.ruler] if record.ruler < len(self.rulers) else None
                found.append(Shapes(self, record, ruler or self.ruler_used).ends())
        if word == "radius" and found:
            return found[0], ("centre", "edge")
        if word == "diameter" and found:
            centre, edge = found[0]
            return [tuple(2 * a - b for a, b in zip(centre, edge, strict=True)), edge], ("far", "edge")
        paths = [
            curves.flatten(shape, self.ruler_used.scale * tables.POINT / UNITS[self.ruler_used.unit])
            for child in children
            if child.word in CURVES
            for shape in child.shapes
            if not isinstance(shape, Area)
        ]
        path = max(paths, key=lambda points: math.dist(points[0], points[-1]), default=())
        if word == "angular dimension" and len(found) > 1 and len(path) > 2:
            roles = "first", "first end", "second", "second end", "line"
            return [*found[0], *found[1], path[len(path) // 2][:2]], roles
        return [], ()

    def library(self):
        """The things that the drawing has names for, to use them again."""
        names = raw.pascal_strings(self.document.parts[raw.LIBRARY_NAMES])
        for number, layer in enumerate(self.document.layers, 1):
            for which, place in library_items(self.document, layer):
                if 0 < which <= len(names) and (number, place) in self.members:
                    self.drawing.groups.append(Group(names[which - 1], [self.members[number, place]]))


def _measured(lines):
    """The points of a dimension between two places, and what they are, or none if it isn't one.

    Its first two lines go out from what's measured, and the ones with arrows go straight across them.
    """
    sides = [line.points for line in lines if not any(line.ends)][:2]
    arrows = [line.points for line in lines if any(line.ends)]
    if len(sides) < 2 or not arrows:
        return [side[0] for side in sides], ()
    across = max(arrows, key=lambda points: math.dist(points[0], points[-1]))
    (ax, ay), (bx, by) = across[0], across[-1]
    for start, *_, end in sides:
        x, y = end[0] - start[0], end[1] - start[1]
        if abs(x * (bx - ax) + y * (by - ay)) > 0.01 * math.hypot(x, y) * math.hypot(bx - ax, by - ay):
            return [side[0] for side in sides], ()
    return [sides[0][0], sides[1][0], across[0], across[-1]], ("first", "second", "line", "line end")


def library_items(document, layer):
    """Which names in the library are for something on a layer, and which record each is."""
    try:
        chunk = raw.Heap(document.parts[raw.LIBRARY_HEAP]).chunk(struct.unpack_from(">I", layer.data, 124)[0])
    except (FormatError, struct.error):
        return []
    return list(struct.iter_unpack(">2I", chunk[: len(chunk) // 8 * 8]))


class Shapes:
    """The shapes of one record."""

    def __init__(self, maker, record, ruler):
        self.maker, self.record = maker, record
        self.height = maker.height
        self.trade = None
        self.size = ruler.scale * tables.POINT / UNITS[maker.ruler_used.unit]  # of a point
        width = maker.pens[record.pen - 1] if 0 < record.pen <= len(maker.pens) else 0
        inks = maker.dots, maker.colours
        pen, inside = record.patterns
        dash = ()
        number = record.word >> 24
        if record.kind in (raw.LINE, raw.RECTANGLE, raw.ROUNDED, raw.OVAL, raw.POLYGON, raw.FREEHAND, raw.ARC) and (
            0 < number <= len(maker.dashes)
        ):
            dash = maker.dashes[number - 1]
        self.pen = tables.pen(pen, width, dash, *inks)
        self.fill = tables.fill(inside, *inks)
        top, left, bottom, right = record.box
        half = width / 2
        self.box = top + half, left + half, bottom - half, right - half
        self.words = [
            value / 65536 for (value,) in struct.iter_unpack(">i", record.shape[: len(record.shape) // 4 * 4])
        ]

    def at(self, x, y):
        """Where a point on the paper really is."""
        return x * self.size, (self.height - y) * self.size

    def inside(self, y, x):
        """The same for a point in a chunk, which are from the object's own corner."""
        return self.at(self.box[1] + x, self.box[0] + y)

    def points(self, first, last=None):
        words = self.words[first:last]
        return [self.inside(y, x) for y, x in zip(words[::2], words[1::2], strict=False)]

    def make(self):
        """What it is, and what the program draws if that isn't the same."""
        kind = self.record.kind
        if not self.pen and not self.fill and kind != raw.TEXT:
            return [], None
        if kind == raw.LINE:
            return self.line()
        if kind == raw.TEXT:
            return self.text(), None
        if kind == raw.ARC:
            return self.arc(), None
        if kind in (raw.POLYGON, raw.FREEHAND):
            return self.polygon()
        if kind == raw.WALL:
            return self.wall(), None
        top, left, bottom, right = self.box
        if kind == raw.POINT:
            x, y = (left + right) / 2, (top + bottom) / 2
            slopes = [[self.at(x - CROSS, y - up), self.at(x + CROSS, y + up)] for up in (CROSS, -CROSS)]
            pen = Pen(colour=self.pen.colour) if self.pen else Pen()
            return [Marker("point", [self.at(x, y)])], [Lines(slopes, pen)]
        if kind not in (raw.RECTANGLE, raw.ROUNDED, raw.OVAL):
            return [], None
        angle, middle, across, up = self.turned_box()
        radii = across * self.size / 2, up * self.size / 2
        centre = self.at(*middle)
        if kind == raw.OVAL:
            if math.isclose(*radii, rel_tol=1e-4):
                edge = Arc(centre, radii[0], 0, math.tau, self.pen)
            else:
                edge = Ellipse(centre, radii, -angle, 0, math.tau, self.pen)
            return parts.closed(edge, self.fill, self.pen), None
        x, y = middle
        corners = [(x - across / 2, y - up / 2), (x + across / 2, y - up / 2)]
        corners += [(x + across / 2, y + up / 2), (x - across / 2, y + up / 2)]
        if kind == raw.ROUNDED:
            radius = min(across, up) / 2
            if not self.record.data[17] & raw.CLOSED:
                radius = min(radius, self.corner() / 2)
            return parts.closed(self.rounded(corners, middle, angle, radius), self.fill, self.pen), None
        return parts.closed([self.at(*turn(point, middle, angle)) for point in corners], self.fill, self.pen), None

    def corner(self):
        """The size of the circle that the corners are quarters of, in points."""
        word = self.record.word
        if self.record.flags & raw.HAS_CHUNK:
            word = struct.unpack_from(">I", self.record.shape)[0]
        return (word & 0xFFFFFF) / CORNER

    def rounded(self, corners, middle, angle, radius):
        """A box with round corners. The curves are arcs, so that it can be turned."""
        (left, top), (right, bottom) = corners[0], corners[2]
        if not radius:
            return [self.at(*turn(point, middle, angle)) for point in corners]
        box = [value * self.size for value in (left, self.height - bottom, right, self.height - top)]
        flat = parts.rounded(box, radius * self.size, radius * self.size, self.pen or Pen())
        if not angle:
            return flat
        centre = self.at(*middle)
        for part in flat.parts:
            if isinstance(part, Line):
                part.points = [turn(point, centre, -angle) for point in part.points]
            else:
                part.centre, part.angle = turn(part.centre, centre, -angle), -angle
        return flat

    def turned_box(self):
        """The angle that it's turned by, its middle on the paper, and its width and height."""
        top, left, bottom, right = self.box
        middle = (left + right) / 2, (top + bottom) / 2
        found = self.record.turn
        if found is None:
            return 0, middle, right - left, bottom - top
        angle, (up, near, down, far) = found
        return angle, (left + (near + far) / 2, top + (up + down) / 2), far - near, down - up

    def ends(self):
        """The two points of a line."""
        top, left, bottom, right = self.box
        if self.record.flags & raw.HAS_CHUNK:
            # The box would have the arrowheads in it.
            if len(self.words) < 6:
                raise FormatError("a line has no ends")
            top, left, bottom, right = (
                value + start for value, start in zip(self.words[2:6], (top, left) * 2, strict=True)
            )
        across = (right, left) if self.record.data[17] & raw.LEFTWARDS else (left, right)
        up = (bottom, top) if self.record.data[17] & raw.UPWARDS else (top, bottom)
        return [self.at(across[0], up[0]), self.at(across[1], up[1])]

    def line(self):
        if not self.pen:
            return [], None
        points = self.ends()
        if not self.record.flags & raw.HAS_CHUNK:
            return [Line(points, self.pen)], None
        which = struct.unpack_from(">H", self.record.chunk, 2)[0]
        ends = tuple("arrow" if which & bit else "" for bit in (1, 2))
        shapes, place = [Line(points, self.pen, ends=ends)], 6
        drawn = [Line(points, self.pen)]
        plain = Pen(width=self.pen.width, on_paper=True, colour=self.pen.colour, name=self.pen.name)
        for end, tip in zip(ends, points, strict=True):
            corners = self.points(place, place + 6) if end else []
            place += 6 * bool(end)
            if len(corners) == 3:
                drawn.append(Area([[tip, *corners]], Fill(self.pen.colour), plain))
        return shapes, drawn

    def arc(self):
        """Part of an oval, which goes clockwise. Its ends say where, as the angles of a flat one aren't the usual."""
        if len(self.words) < 11:
            raise FormatError("an arc is too short")
        angle, middle, _, _ = self.turned_box()
        sweep = math.radians(self.words[2])
        top, left, bottom, right = self.words[7:11]
        x, y = self.box[1] + (left + right) / 2, self.box[0] + (top + bottom) / 2
        across, up = (right - left) / 2, (bottom - top) / 2
        if across <= 0 or up <= 0:
            raise FormatError("an arc has no size")
        places = []
        for place in (3, 5):
            point = self.box[1] + self.words[place + 1], self.box[0] + self.words[place]
            point = turn(point, middle, -angle)
            places.append(math.atan2((y - point[1]) / up, (point[0] - x) / across))
        start, end = places
        # The sweep only has to say how many times it goes round, and which way.
        end = start - sweep + (end - start + sweep + math.pi) % math.tau - math.pi
        centre, radii = self.at(*turn((x, y), middle, angle)), (across * self.size, up * self.size)
        if math.isclose(*radii, rel_tol=1e-4) and not angle:
            edge = Arc(centre, radii[0], start, end, self.pen)
        else:
            edge = Ellipse(centre, radii, -angle, start, end, self.pen)
        found = [edge] if self.pen else []
        if self.fill:
            if isinstance(edge, Arc):
                edge = Ellipse(centre, radii, 0, start, end, self.pen)
            found.insert(0, Area([parts.wedge(edge)], self.fill, None))
        return found

    def polygon(self):
        """Straight sides, or a curve with its own points first and then the short lines that the program made of it."""
        points = self.points(1)
        closed = bool(self.record.data[17] & raw.CLOSED)
        count = struct.unpack_from(">I", self.record.shape)[0] if self.record.shape else 0
        if 1 < count < len(points):
            held, curve = points[:count], points[count:]
            found = self.sides(curve, closed)
            smooth = spline(held)
            if closed or self.fill or not self.pen or not _follows(smooth, curve, self.size / 100):
                return found, None
            return [Bezier(smooth, self.pen)], found
        return self.sides(points, closed), None

    def sides(self, points, closed):
        if len(points) < 2:
            return []
        if closed:
            return parts.closed(points, self.fill, self.pen)
        return [Area([points], self.fill, self.pen, open=True)] if self.fill else [Line(points, self.pen)]

    def wall(self):
        """Both sides of a wall. The ends are only drawn if it has caps."""
        corners = self.points(20, 28)
        if len(corners) < 4:
            raise FormatError("a wall is too short")
        self.trade = Wall(*self.points(8, 12), self.words[3] * self.size, 0)
        found = [Area([corners], self.fill, None)] if self.fill else []
        if self.pen:
            found.append(Lines([corners[:2], corners[2:4]], self.pen))
        return found

    def text(self):
        """Some text, whose box is a little wider than its longest line."""
        chunk = self.record.shape
        align, length, count, runs = struct.unpack_from(">i3H", chunk, 4)
        starts = struct.unpack_from(f">{count + 1}H", chunk, 14)
        place = 14 + 2 * len(starts)
        styles = [struct.unpack_from(">HH", chunk, place + 4 * run) for run in range(runs)]
        place += 4 * (runs + 1)
        rows = [struct.unpack_from(">2h", chunk, place + 4 * line) for line in range(count)]
        text = self.record.text[:length].decode("mac_roman")
        lines = [text[a:b].rstrip("\r") for a, b in itertools.pairwise(starts)]
        if not any(line.strip() for line in lines):
            return []
        if len({style for _, style in styles}) > 1:
            self.maker.drawing.note("text-changed: A text with several styles is all in the first of them")
        number = styles[0][1] if styles else 0
        if number >= len(self.maker.styles):
            raise FormatError("the style of a text isn't there")
        _, _, ascent, font, face, _, size, red, green, blue = self.maker.styles[number]
        angle, middle, across, down = self.turned_box()
        x, y = middle[0] - across / 2, middle[1] - down / 2
        name = tables.FONTS.get(font, f"font {font}")
        name = " ".join([name, str(size), *(word for bit, word in tables.FACES.items() if face & bit)])
        height = size * tables.CAPITALS * tables.POINT
        align = tables.ALIGNS.get(align, "left")
        x += {"left": 0, "centre": across / 2, "right": across}[align]
        longest = max(map(len, lines))
        # Only the box of a caption is as wide as its text.
        length = across - 1 if self.record.ruler or align != "left" else 0
        rough = longest * size * tables.LETTER
        if not length:
            length = min(rough, across)
        step = rows[0][0] if rows else size
        first = turn((x, y + (rows[0][1] if rows else ascent)), middle, angle)
        return [
            Text(
                self.at(*first),
                "\n".join(lines),
                name,
                height,
                length / longest * tables.POINT,
                angle=-angle,
                slant=tables.SLANT if face & 2 else 0,
                align=align,
                underlined=bool(face & 4),
                bold=bool(face & 1),
                line_spacing=step / (size * tables.CAPITALS),
                pen=Pen(colour=self.colour((red, green, blue))),
                on_paper=True,
                length=length * tables.POINT,
            )
        ]

    def colour(self, levels):
        rgb = tuple(level >> 8 for level in levels)
        known = self.maker.colours
        return tables.Colour(known.index(rgb) if rgb in known else None, rgb)


def spline(points):
    """The program's curve through some points, as the points of cubic Bézier curves.

    How long each part takes is the distance between its ends, and its bend changes evenly. The
    bend goes on changing the same way past the second point and the last but one.
    """
    last = len(points) - 1
    times = _times(points)
    if last < 2 or not all(times):
        return list(points)
    curves = []
    for values in zip(*points, strict=True):
        slopes = [(b - a) / time for a, b, time in zip(values, values[1:], times, strict=False)]
        bends = _bends(slopes, times)
        found = [values[0]]
        for place, time in enumerate(times):
            a, b, start, end = *values[place : place + 2], *bends[place : place + 2]
            leaving = slopes[place] - time * (2 * start + end) / 6
            arriving = slopes[place] + time * (start + 2 * end) / 6
            found += [a + leaving * time / 3, b - arriving * time / 3, b]
        curves.append(found)
    return list(zip(*curves, strict=True))


def _times(points):
    return [math.dist(a, b) for a, b in itertools.pairwise(points)]


def _bends(slopes, times):
    """How much the curve bends at each point, from how steep it is between them and how long that takes."""
    if len(times) == 2:
        return [2 * (slopes[1] - slopes[0]) / sum(times)] * 3
    # Each depends on the ones beside it, and the first and last on the two nearest.
    count = len(times) - 1
    rows = [[a, 2 * (a + b), b, 6 * (q - p)] for (a, b), (p, q) in zip(_pairs(times), _pairs(slopes), strict=True)]
    first, end = times[0] / times[1], times[-1] / times[-2]
    rows[0][1:3] = rows[0][1] + times[0] * (1 + first), rows[0][2] - times[0] * first
    rows[-1][:2] = rows[-1][0] - times[-1] * end, rows[-1][1] + times[-1] * (1 + end)
    for place in range(1, count):
        share = rows[place][0] / rows[place - 1][1]
        rows[place][1] -= share * rows[place - 1][2]
        rows[place][3] -= share * rows[place - 1][3]
    bends = [0.0] * count
    for place in range(count - 1, -1, -1):
        after = rows[place][2] * bends[place + 1] if place < count - 1 else 0
        bends[place] = (rows[place][3] - after) / rows[place][1]
    start = bends[0] + first * (bends[0] - bends[1])
    return [start, *bends, bends[-1] + end * (bends[-1] - bends[-2])]


def _pairs(values):
    return list(itertools.pairwise(values))


def spline_lines(points):
    """The points that the program draws that curve through, which are 8 for each point that it was given."""
    smooth, times = spline(points), _times(points)
    if len(smooth) == len(points):
        return list(points)
    ends = list(itertools.accumulate(times))
    found, part = [], 0
    for number in range(8 * len(points)):
        time = ends[-1] * number / (8 * len(points) - 1)
        while part < len(times) - 1 and time > ends[part]:
            part += 1
        t = 1 - (ends[part] - time) / times[part]
        shares = (1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t**3
        corners = smooth[3 * part : 3 * part + 4]
        found.append(
            tuple(sum(a * b for a, b in zip(shares, axis, strict=True)) for axis in zip(*corners, strict=True))
        )
    return found


def _follows(smooth, curve, most):
    ours = spline_lines(smooth[::3])
    return len(smooth) > 3 and len(ours) == len(curve) and all(map(lambda a, b: math.dist(a, b) < most, ours, curve))


def turn(point, middle, angle):
    """A point after going round another, clockwise where y goes down."""
    if not angle:
        return point
    x, y = point[0] - middle[0], point[1] - middle[1]
    cos, sin = math.cos(angle), math.sin(angle)
    return middle[0] + x * cos - y * sin, middle[1] + x * sin + y * cos
