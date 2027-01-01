"""Turns a 3D Landscape file into a general drawing, as its Top View shows it.

The file only has what each item is, where it goes and how big it is. What the plan shows for that was measured on the
program's screen. Plants are plain circles, as they are there without their foliage.
"""

import itertools
import math
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.landscape import tables
from oldcad.formats.landscape.document import GROUND, SITE, VIEW
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Area, Ellipse, Line, Lines, Outline, Pen, Text

PROGRAM = "3D Landscape"
LAYER = 1
PLOT, GRID = "plot", "grid"
# What the View menu shows, as bits of a number.
UTILITIES, TOOLS, LABELS, SPRAY = 0x08, 0x10, 0x40, 0x80
ALL_SHOWN = 0xFFBF
USUAL_PLOT = 100, 80
OVER_GRID = 21  # the program draws the first items below it, by their own order
MOST_LINES = 2000  # in a grid
MOST_PLANTS = 2000  # in a hedge
FURTHEST = 1e6  # feet
CLOSE = 0.01  # feet, that the middle of a side can be off it
CAPITAL, LETTER, BASELINE = 0.7, 0.62, 0.8  # of a note, in heights of its line
FONT = "Arial"
DOT = 1 / tables.ZOOM
SIZES = {"HEIGHT": "height", "HEIGHTOFFGROUND": "height above ground", "TOP": "top", "BOTTOM": "bottom"}


def convert(document):
    return _Converter(document).run()


def plot_of(document):
    """The left, bottom, right and top of the plot."""
    found = document.settings[SITE].numbers("BOUNDS", 4)
    return found if found and max(map(abs, found)) <= FURTHEST else [0, 0, *USUAL_PLOT]


def corners(points, closed):
    """The corners of a shape, without the middle of each side, which the program keeps between them."""
    middles, ends = points[1::2], points[::2]
    if len(points) < 3 or len(points) % 2 == closed:
        return points
    after = [*ends[1:], ends[0]] if closed else ends[1:]
    for (x, y), (left, low), (right, high) in zip(middles, ends, after, strict=False):
        if math.dist((x, y), ((left + right) / 2, (low + high) / 2)) > CLOSE:
            return points
    return ends


