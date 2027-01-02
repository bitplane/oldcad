"""Writes any drawing as a glTF 2.0 model, in metres, for today's 3D viewers and editors."""

import base64
import itertools
import json
import math
import struct
import sys
from array import array
from collections import Counter
from dataclasses import dataclass, field, replace

from oldcad.model import shapes as kinds
from oldcad.model.drawing import UNITS, Object
from oldcad.model.solids import SEAM, SOLIDS, mesh
from oldcad.shared import curves, dimensions, geometry, lettering, parts, pixels, repeats, ruling, textures, triangles
from oldcad.shared.extent import points_of
from oldcad.shared.facing import has_depth, in_space
from oldcad.shared.fonts.caddraw import FONT as STAND_IN
from oldcad.shared.one_sheet import for_one
from oldcad.shared.simplify import DOT, PAGE

VERSIONS = {"glb": "one binary file", "gltf": "text, with the numbers in it as base64"}

FINENESS = 5000  # how many times smaller than the drawing something is before nobody sees it
ROUND = 500  # and smaller than the curve itself
FURTHEST = 1e15  # millimetres
MOST_CORNERS = 2000000  # of triangles and lines
MOST_DASHES = 200000  # in one object
LIFT = 1e-4  # how far something flat is above what it covers, in sizes of the drawing
MOST_LIFT = 0.02  # and all of them together
SQUARES = 32  # across a drawing, to see what covers what
BORDER = 0.03  # of paper, round a drawing without a sheet
FAR = 100  # times its own size that something can be from the middle, to have its numbers counted from there
PALE = 200, 200, 200  # what a solid without a fill is mixed with
POINTS, LINES, TRIANGLES = 0, 1, 4
FLOAT, WHOLE = 5126, 5125
VERTICES, INDICES = 34962, 34963
UNLIT = "KHR_materials_unlit"
NOWHERE = kinds.Place()
NEAREST, EDGE, REPEAT = 9728, 33071, 10497  # how pictures are shown: with sharp pixels, and only once or over and over


def write(original, version="glb"):
    """The bytes of a file, and notes on what it doesn't have."""
    if original.front and original.has_model and any(map(has_depth, original.on(None).walk())):
        original = original.on(None)  # as it's for looking at the model, and not at pictures of it on paper
    original, notes = for_one(original, "glTF")
    writer = _Writer(repeats.shown(original))
    return writer.run(version), [*notes, *writer.new.notes]


@dataclass(frozen=True)
class _Paint:
    rgb: tuple
    cover: float = 1
    lit: bool = False
    picture: tuple = ()  # a whole file and what kind it is
    again: bool = False  # the picture goes on over and over
    name: str = ""  # of the material, if it has one


@dataclass
class _Piece:
    """Some triangles, lines or points, where they are in millimetres."""

    mode: int
    paint: _Paint
    corners: list
    normals: list = ()  # one for each corner, for triangles
    level: int = 0  # how many flat things it's above
    spots: list = ()  # where each corner is on a picture, across and down from its top left, if it has one


@dataclass
class _Part:
    """Everything that a node shows. If it has a place, its numbers are from there."""

    pieces: list = field(default_factory=list)
    place: kinds.Place | None = None
    levels: int = 0
    mesh: tuple | None = None  # its number in the file, and where its middle is


@dataclass
class _Node:
    name: str
    part: _Part = field(default_factory=_Part)
    place: kinds.Place | None = None
    level: int = 0
    inside: dict = field(default_factory=dict)  # other nodes


class _Levels:
    """Says how far up flat things go, so that each is over the ones before it that it covers."""

    def __init__(self, box):
        self.left, self.low = box[:2]
        self.step = max(box[2] - box[0], box[3] - box[1]) / SQUARES or 1
        self.any, self.solid = {}, {}
        self.most = 0
        self.box = None  # round everything

    def _square(self, value, start):
        return max(0, min(SQUARES, int((value - start) / self.step)))

    def put(self, corners, solid, deep=0):
        """The level for something, which can have more levels in itself."""
        xs, ys = [point[0] for point in corners], [point[1] for point in corners]
        old = self.box or (min(xs), min(ys), max(xs), max(ys))
        self.box = min(*xs, old[0]), min(*ys, old[1]), max(*xs, old[2]), max(*ys, old[3])
        across = range(self._square(min(xs), self.left), self._square(max(xs), self.left) + 1)
        up = range(self._square(min(ys), self.low), self._square(max(ys), self.low) + 1)
        squares = [(x, y) for x in across for y in up]
        below = self.any if solid else self.solid
        level = max(below.get(square, -1) for square in squares) + 1
        for square in squares:
            for levels in (self.any, self.solid) if solid else (self.any,):
                levels[square] = max(levels.get(square, 0), level + deep)
        self.most = max(self.most, level + deep)
        return level


class _Full(Exception):
    """There's more in the drawing than a model should have."""


