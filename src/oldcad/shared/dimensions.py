"""What a dimension measures, in the way that DXF files say it, and a picture for one that has none."""

import itertools
import math
import re
from dataclasses import dataclass, replace

from oldcad.model.drawing import UNITS, Object, Place
from oldcad.model.shapes import Arc, Area, Dimension, DimensionStyle, Fill, Line, Lines, Pen, Reference, Text, named
from oldcad.shared import curves, facing, parts

ROTATED, ALIGNED, ANGULAR, DIAMETER, RADIUS, THREE_POINT, ORDINATE = range(7)
KINDS = ("linear", "aligned", "angle between lines", "diameter", "radius", "angle", "ordinate")
ANGLES = {"horizontal": 0, "vertical": math.pi / 2}
STRAIGHT = ("linear", "aligned", "along", "level")
STRAIGHTEST = 1e-6  # how much a line can lean and still count as level, or as along another
SIDES = {13: "first", 10: "second end", 15: "second", 14: "first end", 16: "line"}
# How far it is from the start of a letter to the start of the next, in heights of a capital,
# for the font that a program without the right one is likely to use.
NARROW, WIDE = "il!|.:;,'`ijI", "mwMW@%"
LETTER = 0.8  # how wide a letter is, in heights
# A length in feet, or feet and inches. VersaCAD has a dot before a fraction, as in 1'-6.5/16".
FEET = re.compile(r"(\d+)\s*'[\s-]*(\d+(?:\.\d+)?)?(?:[\s.-]*(\d+)/(\d+))?\s*\"?")
FINEST = 64  # parts of an inch that anybody writes
ENDINGS = {"mm": ("mm",), "cm": ("cm",), "m": ("m",), "in": ('"', "in"), "ft": ("'", "ft")}  # of a length
NUMBER = re.compile(r"\d+[ .]\d+/\d+|\d+/\d+|\d*[.,]\d+|\d+")


def length_of(text):
    """How long a text is, in heights of its capitals."""
    return sum(0.5 if letter in NARROW else 1.2 if letter in WIDE else 1 for letter in text)


@dataclass
class Measure:
    """The kind of a dimension, and its points by the codes that they have in a file."""

    type: int
    points: dict
    angle: float = 0
    across: bool = False  # it measures along x and not y, if it's an ordinate

    @property
    def value(self):
        points = self.points
        if self.type == ROTATED:
            (ax, ay), (bx, by) = points[13][:2], points[14][:2]
            return abs((bx - ax) * math.cos(self.angle) + (by - ay) * math.sin(self.angle))
        if self.type == ALIGNED:
            return math.dist(points[13][:2], points[14][:2])
        if self.type in (DIAMETER, RADIUS):
            return math.dist(points[10][:2], points[15][:2])
        if self.type == ORDINATE:
            return abs(points[13][0 if self.across else 1] - points[10][0 if self.across else 1])
        _, start, end = self.arc
        return end - start

    @property
    def arc(self):
        """The middle, start and end of an angle, which goes past the point on its arc."""
        points = {code: point[:2] for code, point in self.points.items()}
        if self.type == THREE_POINT:
            middle, ways = points[15], [way_to(points[15], points[code]) for code in (13, 14)]
            on = points[10]
        else:
            middle = _meet(points[13], points[14], points[15], points[10])
            on = points.get(16, points[14])
            ways = [way_to(middle, max(points[a], points[b], key=lambda point: math.dist(middle, point)))
                    for a, b in ((13, 14), (15, 10))]  # fmt: skip
        at = way_to(middle, on)
        found = [ways, ways[::-1]]
        if self.type == ANGULAR:
            # The arc is in any of the four parts that two lines make, and never goes round more than half a turn.
            (a, b), half = ways, math.pi
            found += [(b, a + half), (a + half, b), (a, b + half), (b + half, a), (a + half, b + half)]
            found += [(b + half, a + half)]
            found = [(start, end) for start, end in found if (end - start) % math.tau <= half + 1e-9]
        for start, end in found:
            if (at - start) % math.tau <= (end - start) % math.tau:
                return middle, start, start + (end - start) % math.tau
        return middle, ways[0], ways[0] + (ways[1] - ways[0]) % math.tau

    @property
    def on(self):
        """A point on the arc of an angle."""
        return (self.points[10] if self.type == THREE_POINT else self.points.get(16, self.points[14]))[:2]

    @property
    def tips(self):
        """Where its two arrowheads point to. A radius only has one, and the first is its middle."""
        if self.type in (ROTATED, ALIGNED):
            return line_of(self)
        if self.type in (DIAMETER, RADIUS):
            return self.points[10][:2], self.points[15][:2]
        if self.type == ORDINATE:
            return self.points[13][:2], self.points[14][:2]
        centre, *ways = self.arc
        radius = math.dist(centre, self.on)
        return tuple((centre[0] + radius * math.cos(way), centre[1] + radius * math.sin(way)) for way in ways)


def way_to(a, b):
    """The angle from one point to another."""
    return math.atan2(b[1] - a[1], b[0] - a[0])


def _meet(a, b, c, d):
    """Where two lines cross."""
    turn = (b[0] - a[0]) * (d[1] - c[1]) - (b[1] - a[1]) * (d[0] - c[0])
    if not turn:
        return a
    along = ((c[0] - a[0]) * (d[1] - c[1]) - (c[1] - a[1]) * (d[0] - c[0])) / turn
    return a[0] + (b[0] - a[0]) * along, a[1] + (b[1] - a[1]) * along


def measure_of(shape):
    """What any program's dimension measures, or None if it's not something that DXF has."""
    style = shape.style if isinstance(shape.style, dict) else {}
    if isinstance(found := style.get("measure"), Measure):
        found = replace(found, points=dict(zip(found.points, shape.places, strict=True)))
    else:
        found = _measured(shape, style)
    return found if found and found.value > 0 else None


