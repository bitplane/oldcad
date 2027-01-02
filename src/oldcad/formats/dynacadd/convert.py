"""Turns DynaCADD's files into a general drawing.

A part is a model in space, and each of its drawings is a sheet with flat things on it and up to four windows on the
model. The program draws what's in space as lines, whether it has faces or not.
"""

import math
from dataclasses import dataclass, field, replace

from oldcad.formats.dynacadd import curved, letters
from oldcad.formats.dynacadd import document as raw
from oldcad.formats.dynacadd.settings import Settings
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Area, Bezier, BSpline, Colour, Ellipse, Fill, Line, Marker, Pen, Place, Text
from oldcad.model.solids import Mesh
from oldcad.shared import looking

PROGRAM = "DynaCADD"
KINDS = {
    raw.POINT: "point", raw.LINE: "line", raw.CIRCLE: "circle", raw.ARC: "arc", raw.ELLIPSE: "ellipse",
    raw.ELLIPSE_ARC: "elliptical arc", raw.TEXT: "text", raw.SPLINE: "B-spline", raw.BEZIER: "Bezier curve",
    raw.SOLID: "solid",
}  # fmt: skip
INCH = 25.4
SHEET, WINDOWS = 1, 2  # the numbers of the view with what's flat, and of the first window
PLANES = "Top", "Front", "Right", "Bottom", "Rear", "Left", "Iso"


ATARI = (
    (1000, 1000, 1000), (0, 0, 0), (1000, 0, 0), (0, 750, 750), (0, 0, 1000), (0, 1000, 1000), (1000, 1000, 0),
    (1000, 0, 1000), (700, 700, 700), (400, 400, 400), (750, 0, 0), (0, 750, 0), (0, 0, 750), (0, 1000, 0),
    (500, 250, 0), (750, 0, 750),
)  # fmt: skip


@dataclass
class Part:
    """Everything that there is of a drawing, whichever files it was in. The places in it are from the origin."""

    settings: Settings = field(default_factory=Settings)
    flat: list = field(default_factory=list)
    solid: list = field(default_factory=list)  # what's in space
    kind: str = ""  # which of its files it was read from, by what those end in
    paper: bool = True  # there's a sheet, and not only a model
    problem: str = ""
    missing: bool = False  # the file with the sheet isn't there
    amiga: bool = False
    document: object = None  # the file that it was read from
    files: dict = field(default_factory=dict)  # the bytes of the others that belong with it


def rotated(point, axis, angle):
    """A point turned about one of the axes, by its number."""
    one, other = ((1, 2), (2, 0), (0, 1))[axis]
    cos, sin = math.cos(angle), math.sin(angle)
    found = list(point)
    found[one], found[other] = cos * point[one] - sin * point[other], sin * point[one] + cos * point[other]
    return tuple(found)


def facing(angles):
    """How a view with some angles about z, x and y turns what's in space, or None if it's seen from above."""
    about_z, about_x, about_y = angles

    def turned(point):
        return rotated(rotated(rotated(point, 1, -about_y), 2, -about_z), 0, about_x)

    place = Place((0, 0, 0), *(_clean(turned(axis)) for axis in ((1, 0, 0), (0, 1, 0), (0, 0, 1))))
    return None if place == Place() else place


def plane(angles, origin=(0, 0, 0)):
    """Where something flat is in space, which is the other way round."""
    about_z, about_x, about_y = angles

    def turned(point):
        return rotated(rotated(rotated(point, 0, -about_x), 2, about_z), 1, about_y)

    return Place(tuple(origin), *(_clean(turned(axis)) for axis in ((1, 0, 0), (0, 1, 0), (0, 0, 1))))


def _clean(axis):
    return tuple(0.0 if abs(value) < 1e-12 else 1.0 if value > 1 - 1e-15 else value for value in axis)


def convert(part):
    return _Maker(part).run()


