"""Turns a general drawing into a SolveSpace file, with a group for each layer.

A file that hasn't changed stays as it was. If things were only added to it, they go into groups after the others, so
what held the rest together still does. Solids become the lines along their edges, as SolveSpace only has solids that it
makes from a sketch.
"""

import itertools
import math
import re
from dataclasses import dataclass, field, replace
from decimal import Decimal

from oldcad.errors import FormatError
from oldcad.formats.solvespace.convert import (
    DERIVED,
    DOTS,
    FIRST_STYLE,
    FLAT_SKETCH,
    LETTERS,
    PAPER,
    PROGRAM,
    SKETCH,
    WHITE,
    WIDTH,
    convert,
)
from oldcad.formats.solvespace.document import MAGIC, Document
from oldcad.model.shapes import Arc, Area, Bezier, Fill, Line, Lines, Marker, Outline, Pen, Text
from oldcad.model.solids import Mesh
from oldcad.shared import arial, curves, geometry, lettering
from oldcad.shared.fonts import mcad
from oldcad.shared.simplify import Limits, at_real_size, simplify

MOST_REQUESTS = 0x7FFF
MOST_GROUPS = 0x3FFF
MOST_NUMBERS = 900  # in a group, as it can't solve for many more than 1000
MOST_LETTERS = 63
ROUGH = 0.01  # how far lines can be from a curve that has heights
SAME = 1e-9
FONTS = {"arial": "arial.ttf", "times new roman": "times.ttf", "courier new": "cour.ttf"}
FONT = "arial"
UNNAMED = "sketch"
LIMITS = Limits(
    program=PROGRAM,
    unit="mm",
    shapes=(Arc, Area, Bezier, Line, Lines, Marker, Mesh, Outline, Text),
    paper=PAPER,
    fills=(Fill(),),
    weights=(1, WIDTH, 2, 3, 4, 5, 6, 8, 10),
    layers=MOST_GROUPS,
    first_layer=1,
    layer_name=MOST_LETTERS,
    text=MOST_LETTERS,
    letters="cp1252",
    length_of=lambda text: arial.width(text) / arial.LETTER,
    degree=3,
    wide_pens=True,
    wide_lines=True,
    heights=True,
    holes=True,
    several=True,
    groups=True,
    keeps=lambda shape: isinstance(shape, Arc) or isinstance(shape, Bezier) and shape.degree == 3,
)
# The three planes that every drawing has, by which way they face.
PLANES = (1, 0, 0, 0), (0.5, 0.5, 0.5, 0.5), (0.5, -0.5, -0.5, -0.5)
NUMBERS, POINTS, NORMAL, DISTANCE = 0x10, 1, 0x20, 0x40  # where the parts of a request are in it
LINE, CUBIC, CIRCLE, ARC, TEXT, POINT = 200, 300, 400, 500, 600, 101
ENTITIES = {LINE: 11000, CUBIC: 12000, CIRCLE: 13000, ARC: 14000, TEXT: 15000}


def write(original):
    """The bytes of a file, and notes on what was lost."""
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    if before == original:
        return source.data, []
    added = _added(original, before) if before and not source.problem else None
    new = simplify(at_real_size(original if added is None else replace(original, objects=added)), LIMITS)
    if source and added is None:
        new.note(
            "object-changed: What held it together, such as lengths and angles, is gone, and only its lines are left"
        )
    return _Writer(new, source if added is not None else None).run(), new.notes


def _added(original, before):
    """What's new in a drawing, or None if anything that was in it has changed."""
    now = {item.id: item for item in original.objects}
    same = ("layers", "unit", "symbols", "pages", "up")
    if any(getattr(original, name, None) != getattr(before, name, None) for name in same):
        return None
    counts = [item for item in original.objects if item.source is not None]
    if counts != before.objects or len(now) < len({item.id for item in before.objects}):
        return None
    return [item for item in original.objects if item.source is None]