def _measured(shape, style):
    points = shape.points
    try:
        if "centre" in points or "edge" in points:
            return _across(shape, points)
        if "first end" in points:
            return Measure(ANGULAR, {code: points[role] for code, role in SIDES.items()})
        if "corner" in points:
            return _angle(shape, points)
        return _straight(shape, points, style)
    except KeyError:
        return None  # as one of them isn't there


def _straight(shape, points, style):
    first, second = points["first"], points["second"]
    codes = {13: first, 14: second, 10: points.get("line", second)}
    start, end = (first, points["way"]) if "way" in points else (codes[10], points.get("line end", codes[10]))
    if start[:2] != end[:2]:
        angle = math.remainder(way_to(start, end), math.pi)
        lean = math.sin(angle - way_to(first, second))
        if min(abs(math.sin(angle)), abs(math.cos(angle))) > STRAIGHTEST and abs(lean) < STRAIGHTEST:
            return Measure(ALIGNED, codes)
        return Measure(ROTATED, codes, angle)
    if shape.kind in ANGLES:
        return Measure(ROTATED, codes, ANGLES[shape.kind])
    if shape.kind in ("along", "turned") and "angle" in style and "line" in points:
        return Measure(ROTATED, codes, style["angle"])
    return Measure(ALIGNED, codes) if shape.kind in STRAIGHT else None


def _across(shape, points):
    """A radius or a diameter."""
    edge, far = points.get("edge"), points.get("far")
    centre = None if edge and far else points["centre"]
    whole = shape.kind in ("diameter", "diametric")
    if "towards" in points or not edge:
        radius = shape.radius or edge and math.dist(centre[:2], edge[:2])
        angle = getattr(shape.text_style, "angle", math.pi / 4)
        if to := next((to for to in (points.get("towards"), edge) if to and to[:2] != centre[:2]), None):
            angle = way_to(centre, to)
        edge = centre[0] + radius * math.cos(angle), centre[1] + radius * math.sin(angle)
    if not whole:
        return Measure(RADIUS, {10: points["centre"], 15: edge})
    far = far or tuple(2 * a - b for a, b in zip(centre[:2], edge[:2], strict=True))
    return Measure(DIAMETER, {10: far, 15: edge})


def _angle(shape, points):
    middle = points["corner"]
    turns = "start" in points
    start, end = (points[role] for role in (("start", "end") if turns else ("first", "second")))
    on = points.get("line")
    if not on:
        turn = way_to(middle, end) - way_to(middle, start)
        between = way_to(middle, start) + (turn % math.tau if turns else _short(turn)) / 2
        reach = shape.radius or math.dist(middle[:2], start[:2])
        on = middle[0] + reach * math.cos(between), middle[1] + reach * math.sin(between)
    return Measure(THREE_POINT, {13: start, 14: end, 15: middle, 10: on})


def _short(turn):
    return (turn + math.pi) % math.tau - math.pi


def written(measure, places=4):
    """What a dimension says if it only has its measurement."""
    if measure.type in (ANGULAR, THREE_POINT):
        return f"{math.degrees(measure.value):.{places}f}".rstrip("0").rstrip(".") + "°"
    text = f"{measure.value:.{places}f}"
    text = text.rstrip("0").rstrip(".") if "." in text else text
    return {RADIUS: "R", DIAMETER: "Ø"}.get(measure.type, "") + text


def line_of(measure):
    """The ends of the dimension line of something straight."""
    points = {code: point[:2] for code, point in measure.points.items()}
    a, b, on = points[13], points[14], points[10]
    angle = measure.angle if measure.type == ROTATED else way_to(a, b)
    cos, sin = math.cos(angle), math.sin(angle)

    def put(point):
        away = (on[1] - point[1]) * cos - (on[0] - point[0]) * sin
        return point[0] - away * sin, point[1] + away * cos

    return put(a), put(b)


def in_parts(shape, height):
    """The lines and text of any dimension, given how tall its letters are. They're plain if it's an odd one."""
    measure = measure_of(shape)
    if not measure:
        return parts.dimension(shape, height)
    return [replace(part, layer=shape.layer) for part in picture(measure, shape.text, height, shape.pen or Pen())]


def picture(measure, text, height, pen, middle=None):
    """The lines, arrows and text of a dimension, given how tall its letters are."""
    text = written(measure) if text in ("", "<>") else text.replace("<>", written(measure))
    turns = measure.type in (ANGULAR, THREE_POINT)
    usual = DimensionStyle(
        arrow_size=height,
        arrow_width=0.4,
        height=height,
        gap=0 if middle else height / 2,
        offset=0,
        past=height / 2,
        sides=(not turns, not turns),
        on_paper=False,
    )
    words = Text((0, 0), text, "", height, LETTER * height, align="centre", pen=pen, length=length_of(text) * height)
    return styled(measure, words, usual, pen, middle)


def styled(measure, words, style, pen, middle=None, angle=None):
    """The lines, arrows and text of a dimension in a style, whose sizes are in the unit of the drawing.

    `words` is the text in its right size. The middle of it goes in its usual place, unless there's another.
    """
    points = {code: point[:2] for code, point in measure.points.items()}
    if measure.type == ORDINATE:
        a, b = points[13], points[14]
        return [
            Line([a, b], pen),
            placed(words, middle or b, math.pi / 2 if measure.across else 0, -0.5 if middle else 0.5),
        ]
    if measure.type in (ANGULAR, THREE_POINT):
        return _styled_arc(measure, words, style, pen, middle, angle)
    a, b = measure.tips
    way, long = way_to(a, b), math.dist(a, b)
    if angle is None:
        angle = 0 if style.level else readable(way)
    at = middle or middle_for(measure, words, style, long / 2, angle)
    lines, heads = [], [0, 1] if measure.type != RADIUS else [1]
    low, high = (-2 * style.arrow_size, long + 2 * style.arrow_size) if style.outside else (0, long)
    half = reach_of(words, angle, way)
    along_line, above = beside(at, a, b) if long else (0, 0)
    if style.text == "in line" and abs(above) < words.height / 2 and low < along_line - half < along_line + half < high:
        lines += [(low, along_line - half - style.gap), (along_line + half + style.gap, high)]
    else:
        if middle and long and abs(above) < half + words.height * 2:  # it goes on to a text that's beside it
            low, high = min(low, along_line - half), max(high, along_line + half)
        lines.append((low, high))
    ends = {0: a, long: b}
    found = [
        Line([ends.get(one) or towards(a, way, one), ends.get(other) or towards(a, way, other)], pen)
        for one, other in lines
        if one < other or not long
    ]
    if measure.type in (ROTATED, ALIGNED):
        for start, end, side in zip((points[13], points[14]), (a, b), style.sides, strict=True):
            length = math.dist(start, end)
            if side and length > style.offset:
                found.append(Line([_part(start, end, style.offset), _part(start, end, length + style.past)], pen))
    for number in sorted(heads, reverse=measure.type == DIAMETER):
        tip, inwards = (b, way + math.pi) if number else (a, way)
        found += head_of(tip, inwards + math.pi * style.outside, style, number, pen)
    return [*found, placed(words, at, angle)]


