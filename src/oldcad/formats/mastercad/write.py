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
from oldcad.shared.simplify import FINENESS, Limits, at_real_size, simplify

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
    source = original.source if isinstance(original.source, (raw.Document, raw.PrintFile)) else None
    before = convert(source) if source else None
    if before and before == original:
        return source.to_bytes(), []
    kept = {}
    if before and before.unit == original.unit and before.layers == original.layers and before.views == original.views:
        were = {item.id: item for item in before.objects}
        kept = {item.id: item.source for item in original.objects if were.get(item.id) == item}
    plain = at_real_size(original)
    if isinstance(source, raw.PrintFile):
        new = _simpler(plain, PRINTED, kept, source)
        return _printed(new, source, kept), new.notes
    taken = {item.id: item for item in before.objects} if before else {}
    new = _simpler(plain, LIMITS, kept, source)
    elements = _Writer(new, kept, taken).run()
    if _too_many(elements) and any(note.error for note in new.notes):
        # Rounder curves than the program can open are no use.
        size = _size([point for item in new.objects for shape in _shapes(item) for point in points_of(shape)])
        new = _simpler(plain, LIMITS, kept, source, size / ROUGH or None)
        elements = _Writer(new, kept, taken).run()
    if _too_many(elements):
        new.note(
            f"file-info: {PROGRAM} only opens about {MOST_ELEMENTS} lines and faces or {MOST_POINTS} points, "
            f"and this has {len(elements)} and {_points(elements)}"
        )
    return raw.Document(elements).to_bytes(), new.notes


def _points(elements):
    return sum(len(element.points) for element in elements)


def _too_many(elements):
    return len(elements) > MOST_ELEMENTS or _points(elements) > MOST_POINTS


def _simpler(plain, limits, kept, source, tolerance=None):
    """The drawing with only what the program has, apart from what came from its own file."""
    new = simplify(plain, limits, tolerance, same=kept)
    changed = [(shape, item) for item in new.objects if item.id not in kept for shape in _shapes(item)]
    if any(
        getattr(shape, "pen", None) and _darkness(new.rgb(shape.pen.colour, item.layer)) < 1 for shape, item in changed
    ):
        new.note("colour-changed: Every line is black")
    if any(len(getattr(shape, "boundaries", ())) > 1 for item in plain.everything() for shape in item.shapes):
        new.note("fill-changed: There's a line from the edge of an area to each hole in it")
    if source and source.problem:
        new.note("file-lost: What couldn't be read in the file was left out")
    return new


def _printed(new, source, kept):
    """A print file for the same page. Whatever isn't on that is left out, as the program does."""
    lines, size = [], source.zoom / 1000
    for item in new.objects:
        if item.id in kept:
            lines.append(kept[item.id])
            continue
        for points in _strokes(item, new):
            for ends in itertools.pairwise(point[:2] for point in points):
                found = _clipped(ends, [length * size for length in PAGE])
                if found != ends:
                    new.note("object-lost: What isn't on the page was left out")
                if found:
                    lines.append(
                        tuple(
                            round(length * source.zoom - value * raw.PRINT_STEPS)
                            for point in found
                            for value, length in zip(point, raw.PAGE, strict=True)
                        )
                    )
    return raw.PrintFile(source.zoom, lines).to_bytes()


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


def _strokes(item, new):
    """All the lines in an object, and in the ones that are in it."""
    for shape in _shapes(item):
        if isinstance(shape, Text):
            yield from _letters(shape, new)
        else:
            yield from _lines(shape)


def _shapes(item):
    left = [item]
    while left:
        item = left.pop()
        yield from item.shapes
        left += reversed(item.children)


def _lines(shape):
    if isinstance(shape, Lines):
        return shape.lines
    return [[*shape.places, shape.places[0]]] if shape.closed else [shape.places]


