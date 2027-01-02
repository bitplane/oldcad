"""Turns a general drawing into a file for DynaCADD.

Something flat goes on a sheet, at the scale that it has or one that fits. A model goes in space, with a sheet that has
windows on it. Anything round or written that isn't level has its own plane there.

An exchange file has all of that, and both the Atari's and the Amiga's programs read those. The program's own files
have a part of it each.
"""

import itertools
import math
from collections import Counter
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.dynacadd import curved, exchange, files, letters, settings
from oldcad.formats.dynacadd import document as raw
from oldcad.formats.dynacadd.convert import INCH, PLANES, PROGRAM, Part, convert, facing, usual_colours
from oldcad.formats.dynacadd.document import Entity
from oldcad.formats.dynacadd.settings import INCHES, Layer, Settings, Style, Window
from oldcad.model.drawing import UNITS, Note
from oldcad.model.shapes import Arc, Area, Bezier, BSpline, Ellipse, Line, Lines, Marker, Pen, Place, Text
from oldcad.model.solids import Mesh
from oldcad.shared import curves, geometry, ruling, triangles, windows
from oldcad.shared.colours import distance
from oldcad.shared.facing import has_depth
from oldcad.shared.one_sheet import for_one
from oldcad.shared.ruling import Hatch
from oldcad.shared.scales import at_least, paper_for
from oldcad.shared.simplify import DOT, Limits, at_real_size, simplify

SHEETS = (297, 210), (420, 297), (594, 420), (841, 594), (1189, 841)
LETTERS = 3.5  # millimetres, that a text is usually high on paper
ROUGH = 0.02  # millimetres on paper that short lines can be from a curve
MOST_LETTERS, MOST_POINTS, MOST_BEZIER = 800, 49, 12  # as its description of the exchange files says
WIDE = 1.25  # how much room a letter of another font takes, for each of its width
WHITE = (255, 255, 255)
MODEL_SHEET, EDGE, ROOM = (420, 297), 10, 1.15  # of a sheet with four windows, in millimetres
WAYS = (0, 6), (1, 2)  # the planes that they face, from the top left
OWN_STYLES = range(6, 58)  # the numbers that the program has nothing for
FONTS = frozenset(
    [
        "LEROY_R",
        "LEROY_S",
        "ARCH1RE",
        "ARCH2BD",
        "BRUSH",
        "CGTM4RE",
        "DOMC4RE",
        "ENGLISH",
        "OLD_ENGL",
        "OUTLINE",
        "PARKAVEN",
        "REVU2LT",
        "TRIU4RE",
        "ZCHN5ME",
    ]
)
STYLES = {
    0: Style("CONTINUOUS", 1.0, "+" * 64),
    1: Style("HIDDEN", 0.2, "+" * 21 + " " * 21 + "+" * 21),
    2: Style("CENTER", 1.25, "+" * 26 + "  +++++  " + "+" * 26),
    3: Style("PHANTOM", 1.25, "+" * 21 + "  +++++  +++++  " + "+" * 21),
}


def _keeps(shape):
    if isinstance(shape, BSpline):
        found = curved.stored([tuple(point) for point in shape.places])
        return bool(found) and len(found) <= MOST_POINTS and not shape.weights
    return isinstance(shape, Bezier) and shape.degree == len(shape.places) - 1 < MOST_BEZIER


LIMITS = Limits(
    program=PROGRAM,
    unit="",
    shapes=(Line, Lines, Arc, Ellipse, Bezier, Area, Hatch, Text, Marker, Mesh),
    styles=None,
    weights=(1, 2, 3),
    paper=WHITE,
    layers=settings.LAYERS,
    first_layer=0,
    layer_name=settings.LAYER_NAME - 1,
    text=MOST_LETTERS,
    letters="utf-8",
    aligns=("left",),
    length_of=letters.fitted,
    slants=True,
    wide_pens=True,
    degree=3,
    heights=True,
    spacing=True,
    holes=True,
    several=True,
    groups=True,
    keeps=_keeps,
    keeps_fill=lambda fill: True,
)