def _styled_arc(measure, words, style, pen, middle, angle):
    """The same for an angle."""
    centre, start, end = measure.arc
    radius = math.dist(centre, measure.on)
    if not radius:
        return []
    way = way_to(centre, middle) if middle else (start + end) / 2
    if angle is None:
        angle = 0 if style.level else readable((way if middle else (start + end) / 2) - math.pi / 2)
    at = middle or middle_for(measure, words, style, way, angle)
    more = 2 * style.arrow_size / radius if style.outside else 0
    low, high = start - more, end + more
    half = (reach_of(words, angle, way + math.pi / 2) + style.gap) / radius
    here = low + (way - low) % math.tau
    if style.text == "in line" and low < here - half < here + half < high:
        found = [Arc(centre, radius, low, here - half, pen), Arc(centre, radius, here + half, high, pen)]
    else:
        found = [Arc(centre, radius, low, high, pen)]
    for side, turn, reach in zip(style.sides, (start, end), corners_of(measure), strict=True):
        if side and reach + style.offset < radius:
            ends = towards(centre, turn, reach + style.offset), towards(centre, turn, radius + style.past)
            found.append(Line(list(ends), pen))
    for number, (tip, turn, sign) in enumerate(zip(measure.tips, (start, end), (1, -1), strict=True)):
        found += head_of(tip, turn + sign * math.pi / 2 + math.pi * style.outside, style, number, pen)
    return [*found, placed(words, at, angle)]


def corners_of(measure):
    """How far from the corner of an angle the thing that it measures is, along each side."""
    centre, *ways = measure.arc
    points = [point[:2] for code, point in measure.points.items() if code in (13, 14, 15, 10)]
    if measure.type == THREE_POINT:
        points = [measure.points[13][:2], measure.points[14][:2]]
    found = []
    for way in ways:
        sides = [beside(point, centre, towards(centre, way, 1)) for point in points]
        reach = [along for along, across in sides if along > 0 and abs(across) < 1e-6 * along]
        found.append(max(reach, default=0))
    return found


def middle_for(measure, words, style, along, angle):
    """The middle of a text that's so far along the line of a dimension, or that's at an angle from the corner of one."""
    if measure.type in (ANGULAR, THREE_POINT):
        centre = measure.arc[0]
        up = math.copysign(1, math.cos(angle + math.pi / 2 - along) + 1e-9)
        away = _away(words, style, angle, along - math.pi / 2)
        return towards(centre, along, math.dist(centre, measure.on) + up * away)
    a, b = measure.tips
    way = way_to(a, b)
    up = math.copysign(1, math.cos(angle - way) + 1e-9)
    return towards(towards(a, way, along), way + math.pi / 2, up * _away(words, style, angle, way))


def _away(words, style, angle, way):
    """How far above a line the middle of a text is."""
    away = style.gap + reach_of(words, angle, way + math.pi / 2)
    return {"in line": 0, "below": -away}.get(style.text, away)


def reach_of(words, angle, way):
    """How far a text goes from its middle, in some direction."""
    length, turn = words.length or length_of(words.text) * words.width / LETTER, angle - way
    return abs(length * math.cos(turn)) / 2 + abs(words.height * math.sin(turn)) / 2


def readable(angle):
    """The way to turn a text on a line so that it can be read."""
    if math.cos(angle) < -1e-9 or abs(math.cos(angle)) <= 1e-9 and math.sin(angle) < 0:
        angle += math.pi
    return angle


def _part(start, end, length):
    over = length / math.dist(start, end)
    return tuple(p + (q - p) * over for p, q in zip(start, end, strict=True))


def placed(words, place, angle, up=-0.5):
    """A text with its middle at a place, or with its bottom so many heights above that."""
    up *= words.height
    place = place[0] - up * math.sin(angle), place[1] + up * math.cos(angle)
    return replace(words, position=place, angle=angle, align="centre", mirrored=False)


def head_of(tip, angle, style, number, pen):
    """What's at one end of a dimension line, which goes away from its tip at an angle."""
    kind, size = style.arrows[number], style.arrow_size
    if not kind or size <= 0:
        return []
    if kind == "slash":
        return [Line([towards(tip, angle + math.pi / 4, way * size) for way in (-1, 1)], pen)]
    if kind in ("dot", "circle"):
        edge = Arc(tip, size / 2, 0, math.tau, pen)
        return [Area([edge], Fill(pen.colour)) if kind == "dot" else edge]
    half = size * style.arrow_width / 2
    if kind == "open":
        return [parts.arrow(tip, angle, size, half, "wire", pen)]
    return [parts.arrow(tip, angle, size, half, "delta", None, Fill(pen.colour))]


# For a program that has dimensions of its own, to make them from another's.


