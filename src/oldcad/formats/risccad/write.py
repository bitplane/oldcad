"""Turns a general drawing into a RiscCAD file."""

import itertools
import math
import struct
from collections import Counter
from dataclasses import replace
from fractions import Fraction

from oldcad.errors import FormatError
from oldcad.formats.risccad import dimensions, labels, tables
from oldcad.formats.risccad import document as raw
from oldcad.formats.risccad.convert import convert, dimension_of, pointer_of, symbol_shapes
from oldcad.formats.risccad.document import Document, Record
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Area, Dimension, Line, Marker, Reference, Text
from oldcad.shared import native
from oldcad.shared.extent import around, millimetre
from oldcad.shared.fonts import risccad
from oldcad.shared.simplify import Limits, nearest_style, simplify, with_a_view

FURTHEST = 2.1e6  # millimetres, where the numbers in the file end
THICKEST = 255  # tenths of a millimetre
LONGEST_TEXT = 84  # letters, as many as the program lets you type
DOT = 25.4 / 72  # the usual size of one, in millimetres
SHEETS = ((210, 297), (297, 420), (420, 594), (594, 841), (841, 1189))
USUAL_SHEET = 1  # in the list above
MARGIN = 0.8  # of the sheet to use
TOLERANCE = 0.01  # millimetres on the paper that a curve can be off by
DEEPEST = 50  # groups in groups
SCALES = (
    "What's in a view is the size that it is on the sheet",
    "scales, and everything is at its real size now",
)
NUMBERS = {symbol.name: number for number, symbol in tables.SYMBOLS.items()}


def _keeps(thing):
    if isinstance(thing, Dimension):
        return isinstance(thing.style, labels.Style)
    if isinstance(thing, Reference):
        return thing.name in NUMBERS
    return isinstance(thing, Arc)


