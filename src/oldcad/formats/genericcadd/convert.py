"""Turns what's in a Generic CADD file into a general drawing."""

import itertools
import math
from dataclasses import dataclass, replace

from oldcad.formats.firstcadd.places import curve
from oldcad.formats.genericcadd import document as raw
from oldcad.formats.genericcadd import figures, tables
from oldcad.model import drawing
from oldcad.model.shapes import (
    Arc,
    Area,
    Bezier,
    Colour,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Lines,
    Marker,
    Outline,
    Place,
    Reference,
    Rule,
    Spline,
    Text,
    named,
)
from oldcad.shared import curves, ruling

PROGRAM = "Generic CADD"
KINDS = {
    raw.POINT: "point",
    raw.LINE: "line",
    raw.CIRCLE: "circle",
    raw.ARC: "arc",
    raw.ELLIPSE: "ellipse",
    raw.CURVE: "curve",
    raw.BEZIER: "Bézier curve",
    raw.DASHES: "line",
    raw.PLACED_LETTER: "text",
    raw.TEXT: "text",
    raw.PLACED_COMPONENT: "component",
    raw.PLACED_FILL: "fill",
    raw.PLACED_HATCH: "hatch",
    raw.LINEAR: "linear dimension",
    raw.ANGLE: "angular dimension",
    raw.RADIUS: "radial dimension",
    raw.DIAMETER: "diameter dimension",
    raw.LEADER: "leader",
    raw.PLACED_ATTRIBUTE: "attribute",
    raw.INNER_ATTRIBUTE: "attribute",
}
SHOWN = "definition"  # what's there to see in a file that only has definitions
DIMENSIONS = raw.LINEAR, raw.ANGLE, raw.RADIUS, raw.DIAMETER
SPOT = 3  # dots from the middle of a point to the ends of its sign
LETTER = 0.8  # how wide one is taken to be, in sizes of a text
SPACE = 0.5  # how wide a space is, and the usual gap between two letters
GAP = 0.2
NEAR = 1e-3  # of the size of a letter, that the next can be off its line
STRAIGHT = 1e-7  # an arc is a line if it bends less than this
ACROSS = 16  # letters of a font in a row
LINES_APART = 1.5
MOST = 2000000  # points in all the letters and copies that are worked out here
LEAN = 1e-6
LEAST = 1e-3  # of a dash and a gap, for the last dash of a line to show
MOST_DASHES = 10000
FINE = 360, 16  # pieces of a curve in a whole turn, and the fewest between two points
PLAIN = "Hatch"  # the name of a pattern, as the file doesn't say what it's called


def convert(document):
    """Damaged parts are dealt with when the file is read, so there's nothing left to be strict about."""
    return _Converter(document).run()


def unit_of(document):
    """The unit that a drawing was made in, and how many of those there are in the one that its points have."""
    number = document.setting(raw.UNIT, "H")
    unit = number if number in tables.NAMES else tables.INCH
    many = document.setting(raw.PER_UNIT)
    if not many or not math.isfinite(many) or not 1e-6 < many < 1e6:
        many = tables.per_inch(unit)
    # It's only as exact as the file can have it.
    exact = tables.per_inch(unit)
    return unit, exact if math.isclose(many, exact, rel_tol=1e-4) else many


@dataclass
class Pattern:
    """What's in the definition of a filled area or a hatched one."""

    edges: list
    lines: list
    hatched: bool


@dataclass(frozen=True)
class Copy:
    """Where a component goes. The angles of ones inside each other are added up, even if the outer is stretched."""

    origin: tuple = (0, 0)
    scale: tuple = (1, 1)
    angle: float = 0

    @classmethod
    def of(cls, record, size):
        origin, scale, (angle, _) = record.points(3)
        return cls(tuple(value * size for value in origin), scale, math.radians(angle))

    @property
    def place(self):
        across, up = self.scale
        cos, sin = math.cos(self.angle), math.sin(self.angle)
        return Place((*self.origin, 0), (cos * across, sin * across, 0), (-sin * up, cos * up, 0))

    def inside(self, outer):
        scale = self.scale[0] * outer.scale[0], self.scale[1] * outer.scale[1]
        return Copy(outer.place.point(self.origin), scale, self.angle + outer.angle)


