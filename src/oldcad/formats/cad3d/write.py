"""Turns a general drawing into a CAD-3D model, which only has triangles in shades of two colours.

Lines and the letters of texts are thin strips, or thin rods if the drawing has some depth. Whatever came from CAD-3D
keeps its place. Everything else is made to fit in the camera's window, and a flat drawing stands up to face it.
"""

import itertools
import math
from collections import Counter
from dataclasses import dataclass, replace

from oldcad.errors import FormatError
from oldcad.formats.cad3d import document as raw
from oldcad.formats.cad3d.convert import BLACK, PALETTE, PROGRAM, SIDES, convert, looks, name_of
from oldcad.formats.cad3d.document import Document, Film, Solid
from oldcad.model.shapes import Area, Fill, Line, Lines, Text
from oldcad.model.solids import Mesh
from oldcad.shared import atari, curves, geometry, lettering, strips
from oldcad.shared.fonts import mcad
from oldcad.shared.hiding import normal_of
from oldcad.shared.lettering import nearest
from oldcad.shared.simplify import Limits, at_real_size, simplify
from oldcad.shared.strips import volume

ROOM = 80, 80, 36  # towards the camera, across and up, which is what its window shows
SMALL = 0.2  # of the room, for a drawing that has to be made bigger
STEPS = 1, 1.5, 2, 3, 4, 5, 6, 8, 10  # times a power of ten, for how much bigger or smaller
THIN = 0.35  # which is a dot of the screen
LAYER = 3  # how much nearer a flat thing is than what it covers, or a big triangle hides a thin one in front of it
NEAREST = 30  # for the nearest of them
CELL = 0.5  # of each square that's looked at, to know what covers what
MOST_DASHES = 20000
MOST_POINTS, MOST_FACES = 15000, 30000  # that the program has room for, if the computer has 4 MB
MOST_IN_ONE = 65535
NAME = raw.NAME - 1
FLAT = 0.01  # the turn between two faces that are one, in radians
FURTHEST = 1e15
FROM_THE_CAMERA = (1, 0, 0, 7, 4, 3, 1, 2, 1, 1, 2, 0, 2, 1, 0)  # lights that show a flat drawing at its brightest
_FONT = lettering.KNOWN[mcad.FONT]

LIMITS = Limits(
    program=PROGRAM,
    unit="",
    says_unit=False,
    shapes=(Line, Lines, Area, Text, Mesh),
    styles=None,
    palette=(BLACK, *PALETTE),  # as the sides of solids are black
    fills=(Fill(),),
    paper=BLACK,
    layers=65536,  # which only matter for their colours
    layer_name=0,
    hides_layers=False,
    letters="latin-1",
    length_of=lambda text: max(0, (len(text) - 1) * mcad.STEP + mcad.WIDTH) / mcad.WIDTH,
    slants=True,
    mirrored_text=True,
    wide_lines=True,
    wide_pens=True,
    heights=True,
    models=True,
    several=True,
    groups=True,
    holes=True,
    furthest=FURTHEST,
)


def write(original):
    """The bytes of a model, and notes on what it couldn't hold."""
    source = original.source if isinstance(original.source, (Document, Film)) else None
    before = convert(source) if source else None
    if before and before == original and source.original:
        return source.original, []
    model = source if isinstance(source, Document) else None
    same = set()
    if model and before.views == original.views:
        were = {item.id: item for item in before.objects}
        same = {item.id for item in original.objects if were.get(item.id) == item}
    # What's drawn in something else shows on the black paper that the program starts with.
    limits = replace(LIMITS, paper=original.paper) if model else LIMITS
    new = simplify(at_real_size(original), limits, same=same)
    if isinstance(source, Film):
        new.note("picture-changed: An animation that has changed is written as a model, with the picture that shows")
    if source and source.problem:
        new.note("file-lost: What couldn't be read in the file was left out")
    return _Writer(original, new, same, model).run()


@dataclass
class _Letters(Lines):
    """The lines of a text, which are thinner if it's small."""

    high: float = 0