class _Writer:
    def __init__(self, original):
        original = in_space(original)
        self.old = original
        self.new = replace(original, notes=list(original.notes))
        self.seen = [found for found in original.walk() if not isinstance(found.shape, kinds.Marker)]
        self.flat = not any(map(has_depth, self.seen))
        turns = [view.turn for view in original.views.values() if view.open and view.turn]
        # A flat drawing stands up to face you, and a model stands on the ground.
        self.standing = self.flat and all(turn.flat for turn in turns)
        self.upright = self.standing or self.old.up == "y"
        scales = Counter(scale for scale in map(self.scale_of, self.seen) if scale)
        self.scale = scales.most_common(1)[0][0] if scales and self.standing else 1
        if len(scales) > 1 and self.standing:
            self.new.note(
                f"scale-info: Things that aren't at 1:{self.scale:g} are as big as they look beside the ones that are"
            )
        if not self.standing:
            self.without_windows()
        self.box = self.around()
        self.size = max((b - a for a, b in zip(self.box[:3], self.box[3:], strict=True)), default=0)
        known = scales or original.front and self.flat
        self.millimetre = self.scale if known else self.size / PAGE or 1  # how long one on paper is
        self.views = {found.view for found in self.seen if found.view in original.views}
        # Solids without a fill can be seen through, but if they all are it's only how the program draws.
        solids = [found.shape for found in self.seen if isinstance(found.shape, SOLIDS)]
        self.wires = any(solid.fill for solid in solids)
        self.count = 0
        self.materials, self.meshes, self.nodes, self.accessors = {}, [], [], []
        self.vectors, self.numbers = array("f"), array("I")

    # Where things are

    def scale_of(self, found):
        layer, view = self.old.layers.get(found.layer), self.old.views.get(found.view)
        return found.scale or layer and layer.scale or view and view.scale

    def without_windows(self):
        """Leave out the views that only show the model again from another side."""
        chosen, kept = {}, []
        for found in self.seen:
            view = self.old.views.get(found.view)
            model = found.view if view is None or view.same_as is None else view.same_as
            if chosen.setdefault(model, found.view) == found.view:
                kept.append(found)
        self.seen = kept

    def outer(self, found):
        """Where the view of something goes, in millimetres."""
        view = self.old.views.get(found.view)
        size, where = UNITS.get(view and view.unit or self.old.unit, 1), (0, 0, 0)
        if self.standing:
            size *= self.scale / (self.scale_of(found) or 1)
            if view:
                sheet = UNITS[self.old.front.unit] * self.scale if self.old.front else self.scale
                where = *(o * size + c * sheet for o, c in zip(view.origin, view.corner, strict=True)), 0
        place = kinds.Place(where, (size, 0, 0), (0, size, 0), (0, 0, size))
        return view.turn.inside(place) if self.standing and view and view.turn else place

    def place(self, found):
        outer = self.outer(found)
        return found.place.inside(outer) if found.place else outer

    def window(self, found):
        """The left, bottom, right and top of the view that something is in, if others are beside it."""
        view = self.old.views.get(found.view)
        if not self.standing or len(self.views) < 2 or not view or not view.size or view.turn:
            return None
        outer = self.outer(found)
        corner = tuple(-length for length in view.origin)
        far = tuple(a + b for a, b in zip(corner, view.size, strict=True))
        return *outer.point((*corner, 0))[:2], *outer.point((*far, 0))[:2]

    def around(self):
        points = [
            (*place.point(point), 0)[:3]
            for found in self.seen
            for place in [self.place(found)]
            for point in points_of(found.shape)
        ]
        points = [point for point in points if all(abs(value) < FURTHEST for value in point)]
        if not points:
            return 0, 0, 0, 0, 0, 0
        xs, ys, zs = zip(*points, strict=True)
        return min(xs), min(ys), min(zs), max(xs), max(ys), max(zs)

    # What there is

    def run(self, version):
        root = _Node(self.old.front and self.old.front.name or f"{self.old.program} drawing")
        self.levels = _Levels((*self.box[:2], *self.box[3:5]))
        self.shared = {}
        try:
            for _, group in itertools.groupby(self.seen, key=_copy_of):
                self.add(root, list(group))
        except _Full:
            self.new.note("object-lost: There's too much in the drawing to keep all of it")
        self.lift = min(LIFT, MOST_LIFT / (self.levels.most or 1)) * self.size
        if self.standing and (paper := self.paper()):
            root.inside = {"paper": _Node("Paper", paper), **root.inside}
        self.say()
        return self.file(self.node(root), version)

    def add(self, root, group):
        """Put the shapes of one object or one copy of a symbol where they belong."""
        first = group[0]
        number = _first_reference(first.path)
        if number is None:
            for found in group:
                node = self.branch(root, found.path, found.layer, found.shape)
                for piece in self.drawn(found):
                    piece.level = self.levels.put(piece.corners, piece.mode == TRIANGLES) if self.flat else 0
                    node.part.pieces.append(piece)
            return
        reference, place, layer = first.path[number], None, None
        for step in first.path[: number + 1]:
            layer = layer if step.layer is None else step.layer
            if step.place:
                place = step.place.inside(place) if place else step.place
        place = place.inside(self.outer(first))
        target = first.path[number + 1]
        beside = self.branch(root, first.path[:number], layer)
        node = _Node(reference.name.strip() or target.name.strip() or "Symbol")
        beside.inside[len(beside.inside), "copy"] = node
        shares = _can_be_undone(place) and not self.window(first)
        key = target.id, f"{max(place.scale):.9g}", tuple((id(found.shape), *self.look(found)) for found in group)
        part = self.shared.get(key) if shares else None
        if part is None:
            part = _Part([piece for found in group for piece in self.drawn(found)], place if shares else None)
            if self.flat and part.pieces:
                levels = _Levels(_box([point for piece in part.pieces for point in piece.corners]))
                for piece in part.pieces:
                    piece.level = levels.put(piece.corners, piece.mode == TRIANGLES)
                part.levels = levels.most
            if shares:
                self.shared[key] = part
        node.part, node.place = part, place if shares else None
        if self.flat and part.pieces:
            corners = [point for piece in part.pieces for point in piece.corners]
            if shares and part.place is not place:
                back = _undone(part.place)
                box = _box(corners)
                corners = [place.point(back.point((x, y, 0))) for x in box[::2] for y in box[1::2]]
            solid = any(piece.mode == TRIANGLES for piece in part.pieces)
            node.level = self.levels.put(corners, solid, part.levels)

    def branch(self, root, path, layer, shape=None):
        """The node for an object: its layer's, or its own if it has a name or is a solid."""
        node = root
        if layer in self.old.layers:
            name = self.old.layers[layer].name.strip() or f"Layer {layer}"
            node = node.inside.setdefault(("layer", layer), _Node(name))
        for step in path:
            last = step is path[-1] and isinstance(shape, SOLIDS)
            if isinstance(step, Object) and (step.name.strip() or step.trade or last):
                name = step.name.strip() or step.word or "Object"
                node = node.inside.setdefault(("object", id(step)), _Node(name))
        return node

    def look(self, found):
        """The colours of something, which depend on where it is."""
        shape = found.shape
        fill, pen = getattr(shape, "fill", None), getattr(shape, "pen", None)
        return tuple(
            one and self.rgb(one, found) for one in (fill and fill.colour, fill and fill.back, pen and pen.colour)
        )

    def rgb(self, colour, found):
        layer = found.layer if found.shape.layer is None else found.shape.layer
        rgb = self.old.rgb(colour, layer, found.colour)
        if rgb is None:
            return (0, 0, 0) if sum(self.old.paper) > 382 else (255, 255, 255)
        return tuple(max(0, min(255, round(level))) for level in rgb[:3])

    def drawn(self, found):
        """The pieces of a shape, where they're seen."""
        place, window = self.place(found), self.window(found)
        big = max(place.scale) or 1
        points = [point for point in points_of(found.shape) if all(map(math.isfinite, point))]
        own = max((max(values) - min(values) for values in zip(*(p[:2] for p in points), strict=True)), default=0)
        fine = (self.size or 1) / FINENESS / big
        fine = max(min(fine, own / ROUND), fine / 1000) if own else fine
        for one in _Shape(self, found, place, self.millimetre / big, fine).pieces(found.shape):
            one.corners = [(*point, 0)[:3] for point in one.corners]
            if any(not abs(value) < FURTHEST for point in one.corners for value in point):
                self.new.note("object-lost: Something that's too far away was left out")
                continue
            if window:
                one = _clipped(one, window)
            self.count += len(one.corners)
            if self.count > MOST_CORNERS:
                raise _Full
            if one.corners:
                yield one

    def paper(self):
        """The sheet, which is behind everything."""
        if self.old.front:
            left, low, (right, high) = 0, 0, (length * self.scale for length in self.old.millimetres)
        elif not self.levels.box:
            return None
        else:
            left, low, right, high = self.levels.box
            more = max(right - left, high - low) * BORDER
            left, low, right, high = left - more, low - more, right + more, high + more
        if not (right > left and high > low):
            return None
        a, b, c, d = (left, low, 0), (right, low, 0), (right, high, 0), (left, high, 0)
        paint = _Paint(tuple(self.old.paper[:3]))
        return _Part([_Piece(TRIANGLES, paint, [a, b, c, a, c, d], [(0, 0, 1)] * 6, -5)])

    def say(self):
        """Notes on what a model hasn't got."""
        if self.old.unit not in UNITS:
            self.new.note("unit-info: Nobody knows what unit it's in, so it's taken to be millimetres")
        off = [number for number, layer in self.old.layers.items() if not layer.visible]
        items = list(self.old.everything())
        if any(item.layer in off for item in items if item.layer is not None) or any(
            not item.visible for item in items
        ):
            self.new.note("object-lost: What was hidden was left out")
        if not self.standing and tuple(self.old.paper) != (255, 255, 255):
            self.new.note("colour-lost: The colour of the background was left out, as the viewer has its own")

    # The file

    def node(self, node):
        """Write a node and what's in it, and give its number."""
        found = {"name": "".join(letter if letter.isprintable() else " " for letter in node.name)}
        number = len(self.nodes)
        self.nodes.append(found)
        if node.part.pieces:
            if node.part.mesh is None:
                node.part.mesh = self.mesh(node.part, found["name"])
            shown, middle = node.part.mesh
            if shown is not None:
                found["mesh"] = shown
                found |= self.moved(node, middle)
        inside = [self.node(other) for other in node.inside.values()]
        if inside:
            found["children"] = inside
        return number

    def turned(self, point):
        return tuple(point) if self.upright else (point[0], point[2], -point[1])

    def moved(self, node, middle):
        """Where a mesh goes."""
        if not node.place:
            return {"translation": list(middle)} if any(middle) else {}
        place, size = node.place, UNITS.get(self.old.unit, 1)
        axes = [tuple(length / size for length in axis) for axis in (place.x, place.y, place.z)]
        if not self.upright:
            axes = [self.turned(axis) for axis in (axes[0], axes[2], tuple(-length for length in axes[1]))]
        x, y, z = place.origin
        start = tuple(length / 1000 for length in self.turned((x, y, z + node.level * self.lift * self.flat)))
        where = [
            at + sum(axis[row] * length for axis, length in zip(axes, middle, strict=True))
            for row, at in enumerate(start)
        ]
        if axes == [(1, 0, 0), (0, 1, 0), (0, 0, 1)]:
            return {"translation": where} if any(where) else {}
        return {"matrix": [*(value for axis in axes for value in (*axis, 0)), *where, 1]}

    def mesh(self, part, name):
        """Write a mesh, and give its number and where its middle is. There isn't one if it's too small to have a size."""
        size, back, over = UNITS.get(self.old.unit, 1), None, False
        if part.place:
            back = _undone(part.place)
            (a, b, c), (d, e, f), (g, h, i) = part.place.x, part.place.y, part.place.z
            over = a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g) < 0
        groups = {}
        for piece in part.pieces:
            up = piece.level * self.lift if self.flat else 0
            corners = [(x, y, z + up) for x, y, z in piece.corners]
            normals, spots = piece.normals, piece.spots
            if back:
                corners = [tuple(length * size for length in back.point(point)) for point in corners]
                axes = part.place.x, part.place.y, part.place.z
                normals = [triangles.unit([triangles.dot(axis, way) for axis in axes]) for way in normals]
            corners = [tuple(length / 1000 for length in self.turned(point)) for point in corners]
            normals = [self.turned(way) for way in normals]
            if over and piece.mode == TRIANGLES:
                corners, normals, spots = map(_turned_over, (corners, normals, spots))
            points, ways, places = groups.setdefault((piece.mode, piece.paint), ([], [], []))
            points += corners
            ways += normals
            places += spots
        every = [point for points, *_ in groups.values() for point in points]
        low, high = ([pick(values) for values in zip(*every, strict=True)] for pick in (min, max))
        middle = (0, 0, 0)
        if max(map(abs, (*low, *high))) > FAR * max(b - a for a, b in zip(low, high, strict=True)):
            middle = tuple((a + b) / 2 for a, b in zip(low, high, strict=True))
        primitives = []
        for (mode, paint), (points, ways, places) in groups.items():
            if primitive := self.primitive(mode, points, ways, middle, places):
                primitives.append(primitive | {"mode": mode, "material": self.material(paint)})
        if not primitives:
            return None, middle
        self.meshes.append({"name": name, "primitives": primitives})
        return len(self.meshes) - 1, middle

    def primitive(self, mode, points, ways, middle, spots=()):
        """Write the corners of some triangles, lines or points, each of them once."""
        moved = array("f", (a - b for point in points for a, b in zip(point, middle, strict=True)))
        corners = list(zip(moved[::3], moved[1::3], moved[2::3], strict=True))
        if mode == TRIANGLES:
            corners = list(zip(corners, ways, spots or [None] * len(corners), strict=True))
        each = {POINTS: 1, LINES: 2, TRIANGLES: 3}[mode]
        known, indices = {}, array("I")
        for group in zip(*[iter(corners)] * each, strict=True):
            if mode == LINES and group[0] == group[1]:
                continue
            if mode == TRIANGLES and not triangles.normal([corner[0] for corner in group]):
                continue
            indices.extend(known.setdefault(corner, len(known)) for corner in group)
        if not indices:
            return None
        found = {"attributes": {}}
        lists = {"POSITION": [corner[0] for corner in known] if mode == TRIANGLES else list(known)}
        if mode == TRIANGLES:
            lists["NORMAL"] = [corner[1] for corner in known]
        if spots:
            lists["TEXCOORD_0"] = [(*corner[2], 0) for corner in known]
        for name, vectors in lists.items():
            about = {"bufferView": 0, "byteOffset": 4 * len(self.vectors), "componentType": FLOAT}
            about |= {"count": len(vectors), "type": "VEC2" if name == "TEXCOORD_0" else "VEC3"}
            if name == "POSITION":
                about["min"], about["max"] = ([pick(v) for v in zip(*vectors, strict=True)] for pick in (min, max))
            self.vectors.extend(value for vector in vectors for value in vector)
            found["attributes"][name] = len(self.accessors)
            self.accessors.append(about)
        about = {"bufferView": 1, "byteOffset": 4 * len(self.numbers), "componentType": WHOLE}
        self.accessors.append(about | {"count": len(indices), "type": "SCALAR"})
        self.numbers.extend(indices)
        return found | {"indices": len(self.accessors) - 1}

    def material(self, paint):
        return self.materials.setdefault(paint, len(self.materials))

    def file(self, root, version):
        about = {"program": self.old.program, "unit": self.old.unit, "background": list(self.old.paper)}
        found = {
            "asset": {"version": "2.0", "generator": "oldcad"},
            "scene": 0,
            "scenes": [{"nodes": [root], "extras": about}],
            "nodes": self.nodes,
        }
        data = b""
        if self.meshes:
            vectors, numbers = _little(self.vectors), _little(self.numbers)
            data = vectors + numbers
            used = list(dict.fromkeys((paint.picture, paint.again) for paint in self.materials if paint.picture))
            pictures = list(dict.fromkeys(picture for picture, _ in used))
            found |= {
                "meshes": self.meshes,
                "materials": [_material(paint, used) for paint in self.materials],
                "accessors": self.accessors,
                "bufferViews": [
                    {"buffer": 0, "byteLength": len(vectors), "byteStride": 12, "target": VERTICES},
                    {"buffer": 0, "byteOffset": len(vectors), "byteLength": len(numbers), "target": INDICES},
                ],
            }
            for picture, kind in pictures:
                found["bufferViews"].append({"buffer": 0, "byteOffset": len(data), "byteLength": len(picture)})
                data += picture + bytes(-len(picture) % 4)
            if pictures:
                places = range(len(pictures))
                found["images"] = [
                    {"bufferView": 2 + place, "mimeType": f"image/{pictures[place][1]}"} for place in places
                ]
                ways = sorted({paint.again for paint in self.materials if paint.picture})
                wraps = [REPEAT if again else EDGE for again in ways]
                found["samplers"] = [{"magFilter": NEAREST, "wrapS": wrap, "wrapT": wrap} for wrap in wraps]
                found["textures"] = [
                    {"source": pictures.index(picture), "sampler": ways.index(again)} for picture, again in used
                ]
            found["buffers"] = [{"byteLength": len(data)}]
            if not all(paint.lit for paint in self.materials):
                found["extensionsUsed"] = [UNLIT]
        if version == "gltf":
            if data:
                found["buffers"][0]["uri"] = "data:application/octet-stream;base64," + base64.b64encode(data).decode()
            return json.dumps(found, indent=1).encode()
        text = json.dumps(found, separators=(",", ":")).encode()
        text += b" " * (-len(text) % 4)
        chunks = struct.pack("<I4s", len(text), b"JSON") + text
        if data:
            chunks += struct.pack("<I4s", len(data), b"BIN\0") + data
        return struct.pack("<4sII", b"glTF", 2, 12 + len(chunks)) + chunks