def write(original, version=None):
    """The bytes of a file, and notes on what it couldn't hold. For a `.DPT`, `write_files` gives its `.DWG` too."""
    made, notes = write_files(original, version)
    return next(iter(made.values())), notes


def write_files(original, version=None):
    """The bytes of a drawing's files, by what their names end in, and notes.

    Whatever was read from a file like this and hasn't changed is written just as it was.
    """
    source = original.source if isinstance(original.source, Part) else None
    before = convert(source) if source else None
    kind = version or (source.kind if source else files.EXCHANGE)
    if before and before == replace(original, format=before.format) and kind == source.kind:
        found = {f".{kind}": source.files["data"]}
        return found | ({".dwg": source.files["sheet"]} if "sheet" in source.files else {}), []
    return _Writer(original, source, before, kind).run()


class _Writer:
    def __init__(self, original, source, before, kind):
        self.original, self.kind, self.notes = original, kind, []
        alike = before and before.unit == original.unit
        alike = alike and (before.sheets, before.views) == (original.sheets, original.views)
        self.source, self.same = source if alike else None, {}
        if alike:
            were = {item.id: item for item in before.objects}
            self.same = {item.id: item.source for item in original.objects if item.source and were.get(item.id) == item}
        self.plan = Settings()
        self.flat, self.solid, self.group, self.groups = [], [], 0, {}
        self.colours, self.styles = {}, {}
        self.turn = None  # the plane that something in space is in

    def run(self):
        original = self.original
        if self.source:
            self.edited()
        elif any(map(has_depth, self.itself(original).walk(hidden=True))):
            self.model(original)
        else:
            self.sheet(original)
        return self.packed()

    def note(self, text):
        self.notes.append(text if isinstance(text, Note) else Note(text))

    @staticmethod
    def itself(original):
        return original.on(None) if original.sheets and original.has_model else original

    # How it's set up.

    def start(self, unit):
        """The settings of a new drawing."""
        self.unit = unit if unit in INCHES else "mm"
        self.plan.unit = next(number for number, name in settings.UNITS.items() if name == self.unit)
        self.plan.colours = usual_colours()
        self.plan.styles = dict(STYLES)
        self.size = UNITS[self.unit]  # millimetres
        for index, (name, angles) in enumerate(zip(PLANES, ANGLES, strict=True)):
            self.plan.planes.append((index, name, tuple(map(math.radians, angles)), (0.0, 0.0, 0.0)))

    def choose_colours(self, drawings):
        """Keep the colours that the drawing has the most of, as there are only 16 with the paper."""
        found = Counter()
        for some in drawings:
            for seen in some.walk():
                shape = seen.shape
                for look in (getattr(shape, "pen", None), getattr(shape, "fill", None)):
                    if look and (rgb := some.rgb(look.colour, seen.layer, seen.colour)):
                        found[tuple(rgb)] += 1
        usual = {number: self.shown(number) for number in self.plan.colours}
        self.colours = {rgb: number for number, rgb in reversed(usual.items())}
        wanted = [rgb for rgb, _ in found.most_common() if rgb not in self.colours]
        free = [number for number in range(2, settings.COLOURS) if usual.get(number) not in found]
        for rgb, number in zip(wanted, free, strict=False):
            self.colours.pop(usual.get(number), None)
            self.colours[rgb] = number
            self.plan.colours[number] = tuple(round(value * 1000 / 255) for value in rgb)

    def shown(self, number):
        return tuple(round(value * 255 / 1000) for value in self.plan.colours[number])

    def colour(self, colour, layer):
        rgb = self.new.rgb(colour, layer)
        if rgb is None:
            return 1
        rgb = tuple(rgb)
        if rgb not in self.colours:
            self.colours[rgb] = self.colours[min(self.colours, key=lambda known: distance(known, rgb))]
            self.note("colour-changed: Something has the nearest of 15 colours")
        return self.colours[rgb]

    def style(self, pen):
        """The number of a type of line, which is a new one if there's none with the same dashes."""
        dashes = pen.dashes or tuple(dot * DOT for dot in pen.dots)
        if not any(dashes):
            return 0
        if len(dashes) % 2:
            dashes *= 2
        if pen.dashes and not pen.on_paper:
            dashes = tuple(dash * self.size * self.plan.scale for dash in dashes)
        dashes = tuple(round(dash / INCH / self.plan.line_scale, 6) for dash in dashes)
        if dashes in self.styles:
            return self.styles[dashes]
        for number, style in self.plan.styles.items():
            known = curved.runs(style)
            if len(known) == len(dashes) and all(
                abs(a - b) < 0.02 * sum(dashes) for a, b in zip(known, dashes, strict=True)
            ):
                self.styles[dashes] = number
                return number
        number = next((number for number in OWN_STYLES if not self.plan.styles.get(number, Style()).pattern), None)
        if number is None:
            self.note("dash-changed: There's no more room for types of line")
            return 1
        self.styles[dashes] = number
        self.plan.styles[number] = Style(f"DASHES {number}", float(sum(dashes)), _pattern(dashes))
        return number

    def layers(self, new):
        for number, layer in new.layers.items():
            if not 0 <= number < settings.LAYERS:
                continue
            was = self.plan.layers.get(number) or Layer()
            self.new = new
            self.plan.layers[number] = replace(
                was, name=layer.name or str(number), shown=layer.visible, colour=self.colour(layer.colour, number) or 1
            )
        if self.source:
            return
        for number in range(settings.LAYERS):
            self.plan.layers.setdefault(number, Layer(str(number), colour=number % 15 + 1))

    # A flat drawing.

    def sheet(self, original):
        original, lost = for_one(original, PROGRAM)
        self.notes += lost
        plain = _with_lengths(original)
        paper = paper_for(original, SHEETS, SHEETS[0], LETTERS)
        if paper.chosen:
            self.note(f"scale-changed: It's at 1:{paper.scale:g} on the sheet")
        self.start(original.front.unit if paper.whole else original.unit)
        self.plan.scale = 1 / paper.scale
        self.plan.width, self.plan.height = (length / self.size for length in paper.size)
        self.plan.origin = tuple(-place / self.size if place else 0.0 for place in paper.corner)
        flat = at_real_size(plain)
        new = simplify(flat, replace(LIMITS, unit=self.unit, heights=False), ROUGH * paper.scale / self.size)
        self.choose_colours([new])
        self.layers(new)
        self.objects(new, self.flat)

    # A model.

    def model(self, original):
        """What's in space, and the windows on it that the sheet in front has or four new ones."""
        papers = []
        if original.sheets and original.has_model:
            original, papers, lost = windows.apart(original, PROGRAM)
            self.notes += lost
        elif original.front or original.views:
            original = replace(at_real_size(original), sheets=[])
        self.start(original.unit)
        model = _with_lengths(original)
        found = []
        for rows, part in _by_plane(model):
            new = simplify(part, replace(LIMITS, unit=self.unit))
            found.append((rows, new))
        sheet = None
        if papers:
            (paper,) = papers
            sheet = simplify(_with_lengths(paper.drawing), replace(LIMITS, unit=self.unit, heights=False))
            paper.join(found[0][1], sheet, self.unit)
            sheet = replace(found[0][1], objects=paper.objects)
        self.choose_colours([new for _, new in found] + ([sheet] if sheet else []))
        for _, new in found:
            self.layers(new)
        for rows, new in found:
            self.turn = rows
            self.objects(new, self.solid)
        self.turn = None
        if sheet:
            self.objects(sheet, self.flat)
            self.plan.width, self.plan.height = paper.size
            self.windows(paper)
        else:
            self.four_windows(original)

    def windows(self, paper):
        for window in paper.windows:
            turn = window.turn or Place()
            angles = _angles(turn)
            free = next((place for place, known in enumerate(self.plan.windows) if not known), None)
            if free is None or angles is None or window.shown <= 0:
                self.note(f"view-lost: {PROGRAM} only has four views, and none of them can be a mirror")
                continue
            if turn.eye:
                self.note("view-changed: A view doesn't make what's further off smaller any more")
            wide, high = (length * paper.per for length in window.size)
            left, bottom = (at * paper.per - by / 2 for at, by in zip(window.centre, (wide, high), strict=True))
            factor = high / window.shown / (UNITS[self.unit] / UNITS.get(self.original.unit, UNITS[self.unit]))
            start = [
                corner + (at - edge) * factor
                for corner, at, edge in zip((left, bottom), turn.origin, window.box, strict=False)
            ]
            number = next((index for index, _, known, _ in self.plan.planes if _close(known, angles)), 0)
            self.plan.windows[free] = Window(
                number, (left, bottom, left + wide, bottom + high), tuple(start), 1.0, angles, factor
            )

    def four_windows(self, original):
        """The model from above, in front, from the right and from a corner, all at one scale."""
        across, up = (length / self.size for length in MODEL_SHEET)
        self.plan.width, self.plan.height = across, up
        edge = EDGE / self.size
        wide, high = (across - 3 * edge) / 2, (up - 3 * edge) / 2
        points = [point for item in self.solid for point in _reach(item)] or [(0, 0, 0)]
        found = []
        for row, pair in enumerate(WAYS):
            for column, number in enumerate(pair):
                angles = self.plan.planes[number][2]
                turn = facing(angles) or Place()
                xs, ys, _ = zip(*map(turn.point, points), strict=True)
                box = min(xs), min(ys), max(xs), max(ys)
                found.append((number, angles, column, 1 - row, box))
        need = max(max((c - a) / wide, (d - b) / high) for *_, (a, b, c, d) in found) * ROOM
        scale = at_least(need) if need > 0 else 1
        for place, (number, angles, column, row, (a, b, c, d)) in enumerate(found):
            left, bottom = edge + column * (wide + edge), edge + row * (high + edge)
            start = left + wide / 2 - (a + c) / 2 / scale, bottom + high / 2 - (b + d) / 2 / scale
            self.plan.windows[place] = Window(
                number, (left, bottom, left + wide, bottom + high), start, 1.0, angles, 1 / scale
            )
        self.note(f"view-info: The sheet has four views of it, at 1:{scale:g}")

    # A drawing from the program that somebody changed.

    def edited(self):
        original, self.plan = self.original, replace(self.source.settings)
        for name in ("layers", "styles", "colours"):
            setattr(self.plan, name, dict(getattr(self.plan, name)))
        self.unit = self.plan.unit_name
        self.size = UNITS[self.unit]
        flat = [
            item for item in original.objects if item.view is not None or not original.views and not self.deep(item)
        ]
        solid = [item for item in original.objects if item.view is None and (original.views or self.deep(item))]
        plain = replace(original, sheets=[], views={}, in_front=None, groups=[])
        found = []
        for items, where in ((solid, self.solid), (flat, self.flat)):
            items = [replace(item, view=None) for item in items]
            parts = _by_plane(replace(plain, objects=items), self.same) if where is self.solid else [
                (None, replace(plain, objects=items))
            ]  # fmt: skip
            for rows, part in parts:
                part = _with_lengths(part, self.same)
                limits = replace(LIMITS, unit=self.unit, heights=where is self.solid)
                found.append((rows, simplify(part, limits, ROUGH / self.size, same=self.same), where))
        self.choose_colours([new for _, new, _ in found])
        for _, new, _ in found:
            self.layers(new)
        for rows, new, where in found:
            self.turn = rows
            self.objects(new, where)
        self.turn = None

    def deep(self, item):
        source = self.same.get(item.id)
        if self.source.kind == files.MODEL:
            return True
        return (
            source.in_space
            if source
            else any(map(has_depth, replace(self.original, objects=[item], sheets=[], views={}).walk()))
        )

    # Objects.

    def objects(self, new, where):
        self.new, self.where = new, where
        members = {number: (id(group),) for group in self.original.groups for number in group.members}
        for note in new.notes:
            if not note.text.startswith("The groups were left out"):
                self.note(note)
        for item in new.objects:
            self.group = self.number_of(members[item.id]) if item.id in members else 0
            if item.id in self.same:
                entity = self.same[item.id]
                where.append(replace(entity, group=self.group) if entity.group != self.group else entity)
                continue
            first = len(where)
            self.object(item, item.layer or 0)
            if len(where) > first + 1 and not self.group:
                group = self.number_of((id(new), item.id))
                where[first:] = [replace(entity, group=group) for entity in where[first:]]

    def number_of(self, key):
        """The number of a group, which has its own in space and on the sheet."""
        key = (self.where is self.solid, key)
        return self.groups.setdefault(key, len(self.groups) + 1)

    def object(self, item, layer, hidden=False):
        layer = layer if item.layer is None else item.layer
        self.hidden = hidden or not item.visible
        for shape in item.shapes:
            self.shape(shape, layer if shape.layer is None else shape.layer)
        for child in item.children:
            self.object(child, layer, hidden or not item.visible)

    def add(self, kind, numbers, layer, pen, style=0, **more):
        if not all(map(math.isfinite, numbers)) or any(abs(number) >= raw.FURTHEST for number in numbers):
            raise FormatError("There's a place that isn't a number, or that's too far away")
        kind += raw.SPACE * (self.where is self.solid)
        wide = pen.width / DOT if pen.on_paper and pen.width else pen.weight
        weight = min(2, max(0, round(wide) - 1))
        looks = layer, self.colour(pen.colour, layer), style, weight, self.group, self.hidden
        self.where.append(Entity(kind, tuple(map(float, numbers)), *looks, **more))

    def at(self, *points):
        """The numbers for some places, which have a height if they're in space."""
        if self.where is not self.solid:
            return [value for point in points for value in point[:2]]
        points = [(*point, 0)[:3] for point in points]
        return [value for point in points for value in (self.turn.point(point) if self.turn else point)]

    def plane(self):
        """The angles of the plane that something in space is in."""
        if self.where is not self.solid:
            return []
        return _angles(_back(self.turn)) if self.turn else [0, 0, 0]

    def shape(self, shape, layer):
        if isinstance(shape, Area):
            self.area(shape, layer)
        elif isinstance(shape, Mesh):
            self.mesh(shape, layer)
        elif isinstance(shape, Marker):
            for point in shape.places:
                self.add(raw.POINT, self.at(point), layer, Pen())
        elif isinstance(shape, Hatch):
            self.rule(shape.boundaries, [(shape.angle, shape.spacing)], shape.pen, layer)
        elif isinstance(shape, Text):
            self.text(shape, layer)
        elif isinstance(shape, (Arc, Ellipse)):
            self.round(shape, layer)
        elif isinstance(shape, BSpline):
            self.add(raw.SPLINE, self.at(*curved.stored([tuple(point) for point in shape.places])), layer, shape.pen)
        elif isinstance(shape, Bezier):
            self.add(raw.BEZIER, self.at(*shape.places), layer, shape.pen)
        elif isinstance(shape, Lines):
            for points in shape.lines:
                self.line(points, shape.pen, layer)
        else:
            points = [*shape.places, shape.places[0]] if shape.closed and len(shape.places) > 2 else shape.places
            self.line(points, shape.pen, layer)

    def line(self, points, pen, layer):
        points = [tuple(point) for point in points]
        kept = [a for a, b in itertools.pairwise([*points, None]) if a != b]
        style = self.style(pen)
        for start, end in itertools.pairwise(kept if len(kept) > 1 else kept * 2):
            self.add(raw.LINE, self.at(start, end), layer, pen, style)

    def round(self, shape, layer):
        start, end = sorted((shape.start, shape.end))
        oval = isinstance(shape, Ellipse)
        long, short = map(abs, shape.radii) if oval else (shape.radius, shape.radius)
        if min(long, short) <= 0 or start == end:
            if max(long, short) > 0 and start != end:
                self.line(curves.flatten(shape, max(long, short) / 1000), shape.pen, layer)
            return
        whole = end - start >= math.tau * (1 - 1e-9)
        kind = (raw.ELLIPSE if whole else raw.ELLIPSE_ARC) if oval else raw.CIRCLE if whole else raw.ARC
        # The program would swap two angles that go down, so the end of one that goes past the right is over 360 degrees.
        start, end = (0, math.tau) if whole else (start % math.tau, start % math.tau + end - start)
        numbers = [*self.at(shape.centre), long, short, shape.angle if oval else 0, start, end, *self.plane()]
        self.add(kind, numbers, layer, shape.pen, self.style(shape.pen))

    def text(self, shape, layer):
        if not shape.text.strip() or not shape.height or shape.height <= 0:
            return
        ours = shape.font in FONTS
        wide, position = shape.width, shape.position
        if not ours:
            # Its letters start a bit after its place, so that's further to the left.
            back = -letters.first(shape.text) * wide
            x, y, *depth = position
            position = x + back * math.cos(shape.angle), y + back * math.sin(shape.angle), *depth
        said = shape.text.translate(LIKE)
        encoding = "latin-1" if self.source and self.source.amiga else "atarist"
        if raw.decode(raw.encode(said, encoding), encoding) != said:
            self.note(f"text-lost: {PROGRAM} doesn't have some of the letters")
        how = letters.CONSTANT if ours and not shape.proportional else letters.PROPORTIONAL
        size = [wide, shape.height]
        turn = [shape.slant, shape.angle % math.tau]
        numbers = [*self.at(position), *self.plane(), *size, *turn]
        spacing = how, shape.letter_spacing * wide / letters.TWICE if ours else 0.0
        font = shape.font if ours else letters.FONT
        self.add(raw.TEXT, numbers, layer, shape.pen, words=said, font=font, spacing=spacing)

    # Areas and faces.

    def mesh(self, shape, layer):
        """Faces with three or four corners each, which the program draws as the lines round them."""
        pen = shape.pen or Pen(colour=shape.fill.colour)
        for face in shape.faces:
            points = [tuple(shape.places[place]) for place in face]
            for corners, _ in triangles.fan(points, triangles.normal(points)):
                self.face([points[place] for place in corners], pen, layer)

    def face(self, points, pen, layer):
        if len(points) == 3:
            points = [*points, points[2]]
        if len(points) == 4:
            self.add(raw.SOLID, self.at(*points), layer, pen)
        else:
            self.line(points, pen, layer)

    def area(self, shape, layer):
        fill = shape.fill
        if ruling.marks(fill) and not ruling.pairs(fill):
            self.note("fill-changed: A pattern became lines")
            lines = geometry.repeated_marks(
                self.edges(shape.boundaries), ruling.marks(fill), self.paper(), geometry.MOST_CORNERS
            )
            for points in lines:
                self.line(points, Pen(colour=fill.colour), layer)
        elif ruling.pairs(fill):
            lines = [(angle, spacing * self.paper()) for angle, spacing in ruling.pairs(fill)]
            self.rule(shape.boundaries, lines, Pen(colour=fill.colour), layer)
        else:
            self.solid_area(shape, layer)
        if not shape.pen:
            return
        for boundary in shape.boundaries:
            if isinstance(boundary, (Arc, Ellipse)):
                self.round(replace(boundary, pen=shape.pen), layer)
                continue
            points = curves.flatten(boundary, ROUGH * self.paper())
            self.line(points if shape.open else [*points, points[0]], shape.pen, layer)

    def paper(self):
        """How long a millimetre on paper is in the drawing."""
        return 1 / (self.size * self.plan.scale)

    def edges(self, boundaries):
        edges = [
            [point[:2] for point in edge] for edge in curves.boundaries(Area(boundaries, None), ROUGH * self.paper())
        ]
        return [edge for edge in edges if len(edge) > 2]

    def rule(self, boundaries, ways, pen, layer):
        edges = self.edges(boundaries)
        for angle, spacing in ways:
            if edges and spacing > 0:
                for points in geometry.hatch_lines(edges, spacing, angle, geometry.MOST_CORNERS):
                    self.line(points, pen, layer)

    def solid_area(self, shape, layer):
        """A filled area, in pieces with three or four corners."""
        fill, pen = shape.fill, Pen(colour=shape.fill.colour)
        if fill.cover < 1 or fill.shade or fill.dots:
            self.note("fill-changed: An area that's only partly covered is filled all over")
        edges = [list(edge) for edge in curves.boundaries(shape, ROUGH * self.paper()) if len(edge) > 2]
        if self.where is self.solid:
            self.note("fill-changed: An area in a model became faces, which are drawn as lines")
        deep = len({(*point, 0)[2] for edge in edges for point in edge}) > 1
        if len(edges) == 1 and (deep or len(edges[0]) <= 4):
            (edge,) = edges
            if deep or len(edge) > 4:
                pieces = [
                    [edge[place] for place in corners] for corners, _ in triangles.fan(edge, triangles.normal(edge))
                ]
            else:
                pieces = [edge]
        elif edges and not deep:
            height = [*(*edges[0][0], 0)[2:3]] if self.where is self.solid else []
            pieces = [
                [(*point, *height) for point in piece]
                for piece in triangles.area([[point[:2] for point in edge] for edge in edges]) or ()
            ]
        else:
            pieces = []
        if edges and not pieces:
            self.note("fill-lost: An area isn't filled any more, as it has too many corners")
        for piece in pieces:
            self.face(piece, pen, layer)

    # The files.

    def packed(self):
        notes = _together(self.notes)
        if self.kind == files.EXCHANGE:
            source = self.source if self.source and self.source.kind == files.EXCHANGE else None
            entities = [*self.solid, *self.flat]
            if not source:
                entities = [replace(entity, data=b"") for entity in entities]
            if any(not layer.shown for layer in self.plan.layers.values()):
                notes.append(Note("layer-info: The program shows every layer when it reads an exchange file"))
            encoding = source.document.encoding if source else "atarist"
            made = exchange.Exchange(self.plan, entities, encoding)
            if source and source.settings == self.plan:
                made.head = source.document.head
            return {".def": made.to_bytes()}, notes
        layout = raw.AMIGA if self.source and self.source.amiga else raw.ATARI
        native = self.source and self.source.kind != files.EXCHANGE
        head = self.source.document.head if native else layout.head
        inch = self.plan.inch
        x, y = self.plan.origin
        flat = [
            entity if native and entity.data else replace(files.moved(entity, x, y), data=b"") for entity in self.flat
        ]
        solid = self.solid if native else [replace(entity, data=b"") for entity in self.solid]
        if native:
            flat, solid = ([_regrouped(entity, layout, inch) for entity in some] for some in (flat, solid))
        if self.kind == files.MODEL:
            if flat:
                notes.append(
                    Note("object-lost: A .PRT only has what's in space, and the rest goes in a .DPT", len(flat))
                )
            return {".prt": raw.Objects(layout, head, solid).to_bytes(inch)}, notes
        if solid and not (native and solid == self.source.solid):
            notes.append(Note("object-lost: A .DPT only has what's flat, and the rest goes in a .PRT", len(solid)))
        found = {f".{self.kind}": raw.Objects(layout, head, flat).to_bytes(inch)}
        if self.kind == files.FLAT:
            sheet = self.source.files.get("sheet") if native else None
            found[".dwg"] = settings.write(files.from_corner(self.plan), sheet)
        return found, notes


