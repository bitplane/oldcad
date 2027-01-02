"""Turns a general drawing into a ProtoCAD 3D file."""

import math
import struct
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.protocad import document as raw
from oldcad.formats.protocad import letters, views
from oldcad.formats.protocad.convert import PAPER, convert
from oldcad.formats.protocad.document import Document, Looking, Record, pack_points, pack_real
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Area, Bezier, BSpline, Fill, Line, Text
from oldcad.model.solids import SOLIDS, Mesh
from oldcad.shared import curves, geometry
from oldcad.shared.extent import around
from oldcad.shared.simplify import Limits, simplify

LAYERS = 32
MOST_OBJECTS, MOST_POINTS = 10000, 32512  # that the program has room for
MOST_TOGETHER = 250  # objects to put in one group, as the program can't shade one with nearly 300
FURTHEST = (2**31 - 1) // raw.FACTOR
LEAST = 5  # units across, for a drawing that isn't rounded too much
COARSER = 4  # times, if there are too many points
TRIES = 5
SIMILAR = 1e-6  # of the size of something, for places that are the same
# How the program looks at a new drawing: dots of its window, and the angles for perspective.
WINDOW, FOOT, EDGE = (527, 425), 427, 24
UP, AROUND, LENS, DISTANCE = math.radians(30), math.radians(45), math.radians(45), 2
FURTHEST_DOT = 32000
_BRIGHT = (255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0), (255, 0, 255), (0, 255, 255), (255, 255, 255)
_DARK = (127, 0, 0), (0, 127, 0), (0, 0, 127), (127, 127, 0), (127, 0, 127), (0, 127, 127), (127, 127, 127)
COLOURS = (*_BRIGHT, *_DARK, (64, 0, 0), (64, 64, 0)) * 2  # of the layers in a new drawing


def _is_plain(curve):
    """Whether a curve is the kind that the program has: quadratic, with even steps.

    Both ends are used twice, or it goes all the way around. The program rounds off any other that closes.
    """
    points = curve.points
    if curve.degree != 2 or curve.knots or curve.weights or len(points) < 4:
        return False
    return _goes_around(points) or (points[0] == points[1] != points[-1] == points[-2])


def _goes_around(points):
    return len(points) > 4 and points[0] == points[-2] and points[1] == points[-1] != points[0]


