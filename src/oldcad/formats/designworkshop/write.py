"""Turns a general drawing into a DesignWorkshop model.

Whatever came from one and hasn't changed keeps its text, and so does everything before the objects apart from the
phases. All that a model has is solids and lines, so a text is lines too.
"""

import itertools
import math
from collections import Counter
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.designworkshop import document as raw
from oldcad.formats.designworkshop.convert import (
    BLACK,
    GRID,
    MAIN,
    MOST,
    PROGRAM,
    UNITS,
    WHITE,
    all_of,
    convert,
    face_of,
    flipped,
    line_colour,
    rgb_of,
)
from oldcad.formats.designworkshop.document import Document, Group, Phase, Solid, View, number
from oldcad.model import drawing
from oldcad.model.shapes import Area, Fill, Line, Place, Text
from oldcad.model.solids import Mesh
from oldcad.shared import geometry, lettering
from oldcad.shared.fonts import caddraw as letters
from oldcad.shared.simplify import Limits, at_real_size, simplify

FURTHEST = 1e9
MOST_CORNERS = 5000  # in a line
MOST_ITEMS = 50000
MOST_SAVED = 100  # solids and lines, in the free version
LEAST_FLOOR, MOST_FLOOR = 5, 8000  # feet across, outside which the program shows nothing
CLOSE = 1e-6
LIGHTEST = 127  # that a line can be
DECIMALS = {"ft": ".3", "in": ".2", "mi": ".3", "km": ".3", "m": ".3", "cm": ".1", "mm": ".0"}
LENGTHS = {
    UNITS[name]: name for name in ("Feet", "Inches", "Miles", "Kilometers", "Meters", "Centimeters", "Millimeters")
}
NEAREST = 1  # feet from the eye, as the program leaves out anything that's much closer
ROUND = 1, 1.2, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10  # the sizes that a floor can have, times a power of ten
WAYS = {  # the saved views that don't need an eye, by which way they look
    (0, 0, 1): "Plan",
    (0, 1, 0): "NorthElevation",
    (0, -1, 0): "SouthElevation",
    (1, 0, 0): "EastElevation",
    (-1, 0, 0): "WestElevation",
}
HEAD = """4
//	{name}.dw
//	Number of Objects: 0

LengthUnits: {units}
AngleUnits: Degrees.2
BackgroundGridSizeAndSpacing: {floor}, {spacing}
SectionPoint: 0 {section} {height}
SnapGridSpacing: {snap}

SnapToHandleDistance: {handle}
WallifyThickness: {wall}
CircleFaceting: 16
RotationConstraint: 45
RotationPrecision: 0.5
PerspLinkedWithAxon: 0
ViewRotateFactor: 20
ViewMoveFactor: {move}

SunStudyWidthAndHeight: 200, 200
SunStudyFrameCount: 3
SunStudyQuickTime: 1
SunStudyPICT: 0
SunStudyStartTime: 11:00
SunStudyEndTime: 13:00

Latitude: 40
GroundPlaneVisible: 1
GroundColor: 32110  37355  29490
SkyColor: 51110  58320  65535
ObjectColor: 65535  64250  56026

numPhases: 0
CurrPhase: 1

numMaterials: 1

Material: none
0
"""

