"""Turns a general drawing into an Easymodel file, which only has triangles.

Lines and the letters of texts are thin strips, or thin rods if the drawing has some depth. Whatever came from
Easymodel keeps its place, and its pictures if it still has the same faces. Everything else is made to fit in the
views that the program starts with, as it can only show a small part of space.
"""

import itertools
import math
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.easymodel import document as raw
from oldcad.formats.easymodel.convert import PAPER, PROGRAM, SHINES, convert, looks
from oldcad.formats.easymodel.document import Document, Face, Record
from oldcad.model.shapes import Area, Fill, Line, Lines, Text
from oldcad.model.solids import Mesh
from oldcad.shared import curves, geometry, lettering, pixels, textures, triangles
from oldcad.shared.fonts import mcad
from oldcad.shared.hiding import normal_of
from oldcad.shared.lettering import nearest
from oldcad.shared.simplify import Limits, at_real_size, simplify

MIDDLE = 450, -370, 370  # of the program's views
ROOM = 400, 270, 270  # that's in all of them
SMALL = 0.25  # of the room, for a drawing that has to be made bigger
STEPS = 1, 1.5, 2, 3, 4, 5, 6, 8, 10  # times a power of ten, for how much bigger or smaller
LAYER = 1  # how much nearer a flat thing is than what it covers, as the program only looks at whole units
CELL = 4  # units across each square that's looked at, to know what covers what
MOST_DASHES = 20000
MOST_FACES = 100000  # which is about what the program was tried with
FURTHEST = 1e6
_FONT = lettering.KNOWN[mcad.FONT]