ANGLES = (0, 0, 0), (0, -90, 0), (90, -90, 0), (0, 180, 0), (180, -90, 0), (-90, -90, 0), (45.5, -55, -0.3)
LIKE = str.maketrans({"Ø": "ø", "⌀": "ø", "×": "x", "–": "-", "—": "-", "‘": "'", "’": "'", "“": '"', "”": '"'})


def _regrouped(entity, layout, inch):
    """An object whose record says which group it's in now."""
    if not entity.data:
        return entity
    place = 2 + 2 * (entity.kind in raw.CURVES + raw.TEXTS) + layout.links + layout.group
    return replace(entity, data=entity.data[:place] + entity.group.to_bytes(2, "big") + entity.data[place + 2 :])


def _pattern(dashes):
    """The dots for some dashes and gaps, as near as 64 of them can be."""
    whole = sum(dashes)
    best = min(
        range(len(dashes), settings.DOTS + 1),
        key=lambda count: (
            sum(abs(dash * count / whole - max(1, round(dash * count / whole))) for dash in dashes) / count
        ),
    )
    runs = [max(1, round(dash * best / whole)) for dash in dashes]
    return "".join("+ "[place % 2] * run for place, run in enumerate(runs))[: settings.DOTS]


def _with_lengths(original, same=()):
    """The same drawing, where texts in other fonts say how long they are and ones in the program's own don't."""

    def fixed(shape):
        if not isinstance(shape, Text):
            return shape
        if shape.font in FONTS:
            return replace(shape, length=0)
        long = max(map(len, shape.text.splitlines()), default=0)
        return shape if shape.length else replace(shape, length=long * shape.width * WIDE * (1 + shape.letter_spacing))

    def changed(item):
        if item.id in same:
            return item
        drawn = item.drawn and [*map(fixed, item.drawn)]
        return replace(item, shapes=[*map(fixed, item.shapes)], drawn=drawn, children=[*map(changed, item.children)])

    return replace(original, objects=[*map(changed, original.objects)], symbols=[*map(changed, original.symbols)])


