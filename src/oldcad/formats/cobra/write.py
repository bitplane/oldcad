"""Turns a general drawing into a 3D Studio object.

The program only has room for small ones: about 80 points and edges, and fewer if there are many faces. Curves
get rougher until they fit. If that isn't enough the faces go, as the edges alone give the same picture.
"""

import itertools
import math
import unicodedata
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.cobra import document as raw
from oldcad.formats.cobra.convert import BLACK, PAPER, PROGRAM, convert
from oldcad.formats.risccad.tables import FONT
from oldcad.model.shapes import Area, Line, Lines, Marker, Place, Text
from oldcad.model.solids import Mesh
from oldcad.shared import curves, lettering
from oldcad.shared.extent import points_of
from oldcad.shared.facing import is_deep
from oldcad.shared.simplify import Limits, at_real_size, simplify

MOST = 99  # points, edges or faces
MOST_CORNERS = 28  # of a face
LEAST = 9, 9, 9, 4  # that it makes room for. It stops with an error if that's 0
WEIGHTS = 18, 38, 24  # what points, edges and faces take up, apart from the corners
ROOM = 5000  # for all of it. The program lets you ask for 5600, and then has too little memory left to draw that
ROUGH = 300, 100, 30, 15  # times smaller than a drawing that the errors of its curves can be
SPECK = 1e-12  # times the size of a drawing, for what's only left over from sums
NO_FILLS = "Fills were left out, as faces only hide what's behind them"
FURTHEST = 1e37  # that BASIC can have
NAMES = [letter for letter in map(chr, range(33, 127)) if letter not in '",']  # which are between things in a file
NAMES.sort(key=lambda letter: (not letter.islower(), not letter.isupper(), not letter.isdigit(), letter))
NAMES += map(chr, range(0xA1, 0x100))


def _length(text):
    """How long a text is in the letters that are used for it, in widths of one."""
    font = lettering.KNOWN[FONT]
    return max(0, (len(text) - 1) * font.step + font.width) / font.width


LIMITS = Limits(
    program=PROGRAM,
    unit="",
    says_unit=False,
    shapes=(Area, Line, Lines, Marker, Text),
    palette=(BLACK, PAPER),
    paper=PAPER,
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
    holes=True,
    furthest=FURTHEST,
)


def write(original):
    """The bytes of an object, and notes on what it couldn't hold."""
    source = original.source if isinstance(original.source, (raw.Document, raw.Animation)) else None
    before = convert(source) if source else None
    if before and before == original and source.original:
        return source.original, []
    kept = {}
    if isinstance(source, raw.Document) and before.views == original.views and before.up == original.up:
        were = {item.id: item for item in before.objects}
        kept = {item.id: item.source for item in original.objects if were.get(item.id) == item}
    plain = at_real_size(original)
    own = isinstance(source, raw.Document) or any(view.turn not in (None, Place()) for view in original.views.values())
    size = None
    for rough in (None, *ROUGH):
        new = simplify(plain, LIMITS, size / rough if rough and size else None, same=kept)
        if size is None:
            size = _size(new)
        writer = _Writer(new, kept, own)
        found = writer.run()
        if _fits(found):
            break
    if not _fits(found) and _fits(replace(found, faces=[])) and found.edges:
        found.faces = []
        new.note(f"The faces were left out, as {PROGRAM} only has room for the edges")
    if not _fits(found):
        points, edges, *_ = found.counts
        new.note(f"{PROGRAM} only has room for about 80 points and edges, and this has {points} and {edges}")
    found.maxima = _maxima(found, source.maxima if isinstance(source, raw.Document) else raw.MAXIMA)
    if isinstance(source, raw.Animation):
        new.note("An animation that has changed is written as an object, with the pictures that show")
    if source and source.problem:
        new.note("What couldn't be read in the file was left out")
    return found.to_bytes(), new.notes


def _room(counts):
    return sum(count * weight for count, weight in zip(counts, WEIGHTS, strict=False)) + 2 * counts[2] * counts[3]


def _fits(found):
    most = _maxima(found, LEAST)
    return max(most[:3]) <= MOST and most[3] <= MOST_CORNERS and _room(most) <= ROOM


def _maxima(found, usual):
    """The most of each that there can be, which is what there is if the usual ones don't all fit."""
    counts = tuple(map(max, found.counts, LEAST))
    both = tuple(map(max, counts, usual))
    return both if _room(both) <= ROOM else counts


def _size(new):
    """How big everything is, whichever way it goes."""
    points = [_deep(point) for item in _every(new.objects) for shape in item.shapes for point in points_of(shape)]
    points = [point for point in points if all(map(math.isfinite, point))]
    return max((max(values) - min(values) for values in zip(*points, strict=True)), default=0)


def _every(items):
    for item in items:
        yield item
        yield from _every(item.children)


def _deep(point):
    return tuple(map(float, point if len(point) == 3 else (*point, 0)))


