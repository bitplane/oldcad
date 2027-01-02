"""Makes RiscCAD's own dimensions from another program's.

Each only has the points that it measures, one for where its line goes, and a few choices. So they're all tried, and
the one that puts its text nearest to where that was is used.
"""

import itertools
import math
from dataclasses import dataclass, replace

from oldcad.formats.risccad import labels
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Dimension, Text, named
from oldcad.shared import dimensions
from oldcad.shared.dimensions import ALIGNED, DIAMETER, RADIUS
from oldcad.shared.fonts import risccad

LETTERS = 2.5  # millimetres on paper, for a dimension that doesn't say how tall its text is
AROUND = 7  # the most letters before or after a number
FURTHEST = 2**31  # what a number in the file is less than
FAR = 3  # how many heights a text can move
WIDER = 1.2  # how much longer a text can be than it was
DOWN = 2  # and how many more if that's downwards
TURNED = 1  # how many heights it counts as if a text is turned
CODES = {(kind, how): code for code, (kind, how) in (labels.STRAIGHT | labels.ROUND).items()}


@dataclass
class Ours(labels.Style):
    """One whose sizes still are in the unit of its points, which can be moved or made bigger with these."""

    value: int = 0  # what it says, in micrometres
    reach: float = 1  # how far its last two points were from each other, when these were its sizes

    def on_paper(self, points):
        """The program's own, when its points are in millimetres on the paper."""
        size = math.dist(*points[1:]) / self.reach
        names = "code", "decimals", "align", "boxed", "typed", "before", "after"
        same = {name: getattr(self, name) for name in names}
        return labels.Style(size=self.size * size, arrow=self.arrow * size, **same)


def remade(original, same, millimetre, micrometres):
    """A drawing with this program's dimensions. `micrometres` is how long the unit is that it shows."""

    def make(item):
        view = original.views.get(item.view)
        paper = millimetre
        if original.front and view:
            paper = (view.scale or 1) / UNITS.get(view.unit or original.unit, 1)
        return _ours(item, paper, micrometres / 1000 / UNITS.get(original.unit, 1), micrometres)

    return dimensions.remade(original, same, make, placed=False)  # as some are always level or upright


def _ours(item, paper, shown, micrometres):
    """One dimension. `paper` is how long a millimetre on the paper is, and `shown` the unit of the number."""
    shape = item.shapes[0]
    if isinstance(shape.style, labels.Style):
        return item
    look = dimensions.look_of(item, LETTERS * paper)
    said = look and _said(look, shown, micrometres)
    if not said or look.straight and not look.whole:
        return None
    (arrow, size), *_ = look.heads[::-1]
    if arrow not in ("arrow", "open", "slash", ""):
        return None
    arrow = -2 * size if arrow == "slash" else size / math.cos(math.radians(labels.BARB))
    height = min(look.height, look.height * look.length / labels.length_of(look.text, look.height) * WIDER)
    best = None
    for code, points, align in _choices(look, item.drawn or ()):
        sizes = {"size": height / paper, "arrow": arrow / paper, "align": align}
        places = [(x / paper, y / paper) for x, y in points]
        off = _off(labels.dimension(places, labels.Style(code, **sizes), look.text, None, risccad.FONT), look, paper)
        if best is None or off < best[0]:
            best = off, code, points, align
    if best is None or best[0] > FAR * look.height:
        return None
    _, code, points, align = best
    style = Ours(code, height, arrow, align=align, **said, reach=math.dist(*points[1:]))
    places = named(labels.names_of(style), points)
    made = Dimension(
        labels.KINDS[code], places, 0, look.text, replace(shape.pen, dashes=(), dots=()), style, layer=shape.layer
    )
    if code in labels.ROUND:
        made.radius = style.reach
    return replace(item, shapes=[made], drawn=None)


def _said(look, shown, micrometres):
    """What it says, as the program keeps it, or None if that isn't letters, one decimal number, and letters."""
    text = look.text.strip()
    found = dimensions.reading(text, look.measure) or dimensions.around_number(text)
    if not found or "/" in found.number or "," in found.number:
        return None
    around = [part.encode("latin-1", "replace") for part in (found.before, found.after)]
    if any(len(part) > AROUND for part in around) or not {*found.before, *found.after, " "} <= {*risccad.LETTERS, " "}:
        return None
    decimals = dimensions.places_of(found.number)
    number = float(found.number)
    value = look.measure.value / shown
    if labels.written(value, decimals) != found.number:
        value = number  # which is in another unit, or was typed
    exact = round(value * micrometres)
    if not 0 < exact < FURTHEST or labels.written(exact / micrometres, decimals) != found.number:
        return None
    return {"decimals": decimals, "before": found.before, "after": found.after, "value": exact}


def _choices(look, drawn):
    """The codes, points and places of the text that could be for a dimension."""
    measure, near = look.measure, look.height / 5
    a, b = measure.tips
    if look.straight:
        first, second = (measure.points[code][:2] for code in (13, 14))
        x, y = (abs(one - other) for one, other in zip(a, b, strict=True))
        kinds = [kind for kind, apart in (("horizontal", y), ("vertical", x)) if apart < near / 10]
        if abs(math.dist(first, second) - math.dist(a, b)) < near / 10:
            kinds = ["linear"] if not kinds or measure.type == ALIGNED else kinds
        way = math.atan2(b[1] - a[1], b[0] - a[0])
        outside = look.head and dimensions.goes_on(drawn, (a, way + math.pi), (b, way), look.head)
        for kind, ends, align in itertools.product(kinds, ((first, second), (second, first)), labels.ALIGNS):
            code = CODES[kind, labels.OUTSIDE if outside else labels.INSIDE]
            yield code, [a, *ends], align
    elif measure.type in (RADIUS, DIAMETER):
        whole = measure.type == DIAMETER
        centre = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) if whole else a
        kind, crosses = "diameter" if whole else "radius", dimensions.crosses(drawn, a, b, near)
        for edge in (b, a)[: 1 + whole]:
            if math.dist(centre, look.middle) < math.dist(centre, edge):
                yield CODES[kind, 0], [edge, centre, edge], 2
                continue
            way = math.atan2(edge[1] - centre[1], edge[0] - centre[0])
            along, _ = dimensions.beside(look.middle, centre, edge)
            half = look.length / 2
            # Its text can go on level from the end of the line, which has to be found from the middle of the text.
            side = math.copysign(half, math.cos(way))
            level, _ = dimensions.beside((look.middle[0] - side, look.middle[1]), centre, edge)
            for how, reach in ((3, along + half), (1, level)):
                reach = max(reach, math.dist(centre, edge))
                yield CODES[kind, how + crosses], [dimensions.towards(centre, way, reach), centre, edge], 2


def _off(shapes, look, paper):
    """How far what the program draws is from how it was, where a turned text counts too."""
    (text,) = (shape for shape in shapes if isinstance(shape, Text))
    x, y = dimensions.middle_of(text)
    turned = abs(math.sin(text.angle - look.angle)) > 0.1 or math.cos(text.angle - look.angle) < 0
    down = turned and math.sin(text.angle) < -0.99  # it can be read from the left too, but hardly any program does that
    return math.dist((x * paper, y * paper), look.middle) + (turned * TURNED + down * DOWN) * look.height
