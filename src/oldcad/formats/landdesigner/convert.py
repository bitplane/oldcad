"""Turns a LandDesigner file into a general drawing, as its Top view shows it.

Plants and accessories are plain shapes of the right size, as their pictures come with the program.
"""

import itertools
import math

from oldcad.formats.landdesigner import document as raw
from oldcad.formats.landdesigner import tables
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Area, Bezier, Colour, Dimension, Line, Lines, Outline, Pen, Text, named
from oldcad.shared import arial, dimensions

PROGRAM = "Sierra LandDesigner 3D"
LAYER = 1
LOT = "lot"
NOTE = "BTWMeasurementObject"
ACROSS = 457  # dots of the screen that the longer side of the lot is, when all of it is shown
LEADING, EDGE = 14 / 11, 3  # the height of a line of a note in sizes of its font, and dots round it
BLOCK = 0.3  # how far the ridge of a hip roof is from its end, in widths
COMPASS = 0.46  # and the same for half of a compass
MOUND = 0.9  # how much of its size a mound is drawn
FURTHEST = 1e6  # feet
CLOSE = 0.01
FONT_SIZE = 72  # bytes, with the colours after it
WIDEST = 0.6  # letters of a font that isn't Arial, in sizes


def convert(document):
    return _Converter(document).run()


def dot_of(document):
    """How big a dot of the screen is, in feet, when all of the lot is shown."""
    return max(document.size) / ACROSS


def _sides(shapes):
    return Outline(shapes, tables.LINE, True)