class _Writer:
    def __init__(self, original, new, same, source):
        self.new, self.same, self.source = new, same, source
        self.sources = {item.id: item.source for item in original.objects} if source else {}
        self.size, self.move = 1, (0, 0, 0)
        self.deep = False
        self.layers = strips.Layers(CELL, LAYER)
        self.names = set()
        self.old_names = {item.id: item.name for item in original.objects}

    def run(self):
        items = [(item, [] if item.id in self.same else self.parts(item, item.layer)) for item in self.new.objects]
        self.fit([point for _, parts in items for shape, _ in parts for point in _corners(shape)])
        found = []
        for item, parts in items:
            if item.id in self.same:
                solid = item.source
                self.names.add(name_of(solid))
                found.append((item, solid.points, solid.faces, solid))
            else:
                found.append((item, *(self.again(item) or self.solid(parts)), None))
        if not self.deep:
            found = _pressed(found)
        solids = [
            kept or Solid(self.name(item), points, faces)
            for item, points, faces, kept in self.few([one for one in found if one[2]])
        ]
        if not solids:
            raise FormatError(f"There's nothing to draw, and {PROGRAM} can't open an empty file")
        points, faces = (sum(len(getattr(solid, what)) for solid in solids) for what in ("points", "faces"))
        if points > MOST_POINTS or faces > MOST_FACES:
            self.new.note(
                f"file-info: {PROGRAM} has room for {MOST_POINTS} points and {MOST_FACES} triangles at most, and this "
                f"has {points} and {faces}"
            )
        lights = self.source.lights if self.source else raw.LIGHTS if self.deep else FROM_THE_CAMERA
        return Document(lights, solids).to_bytes(), self.new.notes

    def few(self, found):
        """No more objects than there can be, with the ones next to each other put together."""
        if len(found) <= raw.MOST:
            return found
        self.new.note(f"object-changed: {PROGRAM} only has {raw.MOST} objects, so some were put together")
        new = []
        for number in range(raw.MOST):
            part = found[number * len(found) // raw.MOST : (number + 1) * len(found) // raw.MOST]
            points, faces = [], []
            for _, more, those, _ in part:
                faces += [(*(corner + len(points) for corner in face[:3]), *face[3:]) for face in those]
                points += more
            if len(points) > MOST_IN_ONE or len(faces) > MOST_IN_ONE:
                raise FormatError(f"It has too many triangles for {PROGRAM}")
            new.append((part[0][0], points, faces, part[0][3] if len(part) == 1 else None))
        return new

    def name(self, item):
        """One with up to 8 letters, that no other object has."""
        plain = "".join(letter if " " <= letter <= "~" else "" for letter in self.old_names.get(item.id) or item.word)
        plain = plain.strip()[:NAME] or "PART"
        name = plain
        for number in itertools.count(2):
            if name not in self.names:
                break
            name = f"{plain[: NAME - len(str(number))]}{number}"
        self.names.add(name)
        return bytes(atari.encode(name))

    # What's in each object, with its layer, before it's made to fit.

    def parts(self, item, layer):
        layer = layer if item.layer is None else item.layer
        found = []
        for shape in item.shapes:
            on = layer if shape.layer is None else shape.layer
            if isinstance(shape, Text):
                shape = self.text(shape)
            elif isinstance(shape, Mesh) and not shape.fill:
                shape = Lines(shape.edges, shape.pen) if shape.pen else None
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
        lines = lettering.lines(replace(shape, text=plain, font=mcad.FONT, width=width))
        return _Letters(lines.lines, lines.pen, layer=lines.layer, high=shape.height)

    def fit(self, points):
        """Work out how to put everything in the camera's window."""
        self.deep = bool(self.source) or any(len(point) == 3 and point[2] for point in points)
        if self.source or not points:
            return
        sides = list(zip(*map(self.stand, points), strict=True))
        across = [max(side) - min(side) for side in sides]
        full = max(length / room for length, room in zip(across, ROOM, strict=True))
        if full and not SMALL <= full <= 1:
            bigger = full < 1
            times = _round_number(1 / full if bigger else full, up=not bigger)
            self.size = times if bigger else 1 / times
            self.new.note(
                f"scale-changed: It's {times:.10g} times {'bigger' if bigger else 'smaller'}, to fit in the program's views"
            )
        self.move = tuple(-(max(side) + min(side)) / 2 * self.size for side in sides)
        if not self.deep:
            self.new.note("object-changed: It stands up, as the camera looks at things from the side")

    def stand(self, point):
        """Where the program has a point. What's flat, or has y going up, stands up and looks at the camera."""
        x, y, z = (*point, 0)[:3]
        return (x, y, z) if self.deep and self.new.up != "y" else (z, x, y)

    def put(self, point):
        return tuple(value * self.size + move for value, move in zip(self.stand(point), self.move, strict=True))

    # The triangles of each object.

    def shade(self, shape, layer):
        look = shape.fill if isinstance(shape, (Area, Mesh)) else shape.pen
        rgb = self.new.rgb(look.colour, layer) or BLACK
        return 1 + min(range(len(PALETTE)), key=lambda place: math.dist(PALETTE[place], rgb))

    def again(self, item):
        """The same triangles as an object had, if they've only moved or have other colours."""
        solid = self.sources.get(item.id)
        if not solid or item.children or not all(isinstance(shape, Mesh) and shape.fill for shape in item.shapes):
            return None
        groups = list(looks(solid).values())
        if [len(places) for places in groups] != [len(shape.faces) for shape in item.shapes]:
            return None
        if any(len(face) != 3 for shape in item.shapes for face in shape.faces):
            return None
        points, faces = {}, list(solid.faces)
        for places, shape in zip(groups, item.shapes, strict=True):
            shade = self.shade(shape, item.layer if shape.layer is None else shape.layer)
            for place, face in zip(places, shape.faces, strict=True):
                corners = [points.setdefault(_rounded(shape.points[number]), len(points)) for number in face]
                faces[place] = (*corners, solid.faces[place][3], shade)
        return list(points), faces

    def solid(self, parts):
        points, faces = {}, []
        inwards = volume([three for shape, _ in parts if isinstance(shape, Mesh) for three in self.threes(shape)]) < 0
        for shape, layer in parts:
            shade = self.shade(shape, layer)
            if isinstance(shape, Mesh):
                found = self.mesh(shape, inwards)
            else:
                found = self.area(shape) if isinstance(shape, Area) else self.lines(shape)
                if not self.deep:
                    look = shape.fill if isinstance(shape, Area) else shape.pen
                    if self.new.rgb(look.colour, layer) == BLACK and not self.layers.covers(found):
                        continue  # as it's the paper, and there's nothing for it to hide
                    found = self.layers.over(found, shade)
                # A strip has no sides that show, as their lines would hide it.
                found = _outlined(found) if isinstance(shape, Area) else [(three, 0) for three in found]
            for three, sides in found:
                if not normal_of(three):
                    continue
                corners = [points.setdefault(_rounded(self.turned(point)), len(points)) for point in three]
                if len(set(corners)) == 3:
                    faces.append((*corners, sides, shade))
                if len(faces) > MOST_IN_ONE or len(points) > MOST_IN_ONE:
                    raise FormatError(f"It has too many triangles for {PROGRAM}")
        if faces and not any(face[3] for face in faces):
            # An object where none of them show gets them all when it's opened.
            faces[0] = (*faces[0][:3], SIDES[0], faces[0][4])
        return list(points), faces

    def flat(self, point):
        """Where a point goes, before it stands up if the drawing is flat."""
        if self.deep:
            return self.put(point)
        x, y, z = self.put(point)
        return y, z, x

    def turned(self, point):
        x, y, z = point
        return point if self.deep else (z, x, y)

    def threes(self, shape):
        points = [self.flat(point) for point in shape.points]
        return [three for face in shape.faces for three in strips.three_each([points[place] for place in face])]

    def mesh(self, shape, inwards):
        """The triangles of each face, and which of its own sides show in each.

        They have to look outwards. A part of an object with other colours has a hole in it, so that goes by the rest.
        """
        points = [self.flat(point) for point in shape.points]
        if not shape.pen:
            shape = replace(shape, hidden=[], smooth=max(shape.smooth, FLAT))
        found = []
        for face, shown in zip(shape.faces, shape.sides(), strict=True):
            ends = {}
            for a, b, show in zip(face, [*face[1:], face[0]], shown, strict=True):
                ends[points[a], points[b]] = show
            for three in strips.three_each([points[place] for place in face]):
                sides = [ends.get(pair, ends.get(pair[::-1], False)) for pair in _pairs(three)]
                found.append((three, sum(bit for bit, side in zip(SIDES, sides, strict=True) if side)))
        if _is_closed(shape.faces):
            inwards = volume([three for three, _ in found]) < 0
        if self.source or not inwards:
            return found
        # The sides of a triangle that goes round the other way come in another order.
        return [(three[::-1], sides >> 1 & 2 | sides << 1 & 4 | sides & 1) for three, sides in found]

    def area(self, shape):
        edges = [[self.flat(point) for point in edge] for edge in curves.boundaries(shape, 0) if len(edge) > 2]
        found = strips.flat(edges) if edges else []
        if found is None:
            self.new.note("fill-lost: An area that's too complicated was left out")
        return found or []

    def lines(self, shape):
        pen = shape.pen
        lines = shape.lines if isinstance(shape, Lines) else curves.strokes(shape, 0)
        if pen.dashes:
            lines = lines if not self.deep else [[(*point, 0)[:3] for point in line] for line in lines]
            lines = geometry.split_dashes(lines, pen.dashes, MOST_DASHES)
        width = max(THIN, pen.width * self.size, THIN * pen.weight)
        if isinstance(shape, _Letters):
            width = min(width, shape.high * self.size / 8)
        found = []
        for line in lines:
            points = [self.flat(point) for point in line]
            points = [a for a, b in zip(points, [None, *points], strict=False) if a != b]
            if len(points) == 1:
                x, y, z = points[0]
                points = [(x - width / 2, y, z), (x + width / 2, y, z)]
            if self.deep:
                found += [three for a, b in itertools.pairwise(points) for three in strips.rod(a, b, width)]
            elif points:
                found += [three for part in strips.sharp_parts(points) for three in strips.strip(part, width)]
            if len(found) > MOST_IN_ONE:
                raise FormatError(f"It has too many lines for {PROGRAM}")
        self.new.note(f"width-changed: A line became a thin {'rod' if self.deep else 'strip'}")
        return found


def _pressed(found):
    """Objects made of flat things, with those closer together if there are so many that the last would be too near."""
    most = max((point[0] for _, points, *_ in found for point in points), default=0)
    if most <= NEAREST:
        return found
    size = NEAREST / most
    return [(item, [_rounded((x * size, y, z)) for x, y, z in points], *rest) for item, points, *rest in found]


def _round_number(value, up):
    """The nearest of the steps that isn't less than a number, or isn't more."""
    power = 10.0 ** math.floor(math.log10(value))
    if up:
        return next((step for step in STEPS if step * power >= value * (1 - 1e-9)), STEPS[-1]) * power
    return max(step for step in STEPS if step == 1 or step * power <= value * (1 + 1e-9)) * power


def _corners(shape):
    """Every point of a shape that's in the parts of an object."""
    if isinstance(shape, Area):
        return [point for edge in curves.boundaries(shape, 0) for point in edge]
    if isinstance(shape, Lines):
        return [point for line in shape.lines for point in line]
    return shape.points


def _is_closed(faces):
    """Whether every side of a face is another one's too, the other way round."""
    sides = Counter((a, b) for face in faces for a, b in zip(face, [*face[1:], face[0]], strict=True))
    return all(sides[b, a] == count for (a, b), count in sides.items())


def _pairs(three):
    a, b, c = three
    return (a, b), (b, c), (c, a)


def _outlined(faces):
    """Each triangle, and which of its sides aren't another one's too."""
    count = {}
    for three in faces:
        for pair in _pairs(three):
            count[frozenset(pair)] = count.get(frozenset(pair), 0) + 1
    return [
        (three, sum(bit for bit, pair in zip(SIDES, _pairs(three), strict=True) if count[frozenset(pair)] == 1))
        for three in faces
    ]


def _rounded(point):
    """A point with the digits that the program keeps."""
    return tuple(raw.number(int.from_bytes(raw.real(value), "big")) for value in point)
