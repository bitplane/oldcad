"""Turns a general drawing into one for MaxonCAD 2, whose lengths are all real ones in thousandths of a millimetre.

The program has lines, circles, ellipses, freehand lines, texts, points and groups of those. So a line with more corners
is a group of lines, and so are the lines of a hatching, a dimension and a symbol.
"""

import itertools
import math
import statistics
from dataclasses import replace

from oldcad.formats.maxoncad import document as raw
from oldcad.formats.maxoncad import letters, own, tables
from oldcad.formats.maxoncad.convert import GROUPS, NAMES, PROGRAM, convert
from oldcad.formats.maxoncad.document import Document, Element
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Arc, Dimension, Ellipse, Line, Lines, Marker, Text
from oldcad.shared import dimensions, native, parts
from oldcad.shared.scales import paper_for
from oldcad.shared.simplify import DOT, Limits, at_real_size, nearest_style, simplify

ROUGH = 0.02  # millimetres on paper that short lines can be from a curve
LETTERS = 3.5  # millimetres that a text is high on paper, usually
SHEETS = (1189, 841), (841, 594), (594, 420), (420, 297), (297, 210)
NARROWEST, BROADEST = 0.05, 20  # times as wide as usual
LEAN = 0.2618  # what a text says about leaning letters if it has none
BY_ITSELF = 0x20  # the look of letters that the program worked out
WIDTHS = {1: 0, 2: 2, 3: 4}  # the number of the width for a line that's a few dots wide
WORDS = {word: kind for kind, word in GROUPS.items()}
ENDS = {"": tables.NOTHING, "arrow": tables.ARROW, "bullet": tables.DOT}
SIGNS = {"cross": 2, "plus": 2, "circle": 4}


def _keeps(shape):
    return isinstance(shape, Dimension) and isinstance(shape.style, own.Made)


