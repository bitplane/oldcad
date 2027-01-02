"""Turns a general drawing into an Anim8or file.

Whatever came from Anim8or and is the same keeps its own text, and if it was only moved or has another name, only that
changes. Anything else that's solid or filled becomes a mesh. Lines and texts stay what they are, but the program has
them all in black.
"""

import itertools
import math
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.anim8or.convert import (
    CAPITAL,
    DEFAULT,
    EDITORS,
    KINDS,
    ON_TEXTURE,
    PAPER,
    PROGRAM,
    SMOOTH,
    convert,
    files_of,
    fill_of,
    length_of,
)
from oldcad.formats.anim8or.document import Chunk, Document
from oldcad.model.shapes import Area, Bezier, Fill, Line, Lines, Place, Text
from oldcad.model.solids import Mesh
from oldcad.shared import arial, curves, lettering, ruling, textures, triangles
from oldcad.shared.simplify import Limits, at_real_size, simplify

ROOM = 190, 130, 190  # of the program's units that there are in its front view when it opens a file, and as deep
SMALL = 0.25  # of the room, for a drawing that has to be made bigger
STEPS = 1, 2, 5, 10  # times a power of ten, for how much bigger or smaller
LIFT = 1e-4  # how far something flat is above what's before it, in sizes of the drawing
MOST_LIFT = 0.02  # and all of them together
MOST_FACES = 300000
WIDE = 78  # letters in a line of the file
EXACT = 1e-6
FONT = "Arial"

LIMITS = Limits(
    program=PROGRAM,
    unit="",
    says_unit=False,
    shapes=(Line, Lines, Bezier, Area, Text, Mesh),
    degree=3,
    fills=(Fill(),),
    keeps_fill=lambda fill: not (fill.pattern or fill.shade or fill.back or ruling.is_ruled(fill) or fill.dots),
    textures=textures.is_linked,
    paper=PAPER,
    layers=65536,  # which only matter for their colours
    layer_name=0,
    hides_layers=False,
    letters="latin-1",
    aligns=("left",),
    length_of=lambda text: arial.width(text) / arial.LETTER,
    slants=(0, arial.SLANT),
    bold=True,
    heights=True,
    models=True,
    several=True,
    groups=True,
    holes=True,
)

HEAD = """header {
  version { "0.9" }
  build { "2005.01.29" }
}
environment {
  grid { 1 10 50 50 }
  framerate { 24 }
}
"""


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    if before and before == original:
        return source.to_bytes(), []
    if before and original.front:
        source = before = None
    same, changed = _unchanged(before, original) if before else (set(), {})
    if before:
        # Every object is in the file, whichever of them the program shows first.
        ours = {key: replace(view, open=True) if key in before.views else view for key, view in original.views.items()}
        original = replace(original, views=ours)
    new = simplify(at_real_size(original), LIMITS, same=same)
    return _Writer(original, new, source, same, changed).run(), new.notes


def _unchanged(before, original):
    """The numbers of what can keep its own text, and the objects that only moved or have another name."""
    were = {item.id: item for item in before.everything()}
    same, changed = set(), {}
    for item in original.objects:
        old = were.get(item.id)
        if old == item and item.word == "object":
            same.add(item.id)
            continue
        if not old or item.place or old.word != "object" or not item.visible:
            continue
        for child in item.children:
            old = were.get(child.id)
            if not old or old.word == "object" or not child.visible or child.source is not None and not _own(child):
                continue
            if old != replace(child, place=old.place, name=old.name):
                continue
            if child.place != old.place and (old.word == "modifier" or not _is_rigid(child.place)):
                continue
            same.add(child.id)
            if child.place != old.place or child.name != old.name:
                changed[child.id] = child.place != old.place, child.name != old.name
    return same, changed


def _own(item):
    return isinstance(item.source, Chunk)


