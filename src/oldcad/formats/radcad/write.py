"""Turns a general drawing into a Rad CAD file.

The program has white lines on a black screen, and nothing else. Whatever came from there and hasn't changed keeps its
bytes. A drawing from elsewhere is made as big as the screen.
"""

import math
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.radcad import document as raw
from oldcad.formats.radcad.convert import BLACK, OTHER, PROGRAM, WHITE, convert, faces
from oldcad.formats.radcad.document import Document, Record
from oldcad.model import drawing
from oldcad.model.shapes import Area, Fill, Line, Marker, Text
from oldcad.model.solids import Mesh
from oldcad.shared import curves, geometry, lettering
from oldcad.shared.extent import millimetre, points_of
from oldcad.shared.facing import has_depth, way_to_face
from oldcad.shared.fonts.mcad import FONT
from oldcad.shared.lettering import nearest
from oldcad.shared.simplify import Limits, at_real_size, simplify

SCREEN = 10, 27, 629, 445  # the left, top, right and bottom of where a new drawing goes, inside the program's frame
MOST_POINTS = 2000  # in one object. Its own stop at 32K
MEMORY = 330000  # bytes that the program has for objects. It was full at 360000, and a real PC could have less
SPARE = 112  # more bytes that it needs for each of them
HOPELESS = 30  # times too much, which can't be made to fit
LEVELS = 4  # of less and less detail, to make the rest fit
SAME = 0.01  # dots between two ends that meet
TINY = 0.5  # dots. Something smaller is a point
WIDE = 3  # dots, for a line that shows as both of its edges
CLOSEST = 4  # dots between the lines of a hatch, or for a dash and a gap
MOST_DASHES = 400  # in one line
MOST_HATCHING = 1000  # lines in one area
SMALL = 3  # dots, for what can go if there's too much
READABLE = 6  # dots, for the height of a text
COARSE = 1000  # times smaller than the drawing that the errors of a curve are, if there's too much
FONT_WIDTH = lettering.KNOWN[FONT].width