def _letters(shape, new):
    """The lines of a text, which is all that the program makes of one too."""
    known = lettering.KNOWN[FONT].letters
    plain = "".join(nearest(letter, known) for letter in shape.text)
    if not plain.strip() or not shape.height:
        return []
    new.note("text-changed: A text became lines, as Master CAD has no others")
    if plain != shape.text:
        new.note("text-changed: Some of the letters became the nearest ones that there are lines for")
    return lettering.lines(replace(shape, text=plain, font=FONT)).lines


class _Writer:
    def __init__(self, new, kept, taken):
        self.new, self.kept = new, kept
        self.taken = taken  # the objects that were in the file

    def run(self):
        self.found = []  # elements with their points in metres
        same = set()
        number = max(self.taken, default=0)
        for item in self.new.objects:
            if item.id in self.kept:
                same |= set(map(id, self.kept[item.id]))
                self.found += self.kept[item.id]
                continue
            if item.id in self.taken:
                own = item.id - 1
            else:
                own, number = number, number + 1
            for shape in _shapes(item):
                self.found += self.elements(shape, item, own)
        place = self.fitted([element for element in self.found if id(element) not in same], bool(same))
        return [element if id(element) in same else self.in_steps(element, *place) for element in self.found]

    # Shapes.

    def elements(self, shape, item, number):
        if isinstance(shape, Mesh):
            return self.mesh(shape, item, number)
        if isinstance(shape, Area):
            shade, size = self.shade(shape.fill, item), _size(points_of(shape))
            edges = curves.boundaries(shape, size / FINENESS or 1)
            pieces = [piece for edge in edges for piece in self.cut_up([_deep(point) for point in edge])]
            return [raw.Element(_closed(piece), raw.FLAT, shade, number) for piece in pieces if len(piece) > 2]
        lines = _letters(shape, self.new) if isinstance(shape, Text) else _lines(shape)
        pairs = ([_deep(a), _deep(b)] for points in lines for a, b in itertools.pairwise(points))
        return [raw.Element(pair, raw.FLAT, raw.NO_SHADE, number) for pair in pairs]

    def cut_up(self, corners):
        """A flat face in parts that the program can show."""
        if len(corners) < MOST_CORNERS:
            return [corners]
        self.new.note(f"solid-changed: A face with more than {MOST_CORNERS} corners was cut up")
        return geometry.cut_up(corners, MOST_CORNERS - 1)

    def mesh(self, shape, item, number):
        if shape.pen is None or shape.smooth or shape.hidden:
            self.new.note("solid-changed: Every side of a face has a line, as the program doesn't leave any out")
        shade, found = self.shade(shape.fill, item), []
        for face in shape.faces:
            corners = [_deep(shape.places[place]) for place in face]
            if len(corners) < 3:
                continue
            for piece in self.cut_up(corners):
                wall = _wall(piece)
                if wall:
                    kind = raw.FLAT if item.id in self.taken and item.word == SOLID else raw.WALL
                    found.append(raw.Element(wall, kind, shade, number))
                else:
                    found.append(raw.Element(piece if len(piece) < 5 else _closed(piece), raw.FLAT, shade, number))
        return found

    def shade(self, fill, item):
        """The nearest of the eight shades, or none if nothing is known about it."""
        if fill is None:
            return raw.NO_SHADE
        if item.id in self.taken:
            for shade in {element.shade for element in self.taken[item.id].source}:
                if tables.FILLS[shade] == fill:
                    return shade
        if fill == tables.FILLS[raw.NO_SHADE]:
            return raw.NO_SHADE
        self.new.note("fill-changed: Fills became shades of grey, which only show in the 3-D part of the program")
        cover = 0.5 if fill.shade else 0.25 if ruling.is_ruled(fill) else fill.cover
        dark = _darkness(self.new.rgb(fill.colour, item.layer))
        behind = _darkness(self.new.rgb(fill.back, item.layer)) if fill.back else 0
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