def _is_rigid(place):
    """Whether something only moves and turns."""
    if place is None:
        return True
    axes = place.x, place.y, place.z
    square = all(
        abs(triangles.dot(a, b) - (a is b)) < EXACT for a, b in itertools.combinations_with_replacement(axes, 2)
    )
    (a, b, c), (d, e, f), (g, h, i) = axes
    return square and not place.eye and a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g) > 0


def _turn_of(place):
    """The four numbers for the way something is turned."""
    (a, b, c), (d, e, f), (g, h, i) = place.x, place.y, place.z
    sizes = [1 + a - e - i, 1 - a + e - i, 1 - a - e + i, 1 + a + e + i]
    most = max(range(4), key=sizes.__getitem__)
    found = [
        (sizes[0], b + d, g + c, f - h),
        (b + d, sizes[1], f + h, g - c),
        (g + c, f + h, sizes[2], b - d),
        (f - h, g - c, b - d, sizes[3]),
    ][most]
    size = math.hypot(*found)
    return tuple(value / size for value in found)


class _Raw(str):
    """Some text that's as it was in the file."""

    __slots__ = ()


class _Wide(str):
    """A text that can have any letters."""

    __slots__ = ()


class _Writer:
    def __init__(self, original, new, source, same, changed):
        self.original, self.new, self.source, self.same, self.changed = original, new, source, same, changed
        self.olds = {item.id: item for item in original.everything()}
        self.size, self.move, self.upright = 1, (0, 0, 0), True
        self.lift = self.level = 0
        self.faces = 0
        self.names, self.looks, self.made = set(), {}, []
        self.files, self.pictures = files_of(source) if source else {}, {}  # of textures, and the names of the new ones
        self.shared = {chunk.title: chunk for chunk in source.every("material")} if source else {}

    def run(self):
        if not self.source:
            self.fit()
        text = self.source.text if self.source else HEAD
        ending = "\r\n" if not self.source or "\r\n" in text else "\n"
        if self.source:
            text = self.again(text)
        else:
            text += self.object("object01", self.new.objects) + "\n"
        if self.pictures:
            first = min(at for name in ("object", *EDITORS) if (at := text.find(f"\n{name} {{")) >= 0) + 1
            made = [Chunk("texture", [title, Chunk("file", [name])]) for name, title in self.pictures.items()]
            text = text[:first] + "".join(f"{_text(chunk)}\n" for chunk in made) + text[first:]
        return text.replace("\r\n", "\n").replace("\n", ending).encode("latin-1", "replace")

    def again(self, text):
        """The text of the file with its changed objects in it."""
        left = {item.id: item for item in self.new.objects}
        whole = {id(item.source): item.id for item in self.original.objects if item.word == "object" and _own(item)}
        extra = [item for item in self.new.objects if item.id not in whole.values()]
        chunks = [chunk for chunk in self.source.chunks if chunk.name == "object"]
        pieces, at, last = [], 0, None
        for chunk in chunks:
            pieces.append(text[at : chunk.start])
            at = chunk.end
            number = whole.get(id(chunk))
            if number is None:
                at += len(text[at:]) - len(text[at:].lstrip("\r\n"))
                continue
            item, was = left.get(number), self.olds[number]
            if number in self.same and not (extra and last is None):
                pieces.append(text[chunk.start : chunk.end])
            else:
                inside = [item] if item else []
                if number in self.same:
                    inside = item.children
                    self.same |= {child.id for child in inside}
                elif item and item.children:
                    inside = item.children
                pieces.append(self.object(was.name, [*inside, *(extra if last is None else [])], chunk))
            last = number
        rest = text[at:]
        if extra and last is None:
            # What's left are only figures and scenes, which come after the objects.
            first = min(
                (c.start for c in self.source.chunks if c.name in ("figure", "sequence", "scene")), default=None
            )
            new = self.object("object01", extra) + "\n"
            if first is None or chunks:
                return "".join(pieces) + rest.rstrip() + "\n" * bool(rest.strip()) + new
            return text[:first] + new + text[first:]
        return "".join([*pieces, rest])

    # Where things go.

    def fit(self):
        """Put the drawing where the program's views can show it, with what's up going up."""
        points = [point for item in self.new.everything() for shape in item.shapes for point in _corners(shape)]
        deep = any(point[2] for point in points)
        self.upright = self.original.up == "y" or not deep
        if not points:
            self.new.note("object-info: There's nothing in it that can be seen")
            return
        sides = list(zip(*map(self.put, points), strict=True))
        lengths = [max(side) - min(side) for side in sides]
        across, full = max(lengths), max(length / room for length, room in zip(lengths, ROOM, strict=True))
        if full and not SMALL <= full <= 1:
            bigger = full < 1
            times = _round_number(1 / full if bigger else full, up=not bigger)
            self.size = times if bigger else 1 / times
            self.new.note(
                f"scale-changed: It's {times:.10g} times {'bigger' if bigger else 'smaller'}, to fit in the program's view"
            )
        ends = [(min(side) * self.size, max(side) * self.size) for side in sides]
        self.move = tuple(
            0 if -room / 2 <= low and high <= room / 2 else -(low + high) / 2
            for (low, high), room in zip(ends, ROOM, strict=True)
        )
        if any(self.move):
            self.new.note("place-changed: It was moved to the middle of the program's view")
        if not deep:
            count = sum(isinstance(shape, Area) for item in self.new.everything() for shape in item.shapes)
            self.lift = min(LIFT, MOST_LIFT / (count or 1)) * across * self.size

    def put(self, point):
        x, y, z = (*point, 0)[:3]
        if not self.upright:
            y, z = z, -y
        found = (value * self.size + move for value, move in zip((x, y, z), self.move, strict=True))
        x, y, z = found
        return x, y, z + self.level * self.lift

    def way(self, place):
        """Which way something faces in the file."""
        if self.upright:
            return place
        return place.inside(Place(x=(1, 0, 0), y=(0, 0, -1), z=(0, 1, 0)))

    # Chunks.

    def object(self, name, items, chunk=None):
        kept = [part for part in chunk.chunks if part.name not in KINDS] if chunk else []
        own = {part.title: part for part in kept if part.name == "material"}
        self.looks, self.made = {}, []
        for title, material in (self.shared | own).items():
            look = _look(fill_of(material, self.files))
            self.looks.setdefault(look, title)
            self.looks.setdefault((*look, title), title)
        self.looks[_look(fill_of(None))] = DEFAULT
        self.titles = {*self.shared, *own, DEFAULT}
        self.names = {item.name for item in self.original.everything()}
        parts = [part for item in items for part in self.parts(item, None, True)]
        raw = [self.raw(part) for part in kept]
        return _text(Chunk("object", [_plain(name) or "object01", *raw, *self.made, *parts]))

    def raw(self, chunk):
        return _Raw(self.source.text[chunk.start : chunk.end])

    def parts(self, item, layer, top=False):
        """The chunks for an object and what's in it, which are in a group if it's inside another one."""
        if item.id in self.same:
            return [self.kept(self.olds[item.id])]
        layer = layer if item.layer is None else item.layer
        found = self.shapes(item, layer)
        found += [part for child in item.children for part in self.parts(child, layer)]
        if top and not (self.source and item.word == "group") or len(found) < 2 or not item.children:
            return found
        return [Chunk("group", [self.name("group"), *found])]

    def kept(self, item):
        """Something that's as it was, or only somewhere else."""
        chunk = item.source
        moved, named = self.changed.get(item.id, (False, False))
        if not moved and not named:
            return self.raw(chunk)
        items = []
        if item.name:
            items.append(Chunk("name", [_plain(item.name)]))
        if item.place:
            items += self.base(item.place)
        rest = [part for part in chunk.chunks if part.name not in ("name", "base")]
        if not moved and chunk.find("base"):
            items[1 if item.name else 0 :] = [self.raw(chunk.find("base"))]
        return Chunk(chunk.name, items + [self.raw(part) for part in rest])

    def base(self, place):
        items = []
        if any(place.origin):
            items.append(Chunk("origin", [list(place.origin)]))
        turn = _turn_of(place)
        if any(abs(value) > EXACT for value in turn[:3]):
            items.append(Chunk("orientation", [list(turn)]))
        return [Chunk("base", items)] if items else []

    def name(self, kind):
        """A new name for something, the way that the program makes them."""
        found = next(f"{kind}{number:02}" for number in itertools.count(1) if f"{kind}{number:02}" not in self.names)
        self.names.add(found)
        return Chunk("name", [found])

    def material(self, fill, layer):
        """The name of a material for a fill, which is a new one if there isn't any."""
        rgb = tuple(max(0, min(255, round(level))) for level in self.new.rgb(fill.colour, layer) or (0, 0, 0))
        picture = self.texture(fill.texture) if fill.texture else ""
        look = rgb, int(max(0, min(1, fill.cover)) * 255 + EXACT), fill.texture.name if picture else ""
        named = _plain(fill.material)
        if (*look, named) in self.looks:
            return self.looks[(*look, named)]
        if look in self.looks and (not named or named in self.titles):
            return self.looks[look]
        start = "colour {} {} {}".format(*rgb) + (f" {look[1]}" if look[1] < 255 else "")
        others = (f"{start} ({number})" for number in itertools.count(2))
        title = next(name for name in itertools.chain([named or start, start], others) if name not in self.titles)
        self.titles.add(title)
        self.looks.setdefault(look, title)
        self.looks[(*look, named)] = title

        def part(name, share, rgb=rgb, more=()):
            return Chunk(name, [Chunk("rgb", list(rgb)), Chunk("factor", [float(share)]), *more])

        how = [Chunk("blendmode", [_Raw("decal")]), Chunk("alphamode", [_Raw("none")])]
        more = [Chunk("texturename", [picture]), Chunk("textureparams", how)] if picture else []

        surface = [Chunk("rgb", list(rgb)), Chunk("lockambiantdiffuse")]
        surface += [part("ambiant", 0.3), part("diffuse", 0.7, more=more), part("specular", 0.2, (255,) * 3)]
        surface += [Chunk("alpha", [look[1]])] if look[1] < 255 else []
        self.made.append(Chunk("material", [title, Chunk("surface", [*surface, Chunk("phongsize", [32])])]))
        return title

    def texture(self, texture):
        """What the program is to call a picture, which has its own name for each file."""
        known = next((title for title, name in self.files.items() if name == texture.name), None)
        name = textures.file_name(texture)
        if known or not name:
            return known or ""
        if name not in self.pictures:
            self.new.note(textures.LINKED)
            stem = _plain(name.rpartition(".")[0]) or "texture"
            used = {*self.files, *self.pictures.values()}
            titles = itertools.chain([stem], (f"{stem}{number}" for number in itertools.count(2)))
            self.pictures[name] = next(title for title in titles if title not in used)
        return self.pictures[name]

    # Shapes.

    def shapes(self, item, layer):
        found, curve = [], []  # the pieces of one that follow on from each other

        def finish():
            if curve:
                found.append(self.path([_knots(curve)]))
                curve.clear()

        for shape in item.shapes:
            on = layer if shape.layer is None else shape.layer
            if isinstance(shape, Bezier):
                if curve and math.dist(_deep(curve[-1]), _deep(shape.places[0])) > EXACT * self.reach(shape.places):
                    finish()
                self.ink(shape.pen, on)
                curve += shape.places[1:] if curve else shape.places
                continue
            finish()
            if isinstance(shape, Text):
                found += self.text(shape, on)
            elif isinstance(shape, Mesh):
                found += self.solid(shape, on)
            elif isinstance(shape, Area):
                found += self.area(shape, on)
            else:
                lines = shape.lines if isinstance(shape, Lines) else [shape.places]
                found += self.lines(lines, shape.pen, on, isinstance(shape, Line) and shape.closed)
        finish()
        return found

    def reach(self, points):
        return max((abs(value) for point in points for value in point), default=0) or 1

    def ink(self, pen, layer):
        if pen and any(self.new.rgb(pen.colour, layer) or (0, 0, 0)):
            self.new.note("colour-changed: Lines and texts are black, as the program has no other colours for them")

    def lines(self, lines, pen, layer, closed=False):
        self.ink(pen, layer)
        found = []
        for line in lines:
            points = [_deep(point) for point in line]
            points = [a for a, b in zip(points, [None, *points], strict=False) if a != b]
            ring = closed or len(points) > 3 and points[0] == points[-1]
            points = points[:-1] if ring and points[0] == points[-1] else points
            if len(points) > 1:
                found.append((_corner_knots(points, ring), ring))
        return [self.path(found)] if found else []

    def path(self, lines):
        """A path with some lines in it, whose knots have handles that are still in the drawing's own places."""
        made, any_open = [], False
        for knots, closed in lines:
            items = [Chunk("closed")] if closed else []
            for here, out, back, corner in knots:
                here, out, back = (self.put(point) for point in (here, out, back))
                ways = [[a - b for a, b in zip(end, here, strict=True)] for end in (out, back)]
                items.append(Chunk("knot", [list(here), *ways, *([Chunk("corner")] if corner else [])]))
            made.append(Chunk("bezier", items))
            any_open = any_open or not closed
        return Chunk("pathcom", [self.name("path"), *([Chunk("extendable")] if any_open else []), *made])

    def text(self, shape, layer):
        if not shape.text.strip() or not shape.height:
            return []
        self.ink(shape.pen, layer)
        size = max(1, round(shape.height * self.size / CAPITAL))
        if abs(size * CAPITAL / (shape.height * self.size) - 1) > 0.02:
            self.new.note("text-changed: A text isn't exactly as big as it was")
        font = shape.font
        if font in lettering.KNOWN or not font or _plain(font) != font:
            font = FONT
            self.new.note("text-changed: A text has another font")
        wide = length_of(shape.text, size, shape.bold)
        if shape.length and font == FONT and abs(wide / (shape.length * self.size) - 1) > 0.05:
            self.new.note("text-changed: A text is wider or narrower than it was, as its letters can't be stretched")
        place = self.way(Place.at((0, 0), angle=shape.angle))
        place = replace(place, origin=self.put(shape.position))
        styles = [Chunk(name) for name, on in (("bold", shape.bold), ("italic", shape.slant)) if on]
        words = [Chunk("string", [_Wide(shape.text)]), Chunk("typeface", [font]), Chunk("size", [size])]
        return [Chunk("textcom", [self.name("text"), *self.base(place), *words, *styles])]

    def solid(self, shape, layer):
        if not shape.fill:
            return self.lines(shape.edges, shape.pen, layer) if shape.pen else []
        if shape.pen:
            self.new.note("solid-changed: A solid lost the lines along its edges, and only has its faces")
        points = [self.put(point) for point in shape.places]
        faces, more, spots = [], dict(zip(points, range(len(points)), strict=True)), []
        for number, face in enumerate(shape.faces):
            own = shape.on_texture[number] if number < len(shape.on_texture) else []
            corners = [points[place] for place in face]
            facing = triangles.normal(corners) if len(corners) > 2 else None
            if not facing:
                continue
            if len(face) == 3 or triangles.is_convex([triangles.Plane(corners, facing).down(c) for c in corners]):
                faces.append(list(face))
                spots.append(own)
                continue
            spot = textures.spot_finder(corners, own) if own else None
            for three in triangles.face(corners, facing):
                faces.append([more.setdefault(corner, len(more)) for corner in three])
                spots.append(list(map(spot, three)) if spot else [])
        smooth = max(1, round(math.degrees(shape.smooth)))
        return self.mesh(points, more, faces, shape.fill, layer, smooth, spots)

    def area(self, shape, layer):
        edges = [edge for edge in curves.boundaries(shape, 0) if len(edge) > 2]
        found = []
        if edges:
            self.level += 1
            edges = [[self.put(point) for point in edge] for edge in edges]
            facing = triangles.normal(max(edges, key=len)) or (0, 0, 1)
            plane = triangles.Plane(edges[0], facing)
            cut = triangles.area([[plane.down(point) for point in edge] for edge in edges])
            if cut is None:
                self.new.note("fill-lost: An area that's too complicated was left out")
            else:
                more = {}
                faces = [[more.setdefault(plane.up(point), len(more)) for point in three] for three in cut]
                found += self.mesh([], more, faces, shape.fill, layer, SMOOTH)
        if shape.pen:
            lines = curves.strokes(shape, 0)
            lines = [line if shape.open else [*line, line[0]] for line in lines if line]
            self.level += 0.5
            found += self.lines(lines, shape.pen, layer)
            self.level -= 0.5
        return found

    def mesh(self, points, more, faces, fill, layer, smooth, spots=()):
        """A mesh with some points, and the ones after them by their numbers. `spots` are on a texture."""
        points = [*points, *(point for point, number in more.items() if number >= len(points))]
        places, found = {}, []
        for face, own in itertools.zip_longest(faces, spots, fillvalue=()):
            kept = [a != b for a, b in zip(face, [face[-1], *face], strict=False)]
            corners = [[corner] for corner in itertools.compress(face, kept)]
            for corner, spot in zip(corners, itertools.compress(own, kept), strict=False):
                corner.append(places.setdefault(spot, len(places)))
            if len(corners) > 2:
                found.append(corners)
        faces = found
        self.faces += len(faces)
        if self.faces > MOST_FACES:
            raise FormatError(f"{PROGRAM} would need more than {MOST_FACES} faces for this")
        if not faces:
            return []
        name = self.material(fill, layer)
        sides = [[len(face), ON_TEXTURE if len(face[0]) > 1 else 1, 0, -1, face[::-1]] for face in faces]
        return [
            Chunk(
                "mesh",
                [
                    self.name("mesh"),
                    Chunk("material", [name]),
                    Chunk("smoothangle", [smooth]),
                    Chunk("materiallist", [Chunk("materialname", [name])]),
                    Chunk("points", [list(point) for point in points]),
                    *([Chunk("texcoords", [list(place) for place in places])] if places else []),
                    Chunk("faces", [value for side in sides for value in side]),
                ],
            )
        ]