LIMITS = Limits(
    program=PROGRAM,
    unit="",
    says_unit=False,
    shapes=(Line, Lines, Area, Text, Mesh),
    styles=None,
    weights=tuple(range(1, 11)),
    fills=(Fill(),),
    paper=PAPER,
    layers=65536,  # which only matter for their colours
    layer_name=0,
    hides_layers=False,
    letters="latin-1",
    length_of=lambda text: max(0, (len(text) - 1) * mcad.STEP + mcad.WIDTH) / mcad.WIDTH,
    slants=True,
    mirrored_text=True,
    wide_lines=True,
    heights=True,
    models=True,
    several=True,
    groups=True,
    holes=True,
    furthest=FURTHEST,
    keeps_fill=lambda fill: fill.shine is not None,
    textures=lambda shape: textures.is_linked(shape) and bool(pixels.size_of(shape.fill.texture.data)),
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    if before and before == original:
        return source.data, []
    same = set()
    if before:
        were = {item.id: item for item in before.objects}
        if before.views == original.views:
            same = {item.id for item in original.objects if were.get(item.id) == item}
    new = simplify(at_real_size(original), LIMITS, same=same)
    return _Writer(original, new, same, source).run()


class _Writer:
    def __init__(self, original, new, same, source):
        self.original, self.new, self.same, self.source = original, new, same, source
        self.sources = {item.id: item.source for item in original.objects} if source else {}
        self.size, self.move = 1, (0, 0, 0)
        self.deep = False
        self.pictures = list(source.pictures) if source else []  # the names of their files
        self.tops = {}  # how near the nearest flat thing in each square is, and its colour

    def run(self):
        items = [(item, [] if item.id in self.same else self.parts(item, item.layer)) for item in self.new.objects]
        shapes = [shape for _, parts in items for shape, _ in parts]
        self.fit([point for shape in shapes for point in _corners(shape)])
        groups = []
        for item, parts in items:
            faces = item.source if item.id in self.same else self.again(item) or self.faces(parts)
            if faces:
                groups.append(faces)
        if sum(map(len, groups)) > MOST_FACES:
            raise FormatError(f"Easymodel was only tried with {MOST_FACES} triangles, and this needs more")
        return self.document(groups).to_bytes(), self.new.notes

    def document(self, groups):
        faces, records = [], []
        for number, group in enumerate(groups):
            # The program can have the numbers of pictures in an object that was saved without them.
            faces += [replace(face, number=number) for face in group]
            records.append(self.record(group, len(faces) - len(group), number))
        if not faces:
            self.new.note("object-info: There's nothing in it that can be seen")
        alone = bool(self.source and self.source.alone)
        return Document(faces, [] if alone else records, self.pictures, alone)

    def record(self, group, first, number):
        """An object, which is as it was if its faces are."""
        last = first + len(group) - 1
        words = raw.words_for(group[0].colour)
        if self.source and group[0].number < len(self.source.records):
            old = self.source.records[group[0].number]
            if group == self.source.faces[old.first : old.last + 1]:
                return replace(old, first=first, last=last)
            words = old.words  # which is the colour that it was made with, whatever it is now
        places = list(zip(*(corner for face in group for corner in face.corners), strict=True))
        least, most = tuple(map(min, places)), tuple(map(max, places))
        middle = tuple((a + b) / 2 for a, b in zip(least, most, strict=True))
        return Record(first, last, int(any(face.selected for face in group)), least, most, middle, words)

    # What's in each object, with its layer, before it's made to fit.

    def parts(self, item, layer):
        layer = layer if item.layer is None else item.layer
        found = []
        for shape in item.shapes:
            on = layer if shape.layer is None else shape.layer
            if isinstance(shape, Text):
                shape = self.text(shape)
            elif isinstance(shape, Mesh):
                shape = self.mesh(shape)
            if isinstance(shape, Area) and shape.pen:
                edges = curves.strokes(shape, 0)
                edges = [edge if shape.open else [*edge, edge[0]] for edge in edges if edge]
                found += [(replace(shape, pen=None), on), (Lines(edges, shape.pen), on)]
            elif shape:
                found.append((shape, on))
        return found + [part for child in item.children for part in self.parts(child, layer)]

    def text(self, shape):
        plain = "".join(nearest(letter, _FONT.letters) for letter in shape.text)
        if not plain.strip() or not shape.height:
            return None
        if plain != shape.text:
            self.new.note("text-changed: Some of the letters became the nearest ones that there are lines for")
        self.new.note("text-changed: A text became thin strips in the shape of its letters")
        width = shape.width or shape.height * _FONT.width / _FONT.height
        return lettering.lines(replace(shape, text=plain, font=mcad.FONT, width=width))

    def mesh(self, shape):
        if shape.fill:
            if shape.pen:
                self.new.note("solid-changed: A solid lost the lines along its edges, and only has its faces")
            return shape
        return Lines(shape.edges, shape.pen) if shape.pen else None

    def fit(self, points):
        """Work out how to put everything in the middle of the program's views."""
        self.deep = any(len(point) == 3 and point[2] for point in points)
        if self.source or not points:
            self.deep = self.deep or bool(self.source)
            return
        sides = list(zip(*((*point, 0)[:3] for point in points), strict=True))
        across = [max(side) - min(side) for side in sides]
        full = max(length / room for length, room in zip(across, ROOM, strict=True))
        if full and not SMALL <= full <= 1:
            bigger = full < 1
            times = _round_number(1 / full if bigger else full, up=not bigger)
            self.size = times if bigger else 1 / times
            self.new.note(
                f"scale-changed: It's {times:.10g} times {'bigger' if bigger else 'smaller'}, to fit in the program's views"
            )
        middle = [(max(side) + min(side)) / 2 * self.size for side in sides]
        self.move = tuple(a - b for a, b in zip(MIDDLE, middle, strict=True))

    def put(self, point):
        """Where a point goes, still with Y going up."""
        return tuple(value * self.size + move for value, move in zip((*point, 0)[:3], self.move, strict=True))

    # The triangles of each shape.

    def rgb(self, shape, layer):
        look = shape.fill if isinstance(shape, (Area, Mesh)) else shape.pen
        return self.new.rgb(look.colour, layer) or (0, 0, 0)

    def again(self, item):
        """The same faces as an object had, with their pictures, if they've only moved or have other colours."""
        faces = self.sources.get(item.id)
        if not faces or item.children or not all(isinstance(shape, Mesh) and shape.fill for shape in item.shapes):
            return None
        groups = looks(faces)
        if [len(places) for places in groups] != [len(shape.faces) for shape in item.shapes]:
            return None
        if any(len(face) != 3 for shape in item.shapes for face in shape.faces):
            return None
        found = list(faces)
        for places, shape in zip(groups, item.shapes, strict=True):
            colour = tuple(self.rgb(shape, item.layer if shape.layer is None else shape.layer))
            light = _light(shape.fill)
            # A picture hides the colour that's in the file, so nobody can have changed that.
            hidden = bool(shape.fill.texture and shape.fill.texture.data and colour == textures.WHITE.rgb)
            for place, face in zip(places, shape.faces, strict=True):
                corners = [_down((*shape.points[number], 0)[:3]) for number in reversed(face)]
                found[place] = replace(
                    faces[place], corners=corners, colour=faces[place].colour if hidden else colour, light=light
                )
        return found

    def faces(self, parts):
        found = []
        for shape, layer in parts:
            colour = tuple(self.rgb(shape, layer))
            if isinstance(shape, Mesh):
                smooth, light = bool(shape.smooth), _light(shape.fill)
                picture = self.picture(shape.fill.texture) if shape.fill.texture else 0
                corners, spots = self.solid(shape)
                if picture and colour != textures.WHITE.rgb:
                    self.new.note("colour-changed: A picture that had a colour over it has only its own")
                colour = textures.tinted(shape.fill, colour)
            else:
                picture, spots = 0, None
                corners = self.area(shape) if isinstance(shape, Area) else self.lines(shape)
                corners = corners if self.deep else self.over(corners, colour)
                smooth, light = False, raw.NO_LIGHT
            size = pixels.size_of(shape.fill.texture.data) if picture else None
            for number, three in enumerate(corners):
                if normal_of(three):
                    face = Face([_down(point) for point in reversed(three)], colour, 0, smooth, light=light)
                    if picture and spots[number]:
                        face.picture = picture
                        face.places = [(x * size[0], (1 - y) * size[1]) for x, y in reversed(spots[number])]
                    found.append(face)
                if len(found) > MOST_FACES:
                    return found
        return found

    def over(self, faces, colour):
        """Some flat triangles, moved nearer than whatever they cover that has another colour."""
        squares = set()
        for three in faces:
            (left, right), (low, high) = (
                (math.floor(min(side) / CELL), math.floor(max(side) / CELL))
                for side in list(zip(*three, strict=True))[:2]
            )
            squares.update(itertools.product(range(left, right + 1), range(low, high + 1)))
        below = [self.tops[square] for square in squares if square in self.tops]
        up = max((height + LAYER * (other != colour) for height, other in below), default=0)
        for square in squares:
            self.tops[square] = up, colour
        return [[(x, y, z + up) for x, y, z in three] for three in faces]

    def picture(self, texture):
        """The number of a picture, which is 0 if it can't have one."""
        name = texture.name if texture.name in self.pictures else textures.file_name(texture)
        if name not in self.pictures:
            if not name or len(name.encode("latin-1", "replace")) >= raw.NAME:
                self.new.note(textures.LOST)
                return 0
            self.new.note(textures.LINKED)
            self.pictures.append(name)
        return self.pictures.index(name) + 1

    def solid(self, shape):
        points = [self.put(point) for point in shape.points]
        found, spots = [], []
        for number, face in enumerate(shape.faces):
            corners = [points[place] for place in face]
            own = shape.on_texture[number] if number < len(shape.on_texture) else []
            spot = textures.spot_finder(corners, own) if own else None
            threes = _three_each(corners)
            found += threes
            spots += [list(map(spot, three)) if spot else [] for three in threes]
        # It's dark if its faces look inwards.
        way = -1 if _volume(found) < 0 else 1
        return [three[::way] for three in found], [own[::way] for own in spots]

    def area(self, shape):
        edges = [edge for edge in curves.boundaries(shape, 0) if len(edge) > 2]
        if not edges:
            return []
        edges = [[self.put(point) for point in edge] for edge in edges]
        heights = {point[2] for edge in edges for point in edge}
        if len(heights) > 1:
            return _three_each(geometry.join_holes(edges))
        if len(edges) == 1 and _is_convex(edges[0]):
            return [_upwards(three) for three in _three_each(edges[0])]
        pieces = triangles.pieces([[point[:2] for point in edge] for edge in edges])
        if pieces is None:
            self.new.note("fill-lost: An area that's too complicated was left out")
            return []
        (height,) = heights
        pieces = [[(*point, height) for point in piece] for piece in pieces]
        return [_upwards(three) for piece in pieces for three in _three_each(piece)]

    def lines(self, shape):
        pen = shape.pen
        lines = shape.lines if isinstance(shape, Lines) else curves.strokes(shape, 0)
        if pen.dashes and not self.deep:
            lines = geometry.split_dashes(lines, pen.dashes, MOST_DASHES)
        elif pen.dashes:
            lines = geometry.split_dashes([[(*p, 0)[:3] for p in line] for line in lines], pen.dashes, MOST_DASHES)
        width = max(1, pen.width * self.size or pen.weight)
        found = []
        for line in lines:
            points = [self.put(point) for point in line]
            points = [a for a, b in zip(points, [None, *points], strict=False) if a != b]
            if len(points) < 2:
                x, y, z = points[0] if points else self.put((0, 0))
                points = [(x - width / 2, y, z), (x + width / 2, y, z)] if points else []
            if self.deep:
                found += [three for a, b in itertools.pairwise(points) for three in _rod(a, b, width)]
            elif points:
                found += _strip(points, width)
            if len(found) > MOST_FACES:
                break
        self.new.note(
            "width-changed: A line became a thin strip" if not self.deep else "width-changed: A line became a thin rod"
        )
        return found


def _round_number(value, up):
    """The nearest of the steps that isn't less than a number, or isn't more."""
    power = 10.0 ** math.floor(math.log10(value))
    if up:
        return next((step for step in STEPS if step * power >= value * (1 - 1e-9)), STEPS[-1]) * power
    return max(step for step in STEPS if step == 1 or step * power <= value * (1 + 1e-9)) * power


def _light(fill):
    """The nearest kind of reflection. What comes from elsewhere has the least, which changes its colours less."""
    shine = SHINES[raw.DULLEST] if fill.shine is None else fill.shine
    return min(range(len(SHINES)), key=lambda kind: abs(SHINES[kind] - shine))


def _corners(shape):
    """Every point of a shape that's in the parts of an object."""
    if isinstance(shape, Area):
        return [point for edge in curves.boundaries(shape, 0) for point in edge]
    if isinstance(shape, Lines):
        return [point for line in shape.lines for point in line]
    return shape.points


def _down(point):
    """A point with Y the way that it goes in the file."""
    return point[0], 0 - point[1], point[2]


def _three_each(points):
    """The triangles in a face with any number of corners."""
    found = []
    for corners, _ in triangles.fan(points, normal_of(points) or (0, 0, 1)):
        corners = [points[place] for place in corners]
        found += [[corners[0], a, b] for a, b in itertools.pairwise(corners[1:])]
    return found


def _upwards(three):
    """A flat triangle that can be seen from above."""
    a, b, c = three
    return three if (b[0] - a[0]) * (c[1] - a[1]) >= (b[1] - a[1]) * (c[0] - a[0]) else three[::-1]


def _volume(faces):
    """What's inside some triangles, which is less than nothing if they look inwards."""
    if not faces:
        return 0
    middle = [sum(values) / len(faces) for values in zip(*(three[0] for three in faces), strict=True)]
    total = 0
    for three in faces:
        a, b, c = ([p - q for p, q in zip(point, middle, strict=True)] for point in three)
        total += a[0] * (b[1] * c[2] - b[2] * c[1])
        total += a[1] * (b[2] * c[0] - b[0] * c[2])
        total += a[2] * (b[0] * c[1] - b[1] * c[0])
    return total


def _is_convex(points):
    around = zip(points, [*points[1:], points[0]], [*points[2:], *points[:2]], strict=True)
    turns = [(b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0]) for a, b, c in around]
    if min(turns) < 0 < max(turns):
        return False
    # A star turns the same way at every corner too, but it goes round more than once.
    ways = [a[0] < b[0] for a, b in zip(points, [*points[1:], points[0]], strict=True) if a[0] != b[0]]
    return sum(a != b for a, b in zip(ways, [*ways[1:], *ways[:1]], strict=True)) <= 2