class _Writer:
    def __init__(self, new, kept, own):
        """Something of the program's own, or that says where it's seen from, stays as it lies."""
        self.new, self.kept = new, kept
        self.found = raw.Document()
        self.places = {}  # the number of the point at each place
        self.edges = set()
        self.names = iter(NAMES)
        self.used = set()
        shapes = [shape for item in _every(new.objects) if item.id not in kept for shape in item.shapes]
        # Something flat would lie on the ground, where the program only shows it from the side.
        self.flat = not own and not kept and not any(map(is_deep, shapes))
        self.standing = self.flat or new.up == "y"
        self.speck = _size(new) * SPECK

    def run(self):
        for source in self.kept.values():
            self.found.points += source.points
            self.found.edges += source.edges
            self.found.faces += source.faces
            self.edges |= set(map(frozenset, source.edges))
            self.used |= {point.name for point in source.points}
            for number, point in enumerate(source.points, 1):
                self.places.setdefault(_rounded(point.place), number)
        for item in _every(self.new.objects):
            if item.id not in self.kept:
                for shape in item.shapes:
                    self.shape(shape, item.layer if shape.layer is None else shape.layer)
        if not self.found.points:
            raise FormatError(f"There's nothing to draw, and {PROGRAM} can't have an empty file")
        if self.flat:
            self.new.note("It stands up, as the program looks at things from the front")
        return self.found

    def shape(self, shape, layer):
        if isinstance(shape, Mesh):
            self.mesh(shape, layer)
        elif isinstance(shape, Marker):
            for point in shape.points:
                self.point(point)
        elif isinstance(shape, Area):
            self.area(shape)
        elif self.new.rgb(shape.pen.colour, layer) == PAPER:
            self.new.note("Lines in the colour of the paper were left out")
        else:
            lines = shape.lines if isinstance(shape, Lines) else None
            if isinstance(shape, Text):
                lines = self.letters(shape)
            elif lines is None:
                lines = [[*shape.points, shape.points[0]] if shape.closed else shape.points]
            for points in lines:
                self.line([self.point(point) for point in points])

    def point(self, point):
        place = _deep(point)
        if not all(math.isfinite(value) and abs(value) <= FURTHEST for value in place):
            raise FormatError(f"Something is too far away for {PROGRAM}")
        if self.standing:
            x, y, z = place
            place = z, x, y
        place = _rounded(0 if abs(value) < self.speck else value for value in place)
        if place not in self.places:
            self.found.points.append(raw.Point(self.name(), place))
            self.places[place] = len(self.found.points)
        return self.places[place]

    def name(self):
        # The program can't open a drawing that has more points than there are names.
        name = next((letter for letter in self.names if letter not in self.used), "?")
        self.used.add(name)
        return name

    def line(self, numbers):
        for ends in itertools.pairwise(numbers):
            if ends[0] != ends[1] and frozenset(ends) not in self.edges:
                self.edges.add(frozenset(ends))
                self.found.edges.append(ends)

    def mesh(self, shape, layer):
        numbers = [self.point(shape.points[place]) for face in shape.faces for place in face]
        numbers = iter(numbers)
        bare = shape.pen is None or not any(map(any, shape.sides()))
        for face, sides in zip(shape.faces, shape.sides(), strict=True):
            corners = [next(numbers) for _ in face]
            for ends, side in zip(zip(corners, [*corners[1:], corners[0]], strict=True), sides, strict=True):
                if side or bare:
                    self.line(ends)
            self.face(corners)
        if shape.fill and self.new.rgb(shape.fill.colour, layer) != PAPER:
            self.new.note(NO_FILLS)

    def area(self, shape):
        edges = curves.boundaries(shape, self.new_size(shape))
        for edge in edges:
            corners = [self.point(point) for point in edge]
            self.line([*corners, corners[0]])
            if len(edges) == 1:
                self.face(corners)
        if len(edges) > 1:
            self.new.note("An area with holes became its edges, as a face can't have any")
        if shape.fill:
            self.new.note(NO_FILLS)

    def new_size(self, shape):
        points = [point[:2] for point in points_of(shape)]
        return max((max(values) - min(values) for values in zip(*points, strict=True)), default=0) / 1000 or 1

    def face(self, corners):
        corners = [corner for place, corner in enumerate(corners) if corner != corners[place - 1]]
        if len(corners) > MOST_CORNERS:
            self.new.note(f"A face with more than {MOST_CORNERS} corners became its edges")
        elif len(set(corners)) > 2:
            self.found.faces.append(corners)

    def letters(self, shape):
        known = lettering.KNOWN[FONT].letters
        plain = "".join(_nearest(letter, known) for letter in shape.text)
        if not plain.strip() or not shape.height:
            return []
        self.new.note(f"A text became lines, as {PROGRAM} has no others")
        if plain != shape.text:
            self.new.note("Some of the letters became the nearest ones that there are lines for")
        return lettering.lines(replace(shape, text=plain, font=FONT)).lines


def _rounded(place):
    """A point with the digits that BASIC keeps."""
    return tuple(float(raw.number_of(value)) for value in place)


def _nearest(letter, known):
    """The same letter if there's one, or else without its accent, or a question mark."""
    plain = unicodedata.normalize("NFKD", letter)[0]
    return next((one for one in (letter, plain) if one in known or one.isspace()), "?")
