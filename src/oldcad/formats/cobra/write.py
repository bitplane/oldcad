"""Turns a general drawing into a 3D Studio object.

The program only has room for small ones: about 80 points and edges, and fewer if there are many faces. Curves
get rougher until they fit. If that isn't enough the faces go, as the edges alone give the same picture.
"""

import itertools
import math
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.cobra import document as raw
from oldcad.formats.cobra.convert import BLACK, PAPER, PROGRAM, convert
from oldcad.model.shapes import Area, Line, Lines, Marker, Place, Text
from oldcad.model.solids import Mesh
from oldcad.shared import curves, lettering
from oldcad.shared.extent import points_of
from oldcad.shared.facing import is_deep
from oldcad.shared.fonts.risccad import FONT
from oldcad.shared.lettering import nearest
from oldcad.shared.simplify import Limits, simplify
from oldcad.shared.writer import Writer

MOST = 99  # points, edges or faces
MOST_CORNERS = 28  # of a face
LEAST = 9, 9, 9, 4  # that it makes room for. It stops with an error if that's 0
WEIGHTS = 18, 38, 24  # what points, edges and faces take up, apart from the corners
ROOM = 5000  # for all of it. The program lets you ask for 5600, and then has too little memory left to draw that
ROUGH = 300, 100, 30, 15  # times smaller than a drawing that the errors of its curves can be
SPECK = 1e-12  # times the size of a drawing, for what's only left over from sums
NO_FILLS = "fill-lost: Fills were left out, as faces only hide what's behind them"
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
    models=True,
    several=True,
    groups=True,
    holes=True,
    furthest=FURTHEST,
)


def write(original):
    """The bytes of an object, and notes on what it couldn't hold."""
    return _Writer(original).run()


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