def remade(original, same, make, placed=True):
    """A drawing whose dimensions are ones that a program has, if they can be. What's in `same` stays as it is.

    `make` gets an object with one dimension, and gives another for it, or None if it has to be lines. What's drawn of
    it has no symbols in it, and its text has its real size. Without `placed`, `make` doesn't get any that could be
    turned by a place.
    """
    made, new = [], original
    if not _from_the_side(original):  # as nothing has the length there that it really has
        remaker = _Remade(original, same, make, placed)
        new, made = remaker.run(), remaker.made
    return _without_looks(new, {*same, *(item.id for item in made)})


def _without_looks(drawing, made):
    """The same drawing, where only the dimensions that were made for a program say how they look. So a writer can tell
    those from the others, which have to be lines."""

    def change(item):
        if item.children:
            item = replace(item, children=[change(child) for child in item.children])
        if item.id in made or not any(
            isinstance(shape, Dimension) and isinstance(shape.style, DimensionStyle) for shape in item.shapes
        ):
            return item
        shapes = [replace(shape, style=None) if isinstance(shape, Dimension) else shape for shape in item.shapes]
        return replace(item, shapes=shapes)

    objects, symbols = ([change(item) for item in items] for items in (drawing.objects, drawing.symbols))
    return replace(drawing, objects=objects, symbols=symbols)


def has_another_size(original, item):
    """Whether something has another size on the sheet than it really has, for programs that only write what's on that.
    So they can't work out its measurement. Use this in `make`, as that gets to know which view something is in.
    """
    view = original.views.get(item.view) if original.front else None
    return bool(view) and (abs((view.scale or 1) - 1) > 1e-6 or view.unit not in ("", original.unit))


def _from_the_side(original):
    """Whether a model is turned to be looked at."""
    turns = [view.turn for view in original.views.values() if view.turn]
    if not turns and any(map(facing.has_depth, seen := list(original.walk()))):
        turns = [facing.way_to_face(original, seen)]
    return any(turn and not turn.level for turn in turns)


class Pictures:
    """Gets the pictures of the dimensions in a drawing, without symbols and at their real size."""

    def __init__(self, original):
        self.original = original
        self.usual = None  # how long a millimetre on paper is, if only the whole drawing can say

    @staticmethod
    def inside(item, layer=None, view=None, scale=None):
        """The layer, view and scale of what's in an object, given those that it's in itself."""
        layer, view = layer if item.layer is None else item.layer, view if item.view is None else item.view
        return layer, view, scale or item.scale

    def drawn(self, item, *where):
        """The picture of a dimension, without symbols and at its real size."""
        drawn = item.drawn
        if any(isinstance(shape, Reference) for shape in drawn or ()):
            drawn = _without_symbols(self.original, item)
        if any(isinstance(shape, Text) and shape.on_paper for shape in drawn or ()):
            drawn = [self.real_text(shape, *where) for shape in drawn]
        return [part for shape in drawn for part in self.with_ends(shape, *where)] if drawn else drawn

    def with_ends(self, shape, *where):
        """A line, and the arrows that are only named as its ends."""
        if not any(getattr(shape, "ends", ())):
            return [shape]
        return [replace(shape, ends=("", ""), end_sizes=(0, 0)), *parts.line_ends(shape, self.real(*where))]

    def real(self, layer, view, scale):
        """How long a millimetre on paper is for something."""
        layer, view = self.original.layers.get(layer), self.original.views.get(view)
        scale = scale or layer and layer.scale or view and view.scale
        if scale:
            return scale / UNITS.get(view and view.unit or self.original.unit, 1)
        self.usual = self.usual or _millimetre(self.original)
        return self.usual

    def real_text(self, shape, layer, view, scale):
        if not isinstance(shape, Text) or not shape.on_paper:
            return shape
        real = self.real(layer, view, scale)
        sizes = {name: getattr(shape, name) * real for name in ("height", "width", "length")}
        return replace(shape, on_paper=False, **sizes)


class _Remade:
    def __init__(self, original, same, make, placed):
        self.original, self.same, self.make, self.placed = original, same, make, placed
        self.number = max((item.id for item in original.everything()), default=0)
        self.inside = set()  # the symbols that only were pictures of dimensions that have their own now
        self.pictures = Pictures(original)
        self.made = []

    def run(self):
        objects = [new for item in self.original.objects for new in self.change(item)]
        new = replace(self.original, objects=objects, notes=list(self.original.notes))
        alone = {*self.same, *(() if self.placed else self.turned())}
        new.symbols = [
            item if item.id in alone else replace(item, children=self.children(item)) for item in new.symbols
        ]
        used = {shape.target for item in new.everything() for shape in item.picture if isinstance(shape, Reference)}
        new.symbols = [item for item in new.symbols if item.id not in self.inside - used]
        return new

    def turned(self):
        """The symbols that are used turned or mirrored somewhere, and the ones in those."""
        symbols, found = {symbol.id: symbol for symbol in self.original.symbols}, set()

        def turns(place):
            return place and (abs(place.angle) > 1e-9 or place.mirrored)

        left = [(item, False) for item in (*self.original.objects, *self.original.symbols)]
        while left:
            item, turned = left.pop()
            turned = turned or turns(item.place)
            left += [(child, turned) for child in item.children]
            for shape in item.picture:
                if isinstance(shape, Reference) and (turned or turns(shape.place)) and shape.target not in found:
                    found.add(shape.target)
                    left += [(symbols[shape.target], True)] if shape.target in symbols else []
        return found

    def children(self, item, *where):
        return [new for child in item.children for new in self.change(child, *where)]

    def change(self, item, layer=None, view=None, scale=None):
        """What there is in place of an object, which is several if it has several dimensions."""
        if item.id in self.same or item.place and not self.placed:
            return [item]
        where = self.pictures.inside(item, layer, view, scale)
        if item.children:
            item = replace(item, children=self.children(item, *where))
        measured = [isinstance(shape, Dimension) for shape in item.shapes]
        if not measured or not all(measured) or item.drawn == [] or len(measured) > 1 and item.children:
            return [item]
        drawn = self.pictures.drawn(item, *where)
        found = []
        for shape, part in zip(item.shapes, shared(item.shapes, drawn), strict=True):
            heights = {point[2] if len(point) == 3 else 0 for point in shape.places}
            new = len(heights) == 1 and self.make(replace(item, shapes=[shape], drawn=part, view=where[1]))
            if not new:
                return [item]
            new.view = item.view
            found.append(new)
        for new in found[1:]:
            self.number += 1
            new.id = self.number
        self.made += found
        self.inside |= {shape.target for shape in item.drawn or () if isinstance(shape, Reference)}
        return found