def _round_number(value, up):
    """The nearest of the steps that isn't less than a number, or isn't more."""
    power = 10.0 ** math.floor(math.log10(value))
    if up:
        return next((step for step in STEPS if step * power >= value * (1 - EXACT)), STEPS[-1]) * power
    return max(step for step in STEPS if step == 1 or step * power <= value * (1 + EXACT)) * power


def _look(fill):
    return tuple(fill.colour.rgb), int(fill.cover * 255 + EXACT), fill.texture.name if fill.texture else ""


def _deep(point):
    return tuple(point) if len(point) == 3 else (*point, 0)


def _corners(shape):
    if isinstance(shape, Area):
        points = [point for edge in curves.boundaries(shape, 0) for point in edge]
    elif isinstance(shape, Lines):
        points = [point for line in shape.lines for point in line]
    elif isinstance(shape, Text):
        along = shape.length or len(shape.text) * shape.width
        cos, sin = math.cos(shape.angle), math.sin(shape.angle)
        x, y, z = _deep(shape.position)
        points = [(x + a * cos - b * sin, y + a * sin + b * cos, z) for a in (0, along) for b in (0, shape.height)]
    else:
        points = shape.places
    return [_deep(point) for point in points]


def _third(a, b):
    return tuple(p + (q - p) / 3 for p, q in zip(a, b, strict=True))