class _Converter:
    def __init__(self, document):
        self.document = document
        self.unit, self.size = unit_of(document)
        scale = document.setting(raw.LINE_SCALE) or 1
        self.line_scale = (scale if math.isfinite(scale) and 0 < scale < 1e6 else 1) * self.size
        self.letters, self.components, self.patterns, self.fields = {}, {}, {}, {}
        self.loose, self.known_letters = [], {}
        self.cost = 0
        self.collect()

    def collect(self):
        """Put the definitions apart from the drawing. The program keeps the first of two with the same name."""
        outside, members = [], self.loose
        for one in self.document.records:
            if one.kind in raw.STARTS:
                outside.append(members)
                members = []
                if one.kind == raw.LETTER:
                    self.letters.setdefault(one.name(1), (one, members))
                elif one.kind == raw.COMPONENT:
                    self.components.setdefault(one.name(1), (one, members))
                elif one.kind == raw.ATTRIBUTE:
                    self.fields.setdefault(one.name(4), _pairs(one))
                else:
                    self.patterns[round(one.numbers(0)[1])] = one, members
            elif one.kind in raw.STARTS.values():
                members = outside.pop() if outside else self.loose
            else:
                members.append(one)

    def run(self):
        document = self.document
        self.new = new = drawing.Drawing(
            PROGRAM,
            [],
            tables.NAMES[self.unit],
            tables.COLOURS[tables.PAPER],
            palette=tables.COLOURS,
            problem=document.problem,
            source=document,
        )
        self.symbols = {name: number for number, name in enumerate(self.components, 1)}
        self.numbers = itertools.count(len(self.symbols) + 1)
        for name, (_, members) in self.components.items():
            children = self.objects(members, name)
            new.symbols.append(drawing.Object(self.symbols[name], "component", name=_said(name), children=children))
        new.objects = self.objects(self.loose)
        if not new.objects:
            new.objects = self.shown()
        self.layers()
        self.views()
        return new

    def layers(self):
        names = {one.layer: _said(one.name(0)) for one in self.document.records if one.kind == raw.LAYER}
        used = {item.layer for item in self.new.everything()} - {None} | set(names) | {0}
        white = Colour(tables.WHITE)
        self.new.layers = {
            number: drawing.Layer(number, white, names.get(number, str(number))) for number in sorted(used)
        }

    def views(self):
        for one in self.document.records:
            if one.kind == raw.VIEW:
                box = _box(*map(self.at, one.points(2)))
                self.new.saved_views.append(drawing.SavedView(_said(one.name(2)), box))
        if self.document.head:
            corners = [
                tuple(self.document.setting(raw.SCREEN + 4 * (2 * end + axis)) for axis in (0, 1)) for end in (0, 1)
            ]
            if all(math.isfinite(value) and abs(value) < raw.FURTHEST for corner in corners for value in corner):
                box = _box(*map(self.at, corners))
                if box[2] > box[0] and box[3] > box[1]:
                    self.new.last_view = drawing.SavedView(box=box)

    def shown(self):
        """What to look at in a file for a component or a font, which only has definitions in it."""
        inside = {one.name(3) for _, members in self.components.values() for one in members
                  if one.kind == raw.PLACED_COMPONENT}  # fmt: skip
        found = [
            drawing.Object(next(self.numbers), SHOWN, 0, shapes=[Reference(_said(name), target=self.symbols[name])])
            for name in self.components
            if name not in inside
        ]
        for number, name in enumerate(self.letters if not self.components else ()):
            down, along = divmod(number, ACROSS)
            place = Place.at((along * self.size, -down * LINES_APART * self.size), (self.size, self.size))
            shape = Text(place.origin[:2], _said(name[-1:]), _said(name[:-1]), self.size, pen=self.pen_of(None))
            drawn = self.letter(name[:-1], name[-1], place, shape.pen)
            found.append(drawing.Object(next(self.numbers), SHOWN, 0, shapes=[shape], drawn=drawn, worked_out=True))
        return found

    # Objects.

    def objects(self, records, inside=None):
        found = []
        for row in self.together(records):
            one = row[0]
            if one.kind in (raw.VIEW, raw.LAYER):
                continue
            item = drawing.Object(next(self.numbers), KINDS[one.kind], one.layer, source=row)
            if one.kind == raw.PLACED_LETTER:
                self.row_of_letters(row, item)
            elif one.kind in (raw.PLACED_ATTRIBUTE, raw.INNER_ATTRIBUTE):
                self.attribute(one, item)
            else:
                {
                    raw.POINT: self.point,
                    raw.TEXT: self.text,
                    raw.PLACED_COMPONENT: self.copy,
                    raw.PLACED_FILL: self.area,
                    raw.PLACED_HATCH: self.area,
                    raw.LEADER: self.leader,
                    **dict.fromkeys(DIMENSIONS, self.dimension),
                }.get(one.kind, self.shape)(one, item)
            if one.kind == raw.PLACED_COMPONENT and inside is not None and inside in self.names_in(one.name(3)):
                self.new.note("symbol-lost: A component that has itself in it was left out")
                item.shapes[0].target = None
                item.drawn = []
            found.append(item)
        return found

    def together(self, records):
        """The records, with single letters that make a text together."""
        row = []
        for one in records:
            if row and not self.follows(row[-1], one):
                yield row
                row = []
            row.append(one)
        if row:
            yield row

    def at(self, point):
        return tuple(self.long(value) for value in point)

    def long(self, value):
        """A length in the unit of the drawing, with no more figures than the file has."""
        return float(f"{value * self.size:.7g}")

    def pen_of(self, one):
        if one is None:
            return tables.pen(tables.WHITE, 0, 1, 1)
        return tables.pen(one.colour, one.style, one.width, self.line_scale)

    def point(self, one, item):
        place, colour = self.at(one.numbers(0)), self.pen_of(one).colour
        item.shapes = [Marker("point", [place])]
        item.drawn, item.worked_out = (
            [Line([place, place], replace(self.pen_of(None), weight=SPOT, colour=colour))],
            True,
        )

    def shape(self, one, item):
        made = self.shape_of(one, self.pen_of(one), self.size)
        item.shapes = [made] if made else []
        if isinstance(made, Spline):
            item.drawn, item.worked_out = [Line(curve(made.points, *FINE), made.pen)], True

    def shape_of(self, one, pen, size):
        """A line or a curve, which has the same pen as it has points in."""
        points = [tuple(float(f"{value * size:.7g}") for value in point) for point in one.points()]
        if one.kind == raw.LINE:
            return Line(points[:2], pen)
        if one.kind == raw.DASHES:
            return self.dashed(one, points[1:3], pen, size)
        if one.kind == raw.CIRCLE:
            radius = math.dist(*points[:2])
            return Arc(points[0], radius, pen=pen) if radius else None
        if one.kind == raw.ARC:
            return _arc(points, pen)
        if one.kind == raw.ELLIPSE:
            first, last, *short = points[:4]
            centre = (first[0] + last[0]) / 2, (first[1] + last[1]) / 2
            radii = math.dist(first, last) / 2, math.dist(*short) / 2
            angle = math.atan2(last[1] - first[1], last[0] - first[0])
            return Ellipse(centre, radii, angle, pen=pen) if any(radii) else None
        if one.kind == raw.BEZIER:
            return Bezier(points[:4], pen)
        if one.kind == raw.CURVE:
            return Spline(points, pen) if len(points) > 2 else Line(points, pen)
        return None

    def dashed(self, one, points, pen, size):
        """A line in a pattern, which has its own dashes. It starts with one, and an end that's only a gap is left."""
        gap, dash = one.rows[0][3], one.rows[0][4]
        pen, scale = replace(pen, dots=(), dashes=()), one.numbers(0)[1]
        long = math.dist(*points)
        if not (math.isfinite(scale) and scale > 0) or not gap or not long:
            return Line(points, pen)
        dash, apart = dash / scale * size, (dash + gap) / scale * size
        count = math.ceil(long / apart - LEAST)
        if count > MOST_DASHES:
            return Line(points, replace(pen, dashes=(dash, apart - dash)))
        (x, y), across, up = points[0], *((b - a) / long for a, b in zip(*points, strict=True))
        ends = [(number * apart, min(number * apart + dash, long)) for number in range(count)]
        return Lines([[(x + place * across, y + place * up) for place in pair] for pair in ends], pen)

    # Copies.

    def copy(self, one, item):
        name, copy = one.name(3), Copy.of(one, self.size)
        origin = self.at(one.numbers(0))
        shape = Reference(_said(name), replace(copy, origin=origin).place, self.symbols.get(name))
        item.shapes = [shape]
        if name not in self.components:
            self.new.note("symbol-lost: A component that isn't in the file was left out")
        elif not math.isclose(*copy.scale, rel_tol=LEAN) and self.turns(name):
            item.drawn, item.worked_out = self.picture(name, copy), True

    def names_in(self, name):
        """The names of a component and of all that are in it."""
        found, left = set(), [name]
        while left:
            one = left.pop()
            if one not in found and one in self.components:
                found.add(one)
                left += [inner.name(3) for inner in self.components[one][1] if inner.kind == raw.PLACED_COMPONENT]
        return found

    def turns(self, name):
        """Whether there's a turned copy in a component, which the program doesn't stretch as it should."""
        return any(
            inner.kind == raw.PLACED_COMPONENT and abs(math.remainder(inner.numbers(2)[0], 180)) > LEAN
            for part in self.names_in(name)
            for inner in self.components[part][1]
        )

    def picture(self, name, copy, within=()):
        """What the program draws for a copy, with everything where it is in the drawing."""
        found = []
        for row in self.together(self.components[name][1] if name in self.components and name not in within else ()):
            one = row[0]
            if one.kind == raw.PLACED_COMPONENT:
                inner = Copy.of(one, self.size).inside(copy)
                found += self.picture(one.name(3), inner, (*within, name))
                continue
            for item in self.objects(row):
                for shape in item.picture:
                    self.cost += len(getattr(shape, "points", ())) + 1
                    fine = max(map(abs, copy.scale)) * _reach(shape) * 1e-5 or 1e-9
                    layer = one.layer if shape.layer is None else shape.layer
                    found.append(replace(curves.moved(shape, copy.place, fine), layer=layer))
            if self.cost > MOST:
                self.new.note("symbol-lost: Some parts of components were left out, as there are so many")
                break
        return found

    # Filled areas and patterns.

    def pattern(self, number, pen):
        """The edges of an area, and the lines on it, from 0. Their own colours don't count."""
        start, members = self.patterns[number]
        count = int.from_bytes(start.rows[0][:4], "little")
        parts = [self.shape_of(one, tables.pen(0, 0, 0, 1), self.size) for one in members[:count]]
        lines = [self.shape_of(one, pen, self.size) for one in members[count:] if one.kind != raw.POINT]
        edges = _edges([part for part in parts if part])
        return Pattern(edges, [line for line in lines if line], start.kind == raw.HATCH)

    def area(self, one, item):
        number = round(one.numbers(2)[1])
        pen = self.pen_of(one)
        if number not in self.patterns:
            self.new.note("fill-lost: An area whose edges aren't in the file was left out")
            return
        pattern = self.pattern(number, replace(pen, dots=(), dashes=()))
        origin = self.at(one.numbers(0))
        place = replace(Copy.of(one, self.size), origin=origin).place
        if place != Place():
            fine = max(map(_reach, (*pattern.edges, *pattern.lines)), default=0) * 1e-5 or 1e-9
            pattern.edges = [_moved_edge(edge, place, fine) for edge in pattern.edges]
            pattern.lines = [curves.moved(line, place, fine) for line in pattern.lines]
        if not pattern.hatched:
            item.shapes = [Area(pattern.edges, Fill(pen.colour))]
            return
        drawn = _as_few(pattern.lines)
        ruled = _ruled(pattern.edges, drawn)
        item.shapes = [ruled or Area(pattern.edges, Fill(pen.colour, pattern=PLAIN))]
        item.drawn = drawn

    # Texts.

    def text(self, one, item):
        rows = one.rows
        count = int.from_bytes(rows[0][:2], "little")
        said = b"".join(rows[6:])[:count]
        (across, up), (turn, slant), (gap, length) = (one.numbers(row) for row in (1, 2, 3))
        font, proportional = one.name(4), rows[1][1:2] != b"M"
        start, angle, slant = self.at(one.numbers(0)), math.radians(turn), math.radians(slant)
        pen = self.pen_of(one)
        across, up = across * self.size, up * self.size
        text = Text(
            start, _said(said), _said(font), abs(up), abs(across) * LETTER, angle, slant,
            letter_spacing=(gap - GAP) / LETTER if proportional and abs(gap - GAP) > LEAN else 0,
            proportional=proportional, mirrored=up < 0, pen=replace(pen, dots=(), dashes=()),
            length=abs(length * self.size if proportional else (count - 1 + LETTER) * across),
        )  # fmt: skip
        item.shapes = [text]
        steps = self.steps(font, said, gap) if proportional else range(count)
        if steps is None:
            self.new.note("text-changed: The letters of a text aren't in the file, so they're not the right ones")
            return
        item.drawn, item.worked_out = [], True
        for letter, along in zip(said, steps, strict=False):
            item.drawn += self.letter(font, letter, self.placed(start, along, (across, up), angle, slant), text.pen)
        item.drawn = _as_few(item.drawn)

    def placed(self, start, along, scale, angle, slant):
        """Where a letter goes, that's so many sizes along a text."""
        (across, up), cos, sin, lean = scale, math.cos(angle), math.sin(angle), math.tan(slant)
        origin = start[0] + along * across * cos, start[1] + along * across * sin, 0
        return Place(origin, (across * cos, across * sin, 0), (up * (lean * cos - sin), up * (lean * sin + cos), 0))

    def steps(self, font, said, gap):
        """Where each letter of a text starts. Only what's drawn of them counts, and the gaps between."""
        found, along = [], 0
        for code in said:
            name = font + bytes([code])
            if name not in self.letters:
                return None
            left, right = self.ends(name)
            found.append(along - left)
            along += right - left + gap
        return found

    def ends(self, name):
        """The left and the right of a letter, in its own size."""
        start = self.letters[name][0].rows[0]
        return tuple(int.from_bytes(start[place : place + 2], "little", signed=True) / 10000 for place in (6, 8))

    def letter(self, font, code, place, pen):
        """The lines of a letter, where it goes."""
        name = font + bytes([code])
        if name not in self.known_letters:
            members = self.letters.get(name, (None, ()))[1]
            shapes = [self.shape_of(one, pen, 1) for one in members if one.kind != raw.POINT]
            self.known_letters[name] = [shape for shape in shapes if shape]
        shapes = self.known_letters[name]
        self.cost += sum(len(getattr(shape, "points", "...")) for shape in shapes)
        if self.cost > MOST:
            self.new.note("text-lost: Some letters were left out, as there are so many")
            return []
        return [replace(curves.moved(shape, place, max(place.scale) * 1e-3), pen=pen) for shape in shapes]

    def row_of_letters(self, row, item):
        """Letters that each have a place of their own, as Level 3 has them."""
        one = row[0]
        (across, up), (turn, slant) = one.numbers(1), one.numbers(2)
        angle, slant, pen = math.radians(turn), math.radians(slant), replace(self.pen_of(one), dots=(), dashes=())
        font, said = one.name(3)[:-1], ""
        for before, letter in zip([None, *row], row, strict=False):
            if before:
                _, gap = self.apart(before, letter)
                said += " " * max(0, round((gap - GAP) / (SPACE + GAP)))
            said += _said(letter.name(3)[-1:])
        left, _ = self.ends_of(one)
        start = self.placed(self.at(one.numbers(0)), left, (across * self.size, up * self.size), angle, 0).origin[:2]
        last = row[-1]
        long = math.dist(one.numbers(0), last.numbers(0)) + (self.ends_of(last)[1] - left) * across
        item.shapes = [
            Text(
                start, said, _said(font), abs(up) * self.size, abs(across) * self.size * LETTER, angle, slant,
                mirrored=up < 0, pen=pen, length=abs(long) * self.size,
            )
        ]  # fmt: skip
        if all(letter.name(3) not in self.letters for letter in row):
            self.new.note("text-changed: The letters of a text aren't in the file, so they're not the right ones")
            return
        item.worked_out, item.drawn = True, []
        for letter in row:
            place = self.at(letter.numbers(0))
            place = self.placed(place, 0, (across * self.size, up * self.size), angle, slant)
            item.drawn += self.letter(font, letter.name(3)[-1], place, pen)
        item.drawn = _as_few(item.drawn)

    def ends_of(self, letter):
        name = letter.name(3)
        return self.ends(name) if name in self.letters else (0, LETTER)

    def follows(self, before, one):
        """Whether it's the next letter of the same text."""
        if before.kind != raw.PLACED_LETTER or one.kind != raw.PLACED_LETTER:
            return False
        if before.head != one.head or before.name(3)[:-1] != one.name(3)[:-1]:
            return False
        if [before.numbers(row) for row in (1, 2)] != [one.numbers(row) for row in (1, 2)]:
            return False
        off, gap = self.apart(before, one)
        return abs(off) < NEAR and -LETTER < gap < 3 * LETTER

    def apart(self, before, one):
        """How far a letter is off the line of the one before, and the gap between them, in sizes."""
        size, angle = before.numbers(1)[0] or 1, math.radians(before.numbers(2)[0])
        x, y = (b - a for a, b in zip(before.numbers(0), one.numbers(0), strict=True))
        along = (x * math.cos(angle) + y * math.sin(angle)) / size
        off = (y * math.cos(angle) - x * math.sin(angle)) / size
        return off, along + self.ends_of(one)[0] - self.ends_of(before)[1]

    # Dimensions.

    def dimension(self, one, item):
        style = figures.style_of(one, self.size)
        points = [self.at(point) for point in one.points(3)]
        pen = self.pen_of(one)
        text = style.words or ""
        found = points_and_roles(points, style)
        if found:
            kind, places, roles = found
            item.shapes = [Dimension(kind, named(roles, places), 0, text, pen, style)]
        item.drawn, item.worked_out = figures.picture(points, style, pen, 1 / tables.per_inch(self.unit)), True

    def leader(self, one, item):
        pointer, pen = figures.pointer_of(one, self.size), self.pen_of(one)
        item.drawn, item.worked_out = figures.note([self.at(point) for point in one.points(2)], pointer, pen), True
        line = item.drawn[0]
        texts = [shape for shape in item.drawn if isinstance(shape, Text)]
        item.shapes = [replace(line, ends=("arrow", ""), end_sizes=(pointer.arrow, 0)), *texts]

    def attribute(self, one, item):
        """Words about a component, with those that show."""
        name = one.name(4)
        labels = [words for kind, words in self.fields.get(name, ()) if kind in (0, 2)]
        values = [(kind, words) for kind, words in _pairs(one)]
        labels += [f"{_said(name)} {number}".encode() for number in range(len(labels) + 1, len(values) + 1)]
        item.name = _said(name)
        item.attributes = {
            _said(label): drawing.Attribute(_said(words)) for label, (_, words) in zip(labels, values, strict=False)
        }
        across, up = (value * self.size for value in one.numbers(1))
        x, y = self.at(one.numbers(0))
        gap, apart = one.numbers(3)
        pen = replace(self.pen_of(one), dots=(), dashes=())
        font = next((name[:-1] for name in self.letters if name.startswith(b"MAIN")), b"MAIN")
        item.drawn = []
        for number, (label, (kind, words)) in enumerate(zip(labels, values, strict=False)):
            if kind != ATTRIBUTE_SHOWS:
                continue
            said, low = label + b": " + words, y - number * apart * up
            item.shapes.append(
                Text((x, low), _said(said), _said(font), abs(up), abs(across) * LETTER, proportional=False, pen=pen)
            )
            for place, letter in enumerate(said):
                along = place * (1 + gap)
                item.drawn += self.letter(font, letter, self.placed((x, low), along, (across, up), 0, 0), pen)
        item.worked_out = True