def _by_plane(original, same=()):
    """The drawing in parts that each have a plane: first what's level, and then what's flat in some other way."""
    level, others = [], {}
    for item in original.objects:
        turn = None if item.id in same else _plane_of(item)
        if not turn:
            level.append(item)
            continue
        key = tuple(round(value, 9) for axis in (turn.x, turn.y, turn.z) for value in axis)
        others.setdefault(key, (turn, []))[1].append(replace(item, place=_settled(item.place.inside(_back(turn)))))
    yield None, replace(original, objects=level) if others else original
    for turn, items in others.values():
        yield turn, replace(original, objects=items, symbols=original.symbols, groups=[], saved_views=[])


def _plane_of(item):
    """How the plane is turned that something round or written is in, if it isn't level."""
    place = item.place
    if not place or place.level or place.eye or item.children:
        return None
    if not any(isinstance(shape, (Arc, Ellipse, Text, Hatch)) for shape in item.shapes):
        return None
    across, up = triangles.unit(place.x), triangles.unit(place.y)
    if not across or not up or abs(triangles.dot(across, up)) > 1e-9:
        return None
    (a, b, c), (d, e, f) = across, up
    return Place((0, 0, 0), across, up, (b * f - c * e, c * d - a * f, a * e - b * d))


def _back(turn):
    """The opposite of a turn."""
    return Place((0, 0, 0), *zip(turn.x, turn.y, turn.z, strict=True))


