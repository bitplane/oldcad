"""Makes TigerCad's own dimensions from another program's.

It works out the number itself, to three decimals, and only words after that can be added. How tall the text is and how
long the arrows are is one size for a whole drawing.
"""

import math
from collections import Counter
from dataclasses import replace

from oldcad.formats.tigercad import dimensions as ours
from oldcad.formats.tigercad import tables
from oldcad.model.shapes import Dimension, Pen, named
from oldcad.shared import dimensions
from oldcad.shared.dimensions import DIAMETER, RADIUS

LETTERS = 2.5  # millimetres on paper, for a dimension that doesn't say how tall its text is
FAR = 1.5  # how many times taller than the others a text can be
DECIMALS = 3
SIGNS = {RADIUS: ("R", ""), DIAMETER: ("Ø", "")}


def remade(original, same, millimetre, arrow=0):
    """A drawing with this program's dimensions. `arrow` is the size that its file already has, if there is one."""
    usual, heights = LETTERS * millimetre, Counter()

    def words(item):
        shape = item.shapes[0]
        if isinstance(shape.style, ours.Style) or dimensions.has_another_size(original, item):
            return None, None
        look = dimensions.look_of(item, usual, one_arm=True)
        return look, look and _added(look)

    def see(item):
        look, added = words(item)
        if added is not None:
            heights[float(f"{look.height:.9g}")] += 1

    def make(item):
        if isinstance(item.shapes[0].style, ours.Style):
            return item
        look, added = words(item)
        if added is None or not 1 / FAR < look.height / tables.CAPITAL / arrow < FAR:
            return None
        return _made(item, look, added, arrow)

    dimensions.remade(original, same, see)
    if not heights:
        return original
    arrow = arrow or heights.most_common(1)[0][0] / tables.CAPITAL
    return dimensions.remade(original, same, make)


def _added(look):
    """The words after the number, or None if the program would write something else."""
    measure, said = look.measure, look.text.strip()
    found = dimensions.reading(said, measure)
    if not found or "/" in found.number or "\n" in said:
        return None
    angle = not look.straight and measure.type not in SIGNS
    value = math.degrees(measure.value) if angle else measure.value
    places = dimensions.places_of(found.number)
    shown, number = ours.number(value), float(found.number.replace(",", "."))
    if found.before.strip() not in SIGNS.get(measure.type, ("",)):
        return None
    if abs(float(shown) - number) > (0.51 * 10**-DECIMALS if places > DECIMALS else 1e-9):
        return None
    after = found.after.strip()
    if angle:
        after = after.removeprefix("°").strip()
    elif measure.type == DIAMETER:
        after = after.removeprefix("DIA.").strip()  # which the program puts there itself
    added = after.encode("cp1252", "replace")
    return after if added.decode("cp1252") == after and len(added) <= tables.LONGEST else None


def _made(item, look, added, arrow):
    measure, radius = look.measure, 0
    a, b = measure.tips
    if look.straight:
        first, second = (measure.points[code][:2] for code in (13, 14))
        way = math.atan2(b[1] - a[1], b[0] - a[0])
        label = _start(look, way)
        # The program draws the line through the start of the text, and the text over it.
        along, _ = dimensions.beside(label, a, b)
        label = dimensions.towards(a, way, along)
        kind, points = "linear", [first, second, label, dimensions.towards(first, way, math.dist(a, b))]
    elif measure.type in SIGNS:
        whole = measure.type == DIAMETER
        kind, centre = "diameter" if whole else "radius", ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) if whole else a
        radius, way = math.dist(centre, b), math.atan2(b[1] - centre[1], b[0] - centre[0])
        along, _ = dimensions.beside(look.middle, centre, b)
        # The text starts at its label, and goes back to the centre from there if it'd be upside down otherwise.
        half = look.length / 2 * (1 if math.cos(way) > -1e-9 else -1)
        outside = along > radius
        along = max(along - half, radius * (1 + 1e-6)) if outside else max(along - half, 0)
        points = [centre, dimensions.towards(centre, way, along), *_whole(centre, radius)]
    else:
        centre, start, end = measure.arc
        kind, radius = "angle", math.dist(centre, measure.on)
        middle = math.atan2(look.middle[1] - centre[1], look.middle[0] - centre[0])
        points = [centre, *(dimensions.towards(centre, angle, radius) for angle in (middle, start, end))]
    style = ours.Style(arrow, added)
    pen = Pen(tables.WEIGHTS[0], colour=ours.COLOUR)
    made = Dimension(kind, named(ours.ROLES[kind], points), radius, pen=pen, style=style, layer=item.shapes[0].layer)
    return replace(item, shapes=[made], drawn=None)


def _whole(centre, radius):
    return [(centre[0] + radius, centre[1])] * 2


def _start(look, way):
    """Where a text that goes along a line starts, as the program never turns it the other way."""
    readable = math.remainder(way, math.pi)
    readable = math.pi / 2 if math.isclose(readable, -math.pi / 2, abs_tol=1e-9) else readable
    return dimensions.towards(look.middle, readable, -look.length / 2)