LIMITS = Limits(
    program=PROGRAM,
    unit="",
    shapes=(Line, Area, Text, Mesh),
    fills=(Fill(),),
    paper=WHITE,
    layers=MOST,
    layer_name=63,
    letters="mac_roman",
    length_of=lambda text: lettering.KNOWN[letters.FONT].starts(text)[1] / letters.WIDTH,
    line_spacing=True,
    slants=True,
    mirrored_text=True,
    underlines=True,
    points=MOST_CORNERS,
    heights=True,
    models=True,
    several=True,
    groups=True,
    furthest=FURTHEST,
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
    same = {item.id for item in _unchanged(before, original)} if before else set()
    if original.sheet or before is None:
        original = at_real_size(original)
    numbers, plain = _materials(source, original)
    limits = LIMITS if original.unit in LENGTHS else replace(LIMITS, unit="ft" if original.unit == "yd" else "mm")
    plain = _with_groups(plain)
    new = simplify(plain, limits, same=same)
    return _Writer(plain, new, source, before, same, numbers).run().to_bytes(), new.notes


def _unchanged(before, original):
    """The objects that are as they were in the file, with all that's in them."""
    were = {item.id: item for item in before.everything()}
    left = list(original.objects)
    while left:
        item = left.pop()
        if were.get(item.id) == item and (item.layer is None or item.layer in original.layers):
            yield item
        else:
            left += item.children


def _materials(source, original):
    """The number of each object's material, if the file has one with that name, and a drawing without the rest of them."""
    known = {name: key for key, name in source.materials.items()} if source else {}
    numbers = {}

    def without(item):
        children = [without(child) for child in item.children]
        said = item.attributes.get("material")
        attributes = item.attributes
        if said and said.value in known:
            numbers[item.id] = known[said.value]
            attributes = {key: value for key, value in attributes.items() if key != "material"}
        elif all(new is old for new, old in zip(children, item.children, strict=True)):
            return item
        return replace(item, children=children, attributes=attributes)

    return numbers, replace(original, objects=[without(item) for item in original.objects])


def _with_groups(original):
    """A drawing with an object in place of each group, for as many of them as don't share anything."""
    if not original.groups:
        return original
    objects = {item.id: item for item in original.objects}
    free, groups, rest = set(objects), {}, []
    spare = max((item.id for item in original.everything()), default=0) + 1
    for group in original.groups:
        members = list(dict.fromkeys(group.members))
        if not members or not free.issuperset(members):
            rest.append(group)
            continue
        free -= set(members)
        children = [objects[member] for member in objects if member in set(members)]
        groups[children[-1].id] = drawing.Object(spare, "group", name=group.name, children=children)
        spare += 1
    found = [groups.get(key, item) for key, item in objects.items() if key in free or key in groups]
    return replace(original, objects=found, groups=rest)


def _stored(rgb):
    return tuple(round(level * MOST / 255) for level in rgb)


class _Writer:
    def __init__(self, original, new, source, before, same, materials):
        self.original, self.new, self.source, self.same = original, new, source, same
        self.were = {item.id: item for item in before.everything()} if before else {}
        self.names = {item.id: item.name for item in original.everything()}
        self.materials = materials
        self.items = []

    def run(self):
        phases = self.phases()
        for item in self.new.objects:
            self.add(item)
        solids = sum(isinstance(item, Solid) for item in self.items)
        if len(self.items) > MOST_ITEMS:
            raise FormatError(f"{PROGRAM} can have about {MOST_ITEMS} objects, and this needs {len(self.items)}")
        if solids > MOST_SAVED:
            self.new.note(
                f"file-info: The free version can open it but not save it, as it has more than {MOST_SAVED} objects"
            )
        if self.source:
            head, ending, version = list(self.source.head), self.source.ending, self.source.version
            known = self.source.phases
        else:
            head, ending, version, known = self.head(), b"\r\n", 4, []
        head[2] = f"{raw.COUNT} {len(self.items)}"
        if phases != known:
            head = _with_phases(head, phases)
        if head[-1].strip():
            head.append("")
        return Document(version, items=self.items, head=head, ending=ending)

    # What's before the objects.

    def phases(self):
        """The phases, which have the numbers of the layers if it's the program's own file, and go from 1 if not."""
        known = {phase.number: phase for phase in self.source.phases} if self.source else {}
        self.numbers, found = {}, []
        for place, (key, layer) in enumerate(sorted(self.new.layers.items()), 1):
            here = key if self.source else place
            self.numbers[key] = here
            unlocked = known[here].unlocked if here in known else True
            found.append(Phase(here, _plain(layer.name) or f"Layer {here}", layer.visible, unlocked))
        return found

    def head(self):
        """The settings of a new model, whose floor is as big as what stands on it."""
        unit = self.new.unit
        foot = drawing.UNITS["ft"] / drawing.UNITS[unit]
        points = [point for item in self.new.everything() for shape in item.shapes for point in _points(shape)]
        reach = 2 * max((abs(value) for point in points for value in point[:2]), default=0)
        floor = GRID * foot
        if reach > floor or 0 < reach < floor / 4:
            power = 10.0 ** math.floor(math.log10(reach))
            floor = next(size * power for size in ROUND if size * power >= reach * (1 - CLOSE))
        if floor > MOST_FLOOR * foot:
            self.new.note("file-info: It's so big that the program might not show it")
        small = floor < LEAST_FLOOR * foot
        floor = max(floor, LEAST_FLOOR * foot)
        sizes = {
            "floor": floor,
            "spacing": floor / 10,
            "section": -0.3 * floor,
            "height": 0.08 * floor,
            "snap": floor / 100,
            "handle": floor / 25,
            "wall": foot / 2,
            "move": 0.4 * floor,
        }
        text = HEAD.format(
            name="Untitled",
            units=LENGTHS[unit] + DECIMALS[unit],
            **{name: number(size) for name, size in sizes.items()},
        )
        lines = text.split("\n")
        views = list(self.views())
        if small:
            # The program opens it with the eye much too far away.
            eye, look = all_of([_deep(point) for point in points], NEAREST * foot)
            views.append(View(0, "Close", "Perspective", flipped(eye), flipped(look)))
        for place, view in enumerate(views, 1):
            lines += [f"View: {view.name}", str(place), f"ViewType: {view.kind}"]
            lines += [
                f"{word}: {' '.join(map(number, at))}"
                for word, at in (("EyePoint", view.eye), ("LookPoint", view.look))
            ]
            lines += ["ScriptView: 1", ""]
        return lines

    def views(self):
        """The drawing's own views, if they look at a model."""
        original = self.original
        if original.sheet:
            return
        size = drawing.UNITS.get(original.unit, 1) / drawing.UNITS[self.new.unit]
        for key, view in original.views.items():
            opened = key == MAIN and original.program == PROGRAM  # which the program makes for itself
            if opened or not view.turn or view.turn == Place() and len(original.views) == 1:
                continue
            found = _looking(view.turn, size)
            if found:
                yield View(0, _plain(view.name) or f"View {key}", *found)

    # Objects.

    def add(self, item):
        """Write an object and everything in it, and say how many things that is for a group."""
        if item.id in self.same:
            return self.keep(item)
        name = _plain(self.names.get(item.id, ""))
        made = [solid for shape in item.shapes for solid in self.shape(shape, item)]
        for solid in made:
            solid.material = self.materials.get(item.id, 0)
        if len(made) == 1 and not item.children:
            made[0].name = name
        self.items += made
        count = len(made) + sum(map(self.add, item.children))
        if count > 1 or count and item.children:
            self.items.append(Group(count, name))
            return 1
        return count

    def keep(self, item):
        for child in item.children:
            self.keep(child)
        source = item.source
        if source.lines and source.lines[-1].strip():
            source = replace(source, lines=[*source.lines, ""])
        self.items.append(source)
        return 1

    def shape(self, shape, item):
        layer = item.layer if shape.layer is None else shape.layer
        phase = self.numbers.get(layer, next(iter(self.numbers.values())))
        if old := self.old(shape, item):
            return [replace(old, phase=old.phase if item.layer is None else phase)]
        if isinstance(shape, Mesh):
            return self.mesh(shape, phase, layer)
        if isinstance(shape, Area):
            return self.area(shape, phase, layer)
        if isinstance(shape, Text):
            return self.text(shape, phase, layer)
        return self.line(shape.points, shape.closed, phase, self.line_colour(shape.pen, layer))

    def old(self, shape, item):
        """What an object was in the file, with its new places and colour, if it's still made in the same way."""
        was = self.were.get(item.id)
        if (
            not was
            or not isinstance(was.source, Solid)
            or len(was.shapes) != 1
            or type(was.shapes[0]) is not type(shape)
        ):
            return None
        solid, before = was.source, was.shapes[0]
        if len(before.points) != len(shape.points):
            return None
        points = [_deep(point) for point in shape.points]
        moved = [tuple(a - b for a, b in zip(*pair, strict=True)) for pair in zip(points, before.points, strict=True)]
        if any(map(any, moved)):
            places = [flipped(point) for point in points]
            first = len(solid.points)
            holes = []
            for hole in solid.openings:
                holes.append(replace(hole, points=places[first : first + len(hole.points)]))
                first += len(hole.points)
            size = max(abs(value) for point in points for value in point)
            slid = all(math.dist(move, moved[0]) <= CLOSE * size for move in moved)
            solid = replace(solid, points=places[: len(solid.points)], openings=holes, turn=solid.turn if slid else ())
        if isinstance(shape, Mesh):
            if (shape.faces, shape.hidden, bool(shape.fill)) != (before.faces, before.hidden, True):
                return None
            rgb = self.new.rgb(shape.fill.colour, item.layer) or BLACK
            same = rgb == rgb_of(solid.colour)
        else:
            if shape.closed != before.closed:
                return None
            rgb = self.new.rgb(shape.pen.colour, item.layer) or BLACK
            same = rgb == line_colour(rgb_of(solid.colour))
            rgb = _doubled(rgb)
        return replace(solid, colour=solid.colour if same else _stored(rgb), lines=None)

    def line_colour(self, pen, layer):
        rgb = self.new.rgb(pen.colour, layer) or BLACK
        if max(rgb) > LIGHTEST:
            self.new.note("colour-changed: A light line is darker, as all the program's lines are")
        return _stored(_doubled(rgb))

    def line(self, points, closed, phase, colour):
        points = [flipped(_deep(point)) for point in points]
        points = [point for point, _ in itertools.groupby(points)]
        if len(points) > 3 and math.dist(points[0], points[-1]) <= CLOSE * _size(points):
            points.pop()
            closed = True
        if len(points) < 2:
            self.new.note("marker-lost: A dot was left out, as it has no size")
            return []
        edges = list(itertools.pairwise(range(len(points))))
        if closed and len(points) > 2:
            edges.append((len(points) - 1, 0))
        return [Solid("Polyline", phase, colour=colour, points=points, edges=edges)]

    def area(self, shape, phase, layer):
        """A face for each part of it, with its holes cut out."""
        edges = [[_deep(point) for point in edge] for edge in shape.boundaries if len(edge) > 2]
        if len(edges) > 1 and len({point[2] for edge in edges for point in edge}) == 1:
            height = edges[0][0][2]
            groups = _nested([[point[:2] for point in edge] for edge in edges])
            groups = [[[(*point, height) for point in edge] for edge in group] for group in groups]
        else:
            groups = [edges] if edges else []
        made = []
        for group in groups:
            face = face_of(group, Fill(shape.fill.colour))
            made += self.mesh(replace(face, pen=shape.pen), phase, layer)
        return made

    def mesh(self, shape, phase, layer):
        points = [flipped(_deep(point)) for point in shape.points]
        faces = [list(face) for face in shape.faces if len(face) > 2]
        if not faces:
            return []
        if shape.fill:
            colour = self.new.rgb(shape.fill.colour, layer) or BLACK
        else:
            self.new.note("solid-changed: A solid that could be seen through isn't any more")
            rgb = shape.pen and self.new.rgb(shape.pen.colour, layer) or BLACK
            colour = WHITE if rgb == BLACK else rgb
        if shape.pen and shape.fill and self.new.rgb(shape.pen.colour, layer) not in (BLACK, colour):
            self.new.note("colour-changed: The lines of a solid have its own colour, or are black")
        edges = {}
        for face, sides in zip(shape.faces, shape.sides(), strict=True):
            for a, b, side in zip(face, [*face[1:], *face[:1]], sides, strict=True):
                if side and a != b and len(face) > 2:
                    edges.setdefault((min(a, b), max(a, b)))
        # The corners are as they are here and y has been turned round, so the faces still go the same way.
        faces = _seen(shape.points, faces)
        half = len(points) // 2
        kind = "Polyhedron"
        if len(points) == 8 and len(faces) == 6 and all(len(face) == 4 for face in faces):
            kind = "Cube"
        elif {frozenset(range(half)), frozenset(range(half, len(points)))} <= set(map(frozenset, faces)):
            kind = "Extrusion"
        return [Solid(kind, phase, colour=_stored(colour), points=points, edges=list(edges), faces=faces)]

    def text(self, shape, phase, layer):
        """The lines of its letters, which the program has no others for."""
        self.new.note("text-changed: A text became lines")
        font = shape.font if shape.font in lettering.KNOWN else letters.FONT
        height = _deep(shape.position)[2]
        colour = self.line_colour(shape.pen, layer)
        made = []
        for points in lettering.lines(replace(shape, font=font)).lines:
            made += self.line([(*point[:2], height) for point in points], False, phase, colour)
        return made


def _deep(point):
    return tuple(map(float, (*point, 0)[:3]))


def _size(points):
    """How far it is across a box round them."""
    return math.dist(*([way(values) for values in zip(*points, strict=True)] for way in (min, max)))


def _doubled(rgb):
    """The colour that gives lines like this, which are half as light as what they have."""
    return tuple(min(255, level * 2) for level in rgb)


def _plain(text):
    """A name on one line, in the letters that there are."""
    return raw.decoded(raw.encoded(" ".join(text.split())))


def _points(shape):
    if isinstance(shape, Area):
        return [point for edge in shape.boundaries for point in edge]
    return [shape.position] if isinstance(shape, Text) else shape.points


def _seen(points, faces):
    """The faces, so that the program shows them. It leaves out any that look away from you."""
    sides = Counter(side for face in faces for side in zip(face, [*face[1:], *face[:1]], strict=True))
    closed = all(count == sides[b, a] for (a, b), count in sides.items())
    if not closed or len(faces) < 4:
        # It can be seen from both sides, so each face is there twice.
        return [*faces, *(face[::-1] for face in faces)]
    first, size = _deep(points[0]), 0
    for face in faces:
        a, *rest = ([x - y for x, y in zip(_deep(points[place]), first, strict=True)] for place in face)
        for b, c in itertools.pairwise(rest):
            size += a[0] * (b[1] * c[2] - b[2] * c[1]) + a[1] * (b[2] * c[0] - b[0] * c[2])
            size += a[2] * (b[0] * c[1] - b[1] * c[0])
    return [face[::-1] for face in faces] if size < 0 else faces


def _nested(edges):
    """Each edge that has something solid just inside it, followed by the holes in that."""

    def inside(one, other):
        (ax, ay), (bx, by) = one[:2]
        return geometry.within(((ax + bx) / 2, (ay + by) / 2), list(zip(other, [*other[1:], other[0]], strict=True)))

    around = [
        [place for place, other in enumerate(edges) if other is not edge and inside(edge, other)] for edge in edges
    ]
    groups = {place: [edges[place]] for place, outer in enumerate(around) if len(outer) % 2 == 0}
    for place, outer in enumerate(around):
        nearest = max(outer, key=lambda other: len(around[other]), default=None)
        if place not in groups and nearest in groups:
            groups[nearest].append(edges[place])
    return list(groups.values())


def _with_phases(head, phases):
    """The lines before the objects with other phases in them."""
    places = [place for place, line in enumerate(head) if line.startswith((f"{raw.PHASE}:", f"{raw.PHASES}:"))]
    if not places:
        return head
    first, last = places[0], places[-1]
    after = last + 1 + head[last].startswith(f"{raw.PHASE}:")
    lines = [f"{raw.PHASES}: {len(phases)}"]
    for phase in phases:
        lines += [f"{raw.PHASE}: {phase.name}", f"{phase.number}  {phase.visible:d}  {phase.unlocked:d}"]
    return [*head[:first], *lines, *head[after:]]


def _looking(turn, size):
    """The kind of a view, where its eye is and what that looks at, or None if it's turned in some other way."""
    right, up, back = zip(turn.x, turn.y, turn.z, strict=True)
    for one, other in itertools.combinations_with_replacement((right, up, back), 2):
        if abs(sum(a * b for a, b in zip(one, other, strict=True)) - (one is other)) > CLOSE:
            return None
    if abs(right[2]) > CLOSE or up[2] < -CLOSE or abs(back[2]) > 1 - CLOSE and abs(right[0] - 1) > CLOSE:
        return None  # as somebody's head is never on one side

    def place(point):
        moved = [a - b for a, b in zip(point, turn.origin, strict=True)]
        return tuple(sum(a * b for a, b in zip(moved, axis, strict=True)) * size for axis in (turn.x, turn.y, turn.z))

    eye = turn.eye or (0, 0, GRID * drawing.UNITS["ft"] / size)
    kind = "Perspective"
    if not turn.eye:
        kind = WAYS.get(tuple(round(value, 6) + 0.0 for value in back), "Axonometric")
    return kind, flipped(place(eye)), flipped(place((*eye[:2], 0)))