class _Converter:
    def __init__(self, document):
        self.document = document
        self.dot = dot_of(document)
        self.lost = {}
        self.numbers = itertools.count(1)

    def run(self):
        document = self.document
        wide, high = document.size
        corners = [(0, 0), (wide, 0), (wide, high), (0, high)]
        rgb = tables.SOIL
        objects = [
            drawing.Object(next(self.numbers), LOT, LAYER, shapes=[Area([corners], tables.solid(rgb), tables.LINE)])
        ]
        # Notes are on top of everything, wherever they are in the file.
        objects += [self.item(item) for item in sorted(document.items, key=lambda item: item.kind == NOTE)]
        if any(height for _, height in document.profile):
            self.lose("building-lost: The ground isn't flat, and that isn't drawn")
        if document.shown & raw.LABELS and any(item.kind == "BTWPlant" for item in document.items):
            self.lose("name-lost: The names beside the plants aren't drawn")
        found = drawing.Drawing(
            PROGRAM,
            objects,
            "ft",
            layers={LAYER: drawing.Layer(LAYER, tables.colour(tables.BLACK))},
            problem=document.problem,
            source=document,
        )
        for text, count in self.lost.items():
            found.note(text, count=count)
        return found

    def lose(self, text):
        self.lost[text] = self.lost.get(text, 0) + 1

    def item(self, item):
        number = next(self.numbers)
        found = drawing.Object(number, tables.WORDS.get(item.kind, "item"), LAYER, source=item)
        found.name = item.title.rpartition("/")[2]
        geometry = item.geometry
        values = [*geometry.centre, *geometry.size, geometry.angle, *geometry.drawn, geometry.level]
        values += [value for _, points in geometry.parts for point in points for value in point]
        if all(abs(value) <= FURTHEST for value in values):  # which isn't so for something that's no number
            self.draw(item, found)
            found.attributes = attributes(item)
        else:
            self.lose("object-lost: An item whose numbers are damaged isn't drawn")
        found.children = [self.item(inner) for inner in item.members]
        return found

    def draw(self, item, found):
        drawn = {
            "BTWFence": self.line,
            "BTWWallExt": self.line,
            "BTWMarkerLine": self.line,
            "BTWPropertyLine": self.property_line,
            "BTWSimpleAreaGround": self.surface,
            "BTWDeck": self.surface,
            "BTWPlant": self.plant,
            "BTWRectangularObject": self.accessory,
            "BTWObject": self.mound,
            "BTWHouseBlock": self.house,
            "BTWSprinklerHead": self.sprinkler,
            "BTWSprinklerArea": self.sprinkler,
            "BTWCompass": self.compass,
            "BTWCamera": self.camera,
        }
        if item.kind == NOTE:
            self.label(item, found)
        elif item.kind in drawn:
            found.shapes = drawn[item.kind](item)
            found.visible = item.kind != "BTWCamera"
        elif not item.members and "Grouper" not in item.kind:
            self.lose("object-lost: An item that oldcad doesn't know is only its outline")
            found.shapes = [Line(self.box(item), tables.LINE, True)]

    # Places.

    def at(self, item, point):
        x, y = item.geometry.placed(point)
        return x, self.document.size[1] - y

    def box(self, item):
        x, y = item.geometry.drawn[0] / 2, item.geometry.drawn[2] / 2
        return [self.at(item, point) for point in ((-x, y), (x, y), (x, -y), (-x, -y))]

    def outline(self, item):
        """The points of an outline, or its parts if it has curves."""
        parts = [[self.at(item, point) for point in points] for _, points in item.geometry.parts]
        if all(len(points) == raw.LINE for points in parts):
            return [parts[0][0], *(points[-1] for points in parts)] if parts else []
        return [
            Line(points, tables.LINE) if len(points) == raw.LINE else Bezier(points, tables.LINE) for points in parts
        ]

    def ring(self, item):
        found = self.outline(item)
        if found and not isinstance(found[0], tuple):
            return _sides(found)
        return found[:-1] if len(found) > 3 and math.dist(found[0], found[-1]) < CLOSE else found

    # What the plan shows.

    def rgb(self, item, usual):
        found = tables.rgb_of(item)
        if not found:
            self.lose("colour-changed: An item has the usual colour, as its own isn't known")
        return found or usual

    def line(self, item):
        rgb = tables.STONE if item.kind == "BTWWallExt" else self.rgb(item, tables.ROOF)
        pen = Pen(width=max(0, item.geometry.size[2]), colour=tables.colour(rgb))
        found = self.outline(item)
        if not found:
            return []
        if isinstance(found[0], tuple):
            return [Line(found, pen)]
        return [Outline([type(part)(part.points, pen) for part in found], pen)]

    def property_line(self, item):
        pen = Pen(dots=(4, 3), colour=tables.colour(tables.BLACK))
        found = self.ring(item)
        return [Line(found, pen, True)] if isinstance(found, list) else [Outline(found.parts, pen, True)]

    def surface(self, item):
        rgb = self.rgb(item, tables.STONE)
        edge = self.ring(item)
        if isinstance(edge, list) and len(edge) < 3:
            return []
        return [Area([edge], tables.solid(rgb), Pen(colour=tables.colour(tuple(value * 2 // 3 for value in rgb))))]

    def circle(self, item, share=1, pen=tables.LINE):
        return Arc(self.at(item, (0, 0)), abs(item.geometry.size[0]) / 2 * share, 0, math.tau, pen)

    def plant(self, item):
        self.lose("symbol-changed: Plants and accessories are plain shapes, as their pictures come with the program")
        rgb = tables.PLANTS.get(item.title.rpartition("/")[2], tables.LEAVES)
        return [Area([self.circle(item)], tables.solid(rgb), tables.LINE)]

    def accessory(self, item):
        self.lose("symbol-changed: Plants and accessories are plain shapes, as their pictures come with the program")
        return [Area([self.box(item)], tables.solid(tables.ACCESSORY), tables.LINE)]

    def mound(self, item):
        pen = Pen(dots=(4, 3), colour=tables.colour(tables.BLACK))
        circle = self.circle(item, MOUND, pen)
        (x, y), away = circle.centre, circle.radius * math.sqrt(0.5)
        cross = [[(x - away, y - away), (x + away, y + away)], [(x - away, y + away), (x + away, y - away)]]
        return [circle, Lines(cross, pen)]

    def house(self, item):
        """A roof, with its ridges if it's over a box."""
        ring, pen = self.ring(item), Pen(colour=tables.colour(tables.RIDGE))
        if isinstance(ring, list) and len(ring) < 3:
            return []
        shapes = [Area([ring], tables.solid(tables.ROOF), pen)]
        if not isinstance(ring, list) or len(ring) != 4 or not item.title.endswith("/Hip"):
            self.lose("building-lost: The ridges of a roof that isn't a hip roof over a box aren't drawn")
            return shapes
        if math.dist(ring[0], ring[1]) < math.dist(ring[1], ring[2]):
            ring = ring[1:] + ring[:1]
        long, wide = math.dist(ring[0], ring[1]), math.dist(ring[1], ring[2])
        if not long:
            return shapes
        share = BLOCK * wide / long
        a, b, c, d = ring
        ends = [
            tuple(((p + q) * (1 - along) + (r + s) * along) / 2 for p, q, r, s in zip(a, d, b, c, strict=True))
            for along in (share, 1 - share)
        ]
        return [*shapes, Lines([ends, [a, ends[0]], [d, ends[0]], [b, ends[1]], [c, ends[1]]], pen)]

    def sprinkler(self, item):
        """The ground that gets water, with rays to it."""
        pen = Pen(colour=tables.colour(tables.WATER))
        x, y = self.at(item, (0, 0))
        steps = [number * math.tau / 24 for number in range(24)]
        if item.kind == "BTWSprinklerArea":
            edge = self.ring(item)
            if not isinstance(edge, list) or len(edge) < 3:
                return []
            rays = [[(x, y), point] for a, b in itertools.pairwise([*edge, edge[0]]) for point in _along(a, b, 6)]
            return [Line(edge, pen, True), Lines(rays, pen)]
        circle = self.circle(item, pen=pen)
        ends = item.geometry.parts[0][1] if item.geometry.parts else []
        if ends and "360" not in item.title:
            # It goes clockwise from the second point to the first.
            stop, start = (math.atan2(b - y, a - x) for a, b in (self.at(item, ends[-1]), self.at(item, ends[0])))
            turn = (stop - start) % math.tau or math.tau
            steps = [start + turn * number / 12 for number in range(13)]
            circle = Arc(circle.centre, circle.radius, start, start + turn, pen)
        size = circle.radius
        return [circle, Lines([[(x, y), (x + size * math.cos(a), y + size * math.sin(a))] for a in steps], pen)]

    def compass(self, item):
        """A star with one long point that goes north."""
        (x, y), size = self.at(item, (0, 0)), item.geometry.size[0] * COMPASS
        ways = [(0, 1.6), (0.25, 0.25), (1, 0), (0.25, -0.25), (0, -0.4), (-0.25, -0.25), (-1, 0), (-0.25, 0.25)]
        star = [(x + across * size, y + up * size) for across, up in ways]
        tall = size / 3
        letter = Text((x, y + size * 1.75), "N", "Arial", tall, tall, align="centre", pen=tables.LINE)
        return [Area([star], tables.solid(tables.ACCESSORY), tables.LINE), letter]

    def camera(self, item):
        """Where the 3D view is from, which isn't part of the garden."""
        return [Line(self.box(item), tables.LINE, True)]

    # Writing on the plan.

    def label(self, item, found):
        """A note, with a line to what it's about. Without any words it's a tape measure."""
        points = [self.at(item, point) for _, points in item.geometry.parts for point in points]
        font = item.setting(raw.FONT)
        if len(points) < 2 or len(font) < FONT_SIZE:
            self.lose("text-lost: A note whose numbers are damaged isn't drawn")
            return
        start, end = points[0], points[-1]
        size = abs(int.from_bytes(font[:4], "little", signed=True)) or 11
        size = min(size, ACROSS) * self.dot
        text = item.setting(raw.TEXT).rstrip(b"\0").decode("cp1252", "replace").replace("\r\n", "\n")
        pen = Pen(colour=_colour(font[60:63]))
        found.name = ""
        if not text.strip():
            words = tape_text(round(math.dist(start, end) * 12))
            found.word = "tape measure"
            shape = Dimension("aligned", named(("first", "second"), [start, end]), text=words, pen=tables.LINE)
            found.shapes = [shape]
            found.drawn, found.worked_out = dimensions.in_parts(shape, size * arial.CAPITAL), True
            return
        face = font[28:60].split(b"\0")[0].decode("cp1252", "replace")
        bold = int.from_bytes(font[16:20], "little", signed=True) >= 600
        lines = text.split("\n")
        long = max(arial.width(line, bold) if face == "Arial" else len(line) * WIDEST for line in lines) * size
        edge, step = EDGE * self.dot, size * LEADING
        left, low = end
        right, high = left + long + 2 * edge, low + step * len(lines) + edge
        box = [(left, low), (right, low), (right, high), (left, high)]
        flags = font[60:]
        border = tables.LINE if len(flags) >= 12 and any(flags[8:12]) else None
        words = Text(
            (left + edge, high - edge / 2 - size),
            text,
            face,
            size * arial.CAPITAL,
            size * arial.LETTER,
            slant=arial.SLANT if font[20] else 0,
            line_spacing=LEADING / arial.CAPITAL,
            underlined=bool(font[21]),
            bold=bold,
            pen=pen,
            length=long,
        )
        if any(item.setting(raw.ARROW)):
            # It goes to the nearest corner of the box.
            near = min(box, key=lambda corner: math.dist(corner, start))
            found.shapes.append(Line([start, near], tables.LINE, ends=("arrow", ""), end_sizes=(6 * self.dot, 0)))
        found.shapes += [Area([box], tables.solid(_colour(flags[4:7]).rgb), border), words]


def tape_text(inches):
    """What the program writes on a tape measure, which only has feet from three of them on."""
    feet, more = divmod(inches, 12)
    if feet < 3:
        return f'{inches}"'
    return f"{feet}' {more}\"" if more else f"{feet}'"


def _colour(data):
    return Colour(rgb=tuple(data[:3]) if len(data) >= 3 else tables.BLACK)


def _along(a, b, count):
    return [tuple(p + (q - p) * number / count for p, q in zip(a, b, strict=True)) for number in range(count)]


def attributes(item):
    """What's known about an item that the plan doesn't show."""
    found = {}
    if item.kind in (NOTE, "BTWCompass", "BTWCamera"):
        return found
    if item.geometry.size[1] > CLOSE:
        found["height"] = drawing.Attribute(item.geometry.size[1], "length", "ft")
    if item.geometry.level:
        found["height above ground"] = drawing.Attribute(item.geometry.level, "length", "ft")
    if item.materials:
        found["material"] = drawing.Attribute(", ".join(name.rpartition("/")[2] for _, name in item.materials))
    return found