def _corner_knots(points, closed):
    """Knots for straight lines, whose handles are a third of the way to the next one."""
    found = []
    for place, here in enumerate(points):
        after = points[(place + 1) % len(points)] if closed or place + 1 < len(points) else None
        before = points[place - 1] if closed or place else None
        out = _third(here, after) if after else _third(here, [2 * a - b for a, b in zip(here, before, strict=True)])
        back = _third(here, before) if before else _third(here, [2 * a - b for a, b in zip(here, after, strict=True)])
        found.append((here, out, back, True))
    return found


def _knots(points):
    """Knots for curves that follow on from each other, and whether they end where they start."""
    points = [_deep(point) for point in points]
    # The program doesn't close a line that only has two knots.
    closed = len(points) > 7 and math.dist(points[0], points[-1]) <= EXACT * max(
        map(math.hypot, *zip(*points)), default=1
    )
    ends, found = points[::3], []
    last = len(ends) - 1
    for place, here in enumerate(ends[:-1] if closed else ends):
        out = points[3 * place + 1] if place < last else None
        back = points[3 * place - 1] if place else points[-2] if closed else None
        out = out or tuple(2 * a - b for a, b in zip(here, back, strict=True))
        back = back or tuple(2 * a - b for a, b in zip(here, out, strict=True))
        one, two = ([a - b for a, b in zip(end, here, strict=True)] for end in (out, back))
        sizes = math.hypot(*one) * math.hypot(*two)
        # The program keeps the handles of a knot in line unless it's a corner.
        corner = sum(a * b for a, b in zip(one, two, strict=True)) > -(1 - 1e-5) * sizes
        found.append((here, out, back, corner))
    return found, closed


