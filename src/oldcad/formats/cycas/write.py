"""Turns a general drawing into one for CYCAS 2.

Everything goes in at its real size in metres. Walls, rooms and dimensions are the program's own, and other solids are
its loose ones. There are eight pens and eight types of line, so a drawing with more gets the nearest ones.
"""

import itertools
import math
import re
import struct
from collections import Counter
from dataclasses import dataclass, field, replace
from typing import ClassVar

from oldcad.formats.cycas import labels, letters, settings, solids
from oldcad.formats.cycas.convert import CROSSED, PAINTED, PAPER, RULED, convert, rgb
from oldcad.formats.cycas.document import END, GUIDE, MOST, Chunk, Document
from oldcad.formats.cycas.signs import DOOR, HOLE, OTHER_SIDE, OUTWARDS, WINDOW
from oldcad.model.buildings import Room, Wall
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Arc, Area, Bezier, Dimension, Ellipse, Fill, Line, Pen, Place, Text
from oldcad.model.solids import Mesh
from oldcad.shared import curves, native, ruling, triangles
from oldcad.shared.colours import distance
from oldcad.shared.dimensions import ALIGNED, DIAMETER, RADIUS, ROTATED, THREE_POINT, line_of, measure_of
from oldcad.shared.facing import has_depth
from oldcad.shared.lettering import KNOWN, nearest
from oldcad.shared.ruling import Hatch
from oldcad.shared.simplify import DOT, Limits, at_real_size, simplify
from oldcad.shared.walls import with_doors

PROGRAM = "CYCAS 2"
PENS, LINES = 8, 8
THIN = 0.18  # millimetres, for a line that doesn't say how wide it is
WEIGHTS = tuple(range(1, 9))
MOST_GROUPS = 65535
MOST_POINTS = 4000  # in a pattern
NAME = 79
SIGNS = {"door": (DOOR, 1, 3), "window": (WINDOW, 2, 0)}  # the kind, sign and leaf
EMPTY = HOLE, 1, 0
OTHERS = "sliding", "folding", "garage"  # ways to open that it has no signs for
PAINT_LINE = 101  # the type of line that a colour filling has
SHEET = 0.19, 0.27  # metres of an A4 sheet that a drawing without a scale can take up
SCALES = tuple(size * 10.0**power for power in range(-6, 6) for size in (1, 2, 2.5, 5))
FONTS = letters.FONT, "Filled_1", "Simpel", "Freihand", "Rund", "SimpelProp", "Outline"
STANDING = Place(x=(1, 0, 0), y=(0, 0, 1), z=(0, -1, 0))  # for a model whose height is y
ROOM_HEIGHT = 2.5
HALF = 0.5  # of an area is covered, for a pattern of marks
WALL, ROOM, OURS = "wall:", "room:", "CYCAS"
FIGURES = 2.5  # millimetres
STYLES = {
    "m": labels.METRES,
    "cm": labels.CENTIMETRES,
    "mm": labels.MILLIMETRES,
    "in": labels.INCHES,
    "ft": labels.FEET,
}
SAID = re.compile(r"[RrDdØø⌀ ]*(\d+(?:[.,](\d+))?) ?(?:mm|cm|m|\"|'|°)?")
SLOPES = 0, math.pi / 4, math.pi / 2, 3 * math.pi / 4