class _Shape:
    """Turns one shape that's seen into pieces."""

    def __init__(self, writer, found, place, real, fine):
        self.writer, self.found, self.place, self.real, self.fine = writer, found, place, real, fine
        self.note = writer.new.note

    def pieces(self, shape):
        for one in self.simpler(shape):
            if isinstance(one, SOLIDS):
                yield from self.solid(one)
            elif isinstance(one, kinds.Area):
                yield from self.area(one)
            elif isinstance(one, kinds.Reference):
                self.note("symbol-lost: A symbol that isn't in the file was left out")
            elif isinstance(one, kinds.Text):
                yield from self.text(one)
            elif isinstance(one, kinds.Picture):
                yield from self.picture(one)
            elif isinstance(one, curves.STROKES):
                if isinstance(one, curves.CURVES):
                    self.note("curve-changed: A curve became short lines")
                yield from self.lines(curves.strokes(one, self.fine), one.pen)

    def picture(self, shape):
        """Two triangles with a picture on them, or a frame."""
        found = pixels.as_one_of(shape.data, ("png", "jpeg"))
        if not found:
            self.note("picture-lost: There's only a frame for a picture that isn't here or can't be read")
            yield from self.lines([[*shape.corners, shape.corners[0]]], shape.frame.pen)
            return
        corners = list(zip(self.put(shape.corners), ((0, 1), (1, 1), (1, 0), (0, 0)), strict=True))
        corners = [corners[number] for number in (0, 1, 2, 0, 2, 3)]
        way = triangles.normal([point for point, _ in corners[:3]])
        if not way:
            return
        if self.writer.flat and way[2] < 0:
            corners, way = corners[::-1], tuple(-length for length in way)
        points, spots = map(list, zip(*corners, strict=True))
        paint = _Paint((255, 255, 255), 1, not self.writer.flat, found)
        yield _Piece(TRIANGLES, paint, points, [way] * 6, spots=spots)

    def simpler(self, shape):
        if isinstance(shape, kinds.Table):
            return parts.table(shape)
        if isinstance(shape, kinds.Text) and shape.along:
            return parts.text_along(shape, self.fine)
        if isinstance(shape, kinds.Dimension):
            self.note("dimension-changed: A dimension became a line between what it measures")
            found = dimensions.in_parts(shape, 2.5 * self.real)
            heights = [point[2] for point in shape.places if len(point) == 3]
            if any(heights):
                middle = sum(heights) / len(shape.places)
                texts = [one for one in found if isinstance(one, kinds.Text)]
                found = [kinds.Line(list(shape.places), shape.pen or kinds.Pen())]
                found += [replace(one, position=(*one.position[:2], middle)) for one in texts]
            return found
        if isinstance(shape, (kinds.Line, kinds.Arc)) and any(shape.ends):
            return [replace(shape, ends=("", ""), end_sizes=(0, 0)), *parts.line_ends(shape, self.real)]
        return [shape]

    def rgb(self, colour):
        return self.writer.rgb(colour, self.found)

    def put(self, points):
        return [(*self.place.point(point), 0)[:3] for point in points]

    def solid(self, shape):
        shape = mesh(shape, self.fine)
        fill, pen = shape.fill, shape.pen
        if not fill and not pen:
            return
        points = self.put(shape.places)
        if fill or not self.writer.wires:
            yield from self.faces(shape, points)
        if pen:
            sides = {}
            for face, shown in zip(shape.faces, shape.sides(), strict=True):
                for a, b, side in zip(face, [*face[1:], *face[:1]], shown, strict=True):
                    if side:
                        sides[min(a, b), max(a, b)] = None
            corners = [points[number] for side in sides for number in side]
            yield _Piece(LINES, _Paint(self.rgb(pen.colour)), corners)

    def faces(self, shape, points):
        fill, pen, cover, picture = shape.fill, shape.pen, 1, None
        if not fill:
            self.note("fill-changed: A solid without a fill has a pale one")
            rgb = self.pale(pen)
        else:
            rgb, cover = self.rgb(fill.colour), self.cover(fill)
            rgb = self.pale(pen) if self.hides(rgb, pen) else rgb
            picture = self.texture(fill)
        pieces, name = {}, fill.material if fill else ""
        places = shape.on_texture if picture else []
        finders = {}
        for triangle, looks, number in triangles.solid(points, shape.faces, shape.smooth if shape.smooth > SEAM else 0):
            own = number < len(places) and places[number]
            if own and number not in finders:
                corners = [points[corner] for corner in shape.faces[number]]
                finders[number] = textures.spot_finder(corners, own)
            if own:
                paint = _Paint(rgb, cover, True, picture, True, name)
            else:
                paint = _Paint(textures.tinted(fill, rgb) if fill else rgb, cover, True, name=name)
            piece = pieces.setdefault(paint, _Piece(TRIANGLES, paint, [], [], spots=[]))
            piece.corners += triangle
            piece.normals += looks
            if own:
                piece.spots += [(across, 1 - up) for across, up in map(finders[number], triangle)]
        yield from pieces.values()

    def texture(self, fill):
        """The picture of a fill and what kind of file it is, or None if it can't be there."""
        if not fill.texture:
            return None
        found = pixels.as_one_of(fill.texture.data, ("png", "jpeg"))
        if not found:
            self.note(textures.NOT_HERE)
        return found

    def pale(self, pen):
        return _mixed(self.rgb(pen.colour), PALE, 0.25)

    def hides(self, rgb, pen):
        """Whether a face is only there to hide what's behind it, as it's like the dark screen that it's drawn on."""
        paper = self.writer.old.paper
        return pen and not self.writer.flat and rgb == tuple(paper) and sum(paper) <= 382

    def cover(self, fill):
        return 0.5 if fill.shade else round(max(0, min(1, fill.cover)), 3)

    def area(self, shape):
        fill = shape.fill
        edges = [[(*point, 0)[:3] for point in edge] for edge in curves.boundaries(shape, self.fine)]
        edges = [edge for edge in edges if len(edge) > 2]
        facing = triangles.normal(max(edges, key=_reach)) if edges else None
        if facing:
            plane = triangles.Plane(edges[0], facing)
            flat = [[plane.down(point) for point in edge] for edge in edges]
            if fill.pattern:
                self.note("fill-lost: The pattern of an area isn't in the file, so it's plain")
            drawn = {}
            for rule in ruling.rules_of(fill):
                colour = ruling.pen_of(rule, fill).colour
                drawn.setdefault(colour, []).extend(ruling.lines(flat, rule, self.real))
            if paint := self.paint(fill, shape.pen):
                picture = None if ruling.is_ruled(fill) or fill.dots else self.texture(fill)
                spot = None
                if picture:
                    paint = replace(paint, picture=picture, again=True)
                    sides = [count * DOT * self.real for count in pixels.size_of(picture[0])]
                    xs, ys = zip(*(point for points in flat for point in points), strict=True)
                    left, top = min(xs), max(ys)

                    def spot(point):
                        x, y = plane.down(point)
                        return (x - left) / sides[0], (top - y) / sides[1]

                yield from self.filled(edges, flat, plane, facing, paint, spot)
            for colour, lines in drawn.items():
                corners = [plane.up(point) for line in lines for point in line]
                if corners:
                    yield _Piece(LINES, _Paint(self.rgb(colour)), self.put(corners))
        if shape.pen:
            yield from self.lines(curves.strokes(shape, self.fine), shape.pen)

    def paint(self, fill, pen):
        """What an area is filled with, or None if it's only ruled with lines."""
        back, lit = fill.back and self.rgb(fill.back), not self.writer.flat
        if ruling.is_ruled(fill):
            return back and _Paint(back, 1, lit)
        cover = self.cover(fill)
        if fill.dots:
            self.note("fill-changed: A pattern of dots became an even mix of its colours")
            cover = round(sum(row.bit_count() for row in fill.dots) / (8 * len(fill.dots)), 3)
        rgb = self.rgb(fill.colour)
        if self.hides(rgb, pen):
            rgb = self.pale(pen)
        if back:
            return _Paint(_mixed(rgb, back, cover), 1, lit)
        return _Paint(rgb, cover, lit) if cover else None

    def filled(self, edges, flat, plane, facing, paint, spot=None):
        """The triangles of an area. One that isn't quite flat keeps its own corners. `spot` is for its texture."""
        if len(edges) == 1 and plane.off(edges[0]) > self.fine / 100:
            found = triangles.face(edges[0], facing)
        else:
            found = triangles.area(flat)
            if found is None:
                self.note("fill-lost: An area with too many corners lost its fill")
                return
            found = [[plane.up(point) for point in triangle] for triangle in found]
        corners = [point for triangle in found for point in triangle]
        yield from self.level(self.put(corners), paint, list(map(spot, corners)) if spot else ())

    def level(self, corners, paint, spots=()):
        """A piece of triangles, whose normals are their own. On the flat they all look at you."""
        kept, normals, places = [], [], []
        for number, triangle in enumerate(zip(*[iter(corners)] * 3, strict=True)):
            own = spots[number * 3 : number * 3 + 3]
            way = triangles.normal(triangle)
            if way is None:
                continue
            if way[2] < 0 and (self.writer.flat or way[2] < -0.999999):
                triangle, own, way = triangle[::-1], own[::-1], tuple(-length for length in way)
            kept += triangle
            places += own
            normals += [way] * 3
        if kept:
            yield _Piece(TRIANGLES, paint, kept, normals, spots=places)

    def lines(self, lines, pen):
        """What a pen draws: lines without a width, or the area that they cover if they have one."""
        real = self.real
        across = pen.width * (real if pen.on_paper else 1)
        dashes = tuple(length * (real if pen.on_paper else 1) for length in pen.dashes)
        dashes = dashes or tuple(count * DOT * real for count in pen.dots)
        lines = [list(line) for line in lines if line]
        if sum(dashes) > 0:
            lines = geometry.split_dashes(lines, dashes * (1 + len(dashes) % 2), MOST_DASHES)
        rgb = self.rgb(pen.colour)
        if pen.weight < 1 and self.writer.standing:
            rgb = _mixed(rgb, self.writer.old.paper, pen.weight)
        paint = _Paint(rgb)
        if pen.weight > 1 and not across:
            self.note("width-changed: Lines are as thin as the viewer makes them, as glTF has no heavier ones")
        if across > DOT * real:
            heights = {point[2] if len(point) == 3 else 0 for line in lines for point in line}
            if len(heights) == 1:
                yield from self.wide(lines, across, heights.pop(), pen, paint)
                return
            if heights:
                self.note("width-changed: A wide line that isn't level became a thin one")
        thin, dots = [], []
        for line in lines:
            line = self.put(line)
            pairs = [pair for pair in itertools.pairwise(line) if pair[0] != pair[1]]
            thin += itertools.chain(*pairs)
            if not pairs:
                dots.append(line[0])
        if thin:
            yield _Piece(LINES, paint, thin)
        if dots:
            yield _Piece(POINTS, paint, dots)

    def wide(self, lines, across, height, pen, paint):
        corners, edges = [], []
        for line in lines:
            line = [point[:2] for point in line]
            line = [a for a, b in zip(line, [None, *line], strict=False) if a != b]
            if pen.round and pen.filled and line:
                for end in {line[0], line[-1]}:
                    disc = geometry.disc(end, across / 2, self.fine)
                    corners += [point for a, b in itertools.pairwise(disc) for point in (end, a, b)]
            if len(line) < 2:
                continue
            left, right = geometry.offset(line, across / 2), geometry.offset(line, -across / 2)
            edges += itertools.chain(*itertools.pairwise([*left, *reversed(right), left[0]]))
            sides = itertools.pairwise(zip(left, right, strict=True))
            corners += [point for (a, b), (c, d) in sides for point in (a, b, d, a, d, c)]
        if pen.filled:
            yield from self.level(self.put([(*point, height) for point in corners]), paint)
        elif edges:
            yield _Piece(LINES, paint, self.put([(*point, height) for point in edges]))

    def text(self, shape):
        """The lines of its letters, which are plain ones if its font isn't in the file."""
        if shape.on_paper:
            sizes = {name: getattr(shape, name) * self.real for name in ("height", "width", "length")}
            shape = replace(shape, on_paper=False, **sizes)
        self.note("text-changed: A text became lines")
        if shape.font not in lettering.KNOWN:
            font = lettering.KNOWN[STAND_IN]
            lost = {letter for letter in shape.text if not letter.isspace() and letter not in font.letters}
            if lost:
                self.note(f"text-lost: Some letters were left out: {''.join(sorted(lost)[:20])}")
            elif shape.text.strip():
                self.note("text-changed: Texts have plain letters, as their font isn't in the file")
            width = shape.width or shape.height * font.width / font.height
            shape = replace(shape, font=STAND_IN, width=width)
        if shape.height:
            drawn = lettering.lines(shape)
            yield from self.lines(drawn.lines, replace(drawn.pen, dashes=(), dots=()))