LIMITS = Limits(
    program="Rad CAD",
    unit="",
    shapes=(Area, Line, Marker, Text),
    styles=None,
    fills=(Fill(),),
    keeps_fill=lambda fill: True,  # as what it becomes is worked out here
    paper=BLACK,
    layers=1 << 16,  # which are only for their colours
    first_layer=0,
    layer_name=0,
    hides_layers=False,
    letters="latin-1",
    length_of=lambda text: lettering.KNOWN[FONT].starts(text)[1] / FONT_WIDTH,
    line_spacing=True,
    points=MOST_POINTS,
    slants=True,
    mirrored_text=True,
    underlines=True,
    wide_lines=True,
    heights=True,
    several=True,
    holes=True,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    if before and before == original:
        return source.to_bytes(), []
    if before and before.unit != original.unit:
        source = before = None
    were = {item.id: item for item in before.objects} if before else {}
    same = {item.id for item in original.objects if were.get(item.id) == item}
    shown, pairs = _with_others(original)
    for level in range(LEVELS):
        writer = _Writer(shown, same, pairs, source, level)
        records = writer.run()
        needed = _memory(records)
        if records and needed <= MEMORY or not level and not records:
            break
        if needed > HOPELESS * MEMORY or level == LEVELS - 1:
            raise FormatError("There's more in the drawing than Rad CAD has memory for")
    if not records:
        raise FormatError("There's nothing in the drawing that Rad CAD can have, and it can't open an empty one")
    rest = source.rest if source and not source.problem else b""
    return Document(source.down if source else raw.DOWN[0], records, rest).to_bytes(), writer.new.notes


def _memory(records):
    states = (state for record in records for state in (record, record.other) if state)
    return sum(len(state.data) + SPARE for state in states)


def _with_others(original):
    """The drawing with the other positions of its objects showing, and the number of each by that of its object."""
    objects, pairs = [], {}
    for item in original.objects:
        last = objects[-1] if objects else None
        if item.word == OTHER and not item.visible and last and last.visible and last.id not in pairs.values():
            pairs[last.id] = item.id
            item = replace(item, visible=True)
        objects.append(item)
    return replace(original, objects=objects), pairs


def _facing(original):
    """How to turn a drawing that has some depth, or None if it's flat or isn't all turned the same way."""
    seen = list(original.walk())
    if original.sheet and original.views or not any(map(has_depth, seen)):
        return None
    turns = []
    for found in seen:
        view = original.views.get(found.view)
        turn = view.turn if view else None
        if turn not in turns:
            turns.append(turn)
    return None if len(turns) > 1 else turns[0] or way_to_face(original, seen)


class _Writer:
    """Makes the objects. Each level has less detail than the one before, for when there's too much."""

    def __init__(self, original, same, pairs, source, level):
        self.same, self.pairs, self.level = same, pairs, level
        facing = _facing(original)
        limits = LIMITS if facing else replace(LIMITS, heights=False)
        self.new = simplify(at_real_size(original), limits, same=same, facing=facing)
        self.millimetre = millimetre(original)
        self.stays = source is not None or original.program == PROGRAM and not original.unit
        self.size, self.left, self.top = 1, 0, source.down if source else raw.DOWN[0]
        if not self.stays:
            self.fit()
            if level > 1:
                tolerance = self.across / COARSE or None
                self.new = simplify(at_real_size(original), limits, tolerance, same, facing)
        if len({item.layer for item in self.new.objects}) > 1:
            self.new.note("layer-lost: Rad CAD doesn't have layers")

    def crowded(self, text):
        self.new.note(f"{text}, as there's too much for the program's memory")

    def fit(self):
        """Make the drawing as big as the screen."""
        boxes = []
        for item in self.new.objects:
            for shape in item.shapes:
                points = [point for line in _letters(shape) for point in line] if isinstance(shape, Text) else None
                points = points_of(shape) if points is None else points
                points = [point[:2] for point in points if all(map(math.isfinite, point))]
                if points:
                    xs, ys = zip(*points, strict=True)
                    boxes.append((min(xs), min(ys), max(xs), max(ys)))
        low_x, low_y, high_x, high_y = geometry.without_strays(boxes)[0] if boxes else (0, 0, 0, 0)
        left, top, right, bottom = SCREEN
        wide, high = high_x - low_x, high_y - low_y
        self.across = max(wide, high)
        sizes = [room / length for room, length in ((right - left, wide), (bottom - top, high)) if length > 0]
        self.size = min(sizes, default=1)
        if not (0 < self.size < math.inf and self.across < math.inf):
            raise FormatError("The sizes in the drawing are too small or too big for Rad CAD")
        self.left = (left + right) / 2 - (low_x + high_x) / 2 * self.size
        self.top = (top + bottom) / 2 + (low_y + high_y) / 2 * self.size
        if self.new.unit in drawing.UNITS:
            self.new.note(f"unit-changed: Rad CAD has no units. Here, {self.size:.4g} dots are 1 {self.new.unit}")

    def at(self, point):
        """Where a point goes on the screen."""
        x, y, z = point if len(point) == 3 else (*point, 0)
        return x * self.size + self.left, self.top - y * self.size, z * self.size

    def run(self):
        found = {item.id: self.records(item) for item in self.new.objects}
        others = set(self.pairs.values())
        records, loose = [], []
        for item in self.new.objects:
            if item.id in others:
                continue
            mine, other = found[item.id], found.get(self.pairs.get(item.id), [])
            if len(mine) == 1 and len(other) == 1:
                records.append(mine[0].beside(other[0]))
                continue
            if other:
                self.new.note(
                    "object-changed: An object doesn't have its other position, as one of them became several objects"
                )
            if self.level and item.id not in self.same:
                self.crowded("line-changed: Lines that meet were joined")
                loose += [record for record in mine if record.kind in (raw.LINE, raw.OUTLINE)]
                mine = [record for record in mine if record.kind not in (raw.LINE, raw.OUTLINE)]
            records += [record.beside(None) for record in mine]
        return records + [_record(points) for points in _joined([record.points for record in loose])]

    def records(self, item):
        if item.id in self.same:
            return [item.source]
        self.made, self.lines = [], []
        for shape in item.shapes:
            self.layer = item.layer if shape.layer is None else shape.layer
            self.shape(shape)
        lines = _joined(self.lines) if len(self.lines) > 1 else self.lines
        return self.made + [_record(points) for points in lines]

    def shape(self, shape):
        if isinstance(shape, Marker):
            points = [self.at(point) for point in shape.points]
            if shape.kind != "point":
                self.new.note("marker-lost: A mark for the screen was left out")
            elif self.fits(points):
                self.made += [Record.made(raw.POINTS, part) for part in _parts(points, MOST_POINTS)]
        elif isinstance(shape, Text):
            self.text(shape)
        elif isinstance(shape, Area):
            self.area(shape)
        elif self.shows((shape.pen or shape.fill).colour):
            if isinstance(shape, Mesh):
                self.solid(shape)
            else:
                self.line(shape)

    def shows(self, colour):
        """Whether something can be seen, as all that the program has is white."""
        layer = self.layer if self.layer in self.new.layers else min(self.new.layers)
        rgb = self.new.rgb(colour, layer) or WHITE
        if tuple(rgb) == BLACK:
            self.new.note("colour-lost: Something that's the colour of the paper was left out")
            return False
        if tuple(rgb) != WHITE:
            self.new.note("colour-changed: A colour became white, as Rad CAD has no others")
        return True

    def fits(self, points):
        if all(abs(value) < raw.FURTHEST for point in points for value in point):
            return True
        self.new.note("object-lost: Something was too far away for the screen, and was left out")
        return False

    def add(self, points):
        """A line through some points of the drawing."""
        points = [self.at(point) for point in points]
        if not points or not self.fits(points):
            return
        size = max(max(values) - min(values) for values in zip(*points, strict=True))
        if self.level > 2 and size < SMALL:
            self.crowded("object-lost: Something tiny was left out")
            return
        if size < TINY:
            self.made.append(Record.made(raw.POINTS, points[:1]))
            return
        kept = points[:1]
        for point in points[1:]:
            if point != kept[-1] and (self.level < 2 or point is points[-1] or math.dist(point, kept[-1]) > 2 * TINY):
                kept.append(point)
        points = kept
        self.lines += _parts(points, MOST_POINTS, 1)

    def line(self, shape):
        points, pen = list(shape.points), shape.pen
        if shape.closed and points[0] != points[-1]:
            points.append(points[0])
        if pen.width * self.size > WIDE:
            self.new.note("width-changed: A wide line became its edges")
            edge = geometry.widen([point[:2] for point in points], pen.width)
            if edge:
                self.add(edge)
                return
        elif pen.width:
            self.new.note("width-changed: A wide line became a thin one")
        for part in self.dashes([points], pen.dashes) if any(pen.dashes) else [points]:
            self.add(part)

    def dashes(self, lines, pattern):
        """Each dash as a line of its own, if they'd be long enough to see."""
        if self.level > 1:
            self.crowded("line-changed: A line with dashes became a whole one")
            return lines
        pattern = pattern * 2 if len(pattern) % 2 else pattern
        found = geometry.split_dashes(lines, pattern, MOST_DASHES)
        if sum(pattern) * self.size / (len(pattern) / 2) < CLOSEST or found is lines:
            self.new.note("dash-changed: A line with small dashes became a whole one")
            return lines
        self.new.note("dash-changed: The dashes of a line became lines of their own")
        return found

    def area(self, shape):
        """The edges of an area, and the lines on it. All white, it'd hide everything that's drawn on top of it."""
        fill = shape.fill
        colours = [fill.colour, fill.back, shape.pen and shape.pen.colour]
        if not any(self.shows(colour) for colour in colours if colour):
            return
        edges = [edge for edge in curves.boundaries(shape, self.new_tolerance()) if edge]
        for edge in edges:
            self.add(edge if shape.open and shape.pen else [*edge, edge[0]])
        if not fill.lines and not fill.marks:
            self.new.note("fill-changed: A filled area became its edges")
            return
        if self.level > 1:
            self.crowded("fill-lost: An area lost its hatching")
            return
        edges = [[point[:2] for point in edge] for edge in edges if not any(z for _, _, *up in edge for z in up)]
        lines, least = [], CLOSEST / self.size
        if edges:
            for angle, spacing in fill.lines:
                wanted = spacing * self.millimetre
                if wanted < least:
                    self.new.note("fill-changed: The lines of a hatch are further apart")
                lines += geometry.hatch_lines(edges, max(wanted, least), angle, geometry.MOST_CORNERS)
            if fill.marks:
                size = max(self.millimetre, least / (fill.spacing or 1))
                lines += geometry.repeated_marks(edges, fill.marks, size, geometry.MOST_CORNERS)
        if not 0 < len(lines) <= MOST_HATCHING:
            self.new.note("fill-lost: An area lost its hatching")
            return
        for line in lines:
            self.add(line)

    def new_tolerance(self):
        """How far the corners of an area can be from its curves, in the drawing."""
        return TINY / 2 / self.size

    def solid(self, shape):
        """A 3D shape if it's an outline that was spun, or else the lines of its edges."""
        if shape.fill:
            self.new.note("solid-changed: You can see through a solid")
        found = _copies(shape)
        if found and len(found[0]) <= MOST_POINTS:
            points = [self.at(point) for point in found[0]]
            if self.fits(points):
                self.made.append(Record.made(raw.SPUN, points, found[1]))
            return
        edges = shape.edges
        if self.level > 2:
            self.crowded("line-lost: The tiny lines of a solid were left out")
            edges = [ends for ends in edges if math.dist(*ends) * self.size > SMALL]
        for line in _joined(edges, 0):
            self.add(line)

    def text(self, shape):
        if not shape.text.strip() or not shape.height or not self.shows(shape.pen.colour):
            return
        if self.level > 2:
            self.crowded("A text was left out")
            return
        self.new.note("text-changed: A text became lines, as Rad CAD has no others")
        if shape.height * self.size < READABLE:
            self.new.note("text-changed: A text is too small to read on the screen")
        if _plain(shape.text) != shape.text:
            self.new.note("text-changed: Some of the letters became the nearest ones that there are lines for")
        for points in _letters(shape):
            self.add(points)


def _record(points):
    return Record.made(raw.LINE if len(points) == 2 else raw.OUTLINE, points)


def _parts(points, most, shared=0):
    """The points in lists that aren't too long, which can have points at their ends in common."""
    return [points[start : start + most] for start in range(0, max(1, len(points) - shared), most - shared)]


def _copies(mesh):
    """The points of a mesh that's an outline copied round a line, and how many are in each copy, or None."""
    if mesh.smooth or mesh.hidden or not mesh.faces or len(mesh.faces[0]) != 4:
        return None
    count, per = len(mesh.points), mesh.faces[0][3]
    if per < 2 or count % per:
        return None
    for closed in (False, True):
        if mesh.faces == faces(count // per, per, closed):
            if not closed:
                return mesh.points, per
            copies = (mesh.points[start : start + per] for start in range(0, count, per))
            return [point for copy in copies for point in (*copy, copy[0])], per + 1
    return None


def _joined(lines, near=SAME):
    """The same lines, with the ones that meet at their ends made into one. They're lists of points."""
    size = 1 / near if near else 0

    def key(point):
        return tuple(round(value * size) for value in point) if size else point

    ends = {}
    for number, line in enumerate(lines):
        for point in (line[0], line[-1]):
            ends.setdefault(key(point), []).append(number)
    left = set(range(len(lines)))

    def after(point):
        """A line that starts or ends at a point, going away from it."""
        there = ends[key(point)]
        while there:
            number = there.pop()
            if number in left:
                left.remove(number)
                line = lines[number]
                return line if key(line[0]) == key(point) else line[::-1]
        return None

    found = []
    # A line that starts where an odd number of them meet has to end there anyway.
    odd = {point for point, there in ends.items() if len(there) % 2}
    for number in sorted(
        range(len(lines)), key=lambda number: not {key(lines[number][0]), key(lines[number][-1])} & odd
    ):
        if number not in left:
            continue
        left.remove(number)
        line = lines[number]
        joined = list(line if key(line[0]) in odd or key(line[-1]) not in odd else line[::-1])
        while len(joined) < MOST_POINTS and (more := after(joined[-1])):
            joined += more[1:]
        found += _parts(joined, MOST_POINTS, 1)
    return found


def _letters(shape):
    """The lines of a text."""
    plain = _plain(shape.text)
    width = shape.width or shape.height * FONT_WIDTH / lettering.KNOWN[FONT].height
    if not plain.strip():
        return []
    return lettering.lines(replace(shape, text=plain, font=FONT, width=width)).lines


def _plain(text):
    letters = lettering.KNOWN[FONT].letters
    return "".join(nearest(letter, letters) for letter in text)