class _Converter:
    def __init__(self, document):
        self.document = document
        self.shown = int(document.settings[VIEW].number_of("PAINTMASK", ALL_SHOWN)) & 0xFFFF
        self.lost = {}
        self.numbers = itertools.count(1)

    def run(self):
        objects = [self.plot()]
        grid = self.grid()
        # The program saves them in this order, but it can also open files that aren't.
        for item in sorted(self.document.items, key=lambda item: item.number_of("LAYER")):
            if grid and item.number_of("LAYER") >= OVER_GRID:
                objects.append(grid)
                grid = None
            objects.append(self.item(item))
        objects += [grid] if grid else []
        if self.document.settings[GROUND].number_of("FLAT", 1) != 1:
            self.lose("building-lost: The ground isn't flat, and that isn't drawn")
        if self.document.items and self.shown & LABELS:
            self.lose("name-lost: The names beside the items aren't drawn")
        found = drawing.Drawing(
            PROGRAM,
            objects,
            "ft",
            layers={LAYER: drawing.Layer(LAYER, tables.colour(tables.BLACK))},
            problem=self.document.problem,
            source=self.document,
        )
        for text, count in self.lost.items():
            found.note(text, count=count)
        return found

    def lose(self, text):
        self.lost[text] = self.lost.get(text, 0) + 1

    def plot(self):
        left, low, right, high = plot_of(self.document)
        shape = Line([(left, low), (right, low), (right, high), (left, high)], tables.LINE, True)
        return drawing.Object(next(self.numbers), PLOT, LAYER, shapes=[shape])

    def grid(self):
        view = self.document.settings[VIEW]
        step = view.number_of("GRIDSPACING")
        if view.number_of("GRIDON") != 1:
            return None
        left, low, right, high = plot_of(self.document)
        if not step > 0 or (right - left + high - low) / step > MOST_LINES:
            self.lose("object-lost: The grid isn't drawn, as it's too fine")
            return None
        across = [left + step * count for count in range(1, math.ceil((right - left) / step - CLOSE))]
        up = [low + step * count for count in range(1, math.ceil((high - low) / step - CLOSE))]
        lines = [[(x, low), (x, high)] for x in across] + [[(left, y), (right, y)] for y in up]
        if not lines:
            return None
        return drawing.Object(next(self.numbers), GRID, LAYER, shapes=[Lines(lines, replace(tables.LINE, dots=(3, 3)))])

    def item(self, item):
        number = next(self.numbers)
        try:
            shapes = self.shapes(item)
        except FormatError:
            self.lose("object-lost: An item whose numbers are damaged isn't drawn")
            shapes = []
        mask = int(item.number_of("MASK")) & 0xFFFF
        found = drawing.Object(number, item.kind, LAYER, shapes=shapes, source=item)
        # The bits for the rest have never been seen to hide anything.
        found.visible = not mask & (UTILITIES | TOOLS) & ~self.shown
        found.name = item.words("STRING")
        if item.kind in tables.PLANTED or item.words("PLANTINDEX"):
            plant = int(item.number_of("PLANTINDEX"))
            found.name = tables.PLANTS.get(plant, f"Plant {plant}")
        found.attributes = attributes(item)
        found.children = [self.item(inner) for inner in item.items]
        return found

    # Places.

    def box(self, item):
        """The left, bottom, right and top of an item, whose place is its top left corner."""
        place, size = item.numbers("POSITION", 2), item.numbers("SIZE", 3)
        if not place or not size or min(size) < 0 or max(map(abs, (*place, *size))) > FURTHEST:
            raise FormatError("An item has no place")
        (x, y), (wide, high, _) = place, size
        return x, y - high, x + wide, y

    def points(self, item, name, closed=True):
        points = item.points(name)
        if len(points) < (3 if closed else 2) or max(abs(value) for point in points for value in point) > FURTHEST:
            raise FormatError("An item has no shape")
        return corners(points, closed)

    def choice(self, item, choices):
        """What an item's type looks like, or the usual one if nobody has seen it."""
        number = int(item.number_of("TYPE"))
        if number not in choices:
            self.lose(f"object-changed: A {item.kind.lower()} is drawn as the usual one, as its own look isn't known")
        return choices.get(number, next(iter(choices.values())))

    # What the plan shows.

    def shapes(self, item):
        kind = item.kind
        if kind in tables.SURFACES:
            surface = tables.SURFACES[kind]
            pen = Pen(colour=tables.colour(surface.line))
            return [Area([self.points(item, "POLYGON")], self.choice(item, surface.fills), pen)]
        if kind in tables.STRIPS:
            pen = Pen(
                width=max(0, item.number_of("WIDTH")), colour=tables.colour(self.choice(item, tables.STRIPS[kind]))
            )
            return [Line(self.points(item, "POLYLINE", False), pen)]
        if kind in tables.WIRES:
            pen = Pen(width=2 * DOT, filled=False, colour=tables.colour(tables.WIRES[kind]))
            return [Line(self.points(item, "POLYLINE", False), pen)]
        if kind in tables.ROOFED:
            return self.roof(item)
        if kind in tables.ON_WALL:
            points = self.points(item, "BOUNDSPOLYGON")
            return [Area([points], tables.solid(tables.ON_WALL[kind]), tables.LINE)]
        drawn = {
            "Property Line": self.property_line,
            "Plant": self.plant,
            "Vine": self.hedge,
            "Hedge": self.hedge,
            "Gazebo": self.gazebo,
            "FurnitureSet": self.furniture,
            "Boulder": self.boulder,
            "BBQ": self.barbecue,
            "Fountain": self.fountain,
            "FloodLight": self.light,
            "Drain": self.cover,
            "WaterMeter": self.cover,
            "Sprinkler Head": self.sprinkler,
            "Note": self.words,
            "Arrow": self.arrow,
            "Bubble": self.bubble,
            "Compass Rose": self.compass,
        }
        if kind in drawn:
            return drawn[kind](item)
        self.lose("object-lost: An item that oldcad doesn't know is only a box")
        left, low, right, high = self.box(item)
        return [Line([(left, low), (right, low), (right, high), (left, high)], tables.LINE, True)]

    def property_line(self, item):
        pen = Pen(dots=(9, 3, 2, 3), colour=tables.colour(tables.DARK_GREY))
        return [Line(self.points(item, "POLYGON"), pen, True)]

    def roof(self, item):
        """A hip roof, if it's over a rectangle."""
        points = self.points(item, "POLYGON")
        rgb = [min(255, max(0, value) / 257) for value in item.numbers("ROOFCOLOR", 3)] or [162, 81, 81]

        def shade(bright):
            return tables.solid(tuple(round(value * bright) for value in rgb))

        xs, ys = (sorted(values) for values in zip(*points, strict=True))
        level = len(points) == 4 and xs[1] - xs[0] < CLOSE and xs[3] - xs[2] < CLOSE
        if not level or ys[1] - ys[0] > CLOSE or ys[3] - ys[2] > CLOSE:
            self.lose("building-lost: The ridges of a roof that isn't over a box aren't drawn")
            return [Area([points], shade(tables.SUNLIT[1]), tables.LINE)]
        left, low, right, high = xs[0], ys[0], xs[3], ys[3]
        inset = min(right - left, high - low) / 2
        if right - left > high - low:
            ends = (left + inset, low + inset), (right - inset, low + inset)
        else:
            ends = (left + inset, low + inset), (left + inset, high - inset)
        ridge = ends if math.dist(*ends) > CLOSE else ends[:1]
        # Going round each side from its ends, the ridge comes the other way.
        wide = len(ridge) == 2 and right - left > high - low
        tall = len(ridge) == 2 and not wide
        sides = [
            [(left, high), (left, low), *(ridge if tall else ridge[:1])],
            [(right, high), (left, high), *(ridge if wide else ridge[-1:])],
            [(left, low), (right, low), *(ridge[::-1] if wide else ridge[:1])],
            [(right, low), (right, high), *(ridge[::-1] if tall else ridge[-1:])],
        ]
        return [Area([side], shade(bright), tables.LINE) for side, bright in zip(sides, tables.SUNLIT, strict=True)]

    def round(self, item, fill, pen):
        """A filled circle or ellipse that fits in the item's box."""
        left, low, right, high = self.box(item)
        return Area([circle((left + right) / 2, (low + high) / 2, (right - left) / 2, (high - low) / 2)], fill, pen)

    def plant(self, item):
        return [self.round(item, tables.solid(tables.LEAVES), Pen(colour=tables.colour(tables.DARK_GREY)))]

    def hedge(self, item):
        """Plants at even distances along a line."""
        points = self.points(item, "POLYLINE", False)
        size, step = item.number_of("SCALINGTHICKNESS") / 2, item.number_of("SPACING")
        long = sum(itertools.starmap(math.dist, itertools.pairwise(points)))
        fill, pen = tables.solid(tables.LEAVES), Pen(colour=tables.colour(tables.DARK_GREY))
        if not 0 < size <= FURTHEST or not step > 0 or long / step > MOST_PLANTS:
            self.lose("building-changed: A hedge is only a line, as its plants are too small or too many")
            return [Line(points, Pen(colour=fill.colour))]
        places, along = [], 0
        for (x, y), (right, high) in itertools.pairwise(points):
            side = math.dist((x, y), (right, high))
            while side and along <= side + CLOSE:
                places.append((x + (right - x) * along / side, y + (high - y) * along / side))
                along += step
            along -= side
        return [Area([circle(*place, size, size)], fill, pen) for place in places]

    def gazebo(self, item):
        left, low, right, high = self.box(item)
        x, y, wide, tall = (left + right) / 2, (low + high) / 2, (right - left) / 2, (high - low) / 2

        def around(size, count=8, turn=0.5):
            angles = [(number + turn) * math.tau / count for number in range(count)]
            return [(x + wide * size * math.cos(angle), y + tall * size * math.sin(angle)) for angle in angles]

        outer = 1 / math.cos(math.pi / 8)
        spokes = around(0.7, turn=0)
        return [
            Area([around(outer)], tables.solid(tables.GAZEBO), tables.LINE),
            Line(around(outer * 0.88), tables.LINE, True),
            Lines([[a, b] for a, b in zip(spokes[:4], spokes[4:], strict=True)], tables.LINE),
            Area([circle(x, y, wide * 0.07, tall * 0.07)], tables.solid(tables.BLACK)),
        ]

    def furniture(self, item):
        """A table with four chairs."""
        left, low, right, high = self.box(item)
        x, y, wide, tall = (left + right) / 2, (low + high) / 2, (right - left) / 2, (high - low) / 2
        shapes = [Area([circle(x, y, wide * 0.6, tall * 0.6)], tables.solid(tables.WHITE))]
        for across, up in itertools.product((-0.65, 0.65), repeat=2):
            a, b = x + wide * across, y + tall * up
            size = 0.28
            chair = [(a - wide * size, b), (a, b - tall * size), (a + wide * size, b), (a, b + tall * size)]
            shapes.append(Area([chair], tables.solid(tables.BLUE), tables.LINE))
        return shapes

    def boulder(self, item):
        left, low, right, high = self.box(item)
        outline = (0, 0.25), (0.4, 0), (0.7, 0.05), (1, 0.45), (0.8, 0.9), (0.45, 1), (0, 0.7)
        points = [(left + (right - left) * x, low + (high - low) * y) for x, y in outline]
        return [Area([points], tables.solid(tables.DARK_GREY), tables.LINE)]

    def barbecue(self, item):
        return [self.round(item, tables.solid(tables.RED), tables.LINE)]

    def fountain(self, item):
        return [self.round(item, tables.brush(tables.CYAN, tables.WHITE, *(0xAA, 0x55) * 4), tables.LINE)]

    def light(self, item):
        left, low, right, high = self.box(item)
        middle = (left + right) / 2, (low + high) / 2
        dot = circle(*middle, (right - left) / 8, (high - low) / 8)
        return [
            self.round(item, tables.solid(tables.WHITE), tables.LINE),
            Area([dot], tables.solid(tables.BLACK)),
        ]

    def cover(self, item):
        """The lid of a drain or a meter."""
        left, low, right, high = self.box(item)
        x, y = (right - left) / 6, (high - low) / 6
        outer = [(left, low), (right, low), (right, high), (left, high)]
        inner = [(left + x, low + y), (right - x, low + y), (right - x, high - y), (left + x, high - y)]
        white = Pen(colour=tables.colour(tables.WHITE))
        return [Area([outer], tables.solid(tables.BLACK), tables.LINE), Line(inner, white, True)]

    def sprinkler(self, item):
        """A dot, with the part of a circle around it that gets water."""
        left, low, right, high = self.box(item)
        x, y = (left + right) / 2, (low + high) / 2
        shapes = [Area([circle(x, y, (right - left) / 2, (high - low) / 2)], tables.solid(tables.BLACK))]
        radius = item.number_of("RADIUS")
        if not self.shown & SPRAY or not 0 < radius <= FURTHEST:
            return shapes
        start, stop = item.numbers("STARTSWEEP", 2), item.numbers("STOPSWEEP", 2)
        edge = circle(x, y, radius, radius)
        if start and stop and start != stop:
            first = math.atan2(start[1], start[0])
            turn = (math.atan2(stop[1], stop[0]) - first) % math.tau
            ends = [(x + radius * math.cos(angle), y + radius * math.sin(angle)) for angle in (first, first + turn)]
            arc = Arc((x, y), radius, first, first + turn, tables.LINE)
            sides = [Line([(x, y), ends[0]], tables.LINE), arc, Line([ends[1], (x, y)], tables.LINE)]
            edge = Outline(sides, tables.LINE, True)
        return [Area([edge], tables.SPRAY, Pen(colour=tables.colour(tables.BLUE))), *shapes]

    # Writing on the plan.

    def words(self, item):
        left, low, right, high = self.box(item)
        words, tall = item.words("STRING"), high - low
        if not words.strip() or not tall:
            return []
        place = left, high - tall * BASELINE
        return [
            Text(place, words, FONT, CAPITAL * tall, LETTER * tall, length=right - left, bold=True, pen=tables.LINE)
        ]

    def ends(self, item):
        start, stop = item.numbers("START", 2), item.numbers("STOP", 2)
        if not start or not stop or max(map(abs, (*start, *stop))) > FURTHEST:
            raise FormatError("An arrow has no ends")
        return tuple(start), tuple(stop)

    def arrow(self, item):
        pen = Pen(weight=3, colour=tables.colour(tables.NAVY))
        return [Line(list(self.ends(item)), pen, ends=("", "arrow"), end_sizes=(0, 12 * DOT))]

    def bubble(self, item):
        left, low, right, high = self.box(item)
        pen = Pen(weight=3, colour=tables.colour(tables.NAVY))
        middle = (left + right) / 2, (low + high) / 2
        return [Ellipse(middle, ((right - left) / 2, (high - low) / 2), 0, 0, math.tau, pen)]

    def compass(self, item):
        """A star in a ring, with one long point that goes north."""
        (x, y), (right, high) = self.ends(item)
        long, angle = math.dist((x, y), (right, high)), math.atan2(high - y, right - x)
        ring = 35 * DOT

        def at(away, turn):
            return x + away * math.cos(angle + turn), y + away * math.sin(angle + turn)

        quarter = math.pi / 2
        star = []
        for side in range(4):
            star += [at(ring if side else long, side * quarter), at(ring * 0.3, (side + 0.5) * quarter)]
        inner = ring * 0.6
        small = [
            [at(ring * 0.4, turn - 0.35), at(inner, turn), at(ring * 0.4, turn + 0.35)]
            for turn in ((side + 0.5) * quarter for side in range(4))
        ]
        tall = 9 * DOT
        white, grey = tables.solid(tables.WHITE), tables.solid(tables.GREY)
        letter = Text(
            (x, y - tall / 2), "N", FONT, tall, tall, align="centre", length=8 * DOT, bold=True, pen=tables.LINE
        )
        return [
            Area([circle(x, y, ring, ring)], grey, tables.LINE),
            Area([circle(x, y, inner, inner)], white, tables.LINE),
            Lines(small, tables.LINE),
            Area([star], grey, tables.LINE),
            letter,
        ]