@dataclass
class _Group:
    name: str
    visible: bool
    solid: bool  # it has heights, so it isn't on a plane
    filled: bool  # it only has the edges of areas, as other lines in the way would stop it from filling them
    parts: list = field(default_factory=list)  # a kind of request, its points and settings
    numbers: int = 0


class _Writer:
    def __init__(self, new, source=None):
        self.new, self.source = new, source
        self.groups = []
        self.styles = {}  # the numbers of them, by how they look
        self.planes = []  # the entities for the planes of the groups, which come after the others
        self.used = {}  # the points of the areas in each
        self.text = {kind: [] for kind in ("Group", "Param", "Request", "Entity", "Style")}
        self.first_group = max((group.handle for group in source.groups), default=1) + 1 if source else 2
        self.first_order = int(max(group.number("order") for group in source.groups)) + 1 if source else 1
        self.first_request = max((request.handle for request in source.requests), default=3) + 1 if source else 4
        self.first_style = max([FIRST_STYLE - 1, *(source.styles if source else ())]) + 1

    def run(self):
        for item in self.new.objects:
            self.add(item, item.visible)
        if not self.groups and not self.source:
            self.groups.append(_Group(UNNAMED, True, False, False))
        if self.first_group + len(self.groups) > MOST_GROUPS:
            raise FormatError(f"SolveSpace can have {MOST_GROUPS} groups, and this needs more")
        if self.first_request + sum(len(group.parts) for group in self.groups) > MOST_REQUESTS:
            raise FormatError(f"SolveSpace can have {MOST_REQUESTS} lines and other shapes, and this needs more")
        # A line with no style is only white in the last group.
        plain = self.numbered((WHITE, WIDTH, False, None, 0)) if len(self.groups) > 1 else 0
        number = self.first_request
        for handle, group in enumerate(self.groups, self.first_group):
            self.write_group(handle, group)
            for part in group.parts:
                self.write_request(number, handle, group.solid, plain, *part)
                number += 1
        for look, style in self.styles.items():
            self.write_style(style, *look)
        return self.joined()

    def joined(self):
        if not self.source:
            self.write_planes()
            self.text["Entity"] += self.planes
            text = "\n\n\n" + "".join("".join(self.text[kind]) for kind in self.text)
            return MAGIC + text.encode("cp1252", "replace")
        # Each kind goes after the last one of its own, or of the kind before. What groups make comes after the rest.
        text = self.source.data.decode("latin-1")
        for kind, added in self.text.items():
            made = re.search(rf"^{kind}\.h\.v\.?=[89a-f]", text, re.MULTILINE)
            if made and kind in ("Param", "Entity"):
                at = made.start()
            else:
                known = [kind, "Constraint", "Entity"] if kind == "Style" else [kind]
                last = next(at for at in (text.rfind(f"\nAdd{one}\n") for one in known) if at >= 0)
                at = text.find("\n\n", last + 1) + 2
            text = text[:at] + _latin(added) + text[at:]
        at = text.rfind("\nAddEntity\n") + len("\nAddEntity\n\n")
        return (text[:at] + _latin(self.planes) + text[at:]).encode("latin-1")

    # What goes into the groups.

    def group(self, layer, solid, filled, numbers, visible):
        """The group for something on a layer, which is another one of the same name if that's full."""
        known = self.new.layers.get(layer)
        name = (known.name if known else "") or (UNNAMED if layer is None else f"layer-{layer}")
        visible = visible and (not known or known.visible)
        for group in reversed(self.groups):
            if (group.name, group.visible, group.solid, group.filled) == (name, visible, solid, filled):
                if group.numbers + numbers <= MOST_NUMBERS:
                    return group
                break
        self.groups.append(_Group(name, visible, solid, filled))
        return self.groups[-1]

    def add(self, item, visible):
        for shape in item.shapes:
            self.shape(shape, item.layer if shape.layer is None else shape.layer, visible)
        for child in item.children:
            self.add(child, visible and child.visible)

    def shape(self, shape, layer, visible):
        if isinstance(shape, Mesh):
            self.new.note("solid-changed: A solid became the lines along its edges")
            pen = shape.pen or Pen(colour=shape.fill.colour)
            shape = Lines(geometry.join_lines(shape.edges), pen)
        if isinstance(shape, Text) and len(shape.position) > 2 and shape.position[2]:
            shape = lettering.drawn(shape, mcad.FONT, self.new.note)
            if not shape:
                return
        if isinstance(shape, Area):
            parts = [part for edge in shape.boundaries for part in self.parts(edge, True)]
            style = self.style(shape.pen or Pen(colour=shape.fill.colour), layer, shape.fill, parts)
        elif isinstance(shape, Marker):
            if shape.kind != "point":
                return
            parts, style = [(POINT, [point], {}) for point in shape.points], 0
        else:
            parts, style = list(self.parts(shape)), self.style(shape.pen, layer)
        solid = any(len(point) > 2 and point[2] for _, points, _ in parts for point in points)
        for kind, points, settings in parts:
            if solid and kind in (CIRCLE, ARC):
                centre, line = points[0], settings["line"]
                line = [(*point[:2], centre[2]) for point in line]
                pieces = [(LINE, list(pair), {}) for pair in itertools.pairwise(line)]
            else:
                pieces = [(kind, points, settings)]
            for what, places, more in pieces:
                numbers = len(places) * (3 if solid else 2) + (what == CIRCLE)
                group = self.group(layer, solid, isinstance(shape, Area), numbers, visible)
                group.parts.append((what, places, {**more, "style": style}))
                group.numbers += numbers

    def parts(self, shape, closed=False):
        """The requests that make a shape."""
        if isinstance(shape, Outline):
            for part in shape.parts:
                yield from self.parts(part)
            ends = [curves.flatten(part, ROUGH) for part in shape.parts]
            if closed and ends:
                yield from self.segments([ends[-1][-1], ends[0][0]])
        elif isinstance(shape, Arc):
            yield from self.arc(shape)
        elif isinstance(shape, Bezier):
            if shape.degree != 3:
                yield from self.segments(curves.flatten(shape, ROUGH))
                return
            for start in range(0, len(shape.points) - 3, 3):
                yield CUBIC, shape.points[start : start + 4], {}
            if closed:
                yield from self.segments([shape.points[-1], shape.points[0]])
        elif isinstance(shape, Text):
            yield from self.letters(shape)
        elif isinstance(shape, Lines):
            for line in shape.lines:
                yield from self.segments(line)
        else:
            points = shape.points if isinstance(shape, Line) else curves.flatten(shape, ROUGH)
            closed = closed or isinstance(shape, Line) and shape.closed
            yield from self.segments([*points, points[0]] if closed and points else points)

    def segments(self, points):
        for a, b in itertools.pairwise(points):
            if math.dist((*a, 0)[:3], (*b, 0)[:3]) > SAME:
                yield LINE, [a, b], {}

    def arc(self, shape):
        turn, high = shape.end - shape.start, tuple(shape.centre[2:])
        if not shape.radius or not turn:
            return
        line = curves.flatten(shape, ROUGH)
        if abs(turn) >= math.tau - SAME:
            yield CIRCLE, [shape.centre], {"radius": abs(shape.radius), "line": line}
            return
        angles = (shape.start, shape.end) if turn > 0 else (shape.end, shape.start)
        ends = [
            (
                shape.centre[0] + shape.radius * math.cos(angle),
                shape.centre[1] + shape.radius * math.sin(angle),
                *high,
            )
            for angle in angles
        ]
        yield ARC, [shape.centre, *ends], {"line": line}

    def letters(self, shape):
        font = shape.font.lower() if shape.font.lower() in FONTS else FONT
        if shape.font and font != shape.font.lower():
            self.new.note("font-changed: The texts are in Arial, as SolveSpace needs the file of a font")
        if not shape.text.strip() or not shape.height:
            return
        # It goes along from its start, whichever part of it was where it is.
        back = {"left": 0, "centre": 0.5, "right": 1}[shape.align] * arial.width(shape.text) / arial.CAPITAL
        cos, sin = math.cos(shape.angle), math.sin(shape.angle)
        x, y = (at - back * shape.height * way for at, way in zip(shape.position, (cos, sin), strict=False))
        top = x - shape.height * sin, y + shape.height * cos
        yield TEXT, [top, (x, y)], {"str": shape.text, "font": FONTS[font]}

    def style(self, pen, layer, fill=None, parts=()):
        """The number of a style that looks like a pen, and fills what it closes if there's a fill."""
        rgb = _whole(self.new.rgb(pen.colour, layer) or WHITE)
        real = bool(pen.width) and not pen.on_paper
        usual = WIDTH if pen.weight == 1 else pen.weight
        width = pen.width if real else pen.width * DOTS or usual
        if not fill:
            if (rgb, real) == (WHITE, False) and math.isclose(width, WIDTH):
                return 0
            return self.numbered((rgb, width, real, None, 0))
        inside = _whole(self.new.rgb(fill.colour, layer) or WHITE)
        # Areas that touch have a style each, or it couldn't tell which lines close each of them.
        points = {tuple(round(value, 4) for value in point) for _, places, _ in parts for point in places}
        which = 0
        while not points.isdisjoint(self.used.setdefault((rgb, width, real, inside, which), set())):
            which += 1
        look = rgb, width, real, inside, which
        self.used[look] |= points
        return self.numbered(look)

    def numbered(self, look):
        return self.styles.setdefault(look, self.first_style + len(self.styles))

    # The text of each kind of thing.

    def record(self, kind, *values):
        lines = [f"{kind}.{name}={_written(name, value)}\n" for name, value in values if value is not None]
        self.text[kind].append("".join(lines) + f"Add{kind}\n\n")

    def write_planes(self):
        """The three planes that come first in a new drawing."""
        group = self.text["Group"]
        rest, self.text["Group"] = group[:], []
        self.write_group(1, None)
        self.text["Group"] += rest
        others = {kind: self.text[kind][:] for kind in ("Param", "Request", "Entity")}
        for kind in others:
            self.text[kind] = []
        for number, facing in enumerate(PLANES, 1):
            self.record("Request", ("h.v", number), ("type", 100), ("group.v", 1), ("construction", 0))
            at = number << 16
            for place, value in [(0, 0), (1, 0), (2, 0), *enumerate(facing, NORMAL - NUMBERS)]:
                self.record("Param", ("h.v.", at + NUMBERS + place), ("val", float(value) or None))
            self.entity(at, 10000, {"point[0].v": at + POINTS, "normal.v": at + NORMAL})
            self.entity(at + POINTS, 2000)
            self.entity(at + NORMAL, 3000, {"point[0].v": at + POINTS}, _turned(facing))
        for kind, text in others.items():
            self.text[kind] += text

    def write_group(self, handle, group):
        plane = group and not group.solid
        own = DERIVED | handle << 16
        self.record(
            "Group",
            ("h.v", handle),
            ("type", FLAT_SKETCH if plane else SKETCH),
            ("order", self.first_order + handle - self.first_group if group else None),
            ("name", _plain(group.name) if group else "#references"),
            ("activeWorkplane.v", own if plane else None),
            ("subtype", 6000 if plane else None),
            ("skipFirst", 0),
            ("predef.q.w", 1.0 if plane else None),
            ("predef.origin.v", 0x10001 if plane else None),
            ("predef.swapUV", 0),
            ("predef.negateU", 0),
            ("predef.negateV", 0),
            ("visible", int(group.visible) if group else 1),
            ("suppress", 0),
            ("relaxConstraints", 0),
            ("allDimsReference", 0),
            ("scale", 1.0),
            ("remap", "{\n}"),
            ("impFile", ""),
            ("impFileRel", ""),
        )
        if plane:
            entities, self.text["Entity"] = self.text["Entity"], self.planes
            self.entity(own, 10000, {"point[0].v": own + 2, "normal.v": own + 1}, shown=group is self.groups[-1])
            self.entity(own + 1, 3010, {"point[0].v": own + 2}, _turned(PLANES[0]))
            self.entity(own + 2, 2012)
            self.text["Entity"] = entities

    def write_request(self, number, group, solid, plain, kind, points, settings):
        at, style = number << 16, settings["style"] or kind != POINT and plain or None
        plane = None if solid else DERIVED | group << 16
        self.record(
            "Request",
            ("h.v", number),
            ("type", kind),
            ("workplane.v", plane),
            ("group.v", group),
            ("construction", 0),
            ("style", style),
            ("str", settings.get("str")),
            ("font", settings.get("font")),
        )
        first = 0 if kind == POINT else POINTS
        links = {f"point[{place}].v": at + first + place for place in range(len(points))}
        if kind in (CIRCLE, ARC, TEXT):
            links["normal.v"] = at + NORMAL
        if kind == CIRCLE:
            links["distance.v"] = at + DISTANCE
        more = [(name, settings[name]) for name in ("str", "font") if name in settings]
        for place, point in enumerate(points):
            for axis, value in enumerate((*point, 0)[:3] if solid else point[:2]):
                self.record("Param", ("h.v.", at + NUMBERS + 3 * place + axis), ("val", _some(value)))
        if kind == CIRCLE:
            self.record("Param", ("h.v.", at + DISTANCE), ("val", float(settings["radius"])))
        if kind != POINT:
            self.entity(at, ENTITIES[kind], links, more, plane, style)
        for place, point in enumerate(points):
            where = [(f"actPoint.{axis}", _some(value)) for axis, value in zip("xyz", point, strict=False)]
            self.entity(at + first + place, 2000 if solid else 2001, {}, where, plane, style)
        if "normal.v" in links:
            self.entity(at + NORMAL, 3001, {"point[0].v": at + POINTS}, _turned(PLANES[0]), plane, style)
        if kind == CIRCLE:
            self.entity(at + DISTANCE, 4000, {}, [("actDistance", float(settings["radius"]))], plane, style)

    def entity(self, handle, kind, links=(), more=(), plane=None, style=None, shown=True):
        texts = [pair for pair in more if pair[0] in ("str", "font")]
        self.record(
            "Entity",
            ("h.v", handle),
            ("type", kind),
            ("construction", 0),
            ("style", style),
            *texts,
            *dict(links).items(),
            ("workplane.v", plane),
            *(pair for pair in more if pair not in texts),
            ("actVisible", int(shown)),
        )

    def write_style(self, number, rgb, width, real, inside, which):
        name = "line-{:02x}{:02x}{:02x}".format(*rgb) if inside is None else "fill-{:02x}{:02x}{:02x}".format(*inside)
        self.record(
            "Style",
            ("h.v", number),
            ("name", f"{name}-{which + 1}" if which else name),
            ("width", float(width)),
            ("widthAs", 1 if real else None),
            ("textHeight", LETTERS),
            ("color", _colour(rgb)),
            ("fillColor", _colour(inside) if inside and any(inside) else None),
            ("filled", int(inside is not None)),
            ("visible", 1),
            ("exportable", 1),
        )


def _written(name, value):
    if isinstance(value, int) and (name.endswith((".v", ".v.")) or name == "style"):
        return f"{value:08x}"
    if isinstance(value, float):
        return f"{Decimal(f'{value:.16e}'):.20f}"  # as it only writes 17 figures, and then zeros
    return str(value)


def _latin(texts):
    """The bytes of some texts, as letters with the same numbers."""
    return "".join(texts).encode("cp1252", "replace").decode("latin-1")


def _colour(rgb):
    return f"{rgb[2] << 16 | rgb[1] << 8 | rgb[0]:08x}"


def _whole(rgb):
    return tuple(max(0, min(255, round(level))) for level in rgb)


def _some(value):
    """A number, or None for 0, as those aren't written."""
    return float(value) or None


def _turned(facing):
    return [(f"actNormal.{name}", _some(value)) for name, value in zip(("w", "vx", "vy", "vz"), facing, strict=True)]


def _plain(name):
    """A name on one line."""
    return "".join(letter if letter.isprintable() else "-" for letter in name)[:MOST_LETTERS]
