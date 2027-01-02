"""Turns a general drawing into a CadStd file.

The program has lines with corners, circles, arcs, texts, dimensions and arrows, and a colour for each layer. So things
go on the layer with their colour, and an area is filled with lines that are close together. How dimensions look is the
same for a whole drawing, and the program works out what they say.
"""

import colorsys
import itertools
import math
import re
import statistics
import struct
from collections import Counter
from dataclasses import dataclass, replace

from oldcad.errors import FormatError
from oldcad.formats.cadstd import document as raw
from oldcad.formats.cadstd import figures, letters, tables
from oldcad.formats.cadstd.convert import ANGLE, LENGTH, MOST_PLACES, PROGRAM, ROUND, TALL, WAYS, Setup, convert
from oldcad.formats.cadstd.document import Document, Item
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Arc, Area, BSpline, Dimension, Hatch, Line, Lines, Pen, Text
from oldcad.shared import curves, dimensions, geometry, lettering, parts
from oldcad.shared.extent import around
from oldcad.shared.simplify import DOT, Limits, at_real_size, nearest_style, simplify

VERSION = 5  # that both of the versions we know open. Newer files only have another number
ROUGH = 0.02  # millimetres on paper that short lines can be from a curve
SOLID = 0.3  # millimetres on paper between the lines that fill an area, and how wide they are
MOST_RULES = 400  # lines across one area, so they're further apart in a big one
NOWHERE = 0.5  # units, as anything shorter goes nowhere
MOST_LETTERS = 255
NEAR = 1.3  # how many times bigger or smaller a text can be than one of the five sizes
NEAR_MEASURED = 1.8  # the same for the number of a dimension
NEAR_HEAD = 1.6  # and for an arrow
A4, A3 = 6, 7
ROOM = 1.05  # how much bigger than the drawing a sheet has to be
STEPS = 1, 1.25, 1.5, 2, 2.5, 3, 4, 5, 6, 7.5, 8, 10  # for a scale, times any power of 10
MOST_SHEETS = 4  # times that a drawing can be bigger than A4, so that its texts have the right size
TINY = 0.02  # of the sheet, for a drawing that's made bigger
MOST_POINTS = 255  # in one line, as the program only draws so many
THIN = Pen(width=tables.width(tables.THIN), on_paper=True)
_STYLES = {}  # the numbers of the types of line with the same dashes
for _style in range(1, tables.OWN_WIDTH):
    _STYLES.setdefault(tables.dashes(_style), []).append(_style)
HEADS = {"open": tables.OPEN, "slash": tables.SLASHES, "dot": tables.FILLED, "circle": tables.CLOSED}
SIGNS = {"'": "ft", '"': "in"}
SIGNED = re.compile(r"(\d*[.,]\d+|\d+) ?(mm|cm|m|km|in|ft|[\"'°])?", re.IGNORECASE)
FEET = re.compile(r"(?:(\d+)')?(?:[- ]*(\d+)(?![/\d]))?(?:[- ]*(\d+)/(\d+))?(?:\"|(?<='))")
AWAY = 3  # heights of a letter that a number can be from where it was


def _keeps(shape):
    """Whether the program can have a dimension or a curve: an even one that starts and ends at its outer points."""
    if isinstance(shape, Dimension):
        return isinstance(shape.style, _Made)
    points = shape.points if isinstance(shape, BSpline) else []
    return (
        len(points) >= 6
        and shape.degree == 3
        and not shape.knots
        and not shape.weights
        and points[0] == points[1] == points[2]
        and points[-1] == points[-2] == points[-3]
    )