def circle(x, y, wide, high):
    if math.isclose(wide, high, rel_tol=1e-3):
        return Arc((x, y), wide, 0, math.tau, tables.LINE)
    return Ellipse((x, y), (wide, high), 0, 0, math.tau, tables.LINE)


def attributes(item):
    """What's written about an item that the plan doesn't show."""
    found = {}
    for name, title in SIZES.items():
        if item.number_of(name):
            found[title] = drawing.Attribute(item.number_of(name), "length", "ft")
    size = item.numbers("SIZE", 3)
    if size and size[2] > CLOSE * 2 and "height" not in found:
        found["height"] = drawing.Attribute(size[2], "length", "ft")
    if item.number_of("PITCH"):
        found["pitch"] = drawing.Attribute(item.number_of("PITCH"))
    if item.number_of("YOURPRICE"):
        found["price"] = drawing.Attribute(item.number_of("YOURPRICE"), "price")
    if item.number_of("AGE"):
        found["age"] = drawing.Attribute(item.number_of("AGE"))
    if item.words("TYPE"):
        found["type"] = drawing.Attribute(int(item.number_of("TYPE")))
    if item.words("NOTES").strip():
        found["notes"] = drawing.Attribute(item.words("NOTES").strip())
    if item.number_of("EXISTING"):
        found["existing"] = drawing.Attribute(True)
    if item.words("MOVEABLE") == "0":
        found["locked"] = drawing.Attribute(True)
    return found