def _plain(word):
    """A name with only the letters that are sure to work in one."""
    return "".join(letter for letter in word if " " <= letter <= "~" and letter not in '"\\')


def _number(value):
    if isinstance(value, int):
        return str(value)
    if value == round(value) and abs(value) < 1e6:
        return str(round(value))
    return f"{value:.7g}"


def _word(item):
    if isinstance(item, _Raw):
        return str(item)
    if isinstance(item, str):
        letters = (f"\\{ord(a):03o}" if not " " <= a <= "~" else "\\" + a if a in '"\\' else a for a in item)
        return ("L" if isinstance(item, _Wide) else "") + '"' + "".join(letters) + '"'
    if isinstance(item, list):
        gap = " " if item and isinstance(item[0], list) else ""
        return f"({gap}{' '.join(map(_word, item))}{gap})"
    return _number(item)


def _text(chunk, deep=0):
    """A chunk the way that the program writes them, with two spaces for each that it's in."""
    edge = "  " * deep
    if (
        not any(isinstance(item, (Chunk, _Raw, list)) for item in chunk.items)
        or len(chunk.items) == 1
        and not (isinstance(chunk.items[0], (Chunk, _Raw)))
    ):
        return f"{edge}{chunk.name} {{ {''.join(_word(item) + ' ' for item in chunk.items)}}}"
    lines, row = [f"{edge}{chunk.name} {{"], ""
    if isinstance(chunk.items[0], str) and not isinstance(chunk.items[0], _Raw) or chunk.name == "knot":
        count = 1 if chunk.name != "knot" else 3
        lines[0] += " " + " ".join(map(_word, chunk.items[:count]))
        items = chunk.items[count:]
        if not items:
            return lines[0] + " }"
    else:
        items = chunk.items
    for item in items:
        if isinstance(item, (Chunk, _Raw)):
            lines.append(_text(item, deep + 1) if isinstance(item, Chunk) else edge + "  " + item)
            continue
        word = _word(item)
        if row and len(row) + len(word) + 1 > WIDE:
            lines.append(row)
            row = ""
        row = f"{row} {word}" if row else f"{edge}  {word}"
        if chunk.name == "faces" and isinstance(item, list):
            lines.append(row)
            row = ""
    return "\n".join([*lines, *([row] if row else []), edge + "}"])