LIMITS = Limits(
    program=PROGRAM,
    unit="m",
    shapes=(Arc, Area, Bezier, Ellipse, Hatch, Line, Mesh, Text),
    weights=WEIGHTS,
    styles=((), *(dashes for _, dashes in settings.LINES[1:])),
    fills=(
        Fill(),
        *(Fill(rules=ruling.ruled([(slope, 1)])) for slope in SLOPES),
        *(Fill(rules=ruling.ruled([(slope, 1), (slope + math.pi / 2, 1)])) for slope in SLOPES[:2]),
    ),
    layers=1000,
    first_layer=0,
    layer_name=NAME,
    hides_layers=False,
    text=1000,
    letters="latin-1",
    length_of=lambda text: letters.natural(text) * letters.HEIGHT / letters.WIDTH,
    degree=3,
    wide_pens=True,
    dashes=6,
    heights=True,
    models=True,
    holes=True,
    spacing=True,
    several=True,
    groups=True,
    furthest=1e7,
    keeps=lambda thing: isinstance(thing, Pen) or isinstance(thing, Dimension) and OURS in _style(thing),
    keeps_fill=lambda fill: not fill.pattern or bool(ruling.is_ruled(fill) or fill.dots or fill.cover != 1),
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    return written(original, Writer, convert)


def written(original, writer, convert):
    """The same for a version of the program, given what writes and reads its files."""
    source = original.source if isinstance(original.source, writer.document) else None
    before = convert(source) if source else None
    original = native.given_back(original, writer.document)
    if before and before == original:
        return source.to_bytes(), []
    kept = _kept(before, original) if before else {}
    flat = with_doors(original, lambda item: item.id not in kept and _is_wall(item))
    flat = at_real_size(replace(flat, groups=[]))
    if not source:
        flat = _from_nothing(flat)
    scale = _scale(flat)
    laid_out = bool(flat.front and flat.views)
    if not laid_out and not any(layer.scale for layer in flat.layers.values()):
        flat = replace(flat, objects=[replace(item, scale=item.scale or scale) for item in flat.objects])
    trades = {}
    if not laid_out:
        flat = replace(
            flat, objects=[_ours(item, flat.unit, scale, kept, trades, writer.measures) for item in flat.objects]
        )
    standing = original.up == "y" and not laid_out and any(map(has_depth, flat.walk()))
    new = simplify(flat, writer.limits, same=kept, facing=STANDING if standing else None)
    walls = [found[0] for found in trades.values() if isinstance(found, tuple)]
    if any(hole.opens in OTHERS for wall in walls for hole in wall.openings):
        new.note("building-changed: Sliding, folding and garage doors are hinged ones")
    groups = {number: group.name for group in original.groups for number in group.members}
    return writer(new, source if kept else None, kept, scale, trades, groups).run(), new.notes


def _from_nothing(original):
    """A drawing that has a layer 0, as the program only draws on that one. It's the first layer if there wasn't any."""
    if not original.layers or 0 in original.layers:
        return original
    first = min(original.layers, key=lambda number: (not original.layers[number].visible, number))
    layers = {(0 if number == first else number): layer for number, layer in original.layers.items()}
    layers = {number: replace(layer, number=number) for number, layer in sorted(layers.items())}

    def moved(item):
        shapes, drawn = (
            part and [replace(shape, layer=0) if shape.layer == first else shape for shape in part]
            for part in (item.shapes, item.drawn)
        )
        on = 0 if item.layer == first else item.layer
        return replace(item, layer=on, shapes=shapes, drawn=drawn, children=[moved(child) for child in item.children])

    objects, symbols = ([moved(item) for item in items] for items in (original.objects, original.symbols))
    return replace(original, layers=layers, objects=objects, symbols=symbols)


def _kept(before, original):
    """What's in the file for each object that hasn't changed."""
    scales = [{layer.scale for layer in one.layers.values()} for one in (before, original)]
    if original.unit != before.unit or original.front or original.up != before.up or scales[0] != scales[1]:
        return {}
    were = {item.id: item for item in before.objects}
    return {item.id: item.source for item in original.objects if item == were.get(item.id)}


def _scale(original):
    """The scale of a drawing, or a usual one that it fits on a sheet with."""
    if original.front and original.views:
        return 1
    used = Counter(found.layer for found in original.walk())
    scales = Counter()
    for number, layer in original.layers.items():
        if layer.scale:
            scales[layer.scale] += used[number] + 1
    if scales:
        return scales.most_common(1)[0][0]
    box = original.extent()
    if not box or box[0][:2] == box[1][:2]:
        return 100
    size = UNITS.get(original.unit, UNITS["mm"]) / UNITS["m"]
    wanted = max((high - low) * size / most for low, high, most in zip(*box, SHEET, strict=False))
    return next((scale for scale in SCALES if scale >= wanted * (1 - 1e-9)), math.ceil(wanted))


def _style(shape):
    return shape.style if isinstance(shape.style, dict) else {}


def _is_wall(item):
    wall = item.trade
    return isinstance(wall, Wall) and item.shapes and wall.length and wall.thickness > 0 and wall.height > 0


def _ours(item, unit, scale, kept, trades, measures):
    """An object whose walls, rooms and dimensions can be found again after everything else has become simpler."""
    if item.id in kept:
        return item
    children = [_ours(child, unit, scale, kept, trades, measures) for child in item.children]
    trade = item.trade
    if _is_wall(item):
        fill = next((shape.fill for shape in item.shapes if getattr(shape, "fill", None)), None)
        trades[item.id] = trade, fill, _signs(item)
        pens = [shape.pen for shape in (*(item.drawn or ()), *item.shapes) if getattr(shape, "pen", None)]
        line = Line([trade.start, trade.end], pens[0] if pens else Pen())
        return replace(item, word=f"{WALL}{item.id}", shapes=[line], drawn=None, trade=None, children=children)
    word = item.word
    if isinstance(trade, Room):
        item = replace(item, shapes=item.picture, drawn=None)
        if any(isinstance(shape, Line) and shape.closed for shape in item.shapes):
            trades[item.id], word = trade, f"{ROOM}{item.id}"
    shapes = [_ours_too(shape, item, number, unit, scale, measures) for number, shape in enumerate(item.shapes)]
    return replace(item, word=word, shapes=shapes, children=children)


def _sign_of(hole):
    """The kind, sign and leaf of a new opening, which goes back along the wall, and into it to the right."""
    kind, sign, leaf = SIGNS.get(hole.kind, EMPTY)
    if kind == DOOR and hole.swing:
        sign = 2 if len(hole.swing.hinges) > 1 else 1
        leaf = (0 if hole.swing.hinges == (True,) else OTHER_SIDE) | (0 if hole.swing.right else OUTWARDS)
    return kind, sign, leaf, 1, -1


def _signs(item):
    """The signs of the openings in a wall, which are the ones it had before if it's from the program."""
    plain = [_sign_of(hole) for hole in item.trade.openings]
    values = item.source.values if isinstance(item.source, Chunk) and item.source.tag == "WALL" else {}
    before = solids.trade(values) if values else None
    if not before or [hole.kind for hole in before.openings] != [hole.kind for hole in item.trade.openings]:
        return plain
    way = [(b - a) / before.length for a, b in zip(before.start[:2], before.end[:2], strict=True)]
    found = []
    for opening, was, hole, sign in zip(values["openings"], before.openings, item.trade.openings, plain, strict=True):
        if (was.opens, was.swing) != (hole.opens, hole.swing):
            found.append(sign)
            continue
        # Which way along the wall it goes, and the side of the wall that it's on.
        a, b = opening["lower"][:2]
        along = (b[0] - a[0]) * way[0] + (b[1] - a[1]) * way[1]
        side = (a[1] - before.start[1]) * way[0] - (a[0] - before.start[0]) * way[1]
        ways = -1 if along > 0 else 1, -1 if side > 0 else 1
        found.append((opening["kind"], opening["sign"], opening["leaf"], *ways))
    return found


def _ours_too(shape, item, number, unit, scale, measures):
    """A dimension that says how the program can have it, if it can."""
    measure = measure_of(shape) if isinstance(shape, Dimension) else None
    if not measure or measure.type not in measures:
        return shape
    style = _style(shape)
    figures = next((part for part in item.drawn or () if isinstance(part, Text) and part.height), None)
    look = {"style": STYLES.get(unit, labels.MILLIMETRES), "height": _height(figures, unit, scale)}
    point = {}
    if {"mark", "figure_pen", "points"} <= style.keys():
        look = {key: value for key, value in style.items() if key not in ("points", "count")}
        look.pop("pen", None)
        if len(style["points"]) == len(item.shapes) + 1:
            point = {name: style["points"][number + 1][name] for name in ("altered", "second", "moved")}
    elif text := shape.text or _only_text(item):
        value = math.degrees(measure.value) if measure.type == THREE_POINT else measure.value
        said = SAID.fullmatch(text.strip())
        if not said or abs(float(said[1].replace(",", ".")) - value) > 0.51 * 10 ** -len(said[2] or ""):
            return shape
    if figures:
        look["pen"] = figures.pen
    return replace(shape, style=style | {OURS: (look, point)})


def _only_text(item):
    """What's written at a dimension, if it's in the picture of it."""
    texts = [shape.text for shape in item.drawn or () if isinstance(shape, Text)]
    return texts[0] if len(texts) == 1 and len(item.shapes) == 1 else ""


def _height(text, unit, scale):
    """How tall the figures of a dimension are, in millimetres on paper."""
    if not text:
        return FIGURES
    return text.height if text.on_paper else text.height * UNITS.get(unit, UNITS["mm"]) / UNITS["mm"] / scale


@dataclass
class _Part:
    """Something that goes in the file, when its pen and line have their numbers."""

    tag: str
    values: dict
    look: object  # its colour, width and dashes
    others: dict = field(default_factory=dict)  # the same for its other pens, by what their values are called


@dataclass
class Writer:
    new: object
    source: object
    kept: dict  # what's in the file for the objects that stay
    scale: float
    trades: dict
    groups: dict  # the name of each object's group
    found: list = field(default_factory=list)  # a chunk, or the parts of an object with its layer and group

    document: ClassVar = Document
    limits: ClassVar = LIMITS
    measures: ClassVar = (ROTATED, ALIGNED, RADIUS, DIAMETER, THREE_POINT)  # the kinds of dimension that it has
    fonts: ClassVar = FONTS
    no_letters: ClassVar = ""  # that its fonts don't have, where another version's do
    materials: ClassVar = solids.MATERIALS
    wall_material: ClassVar = "Wall_white"
    most_points: ClassVar = MOST_POINTS
    point_size: ClassVar = 24  # bytes of a corner of a solid
    pens_change: ClassVar = True  # a file has its own pens and types of line
    rooms_have_pens: ClassVar = True
    few: ClassVar = "eight"
    given_pens: ClassVar = tuple((rgb(colour), width) for width, colour in settings.PENS)
    given_lines: ClassVar = tuple(dashes for _, dashes in settings.LINES)

    def run(self):
        self.millimetre = self.scale / 1000
        self.names = {}  # of pens
        self.numbers = self.group_numbers()
        for item in self.new.objects:
            group = self.numbers.get(self.groups.get(item.id), 0)
            if item.id in self.kept:
                chunk = self.kept[item.id]
                self.found.append(chunk if group == chunk.values["group"] else self.regrouped(chunk, group))
                continue
            self.parts = []  # with the layer of each
            self.item(item, item.layer)
            if len(self.parts) > 1 and not group:
                group = self.next_group()
            self.found += [(part, layer, group) for part, layer in self.parts]
        self.looks()
        elements = [found if isinstance(found, Chunk) else self.chunk(*found) for found in self.found]
        return self.file(elements).to_bytes()

    def regrouped(self, chunk, group):
        data = chunk.data[:2] + struct.pack(">H", group) + chunk.data[4:]
        return Chunk(chunk.tag, chunk.values | {"group": group}, data)

    def file(self, elements):
        return Document(self.settings(), elements)

    def group_numbers(self):
        """The number of each group, which is its name if that's a number already."""
        names = dict.fromkeys(self.groups.values())
        found = {name: int(name) for name in names if name.isdecimal() and 0 < int(name) <= MOST_GROUPS}
        self.free = max(found.values(), default=0) + 1
        for name in names:
            if name not in found:
                found[name] = self.next_group()
        return found

    def next_group(self):
        if self.free > MOST_GROUPS:
            self.new.note("group-lost: There are too many groups, so some things are on their own")
            return 0
        self.free += 1
        return self.free - 1

    # What's in the drawing.

    def item(self, item, layer):
        layer = layer if item.layer is None else item.layer
        kind, _, number = item.word.partition(":")
        trade = self.trades.get(int(number)) if number.isdecimal() and item.shapes else None
        if trade and f"{kind}:" == WALL:
            self.wall(item.shapes[0], *trade, layer)
        elif trade:
            self.room(item, trade, layer)
        else:
            guide = item.word.startswith("guide ")
            dimensions = [shape for shape in item.shapes if isinstance(shape, Dimension)]
            for shape in item.shapes:
                if not isinstance(shape, Dimension):
                    self.shape(shape, layer if shape.layer is None else shape.layer, guide)
            self.dimensions(dimensions, layer)
        for child in item.children:
            self.item(child, layer)

    def add(self, tag, look, layer, others=None, **values):
        self.parts.append((_Part(tag, values, look, others or {}), layer))

    def look(self, pen, layer):
        """The colour, width and dashes of a line."""
        colour = self.new.rgb(pen.colour, layer) or self.readable()
        width = pen.width if pen.on_paper and pen.width else THIN if pen.weight <= 1 else pen.weight * DOT
        dashes = pen.dashes * (1 + len(pen.dashes) % 2)
        found = tuple(colour), round(width, 4), tuple(round(dash, 4) for dash in dashes)
        self.names.setdefault(found[:2], pen.name)
        return found

    def readable(self):
        return (255, 255, 255) if self.new.paper and sum(self.new.paper) < 384 else (0, 0, 0)

    def shape(self, shape, layer, guide=False):
        look = GUIDE if guide else self.look(shape.pen or Pen(), layer)
        if isinstance(shape, Line):
            points = [*shape.places, *(shape.places[:1] if shape.closed else ())]
            self.lines([points], look, layer)
        elif isinstance(shape, Mesh):
            self.mesh(shape, look, layer)
        elif isinstance(shape, Area):
            self.area(shape, look, layer)
        elif isinstance(shape, Hatch):
            self.hatch(shape, look, layer)
        elif isinstance(shape, Text):
            self.text(shape, look, layer)
        elif isinstance(shape, Bezier):
            points = shape.places
            if any(_height_of(point) for point in points) or len(points) % 3 != 1:
                self.lines(curves.strokes(shape, self.tolerance), look, layer)
                return
            for at in range(0, len(points) - 1, 3):
                self.add("SPLI", look, layer, points=[point[:2] for point in points[at : at + 4]])
        else:
            self.round(shape, look, layer)

    @property
    def tolerance(self):
        return self.millimetre / 20

    def lines(self, lines, look, layer):
        for points in lines:
            for pair in itertools.pairwise(points):
                if any(map(_height_of, pair)):
                    self.add("LIN3", look, layer, points=[(*point[:2], _height_of(point)) for point in pair])
                else:
                    self.add("LINE", look, layer, points=[point[:2] for point in pair])

    def round(self, shape, look, layer):
        if high := _height_of(shape.centre):
            lines = curves.strokes(shape, self.tolerance)
            self.lines([[(*point[:2], high) for point in points] for points in lines], look, layer)
            return
        start, end = sorted((shape.start, shape.end))
        plain = isinstance(shape, Arc)
        self.add(
            *("CIRC", look, layer),
            centre=shape.centre[:2],
            radii=(shape.radius, shape.radius) if plain else shape.radii,
            sweep=min(math.tau, end - start),
            start=0 if end - start >= math.tau else start,
            turned=0 if plain else shape.angle,
        )

    def text(self, shape, look, layer):
        text = shape.text
        font = shape.font if shape.font in self.fonts else letters.FONT
        if font in KNOWN:
            text = "".join(nearest(letter, KNOWN[font].steps.keys() - {*self.no_letters}) for letter in text)
            if text != shape.text:
                self.new.note("text-changed: Some of the letters became the nearest ones that CYCAS has")
        if not text.strip() or not shape.height:
            return
        if _height_of(shape.position):
            self.new.note("text-changed: A text that was higher up is on the ground")
        height = shape.height / self.millimetre
        width = shape.width / shape.height * letters.HEIGHT / letters.WIDTH
        space = shape.letter_spacing * shape.width / shape.height
        back = labels.overhang(text, shape.align, width, space, font) * shape.height
        x, y = shape.position[:2]
        self.add(
            *("TEX2", look[:2] if look != GUIDE else look, layer),
            place=(x + back * math.cos(shape.angle), y + back * math.sin(shape.angle)),
            font=font,
            zero=0,
            align={"left": 0, "right": 1, "centre": 2}[shape.align],
            angle=shape.angle,
            height=height,
            width=width,
            space=space,
            line_spacing=1.4,
            length=0,
            text=text,
        )

    def area(self, shape, look, layer):
        """A colour filling or a pattern, and the line round it. One in space is a flat solid."""
        edges = [edge for edge in curves.boundaries(shape, self.tolerance) if len(edge) > 2]
        if not edges:
            return
        fill = shape.fill
        if any(_height_of(point) for edge in edges for point in edge):
            self.face(edges, fill, layer)
            if shape.pen:
                self.lines([[*edge, edge[0]] for edge in edges], look, layer)
            return
        points = self.outlines(edges)
        if fill.back or not ruling.pairs(fill):
            self.pattern(PAINTED, points, Pen(), layer, colour=self.painted(fill, layer))
        if ruling.pairs(fill):
            sets = [(angle, gap * self.millimetre, (0, 0)) for angle, gap in ruling.pairs(fill)[:2]]
            self.pattern(CROSSED if len(sets) > 1 else RULED, points, Pen(colour=fill.colour), layer, sets)
        if shape.pen:
            self.lines([[*edge, edge[0]] for edge in edges], look, layer)

    def painted(self, fill, layer):
        """One colour that's as dark as a fill is from further away."""
        behind = self.new.rgb(fill.back, layer) if fill.back else self.new.paper or rgb(PAPER)
        if ruling.pairs(fill):
            return tuple(part / 255 for part in behind)
        cover = fill.cover
        if fill.dots:
            cover = sum(row.bit_count() for row in fill.dots) / (64 if len(fill.dots) == 8 else 256)
        elif ruling.marks(fill) or fill.shade:
            cover = HALF
        if cover < 1:
            self.new.note("fill-changed: A pattern of dots became one colour")
        colour = self.new.rgb(fill.colour, layer) or self.readable()
        return tuple((part * cover + other * (1 - cover)) / 255 for part, other in zip(colour, behind, strict=True))

    def hatch(self, shape, look, layer):
        edges = [edge for edge in curves.boundaries(shape, self.tolerance) if len(edge) > 2]
        if not edges or not shape.spacing > 0:
            return
        # The first line goes through the lowest corner.
        cos, sin = math.cos(shape.angle), math.sin(shape.angle)
        low = min(y * cos - x * sin for edge in edges for x, y, *_ in edge)
        sets = [(shape.angle, shape.spacing, (-low * sin, low * cos))]
        self.pattern(RULED, self.outlines(edges), shape.pen or Pen(), layer, sets)

    def outlines(self, edges):
        most = self.most_points - len(edges)
        if sum(map(len, edges)) > most:
            self.new.note("curve-changed: An area with a great many corners has fewer")
            step = math.ceil(sum(map(len, edges)) / most)
            edges = [edge[::step] for edge in edges if len(edge[::step]) > 2]
        return [point for edge in edges for point in (*(tuple(point[:2]) for point in edge), END)]

    def pattern(self, kind, points, pen, layer, sets=(), colour=(0, 0, 0)):
        sets = [*sets, *[(0, 0, (0, 0))] * (2 - len(sets))]
        (angle, spacing, origin), (second_angle, second_spacing, second_origin) = sets
        look = None if kind == PAINTED else self.look(pen, layer)
        self.add(
            *("PAT2", look, layer, {"second": look}),
            origin=origin,
            second_origin=second_origin,
            angle=angle,
            spacing=spacing,
            second_angle=second_angle,
            second_spacing=second_spacing,
            count=len(points),
            kind=kind,
            colour=colour,
            points=points,
        )

    def face(self, edges, fill, layer):
        """An area in space, as a solid without any thickness."""
        edges = [[(*point[:2], _height_of(point)) for point in edge] for edge in edges]
        facing = triangles.normal(edges[0])
        if not facing:
            return
        faces = [edges[0]]
        if len(edges) > 1:
            plane = triangles.Plane(edges[0], facing)
            pieces = triangles.area([[plane.down(point) for point in edge] for edge in edges]) or ()
            faces = [[plane.up(point) for point in piece] for piece in pieces]
        self.solid([side for face in faces for side in (face, face[::-1])], fill, self.look(Pen(), layer), layer, True)

    def mesh(self, shape, look, layer):
        if not shape.fill:
            self.lines(shape.edges, look, layer)
            return
        points = [(*point[:2], _height_of(point)) for point in shape.places]
        faces = [[points[corner] for corner in face[::-1]] for face in shape.faces if len(face) > 2]
        self.solid(faces, shape.fill, look, layer)

    def solid(self, faces, fill, look, layer, flat=False):
        """Faces with their corners clockwise, seen from outside. Too many for one solid make another."""
        material = self.material(fill, layer)
        points, sizes, corners = {}, [], []

        def done():
            self.add(
                *("OBJ3", look, layer),
                material=material,
                point_count=len(points),
                face_count=len(sizes),
                flat=int(flat),
                sizes=list(sizes),
                points=list(points),
                corners=list(corners),
            )

        for face in faces:
            size = 64 + self.point_size * (len(points) + len(face)) + 4 * (len(sizes) + 1 + len(corners) + len(face))
            if size > MOST and sizes:
                done()
                points, sizes, corners = {}, [], []
            corners += [points.setdefault(point, len(points)) for point in face]
            sizes.append(len(face))
        if sizes:
            done()

    def material(self, fill, layer, white="Default"):
        colour = fill and self.new.rgb(fill.colour, layer)
        if not colour:
            return white
        if fill.material in self.materials and self.materials[fill.material] == tuple(colour):
            return fill.material
        name = min(self.materials, key=lambda name: distance(self.materials[name], colour))
        if distance(self.materials[name], colour) > distance((0, 0, 0), (24, 24, 24)):
            self.new.note("colour-changed: Solids have the nearest of the program's materials")
        return white if name == "Default" else name

    def wall(self, line, wall, fill, signs, layer):
        """A wall, with its thickness on both sides of a line."""
        start, end = line.points[0], line.points[-1]
        long, base = math.dist(start[:2], end[:2]), _height_of(start)
        if not long:
            return
        size = long / math.dist(wall.start[:2], wall.end[:2])
        half, top = wall.thickness * size / 2, base + wall.height * size
        ways = [(b - a) / long for a, b in zip(start[:2], end[:2], strict=True)]

        def at(along, side, *height):
            return start[0] + along * ways[0] - side * ways[1], start[1] + along * ways[1] + side * ways[0], *height

        def block(low, high, near, far, side):
            places = ((near, -side), (far, -side), (far, side), (near, side))
            return [[at(*place, height) for place in places] for height in (low, high)]

        openings, gaps = [], []
        for hole, sign in sorted(zip(wall.openings, signs, strict=True), key=lambda pair: pair[0].along):
            near, far = (min(long, max(0, along * size)) for along in (hole.along, hole.along + hole.width))
            low = min(top, max(base, base + hole.sill * size))
            high = min(top, low + hole.height * size)
            if far <= near or high <= low:
                continue
            kind, sign, leaf, way, side = sign
            lower, upper = block(low, high, *((far, near) if way > 0 else (near, far)), half * side)
            sizes = {"base": low - base, "height": high - low, "stop_width": 0, "stop_depth": 0}
            openings.append({"lower": lower, "upper": upper, "kind": kind, "sign": sign, "leaf": leaf, **sizes})
            gaps.append((near, far))
        lines = [(*at(along, -half), *at(along, half)) for along in (0, long, *(end for gap in gaps for end in gap))]
        done = 0
        for near, far in (*gaps, (long, long)):
            if near > done:
                lines += [(*at(done, side), *at(near, side)) for side in (-half, half)]
            done = max(done, far)
        lower, upper = block(base, top, 0, long, half)
        self.add(
            *("WALL", self.look(line.pen, layer), layer),
            lower=lower,
            upper=upper,
            line_count=len(lines),
            opening_count=len(openings),
            material=self.material(fill, layer, self.wall_material),
            gable=0,
            ridge=[(0, 0, 0)] * 2,
            lines=lines,
            openings=openings,
        )

    def room(self, item, room, layer):
        """A room, which says nothing by itself, as what was written in it is there as texts."""
        outline = next((shape for shape in item.shapes if isinstance(shape, Line) and shape.closed), None)
        for shape in item.shapes:
            on = layer if shape.layer is None else shape.layer
            if shape is not outline:
                self.shape(shape, on)
                continue
            points = self.outlines([shape.places])
            xs, ys = zip(*points[:-1], strict=True)
            floor = _height_of(shape.places[0])
            self.add(
                *("ROO2", self.look(shape.pen if self.rooms_have_pens else Pen(), on), on),
                place=((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2),
                font=letters.FONT,
                zero=0,
                angle=0,
                height=FIGURES,
                width=1,
                space=0.1,
                line_spacing=1.4,
                name=room.name,
                number="",
                factor=1,
                floor=floor,
                ceiling=floor + ROOM_HEIGHT,
                **dict.fromkeys(("shows_area", "shows_volume", "shows_name", "shows_number"), 0),
                count=len(points),
                points=points,
            )

    def dimensions(self, shapes, layer):
        """Dimensions, where the ones that go on from each other are one chain."""
        chain, points, turned, before = None, [], 0, None
        for shape in shapes:
            on = layer if shape.layer is None else shape.layer
            measure = measure_of(shape)
            if not measure:
                continue
            look, more = _style(shape)[OURS]
            if measure.type not in (ROTATED, ALIGNED):
                self.dimension(*self.across(shape, measure), look, shape.pen, on)
                continue
            start, end = line_of(measure)
            sides = measure.points[13][:2], measure.points[14][:2]
            angle = math.atan2(end[1] - start[1], end[0] - start[0])
            if not -math.pi / 2 + 1e-9 < angle <= math.pi / 2 + 1e-9:
                angle, start, end, sides = (angle + math.pi) % math.tau, end, start, sides[::-1]
                angle = math.remainder(angle, math.tau)
            length = math.dist(start, end)
            last = _point(end, sides[1], length) | more
            follows = chain and before == (look, shape.pen, on) and math.isclose(turned, angle, abs_tol=1e-9)
            if follows and math.dist(points[-1]["line"], start) < 1e-6:
                points.append(last)
                continue
            points = [_point(start, sides[0]), last]
            chain, turned, before = True, angle, (look, shape.pen, on)
            self.dimension(labels.CHAIN, points, look, shape.pen, on, angle)

    def across(self, shape, measure):
        """The kind and the points of something round."""
        places = measure.points
        if measure.type == THREE_POINT:
            centre, on = places[15][:2], places[10][:2]
            radius = math.dist(centre, on)
            ways = [math.atan2(y - centre[1], x - centre[0]) for x, y, *_ in (places[13], places[14], on)]
            if (ways[2] - ways[0]) % math.tau > (ways[1] - ways[0]) % math.tau:
                ways[0], ways[1] = ways[1], ways[0]
            ends = [(centre[0] + radius * math.cos(way), centre[1] + radius * math.sin(way)) for way in ways[:2]]
            return labels.ANGLE, [_point(place) for place in (centre, *ends)]
        far, edge = places[10][:2], places[15][:2]
        if measure.type == RADIUS:
            end = shape.places[2][:2] if len(shape.places) > 2 and shape.places[2][:2] != edge else far
            return labels.RADIUS, [_point(place) for place in (far, edge, end)]
        middle = tuple((a + b) / 2 for a, b in zip(far, edge, strict=True))
        if "centre" in shape.points:
            middle = shape.points["centre"][:2]
        return labels.DIAMETER, [_point(place) for place in (middle, edge, far)]

    def dimension(self, kind, points, look, pen, layer, angle=0):
        figures = look.get("pen") or pen or Pen()
        values = {
            "font": letters.FONT,
            "zero": 0,
            "style": labels.METRES,
            "mark": labels.ARROW,
            "height": FIGURES,
            "width": 1,
            "space": 0.1,
            "gap": 0.4,
            "upright": 0.8,
        }
        values |= {key: value for key, value in look.items() if key in values}
        values |= {"angle": angle, "kind": kind, "count": 0, "points": points}
        others = {"figure": self.look(replace(figures, dashes=()), layer)}
        self.add("DIM3", self.look(pen or Pen(), layer), layer, others, **values)

    # Pens and types of line.

    def looks(self):
        """Gives the pens and the types of line that are wanted their numbers."""
        old = self.source
        self.pens = {number: look for number, look in enumerate(self.given_pens)}
        self.types = dict(enumerate(self.given_lines))
        fixed = {(0, False), (0, True)}  # the first of the lines is always a plain one
        if not self.pens_change:
            fixed = {(number, False) for number in self.pens} | {(number, True) for number in self.types}
        elif old:
            self.pens |= {pen["number"]: (rgb(pen["colour"]), round(pen["width"], 4)) for pen in old.of("PPEN")}
            for line in old.of("PLIN"):
                dashes = tuple(round(length, 4) for pair in line["dashes"][: line["count"]] for length in pair)
                self.types[line["number"]] = dashes
            for found in self.found:
                if isinstance(found, Chunk):
                    fixed |= _used(found.values)
        parts = [found[0] for found in self.found if not isinstance(found, Chunk)]
        if any(part.tag == "WALL" and part.values["openings"] for part in parts) or old:
            fixed |= {(1, False), (1, True), (3, True)}  # which the signs of doors and windows are drawn with
        looks = [look for part in parts for look in (part.look, *part.others.values()) if isinstance(look, tuple)]
        pens = Counter(look[:2] for look in looks)
        lines = Counter(look[2] for look in looks if len(look) > 2)
        held = {number for number, line in fixed if not line}
        self.pen_of = self.choose(pens, self.pens, held, len(self.given_pens), _pens_apart)
        held = {number for number, line in fixed if line}
        self.line_of = self.choose(lines, self.types, held, len(self.given_lines), _dashes_apart)
        if any(self.pens[number] != pen for pen, number in self.pen_of.items()):
            self.new.note(f"colour-changed: There are only {self.few} pens, so some lines have the nearest one")
        if any(_dashes_apart(self.types[number], dashes) > 1e-3 for dashes, number in self.line_of.items()):
            self.new.note(f"dash-changed: There are only {self.few} types of line, so some have the nearest one")

    def choose(self, wanted, known, fixed, most, apart):
        """A number for everything that's wanted, which changes the known ones that aren't fixed if it has to."""
        found = {look: number for number, look in reversed(known.items()) if look in wanted}
        free = [number for number in range(most) if number not in fixed and number not in found.values()]
        left = [look for look in wanted if look not in found]
        while left and free:
            # The ones that are most used, or least like the others, are best.
            there = [known[number] for number in {*fixed, *found.values()}]
            best = max(left, key=lambda look: min((apart(look, one) for one in there), default=1) * wanted[look] ** 0.5)
            found[best] = free.pop(0)
            known[found[best]] = best
            left.remove(best)
        places = {*fixed, *found.values()}
        return found | {look: min(places, key=lambda number: apart(look, known[number])) for look in left}

    def numbers_of(self, look):
        """The numbers of a pen and a type of line. Something painted doesn't need any."""
        if look == GUIDE:
            return GUIDE, 0
        return (self.pen_of[look[:2]], self.line_of[look[2]] if len(look) > 2 else 0) if look else (0, 0)

    def chunk(self, part, layer, group):
        values, painted = part.values, part.tag == "PAT2" and part.look is None
        pen, line = (0, PAINT_LINE) if painted else self.numbers_of(part.look)
        for name, look in part.others.items():
            values[f"{name}_pen"], values[f"{name}_line"] = self.numbers_of(look)
        if part.tag == "DIM3":
            values["count"] = len(values["points"])
        layer = layer if layer in self.new.layers else min(self.new.layers)
        return Chunk.made(part.tag, layer=layer, group=group, pen=pen, line=line, **values)

    def settings(self):
        layers = []
        old = (
            {chunk.values["number"]: chunk for chunk in self.source.settings if chunk.tag == "LAYR"}
            if self.source
            else {}
        )
        for number, layer in self.new.layers.items():
            if number in old and old[number].values["name"] == layer.name:
                layers.append(old[number])
                continue
            name = layer.name or f"Layer {number}"
            # The program doesn't show any but the first if they aren't in the background.
            back = old[number].values["background"] if number in old else int(number > 0)
            layers.append(Chunk.made("LAYR", number=number, name=name, background=back, unknown=[0, 0]))
        pens = []
        for number in range(PENS):
            colour, width = self.pens[number]
            name = self.names.get((colour, width)) or f"P{number + 1}"
            pens.append((name[:NAME], width, tuple(part / 255 for part in colour)))
        names = {dashes: name for name, dashes in settings.LINES}
        lines = [(names.get(self.types[n]) or f"LINE{n + 1}", self.types[n]) for n in range(LINES)]
        if not self.source:
            paper = tuple(part / 255 for part in self.new.paper or rgb(PAPER))
            return [*settings.start(self.scale, paper, pens, lines), *layers]
        found = []
        for chunk in self.source.settings:
            number = chunk.values.get("number")
            if chunk.tag == "PPEN" and number in self.pens:
                if (rgb(chunk.values["colour"]), round(chunk.values["width"], 4)) != self.pens[number]:
                    chunk = settings.pen(number, *pens[number])
            elif chunk.tag == "PLIN" and number in self.types:
                was = [length for pair in chunk.values["dashes"][: chunk.values["count"]] for length in pair]
                if tuple(round(length, 4) for length in was) != self.types[number]:
                    chunk = settings.line(number, *lines[number])
            if chunk.tag != "LAYR":
                found.append(chunk)
        return [*found, *layers]


def _used(values):
    """The pens and types of line that something in a file has, as pairs of a number and whether it's a line's."""
    names = ("pen", False), ("second_pen", False), ("figure_pen", False), ("line", True), ("second_line", True)
    return {(values[name], line) for name, line in names if values.get(name, PENS) < PENS}


def _pens_apart(one, other):
    """How unlike two pens are. One that's twice as wide is as far off as quite another colour."""
    return math.sqrt(distance(one[0], other[0])) + 100 * abs(math.log2(max(one[1], 0.05) / max(other[1], 0.05)))


def _dashes_apart(one, other):
    if len(one) != len(other):
        return 100 * (bool(one) != bool(other)) + 10 * abs(len(one) - len(other))
    return sum(abs(a - b) for a, b in zip(one, other, strict=True))


def _height_of(point):
    return point[2] if len(point) > 2 else 0


def _point(line, measured=(0, 0), length=0):
    return {
        "line": tuple(line[:2]),
        "measured": tuple(measured[:2]),
        "length": length,
        "altered": 0,
        "second": 0,
        "unknown": 0,
        "moved": (0, 0),
    }