ATTRIBUTE_SHOWS = 2


def points_and_roles(points, style):
    """A dimension's kind and points, in the way that says what each of them is. None if it doesn't measure anything."""
    if style.kind == raw.LINEAR:
        (a, b), _ = figures.line_of(points, style)
        if a == b:
            return None
        if style.direction == figures.TURNED:
            return "turned", [*points[:2], a, b], ("first", "second", "line", "line end")
        kind = {figures.LEVEL: "horizontal", figures.UPRIGHT: "vertical"}.get(style.direction, "aligned")
        return kind, [*points[:2], a], ("first", "second", "line")
    if style.kind == raw.ANGLE:
        first, second, corner = points
        start, end = figures.arc_of(points, style)
        if corner in (first, second) or not style.far:
            return None
        on = figures._at(corner, abs(style.far), (start + end) / 2)
        return "angle", [first, second, corner, on], ("first", "second", "corner", "line")
    radius = math.dist(*points[:2])
    if not radius:
        return None
    edge = figures._at(points[0], radius, style.angle)
    return "diameter" if style.kind == raw.DIAMETER else "radius", [points[0], edge], ("centre", "edge")


def _pairs(one):
    """The fields of an attribute: what sort each is, and its words."""
    found, place = [], 8
    while place < len(one.rows):
        kind, count, rows = one.rows[place][:3]
        found.append((kind, b"".join(one.rows[place + 1 : place + max(rows, 1)])[:count]))
        place += max(rows, 1)
    return found