@dataclass
class Measured(Reference):
    """A dimension, and the symbol that's its picture."""

    dimension: Dimension | None = None


def with_symbols(original, height, same=()):
    """The same drawing, with the picture of each dimension as a symbol, for programs that save both.

    `height` is how tall the text is on paper if a dimension doesn't say. What's in `same` stays as it is.
    """
    several = {item.id for item in original.everything() if _is_chain(item)}
    if several:
        rest = {item.id for item in original.everything() if not several & {one.id for one in _tree(item)}}
        original = remade(original, rest | set(same), lambda item: item if measure_of(item.shapes[0]) else None)
    number = max((item.id for item in original.everything()), default=0)
    pictures = {}
    size = height * _millimetre(original)
    own = {symbol.id: symbol for symbol in original.symbols if symbol.name.upper().startswith("*D")}

    def change(item, on=None, scale=None):
        nonlocal number
        on = on if item.layer is None else item.layer
        scale = scale or item.scale
        children = [change(child, on, scale) for child in item.children]
        if any(new is not old for new, old in zip(children, item.children, strict=True)):
            item = replace(item, children=children)
        if len(item.shapes) != 1 or not isinstance(shape := item.shapes[0], Dimension):
            return item
        measure = measure_of(shape)
        if measure is None or item.drawn is not None and not item.drawn:
            return item
        text = shape.text
        if item.drawn and not text:
            text = _wording(_inside(item.drawn, own), measure)
        drawn = item.drawn or picture(measure, text, size, shape.pen)
        target = own.get(drawn[0].target) if len(drawn) == 1 and isinstance(drawn[0], Reference) else None
        if target and drawn[0].place == Place():
            # It has a symbol already.
            pictures[target.id] = replace(target, word="dimension")
            symbol = target.id
        else:
            number += 1
            layer = original.layers.get(on if shape.layer is None else shape.layer)
            scale = scale or layer and layer.scale
            pictures[number] = Object(number, "dimension", shapes=drawn, scale=scale)
            symbol = number
        shape = replace(
            shape,
            text=text,
            style={
                "measure": measure,
                "height": getattr(shape.text_style, "height", 0),
                "style": shape.style if isinstance(shape.style, DimensionStyle) else None,
            },
            points=[*measure.points.values()],
        )
        found = Measured("*D", Place(), symbol, shape.pen.colour, layer=shape.layer, dimension=shape)
        return replace(item, shapes=[found], drawn=None)

    objects = [item if item.id in same else change(item) for item in original.objects]
    symbols = [item if item.id in same else change(item) for item in original.symbols]
    symbols = [item for item in symbols if item.id not in pictures]
    return replace(original, objects=objects, symbols=[*symbols, *pictures.values()], notes=list(original.notes))


def _is_chain(item):
    """Whether an object is several dimensions, which each need a picture of their own."""
    return len(item.shapes) > 1 and all(isinstance(shape, Dimension) for shape in item.shapes)


def _tree(item):
    """An object and everything in it."""
    return [item, *(found for child in item.children for found in _tree(child))]


def _inside(shapes, symbols):
    """The shapes of a dimension's picture, which can be in a symbol."""
    if shapes and len(shapes) == 1 and isinstance(shapes[0], Reference) and shapes[0].target in symbols:
        return [shape for item in symbols[shapes[0].target].children for shape in item.shapes]
    return shapes


def _wording(shapes, measure):
    """What the picture of a dimension says, if it isn't only what it measures."""
    text = wording(shapes)
    return "" if text == written(measure) else text


def _millimetre(original):
    from oldcad.shared import extent

    return extent.millimetre(original)


@dataclass
class Look:
    """What's drawn for a dimension, to make a program's own look like it."""

    measure: Measure
    text: str  # what it says, with no "<>" in it
    height: float  # of its letters, and where the middle of them is, and how they're turned
    middle: tuple
    angle: float
    font: str
    colour: object
    heads: list  # what `head_at` finds at each end. A radius only has the second
    extensions: list  # what `extension` finds for each end, which only something straight has
    length: float = 0  # of its text
    proportional: bool = True  # whether the letters are as wide as they need to be
    thin: float = 1 / 3  # how wide its arrows are, compared with how long

    @property
    def straight(self):
        return self.measure.type in (ROTATED, ALIGNED)

    @property
    def head(self):
        """The size of its arrows, or 0 if it has anything else."""
        heads = self.heads[1:] if self.measure.type == RADIUS else self.heads
        return max(size for _, size in heads) if all(kind in ("arrow", "open") for kind, _ in heads) else 0

    @property
    def gap(self):
        return max((found[0] for found in self.extensions if found), default=0)

    @property
    def past(self):
        return max((found[1] for found in self.extensions if found), default=0)

    @property
    def whole(self):
        """Whether there's a line from each thing that's measured."""
        return None not in self.extensions