LIMITS = Limits(
    program=PROGRAM,
    unit="mm",
    shapes=(Line, Lines, Arc, Ellipse, Text, Marker),
    styles=None,
    dashes=1000,
    weights=tuple(range(1, 100)),
    palette=tables.COLOURS,
    paper=tables.PAPER,
    layers=1000,
    layer_name=30,
    text=250,
    letters="utf-8",
    length_of=letters.length_of,
    slants=True,
    underlines=True,
    wide_pens=True,
    wide_lines=True,
    several=True,
    groups=True,
    ends=True,
    keeps=_keeps,
    saved_views=True,
    furthest=1e9,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was. That can be a library or a
    file of version 1, but anything else is a drawing for version 2.
    """
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    original = native.given_back(original, Document)
    if before and before == replace(original, format=before.format, notes=before.notes):
        return source.data or source.to_bytes(), []
    return _Writer(original, source, before).run()


class _Writer:
    def __init__(self, original, source, before):
        self.original, self.notes = original, []
        self.paper = paper_for(original, SHEETS, SHEETS[3], LETTERS)
        self.scale = 1 if self.paper.whole else self.paper.scale
        alike = (
            before
            and not source.is_library
            and (before.unit, before.sheets, before.views) == (original.unit, original.sheets, original.views)
        )
        self.source, self.before = (source, before) if alike else (None, None)
        were = {item.id: item for item in before.objects} if alike else {}
        self.same = {item.id for item in original.objects if were.get(item.id) == item}

    def run(self):
        size = UNITS.get(self.original.unit, 1)  # millimetres in one of the drawing's units
        usual = LETTERS * self.scale / size

        def make(item):
            look = dimensions.look_of(item, usual)
            zoom = 1
            if look and dimensions.has_another_size(self.original, item):
                zoom = self.original.views[item.view].scale if self.paper.whole else 1
            return look and own.made(item, look, self.original.unit, zoom, self.notes.append)

        plain = dimensions.remade(self.original, self.same, make, placed=False)
        plain = replace(at_real_size(plain), groups=[])
        if self.same:
            plain.layer_order = []  # which the file has, and isn't lost
        self.new = new = simplify(plain, LIMITS, ROUGH * self.scale, same=self.same)
        for note in self.notes:
            new.note(note)
        made = Document()
        self.choose_layers(made)
        found = [(item.id, element) for item in new.objects if (element := self.object(item))]
        made.elements = [element for _, element in reversed(self.grouped(found))]
        self.tables(made)
        self.settings(made)
        return made.to_bytes(), new.notes

    # What's in the file besides the objects.

    def settings(self, made):
        """The scale and the saved views, and everything else that was set in the file that it's from."""
        made.scale = 1 / self.scale
        views = []
        for number, view in zip(range(10), self.new.saved_views, strict=False):
            left, bottom, right, top = view.box
            size = max((right - left) / tables.WINDOW[0], (top - bottom) / tables.WINDOW[1])
            if size > 0:
                corner = [place * tables.MICROMETRES for place in (left, bottom)]
                views.append((int(view.name) if view.name in tuple("0123456789") else number, *corner, 1 / size))
        if len(self.new.saved_views) > 10:
            self.new.note("view-lost: MaxonCAD only has room for ten saved views")
        made.views = views
        if self.source:
            made.origin = self.source.origin
            if self.source.settings and math.isclose(made.scale, self.source.scale, rel_tol=1e-9):
                made.settings = self.source.settings
                made.views = self.source.views if self.before.saved_views == self.original.saved_views else views

    def tables(self, made):
        """The pens, the fonts and the symbols that the objects need."""
        made.pens, made.fonts = {}, {1: letters.FILES[letters.STANDARD]}
        pens, fonts = {}, dict.fromkeys(made.fonts.values())
        for one in _every(made.elements):
            if one.tag != "GRP ":
                pens.setdefault(one.pen)
            if one.tag == "TEXT" and one.font:
                fonts.setdefault(one.font)
        made.pens = dict(enumerate(pens, 1))
        made.fonts = dict(enumerate(fonts, 1))
        if self.source and any(one.tag == "SYMB" for one in _every(made.elements)):
            made.libraries = self.source.libraries
            made.references = dict(
                enumerate(((place, name) for place, one in enumerate(made.libraries) for name in one.symbols), 1)
            )

    def choose_layers(self, made):
        """A record for each layer, with the one on top first."""
        new, old = self.new, {layer.number: layer for layer in self.source.layers} if self.source else {}
        was = self.before.layers if self.source else {}
        by_layer, own_colours = set(), set()
        for seen in new.walk(hidden=True):
            pen = getattr(seen.shape, "pen", None)
            if pen and seen.layer in new.layers:
                (by_layer if pen.colour.by else own_colours).add(seen.layer)
        active = False
        self.dyed = set()
        for number in self.order():
            layer = new.layers[number]
            if number in old and was.get(number) == layer:
                flags, colour, name = old[number].flags, old[number].colour, old[number].name
            else:
                flags = old[number].flags & ~raw.SHOWN if number in old else raw.CAN_CHANGE
                flags |= raw.SHOWN * bool(layer.visible)
                if number not in old:
                    flags |= raw.OWN_COLOUR * (number in by_layer and number not in own_colours)
                colour = self.ink(layer.colour, number)
                name = " ".join((layer.name or str(number)).split()).encode("latin-1", "replace")[:30]
            made.layers.append(raw.Layer(number, flags & ~raw.ACTIVE, colour, name))
            if flags & raw.OWN_COLOUR:
                self.dyed.add(number)
            active = active or flags & raw.ACTIVE and number
        active = active or next((one.number for one in made.layers if one.flags & raw.SHOWN), made.layers[0].number)
        made.layers = [
            replace(one, flags=one.flags | raw.ACTIVE) if one.number == active else one for one in made.layers
        ]
        if self.dyed & own_colours:
            new.note("colour-changed: Everything on some layers has the colour of the layer")

    def order(self):
        """The layers with the highest first, which decides what's on top before anything else does."""
        given = self.original.layer_order
        places = {number: [] for number in self.new.layers}
        for place, item in enumerate(self.new.objects):
            for one in _layers(item):
                places.setdefault(one, []).append(place)
        if given and {*given} >= {*self.new.layers}:
            return [number for number in reversed(given) if number in self.new.layers]
        height = {number: statistics.mean(found) if found else -1 for number, found in places.items()}
        return sorted(self.new.layers, key=lambda number: (-height[number], -number))

    def grouped(self, found):
        """The elements, with the members of each group of the drawing in one where the highest of them was."""
        groups, taken = [], set()
        for group in self.original.groups:
            members = {*group.members} - taken
            if len(members) > 1:
                taken |= members
                groups.append(members)
        last = {max(place for place, (number, _) in enumerate(found) if number in members): members
                for members in groups if any(number in members for number, _ in found)}  # fmt: skip
        result = []
        for place, (number, element) in enumerate(found):
            if place in last:
                inside = [one for member, one in reversed(found) if member in last[place]]
                result.append((number, _group(inside)))
            elif number not in taken:
                result.append((number, element))
        return result

    # The looks of things.

    def ink(self, colour, layer):
        """The number of a colour. They all are ones that the program has."""
        rgb = self.new.rgb(colour, layer)
        return max(tables.COLOURS.index(rgb), tables.BLACK) if rgb in tables.COLOURS else tables.BLACK

    def pen(self, pen, layer):
        number = min(range(len(tables.WIDTHS)), key=lambda place: abs(tables.WIDTHS[place] - self.width(pen)))
        if not pen.width:
            number = WIDTHS.get(pen.weight, len(tables.WIDTHS) - 1)
        elif self.width(pen) > 1.5 * tables.WIDTHS[-1]:
            self.new.note("width-changed: A line is thinner, as the widest is 1.4 mm")
        return number, self.style(pen), self.ink(pen.colour, layer)

    def width(self, pen):
        """How wide a line is, in millimetres on paper."""
        return pen.width / (1 if pen.on_paper else self.scale)

    def style(self, pen):
        """The number of the nearest type of line."""
        dashes = [length / (1 if pen.on_paper else self.scale) for length in pen.dashes] or [DOT * n for n in pen.dots]
        if not any(dashes):
            return 0
        near = nearest_style(dashes, tables.DASHES, sized=True)
        if len(near) != len(dashes) or any(abs(a - b) > 0.1 * b + 0.01 for a, b in zip(near, dashes, strict=True)):
            self.new.note("dash-changed: A line has the nearest style that the program has")
        return tables.DASHES.index(near)

    # Objects.

    def object(self, item, layer=None):
        """The element for an object, which is a group if there are several things in it. None if it's nothing."""
        if item.id in self.same:
            return item.source
        layer = layer if item.layer is None else item.layer
        found, left = [], iter(item.shapes)
        for shape in left:
            if _keeps(shape):
                found.append(self.dimension(shape, left, layer))
                continue
            found += self.shape(shape, layer if shape.layer is None else shape.layer, item.word)
        found += [element for child in item.children if (element := self.object(child, layer))]
        return found[0] if len(found) == 1 else _group(found[::-1]) if found else None

    def shape(self, shape, layer, word=""):
        layer = layer if layer in self.new.layers else min(self.new.layers)
        if isinstance(shape, Text):
            return self.text(shape, layer)
        if isinstance(shape, Marker):
            kind = SIGNS.get(shape.kind, 1)
            return [Element("POIN", layer, (0, 0, tables.BLACK), _whole(point), kind) for point in shape.places]
        pen = self.pen(shape.pen, layer)
        if any(getattr(shape, "ends", ())):
            return self.arrows(shape, layer, pen)
        if isinstance(shape, Lines):
            lines = [line for points in shape.lines for line in self.lines(points, layer, pen)]
            return [_group(lines, raw.HATCH)] if len(lines) > 1 else lines
        if isinstance(shape, (Arc, Ellipse)):
            return self.round(shape, layer, pen)
        points = [*shape.places, shape.places[0]] if shape.closed and len(shape.places) > 2 else shape.places
        if word == NAMES["POLY"] and len(points) > 1:
            places = [_whole(point) for point in points]
            steps = [b - a for one, other in itertools.pairwise(places) for a, b in zip(one, other, strict=True)]
            return [Element("POLY", layer, pen, (*places[0], *steps))]
        lines = self.lines(points, layer, pen)
        kind = WORDS.get(word, raw.CHAIN)
        kind = raw.CHAIN if kind in (raw.USER, raw.HATCH) or kind == raw.BOX and len(lines) != 4 else kind
        return [_group(lines, kind)] if len(lines) > 1 else lines

    def lines(self, points, layer, pen):
        places = [place for place, _ in itertools.groupby(map(_whole, points))]
        places = places * 2 if len(places) == 1 else places
        return [Element("LINE", layer, pen, (*a, *b)) for a, b in itertools.pairwise(places)]

    def arrows(self, shape, layer, pen):
        """Something with arrows or dots at its ends, which only a line of a dimension can have."""
        kinds = [ENDS[end] for end in shape.ends]
        sizes = [size or parts.ARROW[0] * self.scale for size in shape.end_sizes]
        size = max((size for size, end in zip(sizes, shape.ends, strict=True) if end == "arrow"), default=sizes[0])
        size = max(1, round(size * tables.MICROMETRES))
        if isinstance(shape, Arc):
            ways = [shape.start, shape.end]
            if ways[1] < ways[0]:
                ways, kinds = ways[::-1], kinds[::-1]
            ways = [way % math.tau for way in ways] * 2
            numbers = *_whole(shape.centre), float(round(shape.radius * tables.MICROMETRES)), *ways
            return [Element("MARC", layer, pen, numbers, kinds[0] | kinds[1] << 4, size)]
        lines = self.lines(shape.places, layer, pen)
        for place, kind in ((0, kinds[0]), (-1, kinds[1] << 4)):
            one = lines[place]
            other = tables.NOTHING << 4 if place == 0 else tables.NOTHING
            if one.tag == "LINE":
                lines[place] = replace(one, tag="MLIN", numbers=one.numbers * 2, kind=kind | other, size=size)
            else:
                lines[place] = replace(one, kind=one.kind & 15 | kind)
        return [_group(lines)] if len(lines) > 1 else lines

    def round(self, shape, layer, pen):
        start, end = sorted((shape.start, shape.end))
        ends = () if end - start >= math.tau * (1 - 1e-9) else (start % math.tau, end % math.tau)
        place = _whole(shape.centre)
        if isinstance(shape, Arc):
            radii, turn = [shape.radius], 0
        else:
            radii, turn = shape.radii, shape.angle % math.tau
        radii = [float(round(abs(radius) * tables.MICROMETRES)) for radius in radii]
        if not all(radii) or start == end:
            return []
        if len(radii) == 1:
            return [Element("CARC" if ends else "CIRC", layer, pen, (*place, *radii, *ends))]
        if turn:
            return [Element("REAC" if ends else "RELL", layer, pen, (*place, *radii, turn, *ends))]
        return [Element("EARC" if ends else "ELLP", layer, pen, (*place, *radii, *ends))]

    def text(self, shape, layer, number=""):
        """A text. `number` is the part of it that the program works out."""
        if not shape.text.strip() or not shape.height > 0:
            return []
        name = letters.font_for(shape.font, shape.proportional)
        grid, (code, whole) = letters.grid_of(name), letters.coded(shape.text, name)
        if not whole:
            self.new.note("text-lost: MaxonCAD doesn't have some of the letters")
        size, lean = shape.height / grid.height / grid.up, shape.slant
        _, long = letters.pieces(code, b"", name)
        trim = (2 * grid.left + grid.gap) * grid.across
        natural = max(long - trim, grid.step * grid.across / 2) * size
        if shape.length:
            wide = shape.length / natural
        elif shape.font in letters.FILES:
            wide = shape.width / (grid.step * grid.across * size)
        else:
            wide = letters.length_of(shape.text) * shape.width / natural
        wide = min(max(wide, NARROWEST), BROADEST) if wide > 0 else 1
        align = {"left": raw.LEFT, "centre": raw.CENTRE, "right": raw.RIGHT}[shape.align]
        over = {"left": grid.left, "centre": -grid.gap / 2, "right": -grid.gap - grid.left}[shape.align]
        up = grid.base * grid.up * size
        over = over * grid.across * size * wide + up * math.tan(lean)
        cos, sin = math.cos(shape.angle), math.sin(shape.angle)
        x, y = shape.position[0] - over * cos + up * sin, shape.position[1] - over * sin - up * cos
        look = raw.UNDERLINED * shape.underlined | raw.ITALIC * bool(lean) or raw.PLAIN
        looks = bytearray([look]) * len(code)
        start = code.find(number.encode("latin-1")) if number else -1
        if start >= 0 and look == raw.PLAIN:
            end = start + len(number)
            end += code[end : end + 1] == b"\xb0"
            looks[start:end] = bytes([BY_ITSELF]) * (end - start)
        numbers = (
            *_whole((x, y)),
            float(max(1, round(size * tables.MICROMETRES))),
            wide,
            shape.angle % math.tau,
            lean or LEAN,
        )
        pen = 0, 0, self.ink(shape.pen.colour, layer)
        if shape.pen.width or shape.pen.weight > 1:
            pen = self.pen(replace(shape.pen, dashes=(), dots=()), layer)
        return [Element("TEXT", layer, pen, numbers, align, text=code, looks=bytes(looks), font=letters.file_of(name))]

    def dimension(self, shape, others, layer):
        """One of the program's own, whose lines come after it, and then its text."""
        layer = layer if shape.layer is None else shape.layer
        layer = layer if layer in self.new.layers else min(self.new.layers)
        ours = shape.style
        pen = self.pen(shape.pen, layer)
        *places, size = shape.places
        size = max(1, round(math.dist(places[0], size) * tables.MICROMETRES))
        if ours.kind == raw.ANGLE:
            centre, a, b, *ends = places
            radius = float(round(math.dist(centre, a) * tables.MICROMETRES))
            ways = [dimensions.way_to(centre, place) % math.tau for place in (*ends, a, b)]
            line = Element("MARC", layer, pen, (*_whole(centre), radius, *ways), ours.ends, size)
            measure = replace(ours.measure, first=(0, 0), second=(0, 0))
        else:
            first, second, a, b, *ends = map(_whole, places)
            line = Element("MLIN", layer, pen, (*ends[0], *ends[1], *a, *b), ours.ends, size)
            measure = replace(ours.measure, first=first, second=second)
        members = [line]
        for one in others:
            if isinstance(one, Text):
                members += self.text(one, layer, ours.number)
                break
            if isinstance(one, Line):
                members += self.lines(one.points, layer, self.pen(one.pen, layer))
        return replace(_group(members, ours.kind), measure=measure)


def _whole(point):
    """A place in the file's own unit."""
    return tuple(float(round(value * tables.MICROMETRES)) for value in point[:2])


def _group(members, kind=raw.USER):
    return Element("GRP ", kind=kind, members=tuple(members))


def _every(elements):
    for one in elements:
        yield one
        yield from _every(one.members)


def _layers(item):
    """The layers of whatever is in an object."""
    found = {shape.layer for shape in item.shapes if shape.layer is not None}
    found |= {item.layer} - {None}
    return found.union(*map(_layers, item.children))