def _copy_of(found):
    """What's the same for everything in one copy of a symbol, or in one object."""
    number = _first_reference(found.path)
    path = found.path if number is None else found.path[: number + 1]
    return found.view, tuple(map(id, path))


def _first_reference(path):
    return next((number for number, step in enumerate(path) if isinstance(step, kinds.Reference)), None)


def _reach(points):
    return sum(max(values) - min(values) for values in zip(*points, strict=True))


def _box(points):
    xs, ys = [point[0] for point in points], [point[1] for point in points]
    return min(xs), min(ys), max(xs), max(ys)


def _can_be_undone(place):
    """Whether it only moves, turns, mirrors and stretches along its axes, which is all that a node can do."""
    axes = place.x, place.y, place.z
    sizes = [math.hypot(*axis) for axis in axes]
    if place.eye or not min(sizes) > 1e-9 * max(sizes) or not all(abs(v) < FURTHEST for v in place.origin):
        return False
    return all(
        abs(sum(p * q for p, q in zip(axes[a], axes[b], strict=True))) < 1e-7 * sizes[a] * sizes[b]
        for a, b in ((0, 1), (0, 2), (1, 2))
    )


def _undone(place):
    """The place that puts things back where they were, for one whose axes are square to each other."""
    axes = place.x, place.y, place.z
    sizes = [sum(length * length for length in axis) for axis in axes]
    columns = [tuple(axis[row] / size for axis, size in zip(axes, sizes, strict=True)) for row in range(3)]
    origin = tuple(-sum(o * column[row] for o, column in zip(place.origin, columns, strict=True)) for row in range(3))
    return kinds.Place(origin, *columns)