class _Maker:
    def __init__(self, part):
        self.part, self.plan = part, part.settings
        self.colours = {
            number: tuple(round(value * 255 / 1000) for value in colour)
            for number, colour in (self.plan.colours or usual_colours(part.amiga)).items()
        }
        self.new = drawing.Drawing(PROGRAM, [], self.plan.unit_name, self.colours.get(0, (255, 255, 255)), source=part)
        self.new.palette = [self.colours.get(number, (0, 0, 0)) for number in range(max(self.colours, default=0) + 1)]
        self.new.problem = part.problem
        self.millimetre = drawing.UNITS["in"] / drawing.UNITS[self.plan.unit_name] / INCH
        self.groups = {}

    def run(self):
        plan = self.plan
        windows = any(plan.windows) and self.part.paper
        if self.part.paper and plan.width > 0 and plan.height > 0:
            self.new.sheets = [drawing.Sheet("", (plan.width, plan.height), plan.unit_name)]
        # A plain sheet at its real size needs nothing else.
        self.view = None
        if self.new.sheets and (windows or self.part.solid or plan.scale != 1 or any(plan.origin)):
            self.view = SHEET
            self.new.views[SHEET] = drawing.View(scale=1 / plan.scale, ratio=1 / plan.scale, origin=plan.origin)
        if windows and self.new.sheets:
            self.windows()
        elif self.part.solid and self.new.sheets and not self.part.flat:
            self.new.in_front = None
        for entity in (*self.part.solid, *self.part.flat):
            self.object(entity)
        self.layers()
        for number, members in sorted(self.groups.items()):
            self.new.groups.append(drawing.Group(str(number[1]), members))
        if self.part.missing:
            self.new.note("sheet-info: A .DWG beside it would have its sheet, its scale and the names of its layers")
        if plan.unknown:
            self.new.note("object-lost: There's an object of a kind that isn't known", count=plan.unknown)
        if self.part.paper:
            self.looks()
        return self.new

    def windows(self):
        """The views of the model, which are measured from the sheet's origin too."""
        plan = self.plan
        names = {index: name for index, name, _, _ in plan.planes}
        for index, window in enumerate(plan.windows):
            if not window:
                continue
            factor = window.scale * window.zoom
            left, bottom, right, top = window.box
            if not factor > 0 or not (left < right and bottom < top):
                self.new.note("view-lost: A view has no size")
                continue
            # A model is moved by two places that are both measured from the sheet's origin, so that counts once more.
            x, y = map(sum, zip(window.origin, window.scroll, plan.origin, strict=True))
            self.new.views[WINDOWS + index] = drawing.View(
                name=names.get(window.plane, ""),
                size=((right - left) / factor, (top - bottom) / factor),
                scale=1 / (factor * plan.scale),
                ratio=1 / (factor * plan.scale),
                origin=((x - left) / factor, (y - bottom) / factor),
                corner=tuple((at + by) * plan.scale for at, by in zip((left, bottom), plan.origin, strict=True)),
                turn=facing(window.angles) or Place(),
                of_drawing=True,
            )

    def looks(self):
        """What was on the screen, and the pictures that somebody gave a name."""
        plan, (x, y) = self.plan, self.plan.origin
        for _, name, (a, b, c, d) in plan.images:
            if a != c and b != d:
                box = min(a, c), min(b, d), max(a, c), max(b, d)
                looking.add(self.new, name, box, view=self.view)
        if plan.last:
            left, bottom, right, top = plan.last
            looking.add(self.new, "", (left - x, bottom - y, right - x, top - y), last=True, view=self.view)

    def layers(self):
        used = {item.layer for item in self.new.objects}
        for index in sorted(set(self.plan.layers) | used or {0}):
            layer = self.plan.layers.get(index)
            if not layer:
                self.new.layers[index] = drawing.Layer(index, self.colour(1), str(index))
            elif index in used or not layer.shown or layer.name not in ("", str(index)):
                name = layer.name or str(index)
                self.new.layers[index] = drawing.Layer(
                    index, self.colour(layer.colour or 1), name, layer.shown, layer.shown
                )
        if not self.new.layers:
            self.new.layers[0] = drawing.Layer(0, self.colour(1), "0")

    def colour(self, number):
        return Colour(number, self.colours.get(number))

    def pen(self, entity, dashes=()):
        return Pen(weight=entity.weight + 1, dashes=dashes, on_paper=bool(dashes), colour=self.colour(entity.colour))

    def dashes(self, entity):
        """The lengths of the dashes and gaps of a type of line, in millimetres on paper."""
        runs = curved.runs(self.plan.styles.get(entity.style))
        return tuple(round(run * self.plan.line_scale * INCH, 6) for run in runs)

    def object(self, entity):
        kind = entity.kind % raw.SPACE
        made = drawing.Object(len(self.new.objects) + 1, KINDS[kind], entity.layer, source=entity)
        made.visible = not entity.masked
        made.view = None if entity.in_space else self.view
        made.shapes, made.drawn, made.place = self.shapes(entity, kind)
        if not made.shapes:
            return
        made.worked_out = made.drawn is not None
        if entity.left_out:
            self.new.note("view-changed: Something that's left out of a view shows in all of them")
        self.new.objects.append(made)
        if entity.group:
            self.groups.setdefault((entity.in_space, entity.group), []).append(made.id)

    def shapes(self, entity, kind):
        """What something is, what to draw for it if that's not the same, and where its plane is."""
        numbers, points = entity.numbers, entity.points
        pen = self.pen(entity)
        if kind == raw.POINT:
            return [Marker("plus", points)], None, None
        if kind == raw.LINE:
            return self.dashed(Line(points, pen), entity)
        if kind == raw.SOLID:
            points = [point for place, point in enumerate(points) if point not in points[:place]]
            if entity.in_space:
                return [Mesh(points, [[*range(len(points))]], pen)] if len(points) > 2 else [], None, None
            return [Area([points], Fill(pen.colour))] if len(points) > 2 else [], None, None
        if kind == raw.BEZIER:
            return [Bezier(points, pen, len(points) - 1)], None, None
        if kind == raw.SPLINE:
            return [BSpline(curved.pulled(points), pen, 3, curved.knots(len(points)))], None, None
        if kind == raw.TEXT:
            return self.text(entity, pen)
        return self.round(entity, kind, numbers, pen)

    def dashed(self, shape, entity, place=None):
        """A line that's drawn with as many whole patterns as fit on it, and has its usual ones too."""
        dashes = self.dashes(entity)
        if not dashes:
            return [shape], None, place
        millimetres = curved.length(shape) * self.plan.scale / self.millimetre
        fitted = curved.fitted(dashes, millimetres)
        plain = replace(shape, pen=self.pen(entity, dashes))
        return [plain], [replace(shape, pen=self.pen(entity, fitted))], place

    def round(self, entity, kind, numbers, pen):
        place, centre = None, numbers[:2]
        if entity.in_space:
            (*centre, long, short, turn, start, end), angles = numbers[:8], numbers[8:]
            if any(angles):
                place, centre = plane(angles, centre), (0, 0)
            elif not centre[2]:
                centre = centre[:2]
        else:
            long, short, turn, start, end = numbers[2:]
        if kind in (raw.CIRCLE, raw.ELLIPSE):
            start, end = 0, math.tau
        elif end <= start:
            end += math.tau * math.ceil((start - end) / math.tau + 1e-12)
        end = min(end, start + math.tau)
        if not long > 0 or not short > 0:
            return [], None, None
        if kind in (raw.CIRCLE, raw.ARC):
            shape = Arc(tuple(centre), long, start, end, pen)
        else:
            shape = Ellipse(tuple(centre), (long, short), turn, start, end, pen)
        return self.dashed(shape, entity, place)

    def text(self, entity, pen):
        place, position = None, entity.numbers[:2]
        wide, high, slant, turn = entity.numbers[-4:]
        if entity.in_space:
            position, angles = entity.numbers[:3], entity.numbers[3:6]
            if any(angles):
                place, position = plane(angles, position), (0, 0)
            elif not position[2]:
                position = position[:2]
        if not entity.words.strip() or not wide > 0 or not high > 0 or abs(math.cos(slant)) < 1e-3:
            return [], None, None
        how, more = entity.spacing
        text = Text(tuple(position), entity.words, entity.font, high, wide, turn, slant, pen=pen)
        text.letter_spacing = letters.TWICE * more / wide
        text.proportional = how != letters.CONSTANT
        if how == letters.KERNED and letters.font_for(text):
            text.letter_spacing = letters.closer(text, entity.long)
        # The letters of other fonts are made to fit the box that the file has.
        text.length = entity.long if entity.long and not letters.font_for(text) else letters.length(text)
        return [text], letters.drawn(text), place


def usual_colours(amiga=False):
    """The colours that the program starts with, with up to 1000 of red, green and blue."""
    if amiga:
        found = "aaa000fff679f000f0ccc55500ff0fff00ff840a0accc555"
        return {
            number: tuple(int(digit, 16) * 1000 // 15 for digit in found[3 * number : 3 * number + 3])
            for number in range(16)
        }
    return dict(enumerate(ATARI))