def look_of(item, usual, one_arm=False):
    """How a dimension was drawn, or None if it doesn't measure anything or its line or text isn't there. `usual` is how
    tall the letters are if nothing was drawn. With `one_arm`, a diameter can only have a line from one side."""
    shape = item.shapes[0]
    measure = measure_of(shape)
    if not measure or measure.type == ORDINATE:
        return None
    drawn = picture(measure, shape.text, usual, shape.pen) if item.drawn is None else item.drawn
    texts = [part for part in drawn if isinstance(part, Text) and not part.along and part.text.strip()]
    if not texts or texts[0].height <= 0:
        return None
    text, tips = texts[0], measure.tips
    near = text.height / 5
    needed = tips[measure.type == RADIUS or one_arm and measure.type == DIAMETER :]
    if not reaches(drawn, needed, near):
        return None
    heads = [head_at(drawn, tip, measure, near) for tip in tips]
    ends = []
    if measure.type in (ROTATED, ALIGNED):
        ends = [extension(drawn, measure.points[code][:2], tip, near) for code, tip in zip((13, 14), tips, strict=True)]
    # What was drawn has the number as its own program writes it, with the decimals and signs of that.
    said = "<>" not in shape.text and shape.text or wording(drawn) or shape.text.replace("<>", written(measure))
    # A sign and a number can be two texts, and the first only says how wide the letters are.
    length = text.length or length_of(text.text) * text.width / LETTER
    length *= max(1, length_of(said) / (length_of(text.text) or 1))
    place = middle_of(text)
    return Look(
        measure,
        said,
        text.height,
        place,
        text.angle,
        text.font,
        text.pen.colour,
        heads,
        ends,
        length,
        text.proportional,
        width_of_head(drawn, tips, near),
    )


def along_itself(item):
    """An object with a level, upright or turned dimension, for a program whose own only go along what they measure.

    The point that's further from the dimension line is moved up to be beside the other one. What was drawn from there
    to where it is now is left over, and comes second.
    """
    shape, measure = item.shapes[0], measure_of(item.shapes[0])
    if measure.type != ROTATED:
        return item, []
    points, tips = [measure.points[code][:2] for code in (13, 14)], measure.tips
    if abs(math.sin(way_to(*points) - measure.angle)) < STRAIGHTEST:
        return item, []
    up = -math.sin(measure.angle), math.cos(measure.angle)
    far = [(tip[0] - x) * up[0] + (tip[1] - y) * up[1] for (x, y), tip in zip(points, tips, strict=True)]
    least = min(far, key=abs) if far[0] * far[1] > 0 else 0
    moved = [(x - least * up[0], y - least * up[1]) for x, y in tips]
    near, kept, left = math.dist(*tips) * 1e-4, [], []
    drawn = item.drawn or [Line(pair, shape.pen) for pair in zip(points, tips, strict=True) if math.dist(*pair) > near]
    for part in drawn:
        for one in (
            [Line(line, part.pen, layer=part.layer) for line in part.lines] if isinstance(part, Lines) else [part]
        ):
            pieces = [one], []
            if isinstance(one, Line) and len(one.points) == 2:
                for point, place, tip, long in zip(points, moved, tips, far, strict=True):
                    if abs(long - least) > near and _is_on_way(one, point, tip, near):
                        pieces = _cut(one, place, tip, point, near) if least else ([], [one])
            kept += pieces[0]
            left += pieces[1]
    made = replace(shape, kind="aligned", points=named(("first", "second", "line"), [*moved, tips[0]]))
    return replace(item, shapes=[made], drawn=kept if item.drawn else None), left


def _is_on_way(line, point, tip, near):
    """Whether a line goes from about what's measured to an end of a dimension line."""
    cos, sin = math.cos(way_to(point, tip)), math.sin(way_to(point, tip))
    return all(abs((y - point[1]) * cos - (x - point[0]) * sin) < near for x, y in (end[:2] for end in line.points))


def _cut(line, place, tip, point, near):
    """A line from what's measured, as what goes on from a place and what's before that."""
    first, last = sorted((end[:2] for end in line.points), key=lambda end: math.dist(end, point))
    if math.dist(last, tip) > math.dist(first, tip) or math.dist(first, tip) <= math.dist(place, tip) + near:
        return [line], []
    return [replace(line, points=[place, last])], [replace(line, points=[first, place])]


def shared(shapes, drawn):
    """What's drawn of each of some dimensions, if it's all together. Each text is for the nearest one."""
    if len(shapes) == 1 or not drawn:
        return [drawn] * len(shapes)
    measures = [measure_of(shape) for shape in shapes]
    middles = [measure and [sum(values) / 2 for values in zip(*measure.tips, strict=True)] for measure in measures]
    texts = {}
    for shape in drawn:
        if isinstance(shape, Text):
            place = middle_of(shape)
            far = [math.dist(middle, place) if middle else math.inf for middle in middles]
            texts[id(shape)] = far.index(min(far))
    return [[shape for shape in drawn if texts.get(id(shape), number) == number] for number in range(len(shapes))]


def _without_symbols(original, item):
    """The picture of a dimension with what's in its symbols where they put it."""
    alone = replace(item, shapes=item.drawn, drawn=None, view=None, place=None, children=[], visible=True)
    found = []
    for seen in replace(original, objects=[alone], views={}).walk():
        shape = seen.shape
        if seen.place:
            fine = shape.height if isinstance(shape, Text) else max(seen.place.scale) * 1e-3
            shape = curves.moved(shape, seen.place, fine)
        for part in ("pen", "fill"):
            look = getattr(shape, part, None)
            if look and look.colour.by == "symbol":
                shape = replace(shape, **{part: replace(look, colour=seen.colour)})
        found.append(replace(shape, layer=None if seen.layer == item.layer else seen.layer))
    return found


@dataclass
class Reading:
    """What a dimension says, if its measurement is in there."""

    before: str
    number: str
    after: str


def places_of(number):
    """How many decimals a number is written with."""
    return len(re.split("[.,]", number)[1]) if re.search("[.,]", number) else 0


def reading(text, measure):
    """Which part of a text is the measurement, to as many decimals as it has. None if it says something else."""
    value = math.degrees(measure.value) if measure.type in (ANGULAR, THREE_POINT) else measure.value
    for found in NUMBER.finditer(text):
        number, whole = found[0], 0
        if "/" in number:
            *wholes, part = number.replace(".", " ").split()
            above, below = map(int, part.split("/"))
            whole, step = sum(map(int, wholes)) + above / (below or 1), 1 / (below or 1)
        else:
            whole = float(number.replace(",", "."))
            step = 10 ** -places_of(number)
        if abs(whole - value) <= 0.51 * step and (whole or not value):
            return Reading(text[: found.start()], number, text[found.end() :])
    return None