def _settled(place):
    """A place that's level now, without what's left of its slope."""
    size = max(map(abs, (*place.x, *place.y)))
    axes = (tuple(0 if abs(value) < 1e-9 * size else value for value in axis) for axis in (place.x, place.y, place.z))
    return Place(place.origin, *axes)


def _angles(turn):
    """The angles about z, x and y that turn what's in space to face you like this, or None if it's a mirror."""
    x, y, z = (triangles.unit(axis) for axis in (turn.x, turn.y, turn.z))
    if None in (x, y, z):
        return None
    about_z = math.asin(max(-1, min(1, y[0])))
    if math.hypot(y[1], y[2]) > 1e-9:
        about_x, about_y = math.atan2(y[2], y[1]), math.atan2(-z[0], x[0])
    else:
        way = math.copysign(1, y[0])
        about_x, about_y = math.atan2(-x[2] * way, -x[1] * way), 0.0
    angles = about_z, about_x, about_y
    made = facing(angles) or Place()
    near = all(math.dist(a, b) < 1e-6 for a, b in zip((x, y, z), (made.x, made.y, made.z), strict=True))
    return angles if near else None


def _close(one, other):
    found = [facing(angles) or Place() for angles in (one, other)]
    return all(math.dist(getattr(found[0], axis), getattr(found[1], axis)) < 1e-6 for axis in "xyz")


def _reach(entity):
    """Some points round something in space."""
    kind = entity.kind - raw.SPACE
    if kind in (raw.CIRCLE, raw.ARC, raw.ELLIPSE, raw.ELLIPSE_ARC):
        *centre, long, _ = entity.numbers[:5]
        return [tuple(value + side * long for value in centre) for side in (-1, 1)]
    if kind == raw.TEXT:
        values = letters.box(entity)
        return [tuple(values[place : place + 3]) for place in range(0, len(values), 3)]
    return entity.points


def _together(notes):
    """The notes with the same ones counted."""
    found = {}
    for note in notes:
        key = note.code, note.text
        was = found.get(key)
        found[key] = replace(was, count=was.count + note.count, error=max(was.error, note.error)) if was else note
    return list(found.values())