def _strip(points, width):
    """A flat line with a width, as triangles that can be seen from above."""
    height = points[0][2]
    flat = [point[:2] for point in points]
    closed = len(flat) > 3 and flat[0] == flat[-1]
    around = [flat[-2], *flat, flat[1]] if closed else flat
    left, right = (geometry.offset(around, way * width / 2) for way in (1, -1))
    if closed:
        left, right = left[1:-1], right[1:-1]
    sides = [[(*point, height) for point in side] for side in (left, right)]
    found = []
    for (a, b), (d, c) in zip(itertools.pairwise(sides[0]), itertools.pairwise(sides[1]), strict=True):
        found += [_upwards([a, d, c]), _upwards([a, c, b])]
    return found


def _rod(a, b, width):
    """A line in space as three long sides, which look outwards."""
    length = math.dist(a, b)
    way = [(q - p) / length for p, q in zip(a, b, strict=True)]
    # The side that it's closest to being level with gives the best start for what's square to it.
    least = min(range(3), key=lambda axis: abs(way[axis]))
    across = [(axis == least) - way[least] * value for axis, value in enumerate(way)]
    size = math.hypot(*across)
    across = [value / size for value in across]
    up = (
        way[1] * across[2] - way[2] * across[1],
        way[2] * across[0] - way[0] * across[2],
        way[0] * across[1] - way[1] * across[0],
    )
    rings = []
    for end in (a, b):
        turns = [(math.cos(turn), math.sin(turn)) for turn in (0, math.tau / 3, 2 * math.tau / 3)]
        rings.append(
            [
                tuple(p + width / 2 * (cos * q + sin * r) for p, q, r in zip(end, across, up, strict=True))
                for cos, sin in turns
            ]
        )
    found = []
    for side in range(3):
        after = (side + 1) % 3
        corners = rings[0][side], rings[0][after], rings[1][after], rings[1][side]
        found += [[corners[0], corners[1], corners[2]], [corners[0], corners[2], corners[3]]]
    return found
