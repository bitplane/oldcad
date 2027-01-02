"""Turns a general drawing into a ZPCAD file.

The program has single lines, arcs, ellipses, texts and hatchings, which are any number of lines in one object.
So a line with corners becomes a group of lines, and a filled area is a hatching.
"""

import itertools
import math
from dataclasses import replace

from oldcad.formats.zpcad import document as raw
from oldcad.formats.zpcad.convert import DETAIL, FRAME, PENS, PROGRAM, STYLES, convert
from oldcad.formats.zpcad.document import Detail, Document, Record, pack
from oldcad.formats.zpcad.letters import FONTS, NUMBERS
from oldcad.model.shapes import Arc, Area, Colour, Ellipse, Line, Lines, Marker, Pen, Text
from oldcad.shared import curves, geometry, ruling
from oldcad.shared.atari import encode
from oldcad.shared.black_and_white import is_plain
from oldcad.shared.extent import around, millimetre
from oldcad.shared.simplify import DOT, Limits, at_real_size, nearest_style
from oldcad.shared.writer import Writer

BLACK, WHITE = (0, 0, 0), (255, 255, 255)
# The plotter's pens, as the program's own formats for plots in colour have them, and then the paper.
PALETTE = BLACK, (255, 0, 0), (0, 0, 255), (0, 160, 0), (255, 128, 0), (255, 255, 0), BLACK, BLACK, WHITE
SCREEN = raw.SCREEN
DETAIL_SCREEN = 573 / 365  # the same, for a detail
ROOM = 1.05, 1.4  # how much higher than the drawing its area is, and than a detail's frame that is
AREA = -784.153, -500, 1000  # the left, bottom and height of the usual one
SETTINGS = {12: 5, 20: 5, 28: 1.570796327}  # the height, width and lean of texts to start with
MOST_LETTERS = 200  # in a text
MOST_LINES = 1023  # in a hatching, as the program refuses a file that has one of 32 KB
LARGEST = 1e30
GREY = 40  # how far apart its red, green and blue can be
FAINTEST = 0.03  # how dark one has to be to count
_STYLES = {dashes: number for number, dashes in STYLES.items() if dashes}

