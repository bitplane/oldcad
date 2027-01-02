"""Turns a general drawing into a NorthCAD-3D file.

All that the program has is straight lines in space, between points that are whole numbers up to 7000 from the
middle. A line that came from there and hasn't changed stays as it is. A new drawing is made as big as fits on the
screen, and is seen from above if it's flat.
"""

import itertools
import math
from collections import Counter
from dataclasses import dataclass, replace

from oldcad.errors import FormatError
from oldcad.formats.northcad import document as raw
from oldcad.formats.northcad import tables
from oldcad.formats.northcad.convert import PROGRAM, convert, facing
from oldcad.formats.northcad.document import Document, Settings
from oldcad.model.shapes import BY_LAYER, Area, Fill, Line, Marker, Place, Text
from oldcad.model.solids import Mesh
from oldcad.shared import curves, geometry, lettering
from oldcad.shared.colours import distance
from oldcad.shared.facing import has_depth, way_to_face
from oldcad.shared.fonts.autosketch import FONTS
from oldcad.shared.lettering import nearest
from oldcad.shared.simplify import Limits, at_real_size, simplify

MOST_LINES = 3000
ACROSS, UP = 2800, 2400  # from the middle of the screen, so that a new drawing doesn't touch its edges
LEAST = 500  # across, for a drawing that's already in whole numbers to stay the size that it is
STEPS = 1, 2, 3, 4, 5, 6, 8  # and ten times each of those and so on, that it can get bigger or smaller by
SPREAD = 30  # how many powers of ten
WIDE = 50  # units, for a line to be shown as both of its edges
COARSER = 1000, 300, 100  # how many times smaller than the drawing the errors of a curve can be, if it has to be so
TURNED = 0.02  # how far from the way that it was seen a view can be without a note
LETTERS = FONTS["romans"]
ALIKE = str.maketrans(
    {"×": "x", "–": "-", "—": "-", "‘": "'", "’": "'", "“": '"', "”": '"', "ø": "o", "Ø": "O", "µ": "u", "ß": "ss"}
)
_FONT = lettering.KNOWN[LETTERS]
# The program's frame and menus use the last three colours, so those are the last to change.
SLOTS = range(1, raw.COLOURS)