def _turned_over(corners):
    """Triangles that go round the other way."""
    return [point for a, b, c in zip(*[iter(corners)] * 3, strict=True) for point in (a, c, b)]


def _clipped(piece, window):
    """The part of something flat that's in a view."""
    corners, spots = [], []
    if piece.mode == POINTS:
        corners = [p for p in piece.corners if window[0] <= p[0] <= window[2] and window[1] <= p[1] <= window[3]]
    elif piece.mode == LINES:
        for pair in zip(*[iter(piece.corners)] * 2, strict=True):
            for line in geometry.clip_line([point[:2] for point in pair], window):
                corners += [(*point, 0) for point in line]
    else:
        for number, triangle in enumerate(zip(*[iter(piece.corners)] * 3, strict=True)):
            left = geometry.clip_area([point[:2] for point in triangle], window)
            for a, b in itertools.pairwise(left[1:]):
                corners += [(*left[0], 0), (*a, 0), (*b, 0)]
                if piece.spots:
                    own = piece.spots[number * 3 : number * 3 + 3]
                    spots += [_spot(point, triangle, own) for point in (left[0], a, b)]
    return replace(
        piece, corners=corners, spots=spots, normals=[(0, 0, 1)] * len(corners) if piece.mode == TRIANGLES else ()
    )