LIMITS = Limits(
    program="RiscCAD",
    unit="mm",
    shapes=(Arc, Line, Marker, Text),
    styles=tables.STYLES,
    dashes=max(map(len, tables.STYLES)),
    weights=tuple(range(1, round(THICKEST / 10 / DOT))),
    wide_pens=True,
    wide_lines=True,
    palette=tables.COLOURS,
    layers=tables.LAYERS,
    first_layer=0,
    layer_name=tables.LAYER_NAME,
    text=LONGEST_TEXT,
    letters="latin-1",
    length_of=lambda text: labels.length_of(text, risccad.GRID) / risccad.LETTER,
    slants=(0, tables.SLANT),
    underlines=True,
    several=True,
    groups=True,
    furthest=FURTHEST,
    keeps=_keeps,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was.
    """
    original = native.given_back(original, Document)
    source, same, before = original.source, [], None
    if isinstance(source, Document):
        before = convert(source, tolerant=True)
        if before == original:
            return source.to_bytes(), []
        settings = ("unit", "sheets", "views")
        as_it_was = source.is_whole and all(getattr(before, name) == getattr(original, name) for name in settings)
        if as_it_was and set(original.layers) <= set(range(tables.LAYERS)):
            were = {item.id: item for item in before.everything()}
            same = [item.id for item in original.everything() if were.get(item.id) == item]
    original = original if before else with_a_view(original)
    placed = original if original.front else _on_a_sheet(original)
    view = _only_view(placed)
    unit = source.unit if before and before.unit == original.unit else tables.MICROMETRES[_unit_of(original, view)]
    placed = dimensions.remade(placed, same, millimetre(placed), unit)
    new = simplify(placed, LIMITS, TOLERANCE, same=same)
    if view:
        new.notes = [note for note in new.notes if not note.text.endswith(SCALES)]
    writer = _Writer(placed, new, view, before if before and source.is_whole else None, same)
    return writer.run().to_bytes(), new.notes


def _on_a_sheet(original):
    """The same drawing at a round scale on a sheet that's big enough for it."""
    scales = {layer.scale for layer in original.layers.values()} | {item.scale for item in original.objects}
    scales.discard(None)
    # The scales are left out here, to see how big everything is.
    views = {
        number: replace(view, scale=1, origin=(0, 0), corner=(0, 0), size=None)
        for number, view in original.views.items()
    }
    layers = {number: replace(layer, scale=None) for number, layer in original.layers.items()}
    plain = replace(original, views=views, layers=layers)
    left, bottom, right, top = around(original)
    size = right - left, top - bottom
    wide = size[0] >= size[1]
    long, short = max(size) or 1, min(size)
    scale = scales.pop() if len(scales) == 1 else None
    fits = [sheet for sheet in SHEETS if scale and max(long / sheet[1], short / sheet[0]) <= scale]
    sheet = fits[0] if fits else SHEETS[USUAL_SHEET]
    if not fits:
        scale = _round_scale(max(long / sheet[1], short / sheet[0]) / MARGIN)
    paper = sheet[::-1] if wide else sheet
    middle = (left + right) / 2, (bottom + top) / 2
    corner = tuple(length / 2 - place / scale for length, place in zip(paper, middle, strict=True))
    views = {number: replace(view, scale=scale, corner=corner) for number, view in views.items()}
    number = max(views, default=0) + 1
    views[number] = drawing.View(scale=scale, corner=corner)
    objects = [replace(item, view=number, scale=None) if item.view is None else item for item in original.objects]
    return replace(plain, objects=objects, views=views, sheets=[drawing.Sheet("", paper, "mm")])


def _round_scale(least):
    """The first of 1:1, 1:2, 1:5, 1:10 and so on that's no less than this. It can be bigger than life too."""
    if least > 1:
        return next(size for size in _round_sizes() if size >= least)
    return 1 / max((size for size in itertools.takewhile(lambda size: size <= 1 / least, _round_sizes())), default=1)


def _round_sizes():
    return (size * 10**power for power in range(300) for size in (1, 2, 5))


def _only_view(placed):
    """The view that everything is in, if there's just one scale and one place for it all."""
    used = {item.view for item in placed.objects}
    found = [placed.views.get(number) for number in used]
    if not all(found) or any(item.scale for item in placed.everything()):
        return None
    if len({(view.scale, view.origin, view.corner, view.unit) for view in found}) != 1:
        return None
    return found[0]


class _Writer:
    def __init__(self, original, new, view, before, same):
        self.original, self.new, self.view, self.same = original, new, view, set(same)
        self.source = before.source if before else None
        self.old_layers = self.source.layers if before else {}
        self.scale, self.unit = 1, "mm"
        # A reference has no pen, but what's drawn for it does.
        self.symbol_pens = {
            item.id: next((part.pen for part in item.picture if getattr(part, "pen", None)), None)
            for item in original.everything()
            if any(isinstance(shape, Reference) for shape in item.shapes)
        }
        self.head = self.header()

    def run(self):
        self.share_layers()
        records = [record for item in self.new.objects for record in self.records(item)]
        self.write_layers()
        tail = self.source.tail if self.source and self.source.tail else None
        current = self.head[raw.CURRENT_LAYER]
        return Document(raw.DRAWING, bytes(self.head), records, tail or bytes((raw.END, current, 0, 0)))

    # The header

    def header(self):
        head = bytearray(self.source.head if self.source else _empty_head())
        sheet = self.original.front
        size = [round(length * drawing.UNITS[sheet.unit] * 1000) for length in sheet.size]
        if not all(0 < length < 2**31 for length in size):
            raise FormatError("The sheet is too big for RiscCAD")
        if not self.source or tuple(size) != self.source.paper:
            upright = size[0] < size[1]
            head[raw.UPRIGHT] = upright
            struct.pack_into("<2I", head, raw.PAPER, *(size[::-1] if upright else size))
        colour = tables.COLOURS.index(_nearest_colour(self.original.paper))
        if colour != head[raw.PAPER_COLOUR] & 15:
            head[raw.PAPER_COLOUR] = colour
        if tables.COLOURS[colour] != self.original.paper:
            self.new.note("colour-changed: The paper has the nearest colour there is")
        unit = (self.view and self.view.unit) or self.original.unit
        self.unit = _unit_of(self.original, self.view)
        if unit in drawing.UNITS and self.unit != unit:
            self.new.note(f"unit-changed: RiscCAD doesn't have {unit}, so its lengths are shown in {self.unit}")
        if self.source and self.original.unit == self.source_unit():
            # It can be one of the user's own, which the drawing has no name for.
            micrometres = self.source.unit
        else:
            micrometres = tables.MICROMETRES[self.unit]
        struct.pack_into("<I", head, raw.UNIT, micrometres)
        if not self.view:
            if not self.source:
                return head
            struct.pack_into("<2I", head, raw.SCALE, 1, 1)
            struct.pack_into("<2i", head, raw.ORIGIN, 0, 0)
            return head
        self.scale = self.view.scale
        if not self.source or not math.isclose(self.scale, self.source.scale[1] / self.source.scale[0]):
            scale = Fraction(self.scale).limit_denominator(1000) or Fraction(1, max(1, round(1 / self.scale)))
            if scale.numerator >= 2**31:
                raise FormatError("The scale is too small for RiscCAD")
            if not math.isclose(scale, self.scale, rel_tol=1e-6):
                self.new.note("scale-changed: The scale is the nearest that has whole numbers")
            struct.pack_into("<2I", head, raw.SCALE, scale.denominator, scale.numerator)
        real, on_sheet = drawing.UNITS.get(unit, 1), drawing.UNITS[sheet.unit]
        origin = [
            round((start * real / self.scale + corner * on_sheet) * 1000)
            for start, corner in zip(self.view.origin, self.view.corner, strict=True)
        ]
        if all(abs(value) < 2**31 for value in origin):
            struct.pack_into("<2i", head, raw.ORIGIN, *origin)
        else:
            self.new.note("place-changed: The origin is somewhere else, as it's too far away")
        return head

    def source_unit(self):
        units = {size: name for name, size in tables.MICROMETRES.items()}
        return units.get(self.source.unit, "mm")

    # The layers, which are what give everything its colour, thickness and style

    def own_look(self, layer):
        """How a layer in the file looks."""
        found = self.old_layers.get(layer)
        return (found.thickness, found.style) if found else None

    def look(self, shape, layer, item):
        """The colour, thickness and style of a shape, or None if it can have any."""
        pen = self.symbol_pens.get(item.id) if isinstance(shape, Reference) else getattr(shape, "pen", None)
        if pen is None:
            return None
        colour = pen.colour if pen.colour.number is not None else self.new.layers[layer].colour
        thickness = round((pen.width or (pen.weight * DOT if pen.weight > 1 else 0)) * 10)
        style = 0
        if pen.dashes:
            near = nearest_style(pen.dashes, tables.STYLES, sized=True)
            style = tables.STYLES.index(near)
            if not all(
                math.isclose(a, b, rel_tol=1e-3) for a, b in itertools.zip_longest(pen.dashes, near, fillvalue=0)
            ):
                self.new.note("dash-changed: A line has the nearest style there is")
        found = self.old_layers.get(layer)
        if found:
            # With the styles or thicknesses turned off, what's in the layer still counts.
            thickness = found.thickness if not thickness and not self.head[raw.WEIGHTS_SHOWN] else thickness
            style = found.style if not style and not self.head[raw.STYLES_SHOWN] else style
        if thickness > THICKEST:
            self.new.note("width-changed: A line is thinner, as it can't be that thick")
        return colour.number or 0, min(thickness, THICKEST), style

    def share_layers(self):
        """Give each layer the look that most of what's on it has, and find others for the rest."""
        counts = {number: Counter() for number in self.new.layers}
        kept, used = set(), set()
        for item in self.new.everything():
            if item.id in self.same:
                every = [item.source, *_members(item.source)]
                kept.update(record.layer for record in every)
                continue
            for shape in item.shapes:
                layer = self.layer_of(shape, item)
                used.add(layer)
                if look := self.look(shape, layer, item):
                    counts[layer][look] += 1
        self.looks, self.places = {}, {}
        for number, layer in self.new.layers.items():
            colour, own = layer.colour.number or 0, self.own_look(number)
            if own and (number in kept or not counts[number] or (colour, *own) in counts[number]):
                self.looks[number] = colour, *own
            elif counts[number]:
                self.looks[number] = counts[number].most_common(1)[0][0]
        taken = kept | used
        self.names = {}
        free = [number for number in range(tables.LAYERS) if number not in taken and number not in self.new.layers]
        free += [number for number in self.new.layers if number not in taken]
        for number, looks in counts.items():
            for look, _ in looks.most_common():
                if self.looks[number] == look:
                    self.places[number, look] = number
                    continue
                alike = [other for (first, one), other in self.places.items() if first == number]
                if not free:
                    near = min([number, *alike], key=lambda other: _looks_apart(self.looks[other], look))
                    self.places[number, look] = near
                    self.new.note(
                        "layer-changed: There's no layer left for some of the colours, thicknesses and styles"
                    )
                    continue
                self.new.note(
                    "layer-changed: A layer was split, because each can only have one colour, thickness and style"
                )
                place = free.pop(0)
                end = f"-{len(alike) + 1}"
                self.names[place] = self.new.layers[number].name[: tables.LAYER_NAME - len(end)] + end, number
                self.looks[place] = look
                self.places[number, look] = place

    def layer_of(self, shape, item):
        layer = item.layer if shape.layer is None else shape.layer
        return layer if layer in self.new.layers else next(iter(self.new.layers))

    def layer_for(self, shape, item):
        """The number of the layer to put a shape on."""
        layer = self.layer_of(shape, item)
        look = self.look(shape, layer, item)
        return self.places[layer, look] if look else layer

    def write_layers(self):
        names = dict.fromkeys(self.new.layers)
        for number in sorted(names | self.names):
            name, first = self.names.get(number) or (self.new.layers[number].name, number)
            layer = self.new.layers[first]
            start = raw.LAYERS + number * raw.LAYER_SIZE
            old = self.old_layers.get(number)
            look = self.looks.get(number) or (layer.colour.number or 0, 0, 0)
            as_before = old and (old.name, old.colour, old.thickness, old.style, old.visible)
            if as_before == (name, *look, layer.visible):
                continue
            name = name.replace("\r", " ").encode("latin-1", "replace")[: tables.LAYER_NAME]
            active = bool(layer.visible) if not old or old.visible != layer.visible else self.head[start + raw.ACTIVE]
            colour, thickness, style = look
            if old and name == old.name.encode("latin-1"):
                self.head[start + raw.THICKNESS : start + raw.LAYER_SIZE] = bytes(
                    (thickness, colour, active, layer.visible, style)
                )
                continue
            self.head[start : start + raw.LAYER_SIZE] = _layer(name, thickness, colour, active, layer.visible, style)
        if not self.source:
            current = next(iter(self.places.values()), min(self.new.layers))
            start = raw.LAYERS + current * raw.LAYER_SIZE
            self.head[raw.CURRENT_LAYER] = current
            if self.head[start + raw.VISIBLE]:
                self.head[start + raw.ACTIVE] = 1

    # The objects

    def records(self, item, deep=0):
        """What to store for an object, which is a group if that's more than one thing."""
        if item.id in self.same:
            return [item.source]
        shapes = _without_boxes(item.shapes)
        found = [record for shape, boxed in shapes for record in self.shape(shape, self.layer_for(shape, item), boxed)]
        found += [record for child in item.children for record in self.records(child, deep + 1)]
        if len(found) < 2 and item.word != "group" or not found or deep > DEEPEST:
            return found
        return [Record(raw.GROUP, found[0].layer, 0, _around(record.box for record in found), members=found)]

    def shape(self, shape, layer, boxed=False):
        if isinstance(shape, Marker):
            return [self.point(point, layer) for point in shape.places]
        if isinstance(shape, Text):
            return self.text(shape, layer, boxed)
        if isinstance(shape, Dimension):
            return [self.dimension(shape, layer)]
        if isinstance(shape, Reference):
            return self.symbol(shape, layer)
        if isinstance(shape, Arc):
            return self.arc(shape, layer)
        points = [_micrometres(point) for point in shape.places]
        points += points[:1] if shape.closed else []
        return [_record(raw.LINE, layer, _around([(*a, *a), (*b, *b)]), *a, *b) for a, b in itertools.pairwise(points)]

    def point(self, point, layer):
        x, y = _micrometres(point)
        return _record(raw.POINT, layer, (x - 1000, y - 1000, x + 1000, y + 1000), x, y, 0, 0)

    def arc(self, shape, layer):
        start, end = min(shape.start, shape.end), max(shape.start, shape.end)
        centre = x, y = _micrometres(shape.centre)
        radius = shape.radius
        box = _around([_arc_box(shape.centre, radius, start, end), (*centre, *centre)])
        if end - start < math.tau * (1 - 1e-9):
            ends = [
                _micrometres((shape.centre[0] + radius * math.cos(angle), shape.centre[1] + radius * math.sin(angle)))
                for angle in (start, end)
            ]
            if ends[0] != ends[1]:
                return [_record(raw.ARC, layer, box, *ends[1], *centre, *ends[0])]
            if end - start < math.pi:
                # It would come back as a whole circle.
                return [_record(raw.LINE, layer, box, *ends[0], *ends[1])]
        return [_record(raw.CIRCLE, layer, box, x + _whole(radius), y, x, y)]

    def degrees(self, angle):
        """An angle in whole degrees, as there's nothing between them."""
        exact = math.degrees(angle)
        if abs(exact - round(exact)) > 0.01:
            self.new.note("curve-changed: An angle became a whole number of degrees")
        return round(exact) % 360

    def text(self, shape, layer, boxed):
        letters = shape.text
        if shape.font not in (risccad.FONT, risccad.PLAIN_ZERO):
            letters = "".join(max(letter, " ") for letter in letters).replace("`", "'")
        if not letters.strip():
            return []
        if any(letter not in risccad.LETTERS for letter in letters if letter != " "):
            self.new.note("text-changed: RiscCAD leaves a gap for some of the letters")
        size = shape.height
        # The letters are always half as wide as they're tall, so a narrower text has to be smaller to fit.
        wide = risccad.LETTER / risccad.GRID
        if shape.width and shape.width < size * wide * (1 - 1e-3):
            size = shape.width / wide
            self.new.note("text-changed: A text is smaller, as the letters are wider")
        tenths = max(1, round(size * 10))
        if abs(tenths / 10 - size) > 1e-6:
            self.new.note("scale-changed: The size of a text was rounded to a tenth of a millimetre")
        size = tenths / 10
        along = {"left": 0, "centre": 0.5, "right": 1}[shape.align] * labels.length_of(letters, size)
        x, y = shape.position[0] - along * math.cos(shape.angle), shape.position[1] - along * math.sin(shape.angle)
        flags = raw.ITALIC * bool(shape.slant) | raw.UNDERLINED * shape.underlined | raw.BOXED * boxed
        angle = self.degrees(shape.angle)
        data = letters.encode("latin-1", "replace") + b"\r"
        data += bytes(-len(data) % 4)
        x, y = _micrometres((x, y))
        box = _text_box(x / 1000, y / 1000, letters, size, angle, flags)
        return [Record(raw.TEXT, layer, flags, box, struct.pack("<4i", x, y, angle, tenths) + data)]

    def symbol(self, shape, layer):
        place, number = shape.place, NUMBERS[shape.name]
        tenths = place.scale[0] * risccad.GRID * 10
        exact = abs(tenths - round(tenths)) < 1e-6 and round(tenths) > 0
        degrees = math.degrees(place.angle)
        exact = exact and abs(degrees - round(degrees)) < 0.01
        if not exact or place.mirrored or not place.even:
            self.new.note(
                "symbol-changed: A built-in symbol became lines, as it can't be turned or stretched like that"
            )
            found = []
            for part in symbol_shapes(number, place, None):
                if isinstance(part, Area):
                    [part] = part.boundaries
                part = Line(part, None, True) if isinstance(part, list) else part
                found += self.shape(part, layer)
            return found
        x, y = _micrometres(place.origin)
        shapes = symbol_shapes(number, place, None)
        box = _around(_shape_box(shape) for shape in shapes)
        return [_record(raw.SYMBOL, layer, box, x, y, round(degrees) % 360, round(tenths), number)]

    def dimension(self, shape, layer):
        style = shape.style.on_paper(shape.places) if isinstance(shape.style, dimensions.Ours) else shape.style
        ends = [_micrometres(point) for point in shape.places]
        values = list(itertools.chain(*ends))
        if style.code in labels.POINTERS:
            if style.code == labels.BUBBLE:
                values += values[2:4]  # there is room for a bend here, which is where the arrow is if there is none
            values.append(round(style.arrow * 10))
            data = b""
            if style.code in (labels.BUBBLE, labels.BENT_BUBBLE):
                values.append(round(style.size * 10))
                data = shape.text.encode("latin-1", "replace")[:11] + b"\r"
                data = data.ljust(12, b"\0")
            data = struct.pack(f"<{len(values)}i", *values) + data
            record = Record(style.code, layer, 0, (0, 0, 0, 0), data)
            shapes = labels.pointer(*pointer_of(record), None, risccad.FONT)
        else:
            record, points, letters = self.measured(style, values, layer)
            if letters != shape.text and isinstance(shape.style, dimensions.Ours):
                # It's measured on the sheet here, or moving its points to whole micrometres made a difference.
                style.typed = shape.style.value
                record, points, letters = self.measured(style, values, layer)
            if letters != shape.text:
                self.new.note("dimension-changed: A dimension shows another length, as it's measured again")
            style = dimension_of(record)[1]
            shapes = labels.dimension(points, style, letters, None, risccad.FONT)
        record.box = _around([*map(_shape_box, shapes), *((*point, *point) for point in ends)])
        return record

    def measured(self, style, values, layer):
        """A dimension that isn't a pointer, its points, and what it says."""
        look = bytes((style.typed is not None, style.decimals, style.align, style.boxed))
        data = struct.pack("<6i", *values) + look
        data += struct.pack("<3i", round(style.size * 10), round(style.arrow * 10), round(style.typed or 0))
        for text in (style.before, style.after):
            data += (text.encode("latin-1", "replace")[:7] + b"\r").ljust(8, b"\0")
        record = Record(style.code, layer, 0, (0, 0, 0, 0), data)
        points, style = dimension_of(record)
        return (
            record,
            points,
            labels.worded(points, style, self.scale, struct.unpack_from("<I", self.head, raw.UNIT)[0]),
        )


def _unit_of(original, view):
    """The unit that it shows its lengths in."""
    unit = (view and view.unit) or original.unit
    return unit if unit in tables.MICROMETRES else "m" if unit in ("km", "mi") else "mm"


def _empty_head():
    """The header of a new drawing, with the program's usual settings and layers."""
    head = bytearray(raw.START[raw.DRAWING])
    head[:4] = raw.DRAWING
    struct.pack_into("<I", head, 4, 13)  # the version
    struct.pack_into("<I", head, 0x0C, 800)
    struct.pack_into("<2I", head, raw.PAPER, 420000, 297000)
    struct.pack_into("<8I", head, raw.UNIT, 1000, 10000, 1, 2, 100, 70, 1, 1)
    struct.pack_into("<2I", head, 0x44, 10000, 10)  # the grid
    head[0x4D:0x4F] = 7, 1
    head[raw.STYLES_SHOWN] = head[raw.WEIGHTS_SHOWN] = head[0x5A] = head[raw.CROSSED_ZERO] = 1
    head[0x68] = 100  # which the program puts there when it saves
    for number, (name, thickness, colour, style) in enumerate(tables.NEW_LAYERS):
        start = raw.LAYERS + number * raw.LAYER_SIZE
        head[start : start + raw.LAYER_SIZE] = _layer(name.encode(), thickness, colour, False, True, style)
    return head


def _layer(name, thickness, colour, active, visible, style):
    look = bytes((thickness, colour, active, visible, style))
    return (name + b"\r").ljust(raw.LAYER_NAME + 3, b"\0") + look


def _nearest_colour(rgb):
    return min(tables.COLOURS, key=lambda other: sum((a - b) ** 2 for a, b in zip(other, rgb, strict=True)))


def _looks_apart(one, other):
    """How different two looks are, where the colour counts the most."""
    colours = (tables.COLOURS[look[0]] for look in (one, other))
    colour = sum(abs(a - b) for a, b in zip(*colours, strict=True))
    return colour + min(50, abs(one[1] - other[1])) + 20 * (one[2] != other[2])


def _members(record):
    for member in record.members:
        yield member
        yield from _members(member)


def _whole(length):
    """Whole micrometres from millimetres."""
    if not abs(length) <= FURTHEST:
        raise FormatError("Something is too far away for RiscCAD")
    return round(length * 1000)


def _micrometres(point):
    return _whole(point[0]), _whole(point[1])


def _record(kind, layer, box, *values):
    return Record(kind, layer, 0, tuple(box), struct.pack(f"<{len(values)}i", *values))


def _around(boxes):
    lefts, bottoms, rights, tops = zip(*boxes, strict=True)
    return min(lefts), min(bottoms), max(rights), max(tops)


def _arc_box(centre, radius, start, end):
    angles = [start, end]
    first = math.ceil(start / (math.pi / 2))
    angles += [turn * math.pi / 2 for turn in range(first, first + 4) if turn * math.pi / 2 <= end]
    points = [(centre[0] + radius * math.cos(angle), centre[1] + radius * math.sin(angle)) for angle in angles]
    return _around((*point, *point) for point in map(_micrometres, points))


def _shape_box(shape):
    if isinstance(shape, Area):
        [edge] = shape.boundaries
        shape = Line(edge, None) if isinstance(edge, list) else edge
    if isinstance(shape, Arc):
        return _arc_box(shape.centre, shape.radius, shape.start, shape.end)
    if isinstance(shape, Text):
        return _text_box(*shape.position[:2], shape.text, shape.height, math.degrees(shape.angle), 0)
    return _around((*point, *point) for point in map(_micrometres, shape.places))


def _text_box(x, y, letters, size, degrees, flags):
    """The box round a text, where a few letters and most styles make it bigger."""
    left, right = 0, len(letters) * risccad.STEP / risccad.GRID
    low, high = -0.5 if tables.HANGING & set(letters) else 0, 1.125
    if flags & raw.ITALIC:
        right += 0.4375
    if flags & raw.UNDERLINED:
        low = min(low - 0.125, -0.125)
    if flags & raw.BOXED:
        left, low, high = -labels.MARGIN, low - labels.MARGIN, labels.ABOVE
    cos, sin = math.cos(math.radians(degrees)) * size, math.sin(math.radians(degrees)) * size
    corners = [(x + a * cos - b * sin, y + a * sin + b * cos) for a in (left, right) for b in (low, high)]
    return _around((*corner, *corner) for corner in map(_micrometres, corners))


def _without_boxes(shapes):
    """Each shape, and whether it's a text whose box was after it."""
    found = []
    for shape in shapes:
        last = found[-1][0] if found else None
        if isinstance(last, Text) and isinstance(shape, Line) and not found[-1][1]:
            box = labels.box(last.position, last.text, last.height, math.degrees(last.angle), last.pen)
            points = shape.places if shape.closed else shape.places[:-1]
            around = zip(box.points, points, strict=False)
            if len(points) == len(box.points) and all(math.dist(a[:2], b[:2]) < 0.01 for a, b in around):
                found[-1] = last, True
                continue
        found.append((shape, False))
    return found