def only_value(look, unit):
    """How much a dimension says that it is, in the drawing's unit or degrees, or None if that isn't what it measures or
    it has any other words. So a program that works out the number itself can have it."""
    measure = look.measure
    text = without_sign(look.text.strip(), measure).strip()
    if unit in ("in", "ft") and measure.type not in (ANGULAR, THREE_POINT) and (feet := FEET.fullmatch(text)):
        whole, inches, above, below = feet.groups()
        part = int(above) / (int(below) or 1) if above else 0
        said = (int(whole or 0) * 12 + float(inches or 0) + part) / (12 if unit == "ft" else 1)
        near = 0.5 / (int(below) if above and int(below) else FINEST) / (12 if unit == "ft" else 1)
        return said if abs(said - measure.value) <= 1.02 * near + 1e-4 * measure.value else None
    found = reading(text, measure)
    if not found or found.before.strip() or found.after.strip().lower() not in ("", *ENDINGS.get(unit, ("mm",))):
        return None
    if "/" in found.number:
        *wholes, part = found.number.replace(".", " ").split()
        above, below = map(int, part.split("/"))
        return sum(map(int, wholes)) + above / (below or 1)
    return float(found.number.replace(",", "."))


def around_number(text, measure=None):
    """Which part of a text is a number: the measurement if that's there, or else the first one. None without any."""
    found = measure and reading(text, measure)
    if found or not (number := NUMBER.search(text)):
        return found
    return Reading(text[: number.start()], number[0], text[number.end() :])


def arms(drawn, measure, near):
    """How far from the corner of an angle the line along each of its sides starts and ends, or None without one."""
    centre, *ways = measure.arc
    radius, found = math.dist(centre, measure.on), []
    for way in ways:
        reach = None
        for pair in segments(drawn):
            sides = [beside(point, centre, towards(centre, way, 1)) for point in pair]
            low, high = sorted(along for along, _ in sides)
            if max(abs(across) for _, across in sides) < near and -near < low < radius + near and high > radius - near:
                reach = low, high
        found.append(reach)
    return found


def towards(point, angle, length):
    """The point that's so far away in a direction."""
    return point[0] + length * math.cos(angle), point[1] + length * math.sin(angle)


def without_sign(text, measure):
    """A text without the sign for a radius, a diameter or degrees, which many programs put there by themselves."""
    if measure.type in (RADIUS, DIAMETER):
        return text.removeprefix("R" if measure.type == RADIUS else "Ø").strip()
    return text.replace("°", "", 1) if measure.type in (ANGULAR, THREE_POINT) else text


def beside(point, a, b):
    """How far along a line something is, and how far to the left of it."""
    long = math.dist(a, b) or 1
    cos, sin = (b[0] - a[0]) / long, (b[1] - a[1]) / long
    x, y = point[0] - a[0], point[1] - a[1]
    return x * cos + y * sin, y * cos - x * sin


def wording(shapes):
    """What the picture of a dimension says, or "" if that's nothing or on several lines."""
    texts = [shape for shape in shapes or () if isinstance(shape, Text) and not shape.along]
    if not texts:
        return ""
    # Some programs write a sign and the number as two texts, side by side.
    first = texts[0]
    cos, sin = math.cos(first.angle), math.sin(first.angle)
    ways = [(text.position[0] - first.position[0], text.position[1] - first.position[1]) for text in texts]
    if any(abs(y * cos - x * sin) > first.height / 100 for x, y in ways):
        return ""
    order = sorted(range(len(texts)), key=lambda number: ways[number][0] * cos + ways[number][1] * sin)
    return "".join(texts[number].text.strip() for number in order)


def middle_of(text, length=0):
    """The middle of a text, half way up its capitals. Its length is only needed if it doesn't know that."""
    length = text.length or length or length_of(text.text) * text.width / LETTER
    along, up = {"left": 0.5, "centre": 0, "right": -0.5}[text.align] * length, text.height / 2
    x, y = text.position[:2]
    cos, sin = math.cos(text.angle), math.sin(text.angle)
    return x + along * cos - up * sin, y + along * sin + up * cos


def reaches(shapes, points, near):
    """Whether something that was drawn ends at each of some points, or turns a corner there, or a slash crosses it."""
    ends = []
    for shape in shapes:
        if isinstance(shape, Arc):
            (x, y), radius = shape.centre[:2], shape.radius
            ends += [(x + radius * math.cos(way), y + radius * math.sin(way)) for way in (shape.start, shape.end)]
            ends.append((x, y))
        elif isinstance(shape, Area):
            ends += [point for edge in shape.boundaries if isinstance(edge, list) for point in edge]
            ends += [edge.centre for edge in shape.boundaries if isinstance(edge, Arc)]
    for a, b in segments(shapes):
        ends += [a, b, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)]
    return all(any(math.dist(point, end[:2]) < near for end in ends) for point in points)


def segments(shapes):
    """Each straight bit of some lines, as its two ends."""
    for shape in shapes:
        for line in shape.lines if isinstance(shape, Lines) else [shape.points] if isinstance(shape, Line) else ():
            points = [point[:2] for point in line]
            if isinstance(shape, Line) and shape.closed:
                points.append(points[0])
            yield from (pair for pair in itertools.pairwise(points) if pair[0] != pair[1])


def other_lines(look, drawn, known):
    """Each straight bit that isn't along any of some lines, or part of an arrow."""
    near = look.height / 20
    for pair in segments(drawn):
        if any(max(abs(beside(point, a, b)[1]) for point in pair) < near for a, b in known if a != b):
            continue
        if not any(max(math.dist(point, tip) for point in pair) < look.head * 1.5 for tip in look.measure.tips):
            yield pair


def along(shapes, a, b, near):
    """Where each line that's on the one from `a` to `b` starts and ends, as how far that is from `a`."""
    spans, found = [], []
    for pair in segments(shapes):
        sides = [beside(point, a, b) for point in pair]
        if max(abs(across) for _, across in sides) < near:
            spans.append(sorted(along for along, _ in sides))
    for low, high in sorted(spans):
        if found and low < found[-1][1] + near:
            found[-1][1] = max(found[-1][1], high)
        else:
            found.append([low, high])
    return found