def _spot(point, triangle, spots):
    """Where a point in a triangle is on a picture, from where the corners are on it."""
    (ax, ay), (bx, by), (cx, cy) = (corner[:2] for corner in triangle)
    size = (bx - ax) * (cy - ay) - (cx - ax) * (by - ay)
    b = ((point[0] - ax) * (cy - ay) - (cx - ax) * (point[1] - ay)) / size
    c = ((bx - ax) * (point[1] - ay) - (point[0] - ax) * (by - ay)) / size
    return tuple(p + (q - p) * b + (r - p) * c for p, q, r in zip(*spots, strict=True))


def _mixed(rgb, other, share):
    return tuple(round(a * share + b * (1 - share)) for a, b in zip(rgb, other, strict=True))


def _linear(level):
    """How bright a level of 0 to 255 really is, as glTF wants it."""
    level /= 255
    return round(level / 12.92 if level <= 0.04045 else ((level + 0.055) / 1.055) ** 2.4, 6)


def _material(paint, used):
    look = {"baseColorFactor": [*map(_linear, paint.rgb), paint.cover], "metallicFactor": 0}
    look["roughnessFactor"] = 0.9
    found = {"name": "#" + "".join(f"{level:02x}" for level in paint.rgb), "pbrMetallicRoughness": look}
    found["doubleSided"] = True
    if paint.picture:
        found["name"] = "Picture"
        look["baseColorTexture"] = {"index": used.index((paint.picture, paint.again))}
        if paint.picture[1] == "png":
            found["alphaMode"] = "MASK"  # as it can have see-through pixels
    if paint.name:
        found["name"] = paint.name
    if paint.cover < 1:
        found["alphaMode"] = "BLEND"
    if not paint.lit:
        found["extensions"] = {UNLIT: {}}
    return found


def _little(numbers):
    """The bytes of an array, with the lowest first."""
    if sys.byteorder == "big":
        numbers = numbers[:]
        numbers.byteswap()
    return numbers.tobytes()
