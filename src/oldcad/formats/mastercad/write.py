"""Turns a general drawing into a Master CAD model, or into a print file if it came from one.

Whatever came from one and hasn't changed keeps its bytes. All that the program has is lines and flat faces in space.
"""

import itertools
import math
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.mastercad import document as raw
from oldcad.formats.mastercad import tables
from oldcad.formats.mastercad.convert import PAGE, PROGRAM, SOLID, convert
from oldcad.model.shapes import Area, Line, Lines, Text
from oldcad.model.solids import Mesh
from oldcad.shared import curves, geometry, lettering, ruling
from oldcad.shared.extent import points_of
from oldcad.shared.fonts.risccad import FONT
from oldcad.shared.lettering import nearest
from oldcad.shared.simplify import FINENESS, Limits
from oldcad.shared.writer import Writer

MOST_CORNERS = 1000  # of a face, which is the most that the program was seen to fill
MOST_ELEMENTS = 2900  # the program stops reading a little after this many, without a word, on a computer with 4 MB
MOST_POINTS = 9900  # and after this many points
FURTHEST = 1500  # metres from 0, as the program can stop at things that are much further off its screen
SMALLEST = 1  # metre across a drawing, so that it has enough steps to look right
ROUGH = 300  # times smaller than a drawing that the errors of its curves are, if it has too many lines otherwise
CLOSE = 1e-9


def _length(text):
    """How long a text is in the letters that are used for it, in widths of one."""
    font = lettering.KNOWN[FONT]
    return max(0, (len(text) - 1) * font.step + font.width) / font.width


LIMITS = Limits(
    program=PROGRAM,
    unit="m",
    shapes=(Area, Line, Lines, Text),
    paper=tables.PAPER,
    layers=65536,  # which aren't in the file
    first_layer=0,
    layer_name=0,
    hides_layers=False,
    letters="latin-1",
    length_of=_length,
    slants=True,
    mirrored_text=True,
    heights=True,
    several=True,
    groups=True,
)
PRINTED = replace(LIMITS, shapes=(Line, Lines, Text), heights=False)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    return (_Page if isinstance(original.source, raw.PrintFile) else _Model)(original).run()


def _points(elements):
    return sum(len(element.points) for element in elements)


def _too_many(elements):
    return len(elements) > MOST_ELEMENTS or _points(elements) > MOST_POINTS


def _clipped(ends, page):
    """The part of a line that's on the page, or None."""
    (x, y), there = ends
    first, last = 0, 1
    for start, way, most in zip((x, y), (there[0] - x, there[1] - y), page, strict=True):
        if not way:
            if not -CLOSE <= start <= most + CLOSE:
                return None
            continue
        near, far = sorted(((-CLOSE - start) / way, (most + CLOSE - start) / way))
        first, last = max(first, near), min(last, far)
    if first > last:
        return None
    if (first, last) == (0, 1):
        return ends
    return tuple((x + (there[0] - x) * part, y + (there[1] - y) * part) for part in (first, last))


class _Writer(Writer):
    """What models and print files have in common, which is lines."""

    def convert(self, source):
        return convert(source)

    def unchanged(self):
        about = ("unit", "layers", "views")
        alike = all(getattr(self.before, name) == getattr(self.original, name) for name in about)
        return super().unchanged() if alike else {}

    def simplified(self):
        new = super().simplified()
        changed = [(shape, item) for item in new.objects if item.id not in self.same for shape in _shapes(item)]
        if any(
            getattr(shape, "pen", None) and _darkness(new.rgb(shape.pen.colour, item.layer)) < 1
            for shape, item in changed
        ):
            new.note("colour-changed: Every line is black")
        every = self.original.everything()
        if any(len(getattr(shape, "boundaries", ())) > 1 for item in every for shape in item.shapes):
            new.note("fill-changed: There's a line from the edge of an area to each hole in it")
        if self.source and self.source.problem:
            new.note("file-lost: What couldn't be read in the file was left out")
        return new

    def text(self, shape, layer):
        """The lines of a text, which is all that the program makes of one too."""
        known = lettering.KNOWN[FONT].letters
        plain = "".join(nearest(letter, known) for letter in shape.text)
        if not plain.strip():
            return
        self.new.note("text-changed: A text became lines, as Master CAD has no others")
        if plain != shape.text:
            self.new.note("text-changed: Some of the letters became the nearest ones that there are lines for")
        for points in lettering.lines(replace(shape, text=plain, font=FONT)).lines:
            self.line(points, shape.pen, layer)