LIMITS = Limits(
    program="ZPCAD",
    unit="mm",
    shapes=(Line, Lines, Arc, Ellipse, Area, Text, Marker),
    styles=None,
    dashes=1000,
    real_dashes=True,
    palette=PALETTE,
    paper=WHITE,
    layers=raw.LAYERS,
    layer_name=0,
    hides_layers=False,
    text=MOST_LETTERS,
    letters="utf-8",
    aligns=("left",),
    length_of=FONTS[0].length,
    slants=True,
    mirrored_text=True,
    groups=True,
    holes=True,
    own_fills=True,
    keeps_fill=lambda fill: True,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was.
    """
    return _Writer(original).run()


def _unchanged(original, before):
    """What was in the file for each object that can be written as it was, by its number."""
    were = {item.id: item for item in before.everything()}
    known = {number: layer.number for number, layer in before.layers.items()}
    if any(number in original.layers and not original.layers[number].visible for number in known):
        return {}
    found = {}
    left = list(original.objects)
    while left:
        item = left.pop()
        was = were.get(item.id)
        if was == item:
            found |= {part.id: part.source for part in _all_of(item)}
        elif was and _plain(item):
            left += item.children  # as they're still in the same place
    return found


def _all_of(item):
    yield item
    for child in item.children:
        yield from _all_of(child)


def _plain(item):
    """Whether what's in an object is where it says it is."""
    return not item.place and item.visible and item.view is None and item.scale is None


def _with_pens(original, same):
    """The drawing with the plotter's colours, as the screen's are all black, and without the names of its own layers."""
    layers = original.layers
    if original.program == PROGRAM or all(layer.name in ("", str(number)) for number, layer in layers.items()):
        layers = {number: replace(layer, name="") for number, layer in layers.items()}

    def coloured(shape, layer):
        if getattr(shape, "fill", None):
            layer = layer if shape.layer is None else shape.layer
            shape = replace(shape, fill=_filled(original, shape.fill, layer))
        pen = getattr(shape, "pen", None)
        number = pen and pen.colour.number
        if original.program != PROGRAM or not number or number >= PENS or pen.colour.rgb != BLACK:
            return shape
        return replace(shape, pen=replace(pen, colour=Colour(number, PALETTE[number])))

    def inside(item, layer=None):
        if item.id in same:
            return item
        layer = layer if item.layer is None else item.layer
        drawn = item.drawn and [coloured(shape, layer) for shape in item.drawn]
        children = [inside(child, layer) for child in item.children]
        return replace(item, shapes=[coloured(shape, layer) for shape in item.shapes], drawn=drawn, children=children)

    objects, symbols = ([inside(item) for item in some] for some in (original.objects, original.symbols))
    return replace(original, layers=layers, objects=objects, symbols=symbols)


def _filled(original, fill, layer):
    """A fill with one of the plotter's colours, or none for the paper's. A grey is fewer black lines."""

    def near(colour):
        rgb = original.rgb(colour, layer) or BLACK
        if tuple(rgb) == tuple(original.paper):
            return WHITE
        return BLACK if tuple(rgb) == WHITE else tuple(rgb)

    rgb, back = near(fill.colour), fill.back and near(fill.back)
    if max(rgb) - min(rgb) < GREY:
        cover = 1 - sum(rgb) / (3 * 255)
        fill, rgb = replace(fill, cover=fill.cover * (cover or 1)), BLACK if cover > FAINTEST else WHITE
    colours = [pen for pen in PALETTE if pen != WHITE or rgb == WHITE]
    best = min(colours, key=lambda pen: math.dist(pen, rgb))
    return replace(fill, colour=Colour(PALETTE.index(best), best), back=back and Colour(rgb=back))


def _settings(new, source):
    """What comes before the drawing, and the numbers for the area that it has on the screen."""
    scales = [layer.scale for layer in new.layers.values() if layer.scale]
    scale = pack(1 / scales[0] if scales else 1)
    if source:
        found = bytearray(source.settings)
        found[raw.PLOT_SCALE : raw.PLOT_SCALE + len(scale)] = scale
        return bytes(found), source.drawing.data
    found = bytearray(raw.SETTINGS)
    found[: len(raw.MAGIC)] = raw.MAGIC
    left, bottom, height = _area(new)
    for place, values in {
        **{place: (value,) for place, value in SETTINGS.items()},
        raw.AREA: (left, bottom, height),
    }.items():
        data = pack(*values)
        found[place : place + len(data)] = data
    found[raw.PLOT_SCALE : raw.PLOT_SCALE + len(scale)] = scale
    return bytes(found), pack(left, bottom, left + SCREEN * height, bottom + height)


def _area(new):
    """The left, bottom and height of what the screen shows. It's the usual one if that's about right."""
    left, bottom, right, top = around(new)
    wide, high = right - left, top - bottom
    x, y, height = AREA
    inside = x <= left and right <= x + SCREEN * height and y <= bottom and top <= y + height
    if not max(wide, high) or inside and max(wide / SCREEN, high) > height * 0.6:
        return AREA
    height = max(wide / SCREEN, high) * ROOM[0]
    # A round number that has room for it.
    step = 10.0 ** math.floor(math.log10(height) - 1)
    height = math.ceil(height / step) * step
    return (left + right - SCREEN * height) / 2, (bottom + top - height) / 2, height


class _Writer(Writer):
    limits, document = LIMITS, Document

    def convert(self, source):
        return convert(source)

    def begin(self):
        if self.before and self.before.unit != self.original.unit:
            self.source = self.before = None

    def unchanged(self):
        return _unchanged(self.original, self.before)

    def prepared(self):
        return _with_pens(at_real_size(self.original), self.same)

    def can_keep(self, item):
        return isinstance(self.same[item.id], Record)

    def file(self):
        self.millimetre = millimetre(self.new)
        records = self.several(self.new.objects)
        settings, area = _settings(self.new, self.source)
        detail = self.source.drawing.inside if self.source else Detail(layer=min(self.new.layers, default=1) - 1)
        detail = replace(detail, records=records, whole=True).counted()
        return Document(settings, Record(raw.DETAIL, area, inside=detail)).to_bytes()

    def several(self, objects):
        """The records for some objects, with the newest first."""
        found = [self.linked(self.made([item])) for item in objects]
        return [record for group in reversed(found) for record in group]

    def linked(self, records):
        """The records for one object, newest first and in a group if there's more than one. Points can't be in that."""
        points = [record for record in records if record.kind == raw.POINT]
        others = [record for record in records if record.kind != raw.POINT]
        others = [replace(record, linked=place > 0) for place, record in enumerate(others)]
        return [*points, *others[::-1]]

    def put(self, item, layer=None):
        if item.word == DETAIL and self.new.program == PROGRAM and item.id not in self.same:
            self.detail(item)
        else:
            super().put(item, layer)

    def detail(self, item):
        """A detail whose contents have changed."""
        mine = [shape for thing in (item, *item.children) if not thing.source for shape in thing.shapes]
        frame = next((shape for shape in mine if isinstance(shape, Marker) and shape.kind == FRAME), None)
        children = [child for child in item.children if child.source or not frame or frame not in child.shapes]
        if not frame or len(frame.points) < 3:
            self.found += self.made(children)
            return
        xs, ys = zip(*(point[:2] for point in frame.points), strict=True)
        left, bottom, wide, high = min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)
        height = max(high, wide / DETAIL_SCREEN) * ROOM[1]
        x, y = left + wide / 2, bottom + high / 2
        across, up = height * DETAIL_SCREEN / 2, height / 2
        inside = Detail(raster=pack(left, bottom, wide / 10, high / 10), records=self.several(children))
        inside.frame = pack(*(value for point in frame.points for value in point[:2]))
        area = pack(x - across, y - up, x + across, y + up)
        self.found.append(Record(raw.DETAIL, area, self.layer(item.layer), inside=inside.counted()))

    def layer(self, number):
        """The number of a layer in the file, where they start at 0."""
        return number - 1 if number in self.new.layers else min(self.new.layers, default=1) - 1

    def add(self, kind, values, layer, look=0, **more):
        """One record, or none if a number in it can't be written."""
        if all(abs(value) < LARGEST for value in values):
            self.found.append(Record(kind, pack(*values), layer, look=look, **more))
        else:
            self.new.note("object-lost: Something was too far away for ZPCAD, and was left out")

    def look(self, pen, layer):
        """The number of the pen, and of its dashes."""
        dashes, style = pen.dashes or tuple(DOT * dots for dots in pen.dots), 0
        if any(dashes):
            if pen.dashes and not pen.on_paper:
                dashes = tuple(length / self.millimetre for length in dashes)
            near = nearest_style(dashes, _STYLES, sized=True)
            if len(near) != len(dashes) or any(abs(a - b) > 0.01 for a, b in zip(near, dashes, strict=True)):
                self.new.note("dash-changed: A line has the nearest style there is")
            style = _STYLES[near]
            if self.new.program != PROGRAM:
                self.new.note("dash-changed: A dashed line only looks like one on a plotter, and not on the screen")
        return style << 4 | self.pen(pen.colour, layer)

    def pen(self, colour, layer):
        """The number of the pen for a colour, or None for the paper's."""
        layers = self.new.layers
        if colour.by and layers:
            colour = layers[layer if layer in layers else min(layers)].colour
        number = colour.number or 0
        return None if colour.rgb == WHITE else number if number < PENS else 0

    def unseen(self, colour, layer):
        if self.pen(colour, layer) is not None:
            return False
        self.new.note("colour-lost: Something white was left out")
        return True

    def marker(self, shape, layer):
        for point in shape.places if shape.kind != FRAME else ():
            self.add(raw.POINT, point[:2], 0)

    def line(self, points, pen, layer):
        points, look = [tuple(point[:2]) for point in points], self.look(pen, layer)
        pairs = list(itertools.pairwise(points))
        for start, end in [pair for pair in pairs if pair[0] != pair[1]] or pairs[:1]:
            self.add(raw.LINE, (*start, *end), self.layer(layer), look)

    def lines(self, shape, layer):
        if not self.unseen(shape.pen.colour, layer):
            self.hatching(shape.lines, shape.pen, layer)

    def hatching(self, lines, pen, layer):
        """A hatching, which can be any lines."""
        pairs = (pair for points in lines for pair in itertools.pairwise(points))
        pairs = [pair for pair in pairs if all(abs(value) < LARGEST for point in pair for value in point[:2])]
        look = self.look(pen, layer)
        for start in range(0, len(pairs), MOST_LINES):
            values = [value for pair in pairs[start : start + MOST_LINES] for point in pair for value in point[:2]]
            self.add(raw.HATCHING, values, self.layer(layer), look)

    def path(self, shape, layer):
        if isinstance(shape, Ellipse):
            self.round(shape, layer)
        else:
            super().path(shape, layer)

    def round(self, shape, layer):
        """It always goes anticlockwise, and it's whole if it ends where it starts."""
        start, end = sorted((shape.start, shape.end))
        if end == start or self.unseen(shape.pen.colour, layer):
            return
        angle = getattr(shape, "angle", 0)
        radii = (shape.radius,) * 2 if isinstance(shape, Arc) else shape.radii
        whole = end - start >= math.tau * (1 - 1e-9)
        ends = (0, 0) if whole else (start % math.tau, end % math.tau)
        values = *shape.centre[:2], *map(abs, radii), angle, *ends
        self.add(raw.ARC, values, self.layer(layer), self.look(shape.pen, layer))

    def area(self, shape, layer):
        """The lines that fill an area, and those round it."""
        fill = shape.fill
        ink = self.pen(fill.colour, layer)
        if ink is None and not is_plain(fill):
            # White dots on something else are the other way round.
            ink = 0 if fill.back and fill.back.rgb != WHITE else None
            fill = replace(fill, cover=1 - fill.cover, rules=())
        white = ink is None
        if white:
            self.new.note("fill-info: White areas don't hide what's behind them")
        else:
            fine = self.millimetre / 20
            edges = [[point[:2] for point in edge] for edge in curves.boundaries(shape, fine)]
            lines = self.filling(fill, [edge for edge in edges if len(edge) > 2])
            self.new.note("fill-changed: A filled area became lines")
            self.hatching(lines, Pen(colour=Colour(ink, PALETTE[ink])), layer)
        pen = shape.pen
        if not pen:
            if white:
                return
            pen = Pen(colour=fill.colour)
        for edge in shape.boundaries:
            edge = Line(edge, pen, not (shape.pen and shape.open)) if isinstance(edge, list) else replace(edge, pen=pen)
            self.shape(edge, layer)

    def filling(self, fill, edges):
        if not edges:
            return []
        if ruling.marks(fill) and not ruling.pairs(fill):
            return geometry.repeated_marks(edges, ruling.marks(fill), self.millimetre, geometry.MOST_CORNERS)
        rules = ruling.pairs(fill) or [(0, DOT / max(fill.cover * (0.5 if fill.shade else 1), 0.05))]
        found = []
        for angle, spacing in rules:
            found += geometry.hatch_lines(edges, spacing * self.millimetre, angle, geometry.MOST_CORNERS)
        return found

    def text(self, shape, layer):
        said, look = shape.text, self.look(shape.pen, layer)
        number = NUMBERS.get(shape.font, 0)
        font = FONTS[number]
        codes = bytes(encode(said))
        if any(code == ord("?") != ord(letter) for code, letter in zip(codes, said, strict=True)):
            self.new.note("text-lost: The Atari doesn't have some of the letters")
        long = font.length(said)
        width = shape.length / long if shape.length and long else shape.width
        height = -shape.height if shape.mirrored else shape.height
        lean = math.pi / 2 - (-shape.slant if shape.mirrored else shape.slant)
        x, y = shape.position[:2]
        values = x, y, height, width, shape.angle, lean
        self.add(raw.TEXT, values, self.layer(layer), look, font=number, text=codes + b"\0")