def _said(data):
    return "".join(letter if letter.isprintable() else "\ufffd" for letter in data.decode("cp437"))


def _box(a, b):
    return min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])


def _arc(points, pen):
    """The part of a circle that goes through three points, or a line if they're all on one."""
    a, b, c = points[:3]
    bx, by, cx, cy = b[0] - a[0], b[1] - a[1], c[0] - a[0], c[1] - a[1]
    cross = 2 * (bx * cy - by * cx)
    if abs(cross) <= STRAIGHT * math.hypot(bx, by) * math.hypot(cx, cy):
        return Line([a, b, c], pen)
    near, far = bx * bx + by * by, cx * cx + cy * cy
    centre = a[0] + (cy * near - by * far) / cross, a[1] + (bx * far - cx * near) / cross
    first, middle, last = (math.atan2(y - centre[1], x - centre[0]) for x, y in (a, b, c))
    if (middle - first) % math.tau > (last - first) % math.tau:
        return Arc(centre, math.dist(centre, a), first, first - (first - last) % math.tau, pen)
    return Arc(centre, math.dist(centre, a), first, first + (last - first) % math.tau, pen)


def _reach(shape):
    """About how big something is."""
    if isinstance(shape, list):
        points = shape
    else:
        points = curves.flatten(shape, math.inf) if not hasattr(shape, "boundaries") and hasattr(shape, "pen") and not isinstance(shape, (Lines, Text, Dimension)) else []  # fmt: skip
        points = [point for line in shape.lines for point in line] if isinstance(shape, Lines) else points
    return max((abs(value) for point in points for value in point[:2]), default=getattr(shape, "height", 1))


