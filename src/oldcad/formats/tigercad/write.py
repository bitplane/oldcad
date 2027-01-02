"""Turns a general drawing into a TigerCad file."""

import itertools
import math
import struct
from collections import Counter

from oldcad.formats.tigercad import dimensions, own, tables
from oldcad.formats.tigercad import document as raw
from oldcad.formats.tigercad.convert import convert, hatching
from oldcad.formats.tigercad.document import Document, Element
from oldcad.model.shapes import Arc, Area, Dimension, Line, Outline, Pen, Text
from oldcad.shared import curves, native, ruling
from oldcad.shared.extent import millimetre
from oldcad.shared.simplify import Limits, at_real_size, simplify


def _keeps(thing):
    if isinstance(thing, Dimension):
        return isinstance(thing.style, dimensions.Style)
    return isinstance(thing, Outline) and all(isinstance(part, (Arc, Line)) for part in thing.parts)


LIMITS = Limits(
    program="TigerCad",
    unit="",  # it doesn't have any
    says_unit=False,
    shapes=(Arc, Area, Line, Text),
    styles=tables.STYLES,
    in_dots=True,
    weights=tables.WEIGHTS,
    fills=tuple(map(hatching, tables.HATCH_ANGLES)),
    layers=65535,  # it doesn't have any, so these only last until each shape has its colour
    layer_name=0,
    hides_layers=False,
    text=tables.LONGEST,
    letters="cp1252",
    aligns=("left",),
    length_of=tables.length_of,
    points=1 << 40,
    ends=True,
    several=True,
    furthest=raw.FURTHEST,
    keeps=_keeps,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was. The
    file keeps the number of the trial version that it came from, and a new one has none.
    """
    original = native.given_back(original, Document)
    source, same = original.source if isinstance(original.source, Document) else None, []
    if source:
        before = convert(source, tolerant=True)
        if before == original:
            return source.to_bytes(), []
        were = {item.id: item for item in before.objects}
        same = [item.id for item in original.objects if were.get(item.id) == item]
    real = at_real_size(original)
    plain = own.remade(real, same, millimetre(real), source.arrow if source and same else 0)
    new = simplify(plain, LIMITS, same=same)
    layers = {item.layer if shape.layer is None else shape.layer for item in new.objects for shape in item.shapes}
    if len(layers) > 1:
        new.note("layer-lost: TigerCad doesn't have layers")
    if not source:
        new.note(
            "file-info: A free trial of TigerCad only opens drawings that it made itself, so it won't open this one"
        )
    return _Writer(new, original.paper, source).document(same).to_bytes(), new.notes


class _Writer:
    def __init__(self, new, paper, source):
        self.new = new
        self.paper = paper  # that it was drawn for
        self.source = source
        self.sizes = {"arrow": Counter(), "bullet": Counter()}

    def document(self, same):
        elements = []
        for item in self.new.objects:
            elements += [item.source] if item.id in same else self.elements(item)
        # The file has all the lines first, then the arcs, texts and dimensions.
        elements.sort(key=lambda element: element.kind)
        used = {
            tables.ENDS[number]
            for element in elements
            if element.kind in (raw.LINE, raw.ARC)
            for number in element.look[1:3]
            if number < len(tables.ENDS)
        }
        if any(element.kind == raw.DIMENSION for element in elements):
            used.add("arrow")
        old = self.source or Document()
        arrow = self.size("arrow", old.arrow, same, used, elements)
        bullet = self.size("bullet", old.bullet, same, used, elements)
        return Document(arrow, bullet, old.trial, elements)

    def size(self, name, old, same, used, elements):
        """The one size for every arrow or bullet in the drawing."""
        found = self.sizes[name]
        if name not in used:
            return old
        size = old
        if old <= 0 or found and not same and old not in found:
            size = found.most_common(1)[0][0] if found else _width(elements) * tables.USUAL_ARROW
        if any(not math.isclose(size, other, rel_tol=1e-6) for other in found):
            self.new.note(f"scale-changed: Every {name} in a drawing has the same size")
        return size

    def elements(self, item):
        """The elements for an object that's been cut down to the shapes that there are."""
        found, areas = [], []
        for shape in item.shapes:
            layer = item.layer if shape.layer is None else shape.layer
            if isinstance(shape, Area):
                areas.append((shape, layer))
            elif isinstance(shape, Text):
                found += self.text(shape, layer)
            elif isinstance(shape, Dimension):
                found.append(self.dimension(shape))
            else:
                found += self.strokes(shape, shape.pen, layer)
        for shape, layer in areas:
            found += self.region(shape, layer, found)
        return found

    def colour(self, colour, layer):
        rgb = self.new.rgb(colour, layer)
        if rgb is None:
            return tables.NUMBERS[0]
        rgb = tuple(rgb)
        if rgb == tables.PAPER != self.paper:
            self.new.note("colour-changed: Something has another colour, because the paper does")
            rgb = tables.BLACK
        elif rgb == self.paper:
            rgb = tables.PAPER
        if rgb in tables.PALETTE:
            return tables.NUMBERS[tables.PALETTE.index(rgb)]
        return rgb[0] | rgb[1] << 8 | rgb[2] << 16

    def strokes(self, shape, pen, layer):
        """An element for each side of a line, arc or outline."""
        colour = self.colour(pen.colour, layer)
        dashes = tables.STYLES.index(pen.dots) if pen.dots in tables.STYLES else 0
        weight = tables.WEIGHTS.index(pen.weight) if pen.weight in tables.WEIGHTS else tables.STANDARD
        found = []
        sides = list(_sides(shape))
        ends, sizes = getattr(shape, "ends", ("", "")), getattr(shape, "end_sizes", (0, 0))
        if isinstance(shape, Arc) and shape.end < shape.start:
            ends, sizes = ends[::-1], sizes[::-1]
        for number, (kind, values) in enumerate(sides):
            on = [ends[0] if not number else "", ends[1] if number == len(sides) - 1 else ""]
            for place, (end, size) in enumerate(zip(on, sizes, strict=True)):
                if end and end not in tables.ENDS:
                    self.new.note("line-changed: A line has the nearest end there is")
                    on[place] = end = "arrow"
                if end and size:
                    thick = end == "arrow" and weight == len(tables.WEIGHTS) - 1
                    self.sizes[end][size / tables.THICK_ARROW if thick else size] += 1
            look = dashes, *map(tables.ENDS.index, on), weight
            found.append(Element(_start(kind, colour, look), struct.pack(f"<{len(values)}d", *values)))
        return found

    def region(self, area, layer, drawn):
        """Hatch an area. One of the lines around it has to own it, and what's returned are any that weren't there."""
        edge = area.boundaries[0]
        if isinstance(edge, list):
            edge = Line(edge, area.pen, closed=not area.open or not area.pen)
        sides = list(_sides(edge, halves=True))
        if len(sides) < 2:
            return []
        found = []
        owner, place = _owner(drawn, sides)
        if owner is None:
            pen = area.pen or Pen(colour=area.fill.colour)
            shown = sides if area.pen else sides[-1:]
            if not area.pen:
                self.new.note("fill-changed: One of the lines around a hatched area shows")
            for kind, values in shown:
                part = Line([values[:2], values[2:]], pen)
                if kind == raw.ARC:
                    part = Arc(values[:2], values[2], values[3], values[3] + values[4], pen)
                found += self.strokes(part, pen, layer)
            owner, place = found[-1], len(sides) - 1
        colour, look = owner.colour, (0, 0, 0, tables.STANDARD)
        for kind, values in sides[place:] + sides[:place]:
            start = _start(kind + 1, colour, look)
            owner.boundary.append(Element(start, struct.pack(f"<{len(values)}d", *values)))
        angle = ruling.pairs(area.fill)[0][0]
        way = next(way for way, turn in tables.HATCH_ANGLES.items() if turn == angle)
        owner.start = _start(owner.kind, colour, owner.look, way, len(sides))
        return found

    def text(self, shape, layer):
        if not shape.text.strip() or not shape.height:
            return []
        # The letters can't be squeezed, so a narrower text has to be smaller to fit.
        height, usual = shape.height, tables.width_of(shape.height)
        if shape.width < usual * (1 - 1e-6):
            height *= shape.width / usual
            self.new.note("text-changed: A text is smaller, as the letters are wider")
        height /= tables.CAPITAL
        down = tables.BELOW * height
        x, y = shape.position[0] + math.sin(shape.angle) * down, shape.position[1] - math.cos(shape.angle) * down
        text = shape.text.encode("cp1252", "replace")
        body = struct.pack("<4dI", x, y, shape.angle % math.tau, height, len(text)) + text
        colour = self.colour(shape.pen.colour, layer)
        return [Element(_start(raw.TEXT, colour, (0, 0, 0, tables.STANDARD)), body)]

    def dimension(self, shape):
        points, style = shape.places, shape.style
        look = 0, 0, 0, tables.STANDARD
        direction, line, arc = 0, (0, 0, 1, 1), (0, 0, 1, 0, math.tau)
        label = points[1]
        if shape.kind == "linear":
            a, b, label, way = points
            direction, line = math.atan2(way[1] - a[1], way[0] - a[0]) % math.tau, (*a, *b)
        else:
            # The arc of an angle goes through its label.
            radius = math.dist(points[0], label) if shape.kind == "angle" else shape.radius
            arc = *points[0], radius, *dimensions.turn_of(points)
        self.sizes["arrow"][style.arrow] += 1
        added = style.added.encode("cp1252", "replace")
        part = _start(raw.LINE, 0, look)[4:]
        body = struct.pack("<I2dI", dimensions.KINDS.index(shape.kind), *label, len(added)) + added
        body += struct.pack("<d", direction) + part + struct.pack("<4d", *line) + part + struct.pack("<5d", *arc)
        return Element(_start(raw.DIMENSION, tables.NUMBERS[tables.PALETTE.index(tables.MEASURES)], look), body)


def _start(kind, colour, look, hatch=0, count=0):
    return raw.START.pack(kind, colour, *look, bool(count), hatch, count)


def _sides(shape, halves=False):
    """The kind and numbers of each side. A whole circle can be two halves, as the program does for a region."""
    if isinstance(shape, Outline):
        size = 0
        for part in shape.parts:
            for side in _sides(part, halves):
                size = max(size, *map(abs, side[1][:4]))
                yield side
        ends = [curves.flatten(part, math.inf)[place] for part, place in ((shape.parts[-1], -1), (shape.parts[0], 0))]
        if shape.closed and math.dist(*ends) > 1e-9 * size:
            yield raw.LINE, (*ends[0][:2], *ends[1][:2])
        return
    if isinstance(shape, Line):
        points = curves.flatten(shape, 0)
        for a, b in itertools.pairwise(points):
            yield raw.LINE, (*a[:2], *b[:2])
        return
    start, turn = min(shape.start, shape.end), min(math.tau, abs(shape.end - shape.start))
    if turn >= math.tau * (1 - 1e-9):
        turn = math.tau
        if halves:
            for more in (0, math.pi):
                yield raw.ARC, (*shape.centre[:2], shape.radius, (start + more) % math.tau, math.pi)
            return
    yield raw.ARC, (*shape.centre[:2], shape.radius, start % math.tau, turn)


def _owner(elements, sides):
    """The first element that's one of the sides of a region and hasn't got one already, and which side it is."""
    places = {}
    for place, (kind, values) in enumerate(sides):
        places.setdefault((kind, values), place)
        if kind == raw.LINE:
            places.setdefault((kind, values[2:] + values[:2]), place)
    for element in elements:
        if element.kind in (raw.LINE, raw.ARC) and not element.boundary:
            place = places.get((element.kind, element.numbers()))
            if place is not None:
                return element, place
    return None, 0


def _width(elements):
    """How wide everything is that's drawn."""
    xs = [0] if not elements else []
    for element in elements:
        if element.kind == raw.DIMENSION:
            xs.append(element.numbers(4, 1)[0])
            continue
        values = element.numbers(0, 4)
        reach = values[2] if element.kind == raw.ARC else 0
        xs += [values[0] - reach, values[0] + reach]
        if element.kind == raw.LINE:
            xs.append(values[2])
    return max(xs) - min(xs) or 1