LIMITS = Limits(
    program="ProtoCAD 3D",
    unit="mm",
    shapes=(Line, Bezier, Area, Text, Mesh),
    fills=(Fill(),),
    paper=PAPER,
    own_colours=False,
    layers=LAYERS,
    layer_name=12,
    text=255,
    letters="ascii",
    aligns=("left",),
    length_of=letters.length,
    points=1000,
    degree=2,
    heights=True,
    groups=True,
    holes=True,
    furthest=FURTHEST,
    keeps=lambda thing: isinstance(thing, BSpline) and _is_plain(thing),
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was.
    """
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    if before and before == original:
        return source.data, []
    if before and before.unit != original.unit:
        source = before = None
    were = {item.id: item for item in before.everything()} if before else {}
    same = {item.id for item in original.everything() if item.source and were.get(item.id) == item}
    original = _in_wire(original, same)
    limits = replace(LIMITS, unit=before.unit if before else _unit_for(original), palette=_palette(original))
    tolerance = None
    for _ in range(TRIES):
        new = simplify(original, limits, tolerance, same)
        records = _Records(new, same, were).run()
        if sum(map(_count, records)) <= MOST_POINTS:
            break
        # Only curves get any coarser.
        tolerance = COARSER * (tolerance or _across(original, limits.unit) / 5000)
    if sum(1 for record in records for _ in record.everything()) > MOST_OBJECTS:
        new.note(f"file-info: ProtoCAD 3D only has room for {MOST_OBJECTS} objects, so it may not open this")
    elif sum(map(_count, records)) > MOST_POINTS:
        new.note(f"file-info: ProtoCAD 3D only has room for {MOST_POINTS} points, so it may not open this")
    settings = _settings(new, records, source)
    data = b"".join(map(raw.pack_record, [*settings, Record(raw.END, b""), *records]))
    return raw.MAGIC + data, new.notes


def _in_wire(original, same):
    """The drawing without what fills the faces that have edges, as it's the edges that give things their colour."""

    def bare(item):
        children = [bare(child) for child in item.children]
        shapes, drawn = ([plain(shape) for shape in some or ()] for some in (item.shapes, item.drawn))
        if item.id in same or not item.children and shapes == item.shapes and drawn == (item.drawn or []):
            return item
        return replace(item, children=children, shapes=shapes, drawn=None if item.drawn is None else drawn)

    def plain(shape):
        if not getattr(shape, "pen", None) or not getattr(shape, "fill", None):
            return shape
        if isinstance(shape, Area) and original.rgb(shape.fill.colour) == original.paper:
            return replace(shape, fill=Fill(shape.pen.colour))
        return replace(shape, fill=None) if isinstance(shape, SOLIDS) else shape

    return replace(original, objects=[bare(item) for item in original.objects])


def _across(original, unit):
    """How wide or high a drawing is, in one of the program's units."""
    left, low, right, high = around(original)
    return max(right - left, high - low) / UNITS[unit] or 1


def _unit_for(original):
    """The drawing's own unit if the program has it, or else one like it."""
    unit = {"cm": "mm", "km": "m", "yd": "ft", "mi": "ft"}.get(original.unit, original.unit)
    unit = unit if unit in raw.UNITS.values() else "mm"
    if _across(original, unit) < LEAST:
        return "mm"
    furthest = max(map(abs, around(original))) / UNITS[unit]
    return "m" if furthest > FURTHEST / 2 else unit


def _palette(original):
    """All the colours that are used, as the program can have any but an object only has its layer's."""
    found = [PAPER, (0, 0, 0), (255, 255, 255)]
    looks = [layer.colour for layer in original.layers.values()]
    for item in original.everything():
        for shape in (*item.shapes, *(item.drawn or ())):
            looks += [look.colour for name in ("pen", "fill") if (look := getattr(shape, name, None))]
    found += [original.rgb(colour) for colour in looks if not colour.by]
    return tuple(tuple(rgb) for rgb in dict.fromkeys(found) if rgb)


def _count(record):
    return sum(len(one.points) for one in record.everything() if one.type not in (*raw.WITH_PARTS, raw.TEXT))


class _Records:
    """The records for everything in a drawing that's been cut down to what there is."""

    def __init__(self, new, same, were):
        self.new, self.same, self.were = new, same, were

    def run(self):
        first = next(iter(self.new.layers))
        return [record for item in self.new.objects for record in self.object(item, first)]

    def object(self, item, layer):
        layer = layer if item.layer is None else item.layer
        if item.id in self.same:
            return [item.source]
        found = [record for shape in item.shapes for record in self.shape(shape, layer)]
        inside = [record for child in item.children for record in self.object(child, layer)]
        if not item.children:
            return found
        if item.word == "face with holes" and inside and all(map(_is_face, inside)):
            return [_group(inside, raw.HOLES)]
        return [*found, *_grouped(inside)]

    def shape(self, shape, layer):
        make = {Line: self.line, Bezier: self.curve, BSpline: self.curve, Area: self.area}
        make |= {Text: self.text, Mesh: self.mesh}
        return make[type(shape)](shape, layer)

    def points(self, kind, layer, points):
        return Record(kind, bytes([layer]) + _packed(points))

    def line(self, shape, layer):
        points = [*shape.places, shape.places[0]] if shape.closed else shape.places
        return [self.points(raw.LINE if len(points) == 2 else raw.OUTLINE, layer, points)]

    def curve(self, shape, layer):
        if isinstance(shape, Bezier):
            return [self.points(raw.BEZIER, layer, shape.places)]
        points = shape.places[:-1] if _goes_around(shape.places) else shape.places[1:-1]
        return [self.points(raw.SPLINE, layer, points)]

    def area(self, shape, layer):
        """Faces, whose edges are all that there is to see until the program shades them."""
        self.new.note("fill-info: ProtoCAD 3D only fills an area when it shades the drawing")
        fine = max((_size(loop) for loop in shape.boundaries if isinstance(loop, list)), default=1) / 1000 or 1
        loops = [loop for loop in curves.boundaries(shape, fine) if len(loop) > 2]
        found = []
        for group in geometry.separate(loops):
            # The outside one has to be first.
            group.sort(key=_size, reverse=True)
            edges = [self.points(raw.OUTLINE, layer, [*loop, loop[0]]) for loop in group]
            found += [_group(edges, raw.HOLES)] if len(edges) > 1 else edges
        return found

    def text(self, shape, layer):
        if not shape.text:
            return []
        height = shape.height / letters.TALL
        down = height * letters.DROP
        x, y = shape.position[:2]
        place = x + down * math.sin(shape.angle), y - down * math.cos(shape.angle), *shape.position[2:]
        said = shape.text.encode(raw.LETTERS, "replace")[:255]
        try:
            size = struct.pack("<2i", round(height * raw.FACTOR), round(shape.width * raw.FACTOR))
        except struct.error:
            raise FormatError("A text is too big for ProtoCAD 3D") from None
        angle = math.remainder(shape.angle, math.tau)
        turns = bytes(12) + pack_real(angle)
        return [Record(raw.TEXT, bytes([layer]) + _packed([place]) + size + turns + bytes([len(said)]) + said)]

    def mesh(self, shape, layer):
        """Rows of points where the faces make those, and the other faces one by one."""
        if shape.hidden or shape.smooth:
            self.new.note("solid-changed: Every side of a solid's faces shows")
        grids, faces = _grids(shape.faces)
        found = []
        for rows in grids:
            points = _packed(shape.places[place] for row in rows for place in row)
            found.append(Record(raw.MESH, struct.pack("<BHH", layer, len(rows[0]), len(rows)) + points))
        for face in faces:
            corners = [shape.places[place] for place in face]
            if len(corners) in (3, 4):
                found.append(Record(raw.FACE, struct.pack("<BH", layer, 0) + _packed(corners)))
            elif len(corners) > 4:
                found.append(self.points(raw.OUTLINE, layer, [*corners, corners[0]]))
        return _grouped(found)


def _packed(points):
    """The bytes for some places, whose z goes the other way in the file."""
    return pack_points((x, y, -z[0] if z else 0) for x, y, *z in points)


def _size(points):
    return max((max(values) - min(values) for values in zip(*points, strict=True)), default=0)


def _is_face(record):
    points = record.points if record.type in (raw.BOX, raw.OUTLINE) else ()
    return len(points) > 3 and points[0] == points[-1]


def _group(parts, kind=raw.GROUP):
    return Record(kind, struct.pack("<H", len(parts)), parts)


def _grouped(parts):
    """One record for several, which has more groups in it if there are too many for one."""
    while len(parts) > MOST_TOGETHER:
        cut = [parts[start : start + MOST_TOGETHER] for start in range(0, len(parts), MOST_TOGETHER)]
        parts = [_group(some) for some in cut]
    return [_group(parts)] if len(parts) > 1 else parts


def _grids(faces):
    """Meshes with rows of corners that cover as many of the faces with four sides as they can, and the faces left."""
    beside = {}
    for number, face in enumerate(faces):
        if len(face) == 4:
            for side in range(4):
                beside.setdefault((face[side], face[(side + 1) % 4]), number)
    left = {number for number, face in enumerate(faces) if len(face) == 4}

    def over(a, b, used):
        """The two corners across the face that's on the other side of an edge, and its number."""
        number = beside.get((b, a))
        if number not in left or number in used:
            return None
        face = faces[number]
        side = face.index(b)
        return face[(side + 3) % 4], face[(side + 2) % 4], number

    grids, rest = [], [face for face in faces if len(face) != 4]
    for number in range(len(faces)):
        if number not in left:
            continue
        best = None
        for start in (0, 1):
            a, b, c, d = (*faces[number][start:], *faces[number][:start])
            # Two corners across, with the next ones in a row on the side of c and b.
            low, high, used = [a, b], [d, c], {number}
            while (found := over(high[-1], low[-1], used)) and len(low) < MOST_TOGETHER:
                high.append(found[1])
                low.append(found[0])
                used.add(found[2])
            rows = [low, high]
            while len(rows) < MOST_TOGETHER:
                row, more = [], set()
                for p, q in zip(rows[-1], rows[-1][1:], strict=False):
                    found = over(q, p, used | more)
                    if not found or row and row[-1] != found[0]:
                        break
                    row += [found[1]] if row else [found[0], found[1]]
                    more.add(found[2])
                if len(row) != len(low):
                    break
                rows.append(row)
                used |= more
            if best is None or len(used) > len(best[1]):
                best = rows, used
        rows, used = best
        left -= used
        if len(used) > 1:
            grids.append(rows)
        else:
            rest.append(faces[number])
    return grids, rest


# The settings


def _settings(new, records, source):
    layers = [_layer(new, number) for number in range(1, LAYERS + 1)]
    if source:
        # What isn't about the layers stays as it was.
        known = {struct.unpack_from("<H", one.data)[0]: one for one in layers}
        found = []
        for record in source.settings:
            if record.type == raw.LAYER and len(record.data) >= 23:
                record = known.pop(struct.unpack_from("<H", record.data)[0], record)
                record = _kept(record, source, new)
            found.append(record)
        return [*found, *(one for number, one in known.items() if number in new.layers)]
    points = [(x, y, z) for record in records for x, y, z in _corners(record)]
    deep = len({z for _, _, z in points}) > 1
    looks = {view: _look(view, points) for view in range(9)}
    main = looks[views.ISO if deep else views.FRONT]
    unit = next((number for number, name in raw.UNITS.items() if name == new.unit), 1)
    grid, snap = 10 * raw.FACTOR, 5 * raw.FACTOR
    angles = (round(math.degrees(angle) * 10) for angle in (UP, AROUND, 0))
    general = struct.pack("<3h3H3h", *angles, 100, unit, 1 if unit == 1 else 3, 1000, 1000, -1000)
    general += pack_real(main.zoom / raw.FACTOR) + pack_real(views.ISO_UP) + pack_real(math.pi / 2 - views.ISO_AROUND)
    general += struct.pack("<4i2hH", grid, grid, snap, snap, *main.origin, main.view)
    space = struct.pack("<15i", *[grid] * 3, *[snap] * 3, *_box(points), 0, 0, 0)
    space += pack_real(math.degrees(LENS)) + struct.pack("<i", DISTANCE * raw.FACTOR)
    found = [
        Record(raw.VERSION, struct.pack("<H", 200)),
        Record(raw.GENERAL, general),
        Record(raw.SPACE, space),
        Record(raw.SWITCHES, bytes((0, 0, 0, 0, 1, 0, 0, 1))),
        Record(raw.SHADING, bytes((3, 0, 3, 0, 20, *[0] * 12, 1, 1, 1))),
    ]
    for look in looks.values():
        where = struct.pack("<H2h", look.view, *look.origin)
        found.append(Record(raw.VIEW, where + pack_real(look.zoom / raw.FACTOR)))
    sizes = struct.pack("<2i", 20 * raw.FACTOR, 15 * raw.FACTOR)
    first = min(new.layers, default=1)
    return [*found, *layers, Record(raw.CURRENT, bytes((first, 255, 0)) + sizes + pack_real(1.2) + bytes(6))]


def _layer(new, number):
    layer = new.layers.get(number)
    name = layer.name.replace("\0", "") if layer and layer.name else f"{number}-Layer"
    rgb = layer and new.rgb(layer.colour) or (COLOURS[number - 1] if not layer else (255, 255, 255))
    said = name.encode(raw.LETTERS, "replace")[:12].ljust(12)
    shown = layer is None or layer.visible
    return Record(raw.LAYER, struct.pack("<HB12s3H2B", number, 12, said, *rgb, shown, 0))


def _kept(record, source, new):
    """The record of a layer, which is as it was in the file if it's the same layer."""
    number = struct.unpack_from("<H", record.data)[0]
    old = next(one for one in source.settings if one.type == raw.LAYER and one.data[:2] == record.data[:2])
    was, layer = source.layers[number], new.layers.get(number)
    if layer is None or (layer.name, new.rgb(layer.colour), layer.visible) == (was.name, was.rgb, was.visible):
        return old
    return Record(raw.LAYER, record.data[:22] + bytes([was.protected]) + old.data[23:])


def _corners(record):
    """Every place in a record, with z as it is in the file. A text has the corners of its box."""
    for one in record.everything():
        if one.type == raw.TEXT:
            said = raw.words(one)
            (x, y, z), turn = said.place, said.turns[2]
            long = letters.length(said.text) * said.width
            for along, up in ((0, 0), (long, 0), (0, said.height), (long, said.height)):
                cos, sin = math.cos(turn), math.sin(turn)
                yield x + along * cos - up * sin, y + along * sin + up * cos, z
        elif one.type not in raw.WITH_PARTS:
            yield from one.points


def _box(points):
    """The largest and the smallest x, y and z, in the file's numbers."""
    if not points:
        return [0] * 6
    limit = 2**31 - 1
    sides = [max(values) for values in zip(*points, strict=True)] + [
        min(values) for values in zip(*points, strict=True)
    ]
    return [max(-limit, min(limit, round(value * raw.FACTOR))) for value in sides]


def _look(view, points):
    """A view with everything in the window, as the program does with Image, All."""
    look = Looking(view, (8, 0), 1, UP, AROUND, 0, LENS, DISTANCE)
    if not points or view not in views.NAMES:
        return look
    place = views.turn(look, points)
    xs, ys = zip(*(place.point((x, y, -z))[:2] for x, y, z in points), strict=True)
    sizes = max(xs) - min(xs), max(ys) - min(ys)
    middle = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
    room = [dots - 2 * EDGE for dots in WINDOW]
    zoom = min((dots / size for dots, size in zip(room, sizes, strict=True) if size > 1e-9), default=1)
    zoom = min(zoom, FURTHEST_DOT / max(1, *map(abs, middle)))
    origin = round(WINDOW[0] / 2 - middle[0] * zoom), round(WINDOW[1] / 2 - FOOT + middle[1] * zoom)
    if place.eye:
        # It's the zoom at a distance that doesn't count how far you are from the drawing.
        zoom *= place.eye[2] / (place.eye[2] - DISTANCE * math.dist(*_ends(points)) / 2)
    return replace(look, origin=origin, zoom=zoom)


def _ends(points):
    return [[pick(values) for values in zip(*points, strict=True)] for pick in (min, max)]