def head_at(shapes, tip, measure, near):
    """What's drawn at the end of a dimension line, and how big it is. That's one of the kinds that programs have:

    "arrow", "open" for one of two lines, "slash", "dot", "circle", or "" if there isn't any. The size of an arrow is
    how long it is, and that of a slash how far it goes from the line. Of the round ones it's how far they go across.
    """
    most = math.dist(*measure.tips) / 2
    for shape in shapes:
        edges = shape.boundaries if isinstance(shape, Area) else [shape]
        if isinstance(shape, Line) and shape.closed and len(shape.points) in (3, 4):
            edges = [shape.points]  # a triangle that isn't filled is still a closed arrow
        for edge in edges:
            if isinstance(edge, Arc) and math.dist(edge.centre[:2], tip) < near and edge.radius < most:
                return "dot" if isinstance(shape, Area) else "circle", 2 * edge.radius
            if isinstance(edge, list) and len(edge) > 2:
                far = [math.dist(tip, point[:2]) for point in edge]
                if min(far) < near and max(far) < most * 1.5:
                    return "arrow", _length_ofhead_of(tip, [p for p, long in zip(edge, far, strict=True) if long > 0])
                if max(far) - min(far) < near and max(far) < most:
                    return "dot", 2 * max(far)
    slash, opened = 0, []
    for a, b in segments(shapes):
        long = math.dist(a, b)
        if long > most * 1.5 or is_along(measure, tip, a, b):
            continue
        if long < most and math.dist(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), tip) < min(near, long / 4):
            slash = max(slash, long / 2)
        elif min(ends := (math.dist(a, tip), math.dist(b, tip))) < near:
            opened.append(a if ends[0] > ends[1] else b)
    return ("slash", slash) if slash else ("open", _length_ofhead_of(tip, opened)) if opened else ("", 0)


def width_of_head(shapes, tips, near):
    """How wide a filled arrow is, compared with how long, or a third if there isn't one."""
    for shape in shapes:
        for edge in shape.boundaries if isinstance(shape, Area) else ():
            if not isinstance(edge, list) or len(edge) < 3:
                continue
            for tip in tips:
                far = [point for point in edge if math.dist(point[:2], tip) > near]
                if 0 < len(far) < len(edge) and (long := _length_ofhead_of(tip, far)):
                    return max(math.dist(a[:2], b[:2]) for a, b in itertools.combinations([*far, far[0]], 2)) / long
    return 1 / 3


def _length_ofhead_of(tip, corners):
    """How long an arrow is from its tip to the middle of the far corners, as its edges are longer than that."""
    far = max(math.dist(tip, corner[:2]) for corner in corners)
    corners = [corner for corner in corners if math.dist(tip, corner[:2]) > 0.99 * far]
    return math.dist(tip, [sum(corner[axis] for corner in corners) / len(corners) for axis in (0, 1)])


def is_along(measure, tip, a, b):
    """Whether a line goes the way of a dimension line where that ends, or of the ones that go up to it."""
    if measure.type in (ROTATED, ALIGNED, DIAMETER, RADIUS):
        turns = [way_to(*measure.tips)]
    else:
        turns = [way_to(measure.arc[0], tip) + math.pi / 2]
    turns.append(turns[0] + math.pi / 2)
    if measure.type in (ROTATED, ALIGNED):
        turns += [way_to(measure.points[code][:2], end) for code, end in zip((13, 14), measure.tips, strict=True)]
    return any(abs(math.sin(way_to(a, b) - turn)) < 0.02 for turn in turns)


def extension(shapes, point, tip, near):
    """How far from what's measured the line to one end of a dimension starts, and how far past that it goes. None if
    it has no such line, or (0, 0) if there's no room for one."""
    long = math.dist(point, tip)
    if long < near:
        return 0, 0
    cos, sin = (tip[0] - point[0]) / long, (tip[1] - point[1]) / long
    ends = []
    for pair in segments(shapes):
        ways = [(x - point[0], y - point[1]) for x, y in pair]
        if all(abs(y * cos - x * sin) < near / 4 for x, y in ways):
            ends += [x * cos + y * sin for x, y in ways]
    if not ends or max(ends) < long - near:
        return None
    return max(0, min(ends)), max(0, max(ends) - long)


def goes_on(drawn, *ends):
    """Whether a line goes on past both ends, for arrows that point in from there. Each end is a point and the way out
    from that, and how long the arrows are comes last."""
    *ends, long = ends
    for tip, way in ends:
        out = towards(tip, way, 1)
        for pair in segments(drawn or ()):
            (low, one), (high, other) = sorted(beside(point, tip, out) for point in pair)
            if low < long * 1.05 < high and max(abs(one), abs(other)) < long / 10:
                break
        else:
            return False
    return True


def goes_past(drawn, centre, radius, angles, long):
    """Whether the arc of an angle goes on past both its ends, for arrows outside. That can be in short lines too."""
    start, end = angles
    ends = [(towards(centre, way, radius), way + turn) for way, turn in ((start, -math.pi / 2), (end, math.pi / 2))]
    if goes_on(drawn, *ends, long):
        return True
    arcs = [item for item in drawn if isinstance(item, Arc) and math.dist(item.centre, centre) < long / 10]
    arcs = [arc for arc in arcs if abs(arc.radius - radius) < long / 10]
    step = long * 1.05 / radius
    return all(
        any((way - min(arc.start, arc.end)) % math.tau < abs(arc.end - arc.start) for arc in arcs)
        for way in (start - step, end + step)
    )


def crosses(drawn, a, b, near):
    """Whether there's a line from one point to another, or past that."""
    if not drawn:
        return True
    far = math.dist(a, b)
    for pair in segments(drawn):
        (low, one), (high, other) = sorted(beside(point, a, b) for point in pair)
        if max(abs(one), abs(other)) < near and low < near and high > far / 3:
            return True
    return False