def _edges(parts):
    """Lines and curves that follow each other, as the edges of an area."""
    found, edge, start, end = [], [], None, None

    def finish():
        if all(isinstance(part, Line) for part in edge):
            points = [edge[0].points[0], *(point for part in edge for point in part.points[1:])]
            points = points[:-1] if len(points) > 1 and _meet(points[0], points[-1]) else points
            if len(points) > 2:
                found.append(points)
        else:
            found.append(Outline(list(edge), closed=True))

    for part in parts:
        if isinstance(part, Ellipse) or isinstance(part, Arc) and abs(part.end - part.start) > math.tau - 1e-9:
            found.append(part)
            continue
        first, *_, last = curves.flatten(part, math.inf)
        if edge and not _meet(first, end):
            if len(edge) == 1 and (_meet(first, start) or _meet(last, start)) and not _meet(last, end):
                edge, start, end = [_backwards(edge[0])], end, start
            if _meet(first, end):
                pass
            elif _meet(last, end):
                part, last = _backwards(part), first
            else:
                finish()
                edge, start = [], None
        edge.append(part)
        start, end = start or first, last
        if len(edge) > 1 and _meet(start, end):
            finish()
            edge, start = [], None
    if edge:
        finish()
    return found


def _backwards(part):
    if isinstance(part, Arc):
        return replace(part, start=part.end, end=part.start)
    return replace(part, points=part.points[::-1])