def _shapes(item):
    yield from item.shapes
    for child in item.children:
        yield from _shapes(child)


class _Page(_Writer):
    """A print file for the same page. Whatever isn't on that is left out, as the program does."""

    limits, document = PRINTED, raw.PrintFile

    def file(self):
        return raw.PrintFile(self.source.zoom, self.made(self.new.objects)).to_bytes()

    def line(self, points, pen, layer):
        zoom = self.source.zoom
        for ends in itertools.pairwise(point[:2] for point in points):
            found = _clipped(ends, [length * zoom / 1000 for length in PAGE])
            if found != ends:
                self.new.note("object-lost: What isn't on the page was left out")
            if found:
                pairs = ((value, length) for point in found for value, length in zip(point, raw.PAGE, strict=True))
                self.found.append(tuple(round(length * zoom - value * raw.PRINT_STEPS) for value, length in pairs))


class _Model(_Writer):
    limits, document = LIMITS, raw.Document

    def file(self):
        self.taken = {item.id: item for item in self.before.objects} if self.before else {}  # what was in the file
        elements = self.elements()
        if _too_many(elements) and any(note.error for note in self.new.notes):
            # Rounder curves than the program can open are no use.
            size = _size([point for item in self.new.objects for shape in _shapes(item) for point in points_of(shape)])
            self.tolerance = size / ROUGH or None
            self.new = self.simplified()
            elements = self.elements()
        if _too_many(elements):
            self.new.note(
                f"file-info: {PROGRAM} only opens about {MOST_ELEMENTS} lines and faces or {MOST_POINTS} points, "
                f"and this has {len(elements)} and {_points(elements)}"
            )
        return raw.Document(elements).to_bytes()

    def elements(self):
        self.last = max(self.taken, default=0)
        found = self.made(self.new.objects)  # with their points in metres, apart from what stays as it was
        same = {id(element) for item in self.new.objects for element in self.same.get(item.id, ())}
        place = self.fitted([element for element in found if id(element) not in same], bool(same))
        return [element if id(element) in same else self.in_steps(element, *place) for element in found]

    def keep(self, item, layer):
        self.found += self.same[item.id]

    def put(self, item, layer=None):
        if not self.deep and item.id not in self.same:
            self.item = item
            if item.id in self.taken:
                self.number = item.id - 1
            else:
                self.number, self.last = self.last, self.last + 1
        super().put(item, layer)

    # Shapes.

    def add(self, points, kind, shade):
        self.found.append(raw.Element(points, kind, shade, self.number))

    def line(self, points, pen, layer):
        for a, b in itertools.pairwise(points):
            self.add([_deep(a), _deep(b)], raw.FLAT, raw.NO_SHADE)

    def area(self, shape, layer):
        shade, size = self.shade(shape.fill, layer), _size(points_of(shape))
        for edge in curves.boundaries(shape, size / FINENESS or 1):
            for piece in self.cut_up([_deep(point) for point in edge]):
                if len(piece) > 2:
                    self.add(_closed(piece), raw.FLAT, shade)

    def path(self, shape, layer):
        if isinstance(shape, Mesh):
            self.mesh(shape, layer)
        else:
            super().path(shape, layer)

    def cut_up(self, corners):
        """A flat face in parts that the program can show."""
        if len(corners) < MOST_CORNERS:
            return [corners]
        self.new.note(f"solid-changed: A face with more than {MOST_CORNERS} corners was cut up")
        return geometry.cut_up(corners, MOST_CORNERS - 1)

    def mesh(self, shape, layer):
        if shape.pen is None or shape.smooth or shape.hidden:
            self.new.note("solid-changed: Every side of a face has a line, as the program doesn't leave any out")
        shade = self.shade(shape.fill, layer)
        flat = self.item.id in self.taken and self.item.word == SOLID
        for face in shape.faces:
            corners = [_deep(shape.places[place]) for place in face]
            if len(corners) < 3:
                continue
            for piece in self.cut_up(corners):
                wall = _wall(piece)
                if wall:
                    self.add(wall, raw.FLAT if flat else raw.WALL, shade)
                else:
                    self.add(piece if len(piece) < 5 else _closed(piece), raw.FLAT, shade)

    def shade(self, fill, layer):
        """The nearest of the eight shades, or none if nothing is known about it."""
        if fill is None:
            return raw.NO_SHADE
        if self.item.id in self.taken:
            for shade in {element.shade for element in self.taken[self.item.id].source}:
                if tables.FILLS[shade] == fill:
                    return shade
        if fill == tables.FILLS[raw.NO_SHADE]:
            return raw.NO_SHADE
        self.new.note("fill-changed: Fills became shades of grey, which only show in the 3-D part of the program")
        cover = 0.5 if fill.shade else 0.25 if ruling.is_ruled(fill) else fill.cover
        dark = _darkness(self.new.rgb(fill.colour, layer))
        behind = _darkness(self.new.rgb(fill.back, layer)) if fill.back else 0
        dark = cover * dark + (1 - cover) * behind
        shades = [shade for shade in raw.SHADES if shade < 0]
        return min(shades, key=lambda shade: abs(dark - _cover(tables.FILLS[shade])))

    # Sizes.

    def fitted(self, elements, fixed):
        """What to make everything bigger by, and what to move to 0, so that the program can hold and show it."""
        points = [point for element in elements for point in element.points]
        if not points:
            return 1, (0, 0, 0)
        if not all(math.isfinite(value) for point in points for value in point):
            raise FormatError("Something is at a place that isn't a number")
        ends = [(min(values), max(values)) for values in zip(*points, strict=True)]
        reach, across = max(abs(value) for pair in ends for value in pair), max(high - low for low, high in ends)
        if fixed:
            if reach > FURTHEST:
                raise FormatError(f"Something is too far away for {PROGRAM}")
            return 1, (0, 0, 0)
        middle = (0, 0, 0)
        if reach > FURTHEST and reach > across:
            self.new.note(
                f"place-changed: Everything was moved to the middle, as {PROGRAM} can't show things so far away"
            )
            middle = tuple((low + high) / 2 for low, high in ends)
            reach = across / 2
        size = 1
        while reach * size > FURTHEST:
            size /= 10
        if size < 1:
            self.new.note(
                f"scale-changed: Everything is {round(1 / size)} times smaller, as {PROGRAM} can't show things so far away"
            )
        elif across:
            while across * size < SMALLEST and reach * size * 10 <= FURTHEST:
                size *= 10
            if size > 1:
                self.new.note(
                    f"scale-changed: Everything is {size} times bigger, as {PROGRAM} only keeps half millimetres"
                )
        return size, middle

    def in_steps(self, element, size, middle):
        points = [
            tuple(round((value - start) * size * raw.STEPS) for value, start in zip(point, middle, strict=True))
            for point in element.points
        ]
        return replace(element, points=points)


def _size(points):
    return max((max(values) - min(values) for values in zip(*(point[:2] for point in points), strict=True)), default=0)


def _deep(point):
    return tuple(map(float, point if len(point) == 3 else (*point, 0)))


def _closed(points):
    """A flat polygon ends where it starts, in the program's own files."""
    return points if points[0] == points[-1] else [*points, points[0]]


def _wall(points):
    """A face between two upright sides, from the top of one of them as the program has it. Or None if it isn't one."""
    if len(points) != 4:
        return None
    for turn in range(8):
        way = points[::-1] if turn % 2 else points
        a, b, c, d = found = way[turn // 2 :] + way[: turn // 2]
        if a[:2] == d[:2] and b[:2] == c[:2] and a[:2] != b[:2] and a[2] > d[2] and b[2] > c[2]:
            return found
    return None


def _darkness(rgb):
    red, green, blue = rgb or (0, 0, 0)
    return 1 - (0.299 * red + 0.587 * green + 0.114 * blue) / 255


def _cover(fill):
    return 0 if fill.colour == tables.WHITE else fill.cover