LIMITS = Limits(
    program=PROGRAM,
    unit="",
    shapes=(Line, Lines, Arc, Area, Hatch, Text),
    styles=None,
    dashes=1000,
    weights=tuple(range(1, 100)),
    paper=tables.BLACK,
    layers=raw.LAYERS,
    first_layer=0,
    layer_name=0,
    hides_layers=False,
    text=MOST_LETTERS,
    letters="utf-8",
    length_of=lambda text: letters.length(text) * letters.CAPITAL / letters.WIDE,
    slants=True,
    wide_pens=True,
    wide_lines=True,
    spacing=True,
    holes=True,
    ends=True,
    several=True,
    keeps=_keeps,
    keeps_fill=lambda fill: True,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was.
    """
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    if before and before == replace(original, format=before.format):
        return source.to_bytes(), []
    return _Writer(original, source, before).run()


@dataclass(frozen=True)
class _Made:
    """Which of the program's dimensions something is."""

    kind: int
    way: int = 0


@dataclass
class Sheet:
    kind: int
    upright: bool
    size: tuple  # in millimetres
    scale: float  # how many times smaller things are on it
    corner: tuple  # where its bottom left corner is in the drawing


class _Writer:
    def __init__(self, original, source, before):
        self.source, self.same, self.notes = source, {}, []
        self.moved = 0, 0  # in units of the file
        flat = at_real_size(original) is not original
        self.whole_sheet = bool(original.front and original.views) and not flat  # so what's in it has its size on paper
        unit = original.front.unit if self.whole_sheet else original.unit
        self.unit = unit if unit in tables.NUMBERS else "mm"
        self.size = tables.per(self.unit)  # units of the file in one of the drawing's
        alike = before and (before.unit, before.sheets, before.views) == (
            original.unit,
            original.sheets,
            original.views,
        )
        if alike:
            were = {item.id: item for item in before.objects}
            self.same = {item.id: item.source for item in original.objects if item.source and were.get(item.id) == item}
            self.head = bytearray(source.head)
            self.scale = 1 / Setup(source).scale
        else:
            self.head = bytearray(raw.HEAD)
            self.start(original)
        self.original, self.own = original, original.program == PROGRAM
        self.items, self.inks = [], {}  # the layer for each red, green and blue

    def run(self):
        """Make the file."""
        plain = self.with_dimensions(self.original)
        limits = replace(LIMITS, unit=self.unit, hides_layers=self.own, turned_text=True)
        self.new = simplify(at_real_size(plain), limits, ROUGH * self.scale / UNITS[self.unit], same=self.same)
        for note in self.notes:
            self.new.note(note)
        self.show_layers()
        self.slant()
        for item in self.new.objects:
            if item.id in self.same:
                self.items.append(self.same[item.id])
                continue
            for shape in item.shapes:
                self.shape(shape, item.layer if shape.layer is None else shape.layer)
        return Document(bytes(self.head), self.items).to_bytes(), self.new.notes

    # The head.

    def start(self, original):
        """The settings of a new drawing."""
        head, number = self.put, tables.NUMBERS[self.unit]
        for place, form, value in tables.NEW:
            head(place, form, *(value if isinstance(value, tuple) else (value,)))
        sheet = self.sheet(original)
        head(raw.UNIT, "B", number)
        head(raw.SCALE, "d", 1 / sheet.scale)
        head(raw.KIND, "B", sheet.kind)
        head(raw.UPRIGHT, "B", tables.UPRIGHT if sheet.upright else 0)
        corner = [round(value * self.size) for value in sheet.corner]
        size = [round(value / tables.UNIT * sheet.scale) for value in sheet.size]
        size = [min(long, raw.FURTHEST) for long in size]
        far = [start + long for start, long in zip(corner, size, strict=True)]
        if max(map(abs, (*corner, *far))) > raw.FURTHEST:
            self.notes.append("place-changed: It was moved, as it was too far away for CadStd")
            self.moved = tuple(long // 2 - end for long, end in zip(size, far, strict=True))
            corner, far = ([a + b for a, b in zip(ends, self.moved, strict=True)] for ends in (corner, far))
        head(raw.CORNER_AT, "2i", *corner)
        head(raw.EDGES, "4i", *corner, *far)
        head(raw.SIDES, "2i", *(size[::-1] if size[0] > size[1] or sheet.upright else size))
        head(raw.RATIO, "2i", *_ratio(sheet.scale))
        self.scale = sheet.scale
        head(raw.SIZES, "5i", *map(self.on_sheet, tables.sizes(sheet.kind, number)))
        for place, (long, wide, dashes) in enumerate(tables.STYLES):
            places = [self.on_sheet(value) for value in dashes]
            values = self.on_sheet(long), self.on_sheet(wide), len(places), *places
            head(raw.STYLES + place * raw.STYLE, f"2ih{len(places)}i", *values)
        wide = max(size[0], size[1] / TALL) * tables.AROUND_SHEET
        for place in range(raw.VIEWS):
            middle = ((start + end) // 2 for start, end in zip(corner, far, strict=True))
            head(
                raw.WINDOWS + 16 * place,
                "d2i",
                wide,
                *(value * way for value, way in zip(middle, (1, -1), strict=True)),
            )

    def put(self, place, form, *values):
        struct.pack_into("<" + form, self.head, place, *values)

    def on_sheet(self, value):
        """How many units something is in the drawing, that has so many on paper."""
        return min(round(value * self.scale), raw.FURTHEST)

    def sheet(self, original):
        """The drawing's own sheet, or one with room for it, where its texts have about the size that the program's do."""
        real = UNITS.get(original.unit, 1)
        if original.front:
            scale, corner = 1, (0, 0)
            if at_real_size(original) is not original:
                ((_, view),) = original.views.items()
                scale, inch = view.scale, UNITS.get(original.front.unit, 1)
                places = zip(view.origin, view.corner, strict=True)
                corner = [-(start * real + place * inch * scale) / UNITS[self.unit] for start, place in places]
            size = original.millimetres
            kind, upright = _kind(size)
            return Sheet(kind, upright, size, scale, corner)
        edges = around(original)  # in millimetres
        left, bottom, right, top = edges if all(map(math.isfinite, edges)) else (0, 0, 0, 0)
        wide, high = (right - left) * ROOM, (top - bottom) * ROOM
        scale, kinds = self.find_scale(original, wide, high, real), []
        for kind in (A4, A3, *range(A3 + 1, tables.OWN_SHEET)):
            size = [round(length * tables.UNIT, 2) for length in tables.SHEETS[kind]]
            kinds.append((kind, size[::-1] if high > wide else size))
        fits = [(kind, size) for kind, size in kinds if size[0] * scale >= wide and size[1] * scale >= high]
        kind, size = (
            fits[0] if fits else (tables.OWN_SHEET, [max(10, math.ceil(side / scale)) for side in (wide, high)])
        )
        here, corner = [length * scale for length in size], (0, 0)
        if left < 0 or bottom < 0 or right > here[0] or top > here[1]:
            # Everything stays where it is, and the sheet goes round it.
            corner = [(left + right - here[0]) / 2, (bottom + top - here[1]) / 2]
        if scale != 1:
            self.notes.append(f"scale-changed: It's at 1:{scale:g} on the sheet")
        corner = [value / UNITS[self.unit] for value in corner]
        return Sheet(kind, high > wide and kind != tables.OWN_SHEET, size, scale, corner)

    def find_scale(self, original, wide, high, real):
        """How many times smaller a drawing without a sheet has to be, going by its texts and its size."""
        known = {layer.scale for layer in original.layers.values() if layer.scale}
        known |= {item.scale for item in original.everything() if item.scale}
        if len(known) == 1:
            return known.pop()
        long, short = (length * tables.UNIT for length in tables.SHEETS[A4])
        fits = max(max(wide, high) / long, min(wide, high) / short)
        tall = [
            shape.height * real
            for item in original.everything()
            for shape in item.picture
            if isinstance(shape, Text) and shape.height and shape.height > 0 and not shape.on_paper
        ]
        if tall:
            usual = tables.sizes(A4, tables.NUMBERS[self.unit])[tables.MEASURED] * tables.UNIT
            scale = min(_scales(), key=lambda step: abs(math.log(step * usual / statistics.median(tall))))
            if fits / MOST_SHEETS <= scale <= fits * MOST_SHEETS * 4:
                return scale
        if TINY < fits <= 1 or not fits:
            return 1
        return next(step for step in _scales() if step >= fits)

    def show_layers(self):
        """Which layers show, for a drawing that's from the program."""
        shown = sum(
            1 << number
            for number in range(raw.LAYERS)
            if not self.own or number not in self.original.layers or self.original.layers[number].visible
        )
        self.put(raw.SHOWN, "H", shown)

    def slant(self):
        """All the texts of a drawing are slanted or none are."""
        texts = [shape for item in self.new.objects for shape in item.shapes if isinstance(shape, Text)]
        if self.same or not texts:
            return
        leans = [shape.slant > math.atan(letters.LEAN) / 2 for shape in texts]
        self.put(raw.SLANTED, "B", most := sum(leans) * 2 > len(leans))
        if leans.count(not most):
            self.new.note("text-changed: All the texts are slanted or none of them are", count=leans.count(not most))

    # Dimensions.

    def with_dimensions(self, original):
        """A drawing with the program's own dimensions, for all those that it can have."""
        self.real = UNITS.get(original.unit, 1) / tables.UNIT  # units of the file in one of the drawing's
        self.usual = self.sizes[tables.MEASURED] / self.real
        kept = any(item.kind in (raw.DIMENSION, raw.ROUND, raw.CORNER) for item in self.same.values())
        if not self.own and not kept:
            found = []
            dimensions.remade(original, self.same, lambda item: found.append(self.asked(item)), placed=False)
            self.settle([asked for asked in found if asked])
        look = Setup(Document(bytes(self.head))).look
        self.look = replace(look, size=self.scale, height=self.sizes[tables.MEASURED], slant=0)
        return dimensions.remade(original, self.same, self.own_dimension if self.own else self.made, placed=False)

    def asked(self, item):
        """How a dimension looks in the drawing, if it's one that the program could have."""
        if self.whole_sheet and dimensions.has_another_size(self.original, item):
            return None
        look = dimensions.look_of(item, self.usual)
        if not look or look.measure.type == dimensions.ORDINATE or "\n" in look.text:
            return None
        size = look.height / self.usual
        return look if 1 / NEAR_MEASURED < size < NEAR_MEASURED else None

    def settle(self, looks):
        """Choose how the dimensions are drawn, so that most of them look like they did."""
        if not looks:
            return
        numbers = [tables.NUMBERS[self.unit]]
        numbers += sorted(
            range(len(tables.UNITS)), key=lambda number: (number in tables.IMPERIAL) != (self.unit in ("in", "ft"))
        )
        lengths = [look for look in looks if not _is_angle(look)]
        number = max(numbers, key=lambda number: sum(self.says(look, number) for look in lengths))
        self.put(raw.UNIT, "B", number)
        angles = [look for look in looks if _is_angle(look)]
        groups = (
            (raw.PLACES, [look for look in lengths if look.straight]),
            (raw.ROUND_PLACES, [look for look in lengths if not look.straight]),
            (raw.ANGLE_PLACES, angles),
        )
        for place, group in groups:
            if said := [found for look in group if (found := _number_of(look.text)) and self.says(look, number)]:
                most = 2 if place == raw.ANGLE_PLACES else tables.FINE[tables.UNITS[number]]
                self.put(place, "B", min(most, _decimals([digits for digits, _ in said])))
        if angles:
            self.put(raw.DECIMAL, "B", 2 * sum("'" in look.text for look in angles) < len(angles))
        straight = [look for look in lengths if look.straight]
        if straight:
            self.put(raw.WORDS, "B", Counter(map(_words, straight)).most_common(1)[0][0])
        heads = Counter(HEADS.get(kind, tables.CLOSED) for look in looks for kind, size in look.heads if kind)
        if heads:
            self.put(raw.HEADS, "B", heads.most_common(1)[0][0])

    def says(self, look, number):
        """Whether the program would say the same in a unit, or the same to more or fewer decimals."""
        said, value = look.text.strip(), look.measure.value
        if _is_angle(look):
            if "'" in said:
                return _plain(said) == _plain(figures.degrees(value, replace(figures.Look(1, 1), decimal=False)))
            value = math.degrees(value)
        else:
            value *= self.real * tables.UNIT / UNITS[tables.UNITS[number]]
        if look.measure.type == dimensions.RADIUS:
            said = said.removeprefix("R").removesuffix("R").strip()
        elif look.measure.type == dimensions.DIAMETER:
            said = said.lstrip("Ø⌀ø").strip()
        if number in (tables.FEET_AND_INCHES, tables.FRACTIONS) and not _is_angle(look):
            inches = _inches(said)
            same = value < 12 or ("'" in said) == (number == tables.FEET_AND_INCHES)
            return inches is not None and same and abs(inches - value) < 1 / 50
        found = _number_of(said)
        if not found:
            return False
        digits, sign = found
        if sign and sign != "°" and SIGNS.get(sign.lower(), sign.lower()) != tables.UNITS[number]:
            return False
        return abs(float(digits) - value) <= 0.51 * 10 ** -dimensions.places_of(digits) and (float(digits) or not value)

    def own_dimension(self, item):
        """A dimension in a drawing from the program, which already has the right points."""
        shape = item.shapes[0]
        kinds = {kind: _Made(raw.DIMENSION, way) for way, kind in WAYS.items()}
        kinds |= {"radius": _Made(raw.ROUND, 0), "diameter": _Made(raw.ROUND, 1), "angle": _Made(raw.CORNER)}
        made, points = kinds.get(shape.kind), shape.points
        if made and made.kind == raw.ROUND and shape.roles == ROUND and len(points) == 3:
            # The point on the circle only says how big that is.
            points = [points[0], (points[0][0] + shape.radius, points[0][1]), points[2]]
        elif not made or shape.roles not in (LENGTH, ANGLE):
            return self.made(item)
        return None if shape.text else replace(item, shapes=[replace(shape, points=points, style=made)], drawn=None)

    def made(self, item):
        """One of the program's dimensions for another, or None if it has to be lines."""
        look = self.asked(item)
        if not look or not self.says(look, self.look.unit):
            return None
        left, kind = [], look.measure.type
        if look.straight:
            found = self.straight(item, look)
            if found and found[1] is not item:
                left = found[1]
        elif kind in (dimensions.RADIUS, dimensions.DIAMETER):
            found = self.round(look)
        else:
            found = self.angle(item, look)
        if not found:
            return None
        made, points = found[0], found[2]
        drawn = self.drawn(made, points)
        text = next(part for part in drawn if isinstance(part, Text))
        if math.dist(dimensions.middle_of(text), self.raw(look.middle)) > AWAY * self.look.height:
            return None
        if _plain(text.text) != _plain(look.text):
            self.notes.append("dimension-changed: The program writes the numbers of dimensions in its own way")
        points = [tuple(value / self.real for value in point) for point in points]
        shape = Dimension(
            "", points, pen=Pen(colour=self.line_colour(item, look)), style=made, roles=("",) * len(points)
        )
        return replace(item, shapes=[shape, *left], drawn=None)

    def line_colour(self, item, look):
        """The colour of most of a dimension."""
        return next((part.pen.colour for part in item.drawn or () if isinstance(part, (Line, Lines))), look.colour)

    def raw(self, point):
        return tuple(value * self.real for value in point[:2])

    def drawn(self, made, points):
        """What the program draws for some points, in the units of the file."""
        per = tables.UNIT / UNITS[tables.UNITS[self.look.unit]]
        if made.kind == raw.ROUND:
            return figures.round_dimension(points, made.way, math.dist(*points[:2]) * per, self.look)
        if made.kind == raw.CORNER:
            return figures.angle_dimension(points, figures.corner(points)[1], self.look)
        return figures.dimension(points, made.way, figures.length(points, made.way) * per, self.look)

    def straight(self, item, look):
        """A dimension of a length, what's left of the other one, and its points."""
        measure, left, way = look.measure, [], 0
        if measure.type == dimensions.ROTATED:
            turn = measure.angle % math.pi
            if min(turn, math.pi - turn) < dimensions.STRAIGHTEST:
                way = 1
            elif abs(turn - math.pi / 2) < dimensions.STRAIGHTEST:
                way = 2
            else:
                item, left = dimensions.along_itself(item)
                measure = dimensions.measure_of(item.shapes[0])
        points = [self.raw(measure.points[code]) for code in (13, 14)]
        start, end = map(self.raw, measure.tips)
        long = math.dist(start, end)
        if not long:
            return None
        along = dimensions.beside(self.raw(look.middle), start, end)[0] / long
        points.append(tuple(a + (b - a) * along for a, b in zip(start, end, strict=True)))
        return _Made(raw.DIMENSION, way), left, points

    def round(self, look):
        """A radius or a diameter, whose line ends where its number is the nearest to where it was."""
        measure, middle = look.measure, self.raw(look.middle)
        centre, edge = (self.raw(measure.points[code]) for code in (10, 15))
        if measure.type == dimensions.DIAMETER:
            centre = tuple((a + b) / 2 for a, b in zip(centre, edge, strict=True))
        radius, diameter = math.dist(centre, edge), measure.type == dimensions.DIAMETER
        made, found = _Made(raw.ROUND, int(diameter)), []
        places = [] if diameter else [middle]
        for side in (-1, 1):
            text = self.text_in(made, [centre, edge, (centre[0] + side * 2 * radius, centre[1])])
            away = dimensions.middle_of(text)[0] - centre[0] - side * 2 * radius
            places.append((middle[0] - away, middle[1]))
        for place in places:
            if math.dist(place, centre) < radius and (diameter or place is not middle):
                continue
            text = self.text_in(made, [centre, edge, place])
            found.append((math.dist(dimensions.middle_of(text), middle), [centre, edge, place]))
        return (made, [], min(found)[1]) if found else None

    def text_in(self, made, points):
        return next(part for part in self.drawn(made, points) if isinstance(part, Text))

    def angle(self, item, look):
        """An angle, whose arc goes where it was."""
        measure = look.measure
        centre, *ways = measure.arc
        radius = math.dist(centre, measure.on)
        arms = dimensions.arms(item.drawn or [], measure, look.height / 5)
        reach = [arm[0] if arm and 0 < arm[0] < radius else radius for arm in arms]
        points = [centre, *(dimensions.towards(centre, way, long) for way, long in zip(ways, reach, strict=True))]
        aside = math.atan2(look.middle[1] - centre[1], look.middle[0] - centre[0])
        points = [self.raw(point) for point in (*points, dimensions.towards(centre, aside, radius))]
        if abs(figures.corner(points)[1] - measure.value) > 1e-6:
            return None
        return _Made(raw.CORNER), [], points

    # Shapes.

    def at(self, point):
        """A place in the units of the file."""
        found = [round(value * self.size) + move for value, move in zip(point[:2], self.moved, strict=True)]
        if max(map(abs, found)) > raw.FURTHEST:
            raise FormatError("The drawing is too big for CadStd")
        return tuple(found)

    def add(self, kind, style, layer, points=(), angles=(), radii=(), said=b"", width=0, sort=0):
        """One thing, as its records."""
        data = b"".join(_record(raw.POINT, struct.pack("<2i", *point)) for point in points)
        data += b"".join(_record(raw.ANGLE, struct.pack("<d", angle)) for angle in angles)
        data += b"".join(_record(raw.RADIUS, struct.pack("<d", radius)) for radius in radii)
        for place in range(0, len(said), 8):
            part = said[place : place + 8]
            data += _record(raw.LETTERS, part.ljust(8, b"\0"), len(part))
        self.items.append(
            Item(data + struct.pack("<11B", 0, kind, 0, 0, style, layer, sort, 0, 0, *width.to_bytes(2, "little")))
        )

    def ink(self, colour, layer):
        """The layer for a colour, or None for the paper's."""
        rgb = self.new.rgb(colour, layer) or tables.COLOURS[0]
        if rgb == tables.BLACK:
            return None
        if rgb not in self.inks:
            self.inks[rgb] = min(range(raw.LAYERS), key=lambda number: _apart(tables.COLOURS[number], rgb))
        if tables.COLOURS[self.inks[rgb]] != rgb:
            self.new.note("colour-changed: A colour became the nearest one there is")
        return self.inks[rgb]

    def shape(self, shape, layer):
        if isinstance(shape, Area):
            self.area(shape, layer)
            return
        ink = self.ink(shape.pen.colour, layer)
        if ink is None:
            self.new.note("colour-lost: Something black was left out, as the paper is black")
        elif isinstance(shape, Hatch):
            self.rule(shape.boundaries, shape.spacing, shape.angle, shape.pen, ink)
        elif isinstance(shape, Text):
            self.text(shape, ink)
        elif isinstance(shape, Dimension):
            self.dimension(shape, ink)
        elif isinstance(shape, Arc):
            self.ends(shape, layer)
            self.arc(shape, ink)
        elif isinstance(shape, BSpline):
            style, width = self.style(shape.pen)
            self.add(raw.SPLINE, style, ink, [self.at(point) for point in shape.points[2:-2]], width=width)
        elif isinstance(shape, Lines):
            for points in shape.lines:
                self.line(points, shape.pen, ink)
        else:
            self.with_ends(shape, layer, ink)

    def style(self, pen):
        """The type of line for a pen, and the width if it's one of its own."""
        dashes = pen.dashes or tuple(DOT * dots for dots in pen.dots)
        real = UNITS[self.unit] / self.scale  # millimetres on paper for one in the drawing
        if pen.dashes and not pen.on_paper:
            dashes = tuple(length * real for length in dashes)
        wide = pen.width * (1 if pen.on_paper else real) or max(0, pen.weight - 1) * DOT
        if any(dashes):
            near = nearest_style(dashes, list(_STYLES), sized=True)
            if len(near) != len(dashes) or any(abs(a - b) > 0.1 * b + 0.01 for a, b in zip(near, dashes, strict=True)):
                self.new.note("dash-changed: A line has the nearest style that the program has")
            styles = _STYLES[near]
            style = min(styles, key=lambda style: abs(tables.width(style) - wide))
            if wide > tables.width(style) * 1.3:
                self.new.note("width-changed: A line with dashes isn't as wide")
            return style, 0
        for style in (tables.THIN, tables.THICK):
            if (
                abs(tables.width(style) - wide) < 0.01
                and (pen.on_paper or not pen.width)
                or style == tables.THIN
                and (wide < tables.width(style))
            ):
                return style, 0
        units = round(wide / real * self.size)
        if units > tables.WIDEST:
            self.new.note("width-changed: A line isn't as wide, as there's no room for its width")
        return tables.OWN_WIDTH, max(1, min(units, tables.WIDEST))

    def with_ends(self, shape, layer, ink):
        """A line, which can have an arrow at its start."""
        points = [point[:2] for point in shape.points]
        if shape.closed and len(points) > 2:
            points.append(points[0])
        if any(shape.ends):
            real = self.scale / UNITS[self.unit]
            head = tables.HEAD * tables.UNIT * real
            sizes = [size or head for name, size in zip(shape.ends, shape.end_sizes, strict=True) if name == "arrow"]
            if sorted(shape.ends) == ["", "arrow"] and 1 / NEAR_HEAD < sizes[0] / head < NEAR_HEAD and not shape.closed:
                points = points[::-1] if shape.ends[1] else points
                places = [a for a, b in itertools.pairwise([*map(self.at, points), None]) if a != b]
                if len(places) > 1:
                    style, width = self.style(shape.pen)
                    self.add(raw.ARROW, style, ink, places, width=width)
                    return
            self.ends(shape, layer)
        self.line(points, shape.pen, ink)

    def ends(self, shape, layer):
        """Arrows that aren't like the program's, as what they're made of."""
        for part in parts.line_ends(shape, self.scale / UNITS[self.unit]):
            self.shape(part, layer)

    def line(self, points, pen, ink):
        places = [self.at(point) for point in points]
        places = [a for a, b in itertools.pairwise([*places, None]) if a != b]
        if len(places) == 1:
            # The program doesn't draw what goes nowhere.
            dot = max(1, round(tables.NOWHERE * self.scale))
            places = [places[0], (places[0][0] + dot, places[0][1])]
        style, width = self.style(pen)
        for start in range(0, len(places) - 1, MOST_POINTS - 1):
            self.add(raw.LINE, style, ink, places[start : start + MOST_POINTS], width=width)

    def arc(self, shape, ink):
        start, end = sorted((shape.start, shape.end))
        centre, radius = self.at(shape.centre), shape.radius * self.size
        if not radius or start == end:
            return
        style, width = self.style(shape.pen)
        if end - start >= math.tau * (1 - 1e-9):
            self.add(raw.CIRCLE, style, ink, [centre], radii=[radius], width=width)
            return
        angles = [tables.figures(math.degrees(angle)) % 360 for angle in (start, end)]
        self.add(raw.ARC, style, ink, [centre], angles, [radius], width=width)

    def text(self, shape, ink):
        """A text in one of the five sizes, or its lines if none of those is near."""
        if not shape.text.strip() or not shape.height or shape.height <= 0:
            return
        height = shape.height * self.size
        size = min(range(5), key=lambda number: abs(math.log(self.sizes[number] / height)))
        near = self.sizes[size] / height
        if not 1 / NEAR < near < NEAR:
            found = lettering.drawn(shape, letters.FONT, self.new.note)
            for points in found.lines if found else ():
                self.line(points, found.pen, ink)
            return
        if abs(near - 1) > 0.02:
            self.new.note("text-changed: A text has the nearest of the five sizes that the program has")
        place, angle = shape.position[:2], shape.angle
        long = letters.length(shape.text) * self.sizes[size] / self.size
        back = {"left": 0, "centre": long / 2, "right": long}[shape.align]
        place = place[0] - back * math.cos(angle), place[1] - back * math.sin(angle)
        number = next(number for number, place in tables.PLACES.items() if place == size)
        said = letters.packed(shape.text)
        if letters.said(said) != letters.plain(shape.text):
            self.new.note("text-lost: CadStd doesn't have some of the letters")
        self.add(raw.TEXT, number, ink, [self.at(place)], [tables.figures(math.degrees(angle)) % 360], said=said)

    @property
    def sizes(self):
        """How tall the five sizes of text are in the file, as the program works that out."""
        return [size * self.scale for size in tables.sizes(self.head[raw.KIND], self.head[raw.UNIT])]

    def dimension(self, shape, ink):
        points = [self.at(point) for point in shape.points]
        kind, way = shape.style.kind, shape.style.way
        self.add(kind, way if kind == raw.DIMENSION else 0, ink, points, sort=way if kind == raw.ROUND else 0)

    # Areas.

    def area(self, shape, layer):
        """An area, as the lines that fill it and the ones round it."""
        fill, ink = shape.fill, self.ink(shape.fill.colour, layer)
        solid = not fill.lines and not fill.marks
        if ink is None:
            self.new.note("fill-info: Black areas don't hide what's behind them")
        else:
            self.fill(shape, fill, ink)
        pen = shape.pen or (Pen(colour=fill.colour) if solid else None)
        edge = self.ink(pen.colour, layer) if pen else None
        if edge is None:
            return
        for boundary in shape.boundaries:
            if isinstance(boundary, Arc):
                self.arc(replace(boundary, pen=pen), edge)
                continue
            points = curves.flatten(boundary, ROUGH * self.scale / UNITS[self.unit])
            points = [point[:2] for point in points]
            self.line(points if shape.open else [*points, points[0]], pen, edge)

    def fill(self, shape, fill, ink):
        real = self.scale / UNITS[self.unit]
        if fill.marks and not fill.lines:
            self.new.note("fill-changed: A pattern became lines")
            edges = [[point[:2] for point in edge] for edge in curves.boundaries(shape, ROUGH * real)]
            for points in geometry.repeated_marks(edges, fill.marks, real, geometry.MOST_CORNERS):
                self.line(points, THIN, ink)
            return
        if fill.lines:
            for angle, spacing in fill.lines:
                self.rule(shape.boundaries, spacing * real, angle, THIN, ink)
            return
        self.new.note("fill-changed: A filled area has lines that are close together")
        points = [point for edge in curves.boundaries(shape, ROUGH * real) for point in edge]
        across, up = (max(values) - min(values) for values in zip(*(point[:2] for point in points), strict=True))
        wide = max(SOLID * real, min(across, up) / MOST_RULES)
        cover = max(0.05, fill.cover * (0.5 if fill.shade else 1))
        self.rule(shape.boundaries, wide / cover, 0 if across >= up else math.pi / 2, Pen(width=wide, round=True), ink)

    def rule(self, boundaries, spacing, angle, pen, ink):
        """Lines all over an area."""
        rough = ROUGH * self.scale / UNITS[self.unit]
        edges = [[point[:2] for point in edge] for edge in curves.boundaries(Area(boundaries, None), rough)]
        edges = [edge for edge in edges if len(edge) > 2]
        if edges:
            for points in geometry.hatch_lines(edges, spacing, angle, geometry.MOST_CORNERS):
                self.line(points, pen, ink)


def _record(kind, data, count=0):
    return bytes((0, kind, count)) + data


def _kind(size):
    """Which of the program's sheets has a size in millimetres, and whether it's upright."""
    for kind, sides in tables.SHEETS.items():
        for upright in (False, True):
            wanted = [side * tables.UNIT for side in (sides[::-1] if upright else sides)]
            if all(abs(a - b) < 0.1 for a, b in zip(wanted, size, strict=True)):
                return kind, upright
    return tables.OWN_SHEET, False


def _ratio(scale):
    """A scale as two whole numbers."""
    many = 10000 if max(scale, 1 / scale) < 2e5 else 1
    limit = raw.FURTHEST
    return (many, min(round(many * scale), limit)) if scale >= 1 else (min(round(many / scale), limit), many)


def _scales():
    """The scales that a drawing can have if it doesn't say."""
    return (step * 10.0**power for power in range(-9, 13) for step in STEPS)


def _is_angle(look):
    return look.measure.type in (dimensions.ANGULAR, dimensions.THREE_POINT)


def _number_of(said):
    """The number in what a dimension says, and its unit, if there isn't anything else."""
    found = SIGNED.fullmatch(said.strip().lstrip("RØ⌀ø").removesuffix("R").strip())
    return (found[1].replace(",", "."), found[2] or "") if found else None


def _inches(said):
    """How many inches there are in feet, inches and parts of one, such as 5'-6 1/2", or None if it's anything else."""
    found = FEET.fullmatch(said.strip()) if said.strip() else None
    if not found:
        return None
    feet, inches, above, below = (int(part or 0) for part in found.groups())
    return feet * 12 + inches + above / (below or 1)


def _apart(one, other):
    """How different two colours look. The hue matters most, if they have one."""
    (a, b, c), (d, e, f) = (colorsys.rgb_to_hsv(*(part / 255 for part in rgb)) for rgb in (one, other))
    turn = abs(a - d)
    return 4 * min(turn, 1 - turn) * min(b, e) + abs(b - e) / 2 + abs(c - f) / 2


def _decimals(numbers):
    """How many decimals the numbers of a drawing should have. None of them loses any that matter."""
    usual = Counter(map(dimensions.places_of, numbers)).most_common(1)[0][0]
    needed = max(dimensions.places_of(number.rstrip("0")) if "." in number else 0 for number in numbers)
    return min(max(usual, needed), MOST_PLACES)


def _plain(said):
    """What a dimension says, without what makes no difference."""
    said = re.sub(r"(?<!\d)0+(?=[.,]\d)", "", said.replace(" ", "").replace("⌀", "Ø").replace(",", "."))
    return said.replace("ø", "Ø")


def _words(look):
    """Whether the number of a dimension is across its line, along it or above it."""
    start, end = look.measure.tips
    way = math.atan2(end[1] - start[1], end[0] - start[0])
    if abs(dimensions.beside(look.middle, start, end)[1]) > look.height * 0.6:
        return tables.ABOVE
    level = abs(math.sin(way)) < 1e-3
    return tables.ACROSS if level or abs(math.sin(look.angle)) < 1e-3 else tables.ALONG