def _meet(a, b):
    return math.dist(a, b) <= 1e-5 * max(map(abs, (*a, *b, 1e-9)))


def _moved_edge(edge, place, fine):
    return [place.point(point) for point in edge] if isinstance(edge, list) else curves.moved(edge, place, fine)


def _as_few(shapes):
    """The same lines, with ones that follow each other and have the same pen in one shape."""
    found = []
    for shape in shapes:
        if isinstance(shape, Line) and not shape.closed:
            shape = Lines([shape.places], shape.pen, layer=shape.layer)
        last = found[-1] if found else None
        if isinstance(shape, Lines) and isinstance(last, Lines) and (last.pen, last.layer) == (shape.pen, shape.layer):
            last.lines += shape.lines
        else:
            found.append(shape)
    return found


def _ruled(edges, drawn):
    """Plain lines that are all as far apart, as a hatch, or None if it's any other pattern."""
    if len(drawn) != 1 or not isinstance(drawn[0], Lines) or drawn[0].pen.dashes or len(drawn[0].lines) < 3:
        return None
    lines = drawn[0].lines
    longest = max(lines, key=lambda line: math.dist(line[0], line[-1]))
    (ax, ay), (bx, by) = longest[0], longest[-1]
    angle = math.remainder(math.atan2(by - ay, bx - ax), math.pi)
    cos, sin = math.cos(angle), math.sin(angle)
    heights = [[y * cos - x * sin for x, y in line] for line in lines]
    size = max(abs(high) for line in heights for high in line) or 1
    if any(max(line) - min(line) > 1e-4 * size for line in heights):
        return None
    places = sorted(line[0] for line in heights)
    steps = [b - a for a, b in itertools.pairwise(places) if b - a > 1e-4 * size]
    if not steps or max(steps) - min(steps) > 1e-3 * size:
        return None
    return ruling.hatched(edges, Rule(angle, sum(steps) / len(steps), drawn[0].pen))