class _Writer(Writer):
    limits, document = LIMITS, (raw.Document, raw.Animation)

    def convert(self, source):
        return convert(source)

    def stays(self):
        return bool(self.source.original)

    def as_it_was(self):
        return self.source.original

    def begin(self):
        """Something of the program's own, or that says where it's seen from, stays as it lies."""
        self.was = self.source if isinstance(self.source, raw.Document) else None
        views = self.original.views.values()
        self.own = bool(self.was) or any(view.turn not in (None, Place()) for view in views)

    def unchanged(self):
        before, original = self.before, self.original
        alike = self.was and before.views == original.views and before.up == original.up
        return super().unchanged() if alike else {}

    def simplified(self):
        plain, size = self.prepared(), None
        for rough in (None, *ROUGH):
            self.new = simplify(plain, self.limits, size / rough if rough and size else None, same=self.same)
            if size is None:
                size = _size(self.new)
            self.draw()
            if _fits(self.object):
                break
        return self.new

    def file(self):
        new, found = self.new, self.object
        if not _fits(found) and _fits(replace(found, faces=[])) and found.edges:
            found.faces = []
            new.note(f"solid-lost: The faces were left out, as {PROGRAM} only has room for the edges")
        if not _fits(found):
            points, edges, *_ = found.counts
            new.note(
                f"file-info: {PROGRAM} only has room for about 80 points and edges, and this has {points} and {edges}"
            )
        found.maxima = _maxima(found, self.was.maxima if self.was else raw.MAXIMA)
        if self.source and not self.was:
            new.note(
                "picture-changed: An animation that has changed is written as an object, with the pictures that show"
            )
        if self.source and self.source.problem:
            new.note("file-lost: What couldn't be read in the file was left out")
        return found.to_bytes()

    def draw(self):
        """Makes the object, which has what stays first."""
        new = self.new
        self.object = raw.Document()
        self.places = {}  # the number of the point at each place
        self.edges = set()
        self.names = iter(NAMES)
        self.used = set()
        shapes = [shape for item in _every(new.objects) if item.id not in self.same for shape in item.shapes]
        # Something flat would lie on the ground, where the program only shows it from the side.
        flat = not self.own and not self.same and not any(map(is_deep, shapes))
        self.standing = flat or new.up == "y"
        self.speck = _size(new) * SPECK
        for source in self.same.values():
            self.object.points += source.points
            self.object.edges += source.edges
            self.object.faces += source.faces
            self.edges |= set(map(frozenset, source.edges))
            self.used |= {point.name for point in source.points}
            for number, point in enumerate(source.points, 1):
                self.places.setdefault(_rounded(point.place), number)
        self.made(new.objects)
        if not self.object.points:
            raise FormatError(f"There's nothing to draw, and {PROGRAM} can't have an empty file")
        if flat:
            new.note("object-changed: It stands up, as the program looks at things from the front")

    def keep(self, item, layer):
        """It's there already."""

    def unseen(self, colour, layer):
        if self.new.rgb(colour, layer) != PAPER:
            return False
        self.new.note("colour-lost: Lines in the colour of the paper were left out")
        return True

    def marker(self, shape, layer):
        for point in shape.places:
            self.point(point)

    def point(self, point):
        place = _deep(point)
        if not all(math.isfinite(value) and abs(value) <= FURTHEST for value in place):
            raise FormatError(f"Something is too far away for {PROGRAM}")
        if self.standing:
            x, y, z = place
            place = z, x, y
        place = _rounded(0 if abs(value) < self.speck else value for value in place)
        if place not in self.places:
            self.object.points.append(raw.Point(self.name(), place))
            self.places[place] = len(self.object.points)
        return self.places[place]

    def name(self):
        # The program can't open a drawing that has more points than there are names.
        name = next((letter for letter in self.names if letter not in self.used), "?")
        self.used.add(name)
        return name

    def line(self, points, pen, layer):
        self.join([self.point(point) for point in points])

    def join(self, numbers):
        for ends in itertools.pairwise(numbers):
            if ends[0] != ends[1] and frozenset(ends) not in self.edges:
                self.edges.add(frozenset(ends))
                self.object.edges.append(ends)

    def path(self, shape, layer):
        if isinstance(shape, Mesh):
            self.mesh(shape, layer)
        else:
            super().path(shape, layer)

    def mesh(self, shape, layer):
        numbers = [self.point(shape.places[place]) for face in shape.faces for place in face]
        numbers = iter(numbers)
        bare = shape.pen is None or not any(map(any, shape.sides()))
        for face, sides in zip(shape.faces, shape.sides(), strict=True):
            corners = [next(numbers) for _ in face]
            for ends, side in zip(zip(corners, [*corners[1:], corners[0]], strict=True), sides, strict=True):
                if side or bare:
                    self.join(ends)
            self.face(corners)
        if shape.fill and self.new.rgb(shape.fill.colour, layer) != PAPER:
            self.new.note(NO_FILLS)

    def area(self, shape, layer):
        edges = curves.boundaries(shape, self.new_size(shape))
        for edge in edges:
            corners = [self.point(point) for point in edge]
            self.join([*corners, corners[0]])
            if len(edges) == 1:
                self.face(corners)
        if len(edges) > 1:
            self.new.note("fill-changed: An area with holes became its edges, as a face can't have any")
        if shape.fill:
            self.new.note(NO_FILLS)

    def new_size(self, shape):
        points = [point[:2] for point in points_of(shape)]
        return max((max(values) - min(values) for values in zip(*points, strict=True)), default=0) / 1000 or 1

    def face(self, corners):
        corners = [corner for place, corner in enumerate(corners) if corner != corners[place - 1]]
        if len(corners) > MOST_CORNERS:
            self.new.note(f"solid-changed: A face with more than {MOST_CORNERS} corners became its edges")
        elif len(set(corners)) > 2:
            self.object.faces.append(corners)

    def text(self, shape, layer):
        known = lettering.KNOWN[FONT].letters
        plain = "".join(nearest(letter, known) for letter in shape.text)
        if not plain.strip():
            return
        self.new.note(f"text-changed: A text became lines, as {PROGRAM} has no others")
        if plain != shape.text:
            self.new.note("text-changed: Some of the letters became the nearest ones that there are lines for")
        self.lines(lettering.lines(replace(shape, text=plain, font=FONT)), layer)


def _rounded(place):
    """A point with the digits that BASIC keeps."""
    return tuple(float(raw.number_of(value)) for value in place)