LIMITS = Limits(
    program=PROGRAM,
    unit="",
    shapes=(Line, Area, Marker, Text, Mesh),
    fills=(Fill(),),  # which are only shown by their edges, but the lines of a hatch are lines
    palette=tables.COLOURS,
    layers=65536,  # which only matter for their colours
    first_layer=0,
    layer_name=0,
    hides_layers=False,
    letters="utf-8",
    line_spacing=True,
    slants=True,
    mirrored_text=True,
    underlines=True,
    wide_lines=True,
    heights=True,
    holes=True,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    if before and before == original and not source.problem:
        return source.to_bytes(), []
    if before and before.unit != original.unit:
        before = None
    return _Writer(original, before).run()


@dataclass
class _Stroke:
    """One line, whose ends are in the drawing's unit until they've been put where they go."""

    ends: tuple
    rgb: tuple
    kept: raw.Line | None = None  # what it was in the file, if it's from there


class _Writer:
    def __init__(self, original, before):
        self.original, self.before = original, before
        were = {item.id: item for item in before.objects} if before else {}
        self.same = {item.id for item in original.objects if item.visible and were.get(item.id) == item}
        self.seen = list(original.walk())
        self.flat = not any(map(has_depth, self.seen))
        self.across = 0  # how big the drawing is
        self.scale = 1  # how much bigger it gets

    def run(self):
        strokes = self.simple()
        settings = self.view(self.before.source.settings if self.before else Settings())
        if not self.before:
            strokes = self.placed(strokes, facing(settings.rotation, settings.tip))
        strokes = self.whole(strokes)
        if len(strokes) > MOST_LINES:
            raise FormatError(f"{PROGRAM} can only have {MOST_LINES} lines, and this needs {len(strokes)}")
        settings, numbers = self.colours(settings, strokes)
        settings = replace(settings, has_lines=int(bool(strokes)))
        lines, points = [], []
        for stroke, number in zip(strokes, numbers, strict=True):
            points += stroke.ends
            ends = len(points) - 1, len(points)
            lines.append(
                replace(stroke.kept, first=ends[0], second=ends[1]) if stroke.kept else raw.Line(*ends, number)
            )
        document = Document(settings, lines, points)
        if self.before:
            names = self.before.source.names
            document.names = [*names, *document.names[len(names) :]]
            if self.before.source.surfaces:
                self.new.note("object-lost: What comes after the points isn't known, and was left out")
        return document.to_bytes(), self.new.notes

    # What there is, as lines.

    def simple(self):
        """Every line, with curves that are only as smooth as there's room for."""
        plain = at_real_size(self.original)
        # Without a sheet, everything stays where it really is, and only the view is turned.
        way = None if plain.front else Place()
        limits = replace(LIMITS, paper=tables.nearest(plain.paper))
        self.new = simplify(plain, limits, same=self.same, facing=way)
        strokes = self.strokes()
        size = _size([stroke.ends for stroke in strokes])
        for parts in COARSER:
            if len(strokes) <= MOST_LINES or not size:
                break
            self.new = simplify(plain, limits, size / parts, self.same, way)
            strokes = self.strokes()
        if self.new.unit:
            self.new.note("unit-lost: The file doesn't say what unit its numbers are in")
        return strokes

    def strokes(self):
        found = []
        self.across = _size(_points(shape) for item in self.new.objects for shape in item.shapes)
        for item in self.new.objects:
            if item.id in self.same:
                ends = tuple(self.before.source.ends(item.source))
                found.append(_Stroke(ends, item.shapes[0].pen.colour.rgb, item.source))
                continue
            for shape in item.shapes:
                layer = item.layer if shape.layer is None else shape.layer
                for points, colour in self.lines(shape):
                    rgb = self.colour(colour, layer if layer in self.new.layers else min(self.new.layers))
                    points = [(*point, 0)[:3] for point in points]
                    points = [point for point in points if all(map(math.isfinite, point))]
                    moving = [pair for pair in itertools.pairwise(points) if pair[0] != pair[1]]
                    # Something with no size is still a dot.
                    pairs = moving or [(point, point) for point in points[:1]]
                    found += [_Stroke(pair, rgb) for pair in pairs]
        return found

    def colour(self, colour, layer):
        """One of the program's own colours, which isn't the paper's if it was another."""
        rgb = self.new.rgb(colour, layer)
        near = rgb and tables.nearest(rgb)
        if near and (near != self.new.paper or rgb == near):
            return near
        return max(tables.COLOURS, key=lambda other: distance(other, self.new.paper))

    def lines(self, shape):
        """The points along each line of a shape, and its colour."""
        if isinstance(shape, Text):
            return [(points, shape.pen.colour) for points in self.text(shape)]
        if isinstance(shape, Mesh):
            return self.solid(shape)
        if isinstance(shape, Area):
            return self.area(shape)
        if isinstance(shape, Marker):
            if shape.kind == "point":
                return [([point], BY_LAYER) for point in shape.places]
            self.new.note("marker-lost: A mark for the screen was left out")
            return []
        return [(points, shape.pen.colour) for points in self.thin(curves.flatten(shape, 0), shape.pen)]

    def thin(self, points, pen):
        """A line without a width, or both edges of one that's so wide that they'd show."""
        if not pen.width:
            return [points]
        level = len({(*point, 0)[2] for point in points}) == 1
        edge = geometry.widen([point[:2] for point in points], pen.width) if level and self.shows(pen.width) else []
        if not edge:
            self.new.note("width-changed: A wide line became a thin one")
            return [points]
        self.new.note("width-changed: A wide line became its edges")
        return [[(*point, *points[0][2:]) for point in edge]]

    def shows(self, width):
        """Whether something can be told from a line, when the drawing is as big as it gets."""
        return width * (1 if self.before else 2 * ACROSS / (self.across or 1)) > WIDE

    def area(self, shape):
        pen = shape.pen
        if not pen and self.new.rgb(shape.fill.colour) == self.new.paper:
            self.new.note("fill-info: An area that's the colour of the paper doesn't hide what's behind it")
            return []
        self.new.note("fill-lost: An area isn't filled, and only has its edges")
        found = []
        for points in curves.strokes(shape if pen else replace(shape, open=False), 0):
            found += self.thin(points, pen) if pen else [points]
        return [(points, pen.colour if pen else shape.fill.colour) for points in found]

    def solid(self, shape):
        look = shape.pen or shape.fill
        if shape.fill:
            self.new.note("fill-info: A solid only has its edges, and doesn't hide what's behind it")
        # Something that's round all over has no edges, so it gets the ones between its flat sides.
        edges = shape.edges or replace(shape, smooth=0, hidden=[]).edges
        return [(edge, look.colour) for edge in edges] if look else []

    def text(self, shape):
        plain = "".join(nearest(letter, _FONT.letters) for letter in shape.text.translate(ALIKE))
        if not plain.strip() or not shape.height:
            return []
        if plain != shape.text:
            self.new.note("text-changed: Some of the letters became the nearest ones that there are lines for")
        self.new.note("text-changed: A text became lines, as the program has no others")
        width = shape.width or shape.height * _FONT.width / _FONT.height
        return lettering.lines(replace(shape, text=plain, font=LETTERS, width=width)).lines

    # Where it goes.

    def view(self, settings):
        """The settings with the way that a drawing is seen."""
        views = self.original.views
        if self.before and self.before.views == views:
            return settings
        turn = next((view.turn for view in views.values() if view.turn and view.open), None)
        if self.original.front:
            turn = None  # as what's written is the sheet
        turn = turn or (None if self.flat or self.original.front else way_to_face(self.original, self.seen)) or Place()
        if turn.eye:
            self.new.note("solid-changed: The program doesn't have perspective")
        rotation, tip = _angles(turn)
        there = facing(rotation, tip)
        if any(math.dist(_way(a), b) > TURNED for a, b in zip(_axes(turn), _axes(there), strict=True)):
            self.new.note("place-changed: It's seen from another side")
        plane = raw.TOP_BOTTOM if tip % 180 == 90 else raw.FRONT_BACK
        return replace(settings, rotation=rotation, tip=tip, plane=plane)

    def placed(self, strokes, turn):
        """The lines of a new drawing at a size that fits on the screen, and moved to the middle if they have to be."""
        points = [point for stroke in strokes for point in stroke.ends]
        if not points:
            return strokes
        if _fits(points, turn, 1, raw.ALL, raw.ALL) and _whole(points) and _size([points]) >= LEAST:
            return strokes
        middle = _middle(points)
        around = [tuple(a - b for a, b in zip(point, middle, strict=True)) for point in points]
        sizes = [step * 10**power for power in range(SPREAD) for step in STEPS]
        size = next((1 / one for one in sizes if _fits(around, turn, 1 / one)), None)
        if size is None:
            raise FormatError(f"Something is too far away for {PROGRAM}")
        if size == 1 and _size([points]):
            size = next((one for one in reversed(sizes) if _fits(around, turn, one)), 1)
        if size > 1:
            self.new.note(f"scale-changed: It's {size:g} times bigger, as the program only has whole numbers")
        elif size < 1:
            self.new.note(f"scale-changed: It's {1 / size:g} times smaller, to fit on the screen")
        move = (0, 0, 0)
        if not _fits(points, turn, size):
            move = tuple(-round(value * size) for value in middle)
            self.new.note(
                "place-changed: It was moved to the middle, as the program can't have anything far from there"
            )
        self.scale = size
        return [
            replace(
                stroke,
                ends=tuple(
                    tuple(value * size + away for value, away in zip(point, move, strict=True)) for point in stroke.ends
                ),
            )
            for stroke in strokes
        ]

    def whole(self, strokes):
        """The lines between whole numbers, in the order that the file has those, and each of them once."""
        found, known, tiny, error = [], set(), [], 0
        for stroke in strokes:
            if stroke.kept:
                found.append(stroke)
                continue
            if any(abs(value) >= raw.FURTHEST + 0.5 for point in stroke.ends for value in point):
                self.new.note("object-lost: Something was too far away for the program, and was left out")
                continue
            ends = tuple(tuple(math.floor(value + 0.5) for value in point) for point in stroke.ends)
            error = max(error, *(math.dist(a, b) for a, b in zip(ends, stroke.ends, strict=True)))
            look = min(ends), max(ends), stroke.rgb
            if look in known:
                continue
            known.add(look)
            made = replace(stroke, ends=tuple((x, z, -y) for x, y, z in ends))
            (tiny if ends[0] == ends[1] else found).append(made)
        # What's too small for a line is a dot, unless there's a line there.
        there = {(point, stroke.rgb) for stroke in found for point in stroke.ends}
        found += [stroke for stroke in tiny if (stroke.ends[0], stroke.rgb) not in there]
        if error > 1e-6:
            self.new.note("scale-changed: Places are at the nearest whole numbers", error / self.scale)
        return found

    # Colours.

    def colours(self, settings, strokes):
        """The settings with a palette that has the colours of the lines, and the number of each line's colour."""
        base = self.original.palette if self.before else ()
        palette = list(tables.shown(settings.palette))
        if len(base) == raw.COLOURS and base != self.before.palette:
            palette = [palette[0], *(tables.nearest(rgb) for rgb in base[1:])]
        taken = {stroke.kept.colour for stroke in strokes if stroke.kept}
        numbers = {}
        paper, background = self.new.paper, settings.background
        if self.before and self.original.paper == self.before.paper:
            taken.add(background)
            numbers[palette[background]] = background
        count = Counter(stroke.rgb for stroke in strokes if not stroke.kept)
        wanted = [paper, *(rgb for rgb, _ in count.most_common() if rgb != paper)]
        wanted = [rgb for rgb in wanted if rgb not in numbers]
        for rgb in wanted:
            if rgb in palette:
                numbers[rgb] = palette.index(rgb)
        taken |= set(numbers.values())
        for rgb in wanted:
            if rgb in numbers:
                continue
            free = next((number for number in SLOTS if number not in taken), None)
            if free is None:
                # Nothing that could be seen gets the colour of the paper.
                others = [number for number in range(raw.COLOURS) if rgb == paper or palette[number] != paper]
                free = min(others, key=lambda number: distance(palette[number], rgb))
                self.new.note(
                    f"colour-changed: There are only {raw.COLOURS} colours, so some became the nearest of those"
                )
            else:
                palette[free] = rgb
                taken.add(free)
            numbers[rgb] = free
        stored = [tables.COLOURS.index(rgb) for rgb in palette[1:]]
        settings = replace(settings, palette=tuple(stored), background=numbers[paper])
        return settings, [stroke.kept.colour if stroke.kept else numbers[stroke.rgb] for stroke in strokes]


def _points(shape):
    points = [shape.position] if isinstance(shape, Text) else getattr(shape, "places", ())
    if isinstance(shape, Area):
        points = [point for edge in shape.boundaries for point in curves.flatten(edge, math.inf)]
    return [(*point, 0)[:3] for point in points]


def _size(lists):
    """The longest way across some points."""
    points = [point for points in lists for point in points if all(map(math.isfinite, point))]
    return max((max(values) - min(values) for values in zip(*points, strict=True)), default=0)


def _middle(points):
    return tuple((min(values) + max(values)) / 2 for values in zip(*points, strict=True))


def _whole(points):
    return all(float(value).is_integer() for point in points for value in point)


def _fits(points, turn, size, wide=ACROSS, high=UP):
    """Whether everything is on the screen, and in the space that the program has."""
    if any(abs(value) * size > raw.FURTHEST - 1 for point in points for value in point):
        return False
    seen = (turn.point(point) for point in points)
    return all(abs(x) * size <= wide and abs(y) * size <= high for x, y, _ in seen)


def _axes(turn):
    """Which way is to the right, up and towards you."""
    return tuple(zip(turn.x, turn.y, turn.z, strict=True))


def _way(axis):
    size = math.hypot(*axis) or 1
    return tuple(value / size for value in axis)


def _angles(turn):
    """The rotation and tip that are nearest to a view, in whole degrees."""
    right, up, towards = map(_way, _axes(turn))
    if abs(right[2]) > TURNED:
        # It's leaning over, which the program can't do, so it's only seen from the same side.
        level = math.hypot(*towards[:2])
        right = (-towards[1] / level, towards[0] / level, 0) if level > TURNED else (1, 0, 0)
        up = (0, 0, level)
    rotation = math.degrees(math.atan2(right[1], right[0]))
    return round(rotation) % 360, round(math.degrees(math.atan2(towards[2], up[2]))) % 360
