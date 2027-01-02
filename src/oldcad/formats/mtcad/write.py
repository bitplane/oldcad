"""Turns a general drawing into an MTcad file.

A drawing that came from one keeps its settings, and whatever hasn't changed keeps its records.
"""

import itertools
import math
import struct
from collections import Counter
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.mtcad import document as raw
from oldcad.formats.mtcad import tables
from oldcad.formats.mtcad.convert import ALIGNS, WHOLE, convert, turned
from oldcad.formats.mtcad.document import DEGREE, SHIFT_JIS, Document, Item, Overlay
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import BY_LAYER, Arc, Area, Colour, Line, Marker, Text
from oldcad.shared.simplify import Limits, at_real_size, simplify

FURTHEST = 2147400000  # as the program's manual says
FINENESS = 1000000  # how many steps a new drawing has across, if it needs decimals
EXACT = 1e-6  # of the drawing's unit
TIGHTEST = -0.9  # how much closer together letters can be, in widths
MOST_LETTERS = 255  # in one text, though a file has room for more
MOST_GROUPS = 65535
USUAL_SCALE = 100
SCALES = [step * 10**power for power in range(7) for step in (1, 2, 5)]
MARGIN = 0.05  # round a new drawing on the screen
# What it writes for letters that it doesn't have.
SPELLED = {"m²": "㎡", "²": "^2", "³": "^3", "¹": "^1", "Ø": "φ", "ø": "φ", "⌀": "φ"}
# Its settings for dimensions in a new drawing: with lines out to them, dots at the ends, and letters 250 by 300.
DIMENSIONS = bytes((0, 1, 0, 0, 0, 0, 0)) + struct.pack("<2i", 250, 300)
A4 = 4

LIMITS = Limits(
    program="MTcad",
    unit="mm",
    shapes=(Arc, Line, Marker, Text),
    styles=tables.STYLES,
    in_dots=True,
    palette=tables.PENS,
    paper=tables.BLACK,
    layers=raw.LAYERS,
    first_layer=0,
    text=MOST_LETTERS,
    letters=SHIFT_JIS,
    length_of=len,
    line_spacing=True,
    wide_pens=True,
    groups=True,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was.
    """
    source = original.source if isinstance(original.source, Document) and original.source.head else None
    before = convert(source) if source else None
    if before and before == original:
        return source.to_bytes(), []
    if before and before.unit != original.unit:
        source = before = None
    return _Writer(original, source, before).run()


class _Writer:
    def __init__(self, original, source, before):
        self.source, self.before = source, before
        self.were = {item.id: item for item in before.everything()} if before else {}
        self.parents = _parents(before.objects) if before else {}
        now = _parents(original.objects)
        self.moved = {number for number, parent in now.items() if self.parents.get(number) != parent}
        same = {item.id for item in original.everything() if item.id in self.were and self.were[item.id] == item}
        self.same = same
        self.lists = original.layer_lists
        # Some objects of one group can be apart from each other in the file, and stay so.
        self.points = _point_colours(original)
        groups = [] if before and before.groups == original.groups else original.groups
        plain = replace(at_real_size(original), groups=groups)
        plain.objects, plain.symbols = ([_spelled(item) for item in items] for items in (plain.objects, plain.symbols))
        unit = plain.unit if plain.unit in _UNITS else "mm"
        ours = before or original.palette == tables.PALETTE
        limits = replace(LIMITS, unit=unit, palette=tables.PALETTE if ours else tables.PENS)
        self.new = simplify(plain, limits, same=same)
        self.note = self.new.note
        for number in self.new.layers.keys() & original.layers.keys():
            # Several layers can have the same name here.
            self.new.layers[number].name = original.layers[number].name
        if before and before.symbols != original.symbols:
            self.note("object-lost: What's in a linked drawing is in another file, so changes to it were left out")

    def run(self):
        self.size_up()
        self.items, self.overlays = [], []
        taken = {item.group for item in self.source.items} if self.source else set()
        taken |= {item.copied[0] for item in self.source.items if _is_copy(item)} if self.source else set()
        self.free = (number for number in range(1, MOST_GROUPS + 1) if number not in taken)
        for item in self.new.objects:
            self.object(item)
        self.point_copies()
        names = self.names()
        flags = raw.NAMED if any(names) else 0
        head = self.head(flags)
        new = Document(head, b"", names if flags else b"", self.items)
        return new.to_bytes(), self.new.notes

    # How big everything is

    def size_up(self):
        """Choose how many decimals the numbers have, and the scale."""
        points = [point for item in self.new.everything() for shape in item.shapes for point in _points(shape)]
        reach = max((abs(value) for point in points for value in point), default=0)
        if self.source:
            self.unit, self.decimals = self.source.head[raw.UNIT], self.source.head[raw.DECIMALS]
            self.step = self.source.unit[1]
        else:
            size = max((max(values) - min(values) for values in zip(*points, strict=True)), default=0)
            self.unit, self.decimals = _UNITS[self.new.unit], 0
            texts = [shape for item in self.new.everything() for shape in item.shapes if isinstance(shape, Text)]
            exact = [*points, *(size for shape in texts for size in _sizes(shape))]
            while self.decimals < tables.FINEST and not self.fine(exact, size):
                self.decimals += 1
            while self.decimals and reach * 10**self.decimals > FURTHEST:
                self.decimals -= 1
            self.step = 1 / 10**self.decimals
            if points and size and not self.fine(points, size) and size < 1000 * self.step:
                self.note("scale-changed: It's very small, so its places are rough", self.step / 2)
        if reach > FURTHEST * self.step:
            raise FormatError("Something is too far away for MTcad")
        scales = Counter(found.scale or self.scale_of(found.layer) for found in self.new.walk(hidden=True))
        scales.pop(None, None)
        if not scales:
            scales = Counter(layer.scale for layer in self.new.layers.values() if layer.scale)
        self.scale = scales.most_common(1)[0][0] if scales else self.fitting(points)

    def scale_of(self, layer):
        return self.new.layers[layer].scale if layer in self.new.layers else None

    def fine(self, points, size):
        """Whether the numbers have enough decimals to be right, or to be close enough."""
        steps = 10**self.decimals
        if size * steps >= FINENESS:
            return True
        return all(abs(value * steps - round(value * steps)) < EXACT * steps for point in points for value in point)

    def fitting(self, points):
        """A scale at which it all goes on the usual sheet."""
        if not points:
            return USUAL_SCALE
        unit = UNITS[self.new.unit]
        wide, high = ((max(values) - min(values)) * unit for values in zip(*points, strict=True))
        across, up = tables.SHEETS[A4][1]
        return next((scale for scale in SCALES if wide <= across * scale and high <= up * scale), SCALES[-1])

    def whole(self, value):
        found = math.floor(value / self.step + 0.5)
        if abs(found) > FURTHEST:
            raise FormatError("Something is too far away for MTcad")
        return found

    def at(self, point):
        return self.whole(point[0]), self.whole(point[1])

    # The records

    def object(self, item, group=None):
        """Write an object. What's in a group gets its number."""
        if item.id in self.same and not item.children:
            source = self.were[item.id].source
            if isinstance(source, Overlay):
                self.overlays.append(source)
                return
            if group is not None or item.id in self.moved:
                source = replace(source, group=group or 0)
            self.items.append(source)
            return
        if item.children and group is None:
            group = self.group(item)
        for shape in item.shapes:
            layer = item.layer if shape.layer is None else shape.layer
            colour = self.points.get(item.id) if isinstance(shape, Marker) else shape.pen.colour
            self.shape(shape, colour or BY_LAYER, layer, group)
        for child in item.children:
            self.object(child, group)

    def group(self, item):
        """The number of a group, which stays the same if anything in it does."""
        for child in item.children:
            was = self.were.get(child.id)
            if was and child.id not in self.moved and isinstance(was.source, Item) and was.source.group:
                return was.source.group
        return self.new_group()

    def new_group(self):
        number = next(self.free, 0)
        if not number:
            self.note("group-changed: There were too many groups, so some came apart")
        return number

    def shape(self, shape, colour, layer, group):
        if colour.by:
            colour = self.new.layers[layer].colour if layer in self.new.layers else Colour(len(tables.PENS) - 1)
        if not colour.number:
            self.note("colour-lost: Something in the colour of the paper was left out")
            return
        look = {"colour": colour.number, "layer": layer or 0, "group": group or 0}
        if isinstance(shape, Text):
            self.text(shape, look)
            return
        if isinstance(shape, Marker):
            if shape.kind != "point":
                self.note("marker-lost: A mark for the screen was left out")
                return
            for point in shape.places:
                self.items.append(Item(raw.CIRCLE, (*self.at(point), 0, 0, WHOLE), **look))
            return
        if shape.pen.width:
            self.note("width-changed: A line lost its width")
        look["style"] = tables.STYLES.index(tuple(shape.pen.dots)) if tuple(shape.pen.dots) in tables.STYLES else 0
        if isinstance(shape, Arc):
            self.arc(shape, look)
        else:
            self.line(shape, look)

    def arc(self, arc, look):
        centre, radius = self.at(arc.centre), self.whole(abs(arc.radius))
        if not radius:
            self.note("curve-changed: A tiny circle became a point")
        start, end = sorted((arc.start, arc.end))
        angles = 0, WHOLE
        if end - start < math.tau - 1e-9:
            angles = tuple(round(math.degrees(angle % math.tau) * DEGREE) % WHOLE for angle in (start, end))
            if angles[0] == angles[1]:
                self.note("curve-lost: A tiny arc was left out")
                return
        self.items.append(Item(raw.CIRCLE, (*centre, radius, *angles), **look))

    def line(self, line, look):
        points = [point for point, _ in itertools.groupby(map(self.at, line.points))]
        if line.closed and len(points) > 1 and points[0] != points[-1]:
            points.append(points[0])
        if len(points) == 1:
            self.items.append(Item(raw.CIRCLE, (*points[0], 0, 0, WHOLE), **look))
            return
        if len(points) > 2 and not look["group"]:
            look = look | {"group": self.new_group()}
        self.items += [Item(raw.LINE, (*start, *end, 0), **look) for start, end in itertools.pairwise(points)]

    def text(self, shape, look):
        """A text. Every letter in it gets a place that's as wide as the others'."""
        rows = shape.text.split("\n")
        if _is_upright(shape):
            self.upright(shape, rows, look)
            return
        if len(rows) > 1:
            self.note("text-changed: A text with several lines became several texts")
            look = look | {"group": look["group"] or self.new_group()}
        for number, row in enumerate(rows):
            # The longest line has the length of the text.
            size = len(row) / (max(map(len, rows)) or 1)
            down = turned((0, -number * shape.line_spacing * shape.height), shape.angle)
            place = tuple(value + more for value, more in zip(shape.position, down, strict=False))
            self.row(replace(shape, text=row, position=place, length=shape.length * size), look)

    def row(self, shape, look):
        (wide, high), spacing = _sizes(shape)[0], max(shape.letter_spacing, TIGHTEST)
        if shape.text.strip() and wide > 0 and high > 0:
            base = 3 * ALIGNS.index(shape.align)
            self.writing(shape, shape.text, _bottom(shape), shape.angle, (wide, high, wide * spacing, base), look)

    def upright(self, shape, rows, look):
        """Letters under each other, which are one text with its letters on their sides."""
        wide, high = shape.length, shape.height / tables.CAPITAL
        gap = shape.line_spacing * shape.height - high
        angle = shape.angle - math.pi / 2
        back = turned(((1 - tables.UNDER) * high, wide * ALIGNS.index(shape.align) / 2), angle)
        place = tuple(value - away for value, away in zip(shape.position, back, strict=False))
        text = "".join(row or " " for row in rows)
        self.writing(shape, text, place, angle, (wide, high, gap, raw.DOWNWARDS), look)

    def writing(self, shape, text, place, angle, sizes, look):
        wide, high, gap, base = sizes
        font = tables.FONTS.index(shape.font) if shape.font in tables.FONTS else 0
        writing = self.whole(gap), base, font, raw.LETTERS, (0, 0), 1
        angle = round(math.degrees(angle) * DEGREE) % WHOLE
        values = *self.at(place), max(1, self.whole(wide)), max(1, self.whole(high)), angle
        self.items.append(Item.writing(values, text, writing, **look))

    def point_copies(self):
        """Tell the copies where the group is that they're of, as it can have moved in the file."""
        places = itertools.accumulate((item.records for item in self.items), initial=0)
        firsts = {}
        for place, item in zip(places, self.items):
            firsts.setdefault(item.group, place)
        for number, item in enumerate(self.items):
            if _is_copy(item) and item.copied[0] in firsts:
                group, _, *away = item.copied
                record = bytearray(item.more[1])
                raw.COPIED.pack_into(record, 0, group, firsts[group], *away)
                record[0] = raw.MORE
                self.items[number] = replace(item, more=(item.more[0], bytes(record), *item.more[2:]))

    # What comes before them

    def head(self, flags):
        head = bytearray(self.source.head if self.source else raw.HEAD)
        layers = self.new.layers
        if not self.source:
            head[0] = raw.VERSION
            head[raw.SHOWN : raw.SHOWN + raw.STATE] = b"\xff" * raw.STATE
            shown = [number for number, layer in sorted(layers.items()) if layer.visible]
            raw.CURRENT.pack_into(head, raw.CURRENTLY, len(tables.PENS) - 1, 0, shown[0] if shown else 0, 0)
            raw.WINDOW.pack_into(head, raw.SEEN, *self.window())
            head[raw.UNIT], head[raw.DECIMALS] = self.unit, self.decimals
            head[raw.SHEET] = A4 | A4 << 4
            head[raw.DIMENSIONS : raw.DIMENSIONS + len(DIMENSIONS)] = DIMENSIONS
        head[1] = flags
        for number, layer in layers.items():
            if self.source and number in self.before.layers and self.before.layers[number].visible == layer.visible:
                continue
            place, bit = raw.SHOWN + number // 8, 1 << number % 8
            head[place] = head[place] | bit if layer.visible else head[place] & ~bit
        *current, group = raw.CURRENT.unpack_from(head, raw.CURRENTLY)
        # New objects get the number after this one.
        group = max([group, *(item.group for item in self.items)])
        raw.CURRENT.pack_into(head, raw.CURRENTLY, *current, group)
        if not self.source or not math.isclose(self.scale, self.source.scale):
            struct.pack_into("<i", head, raw.SCALE, self.new_scale())
        kept = [(overlay.name, overlay.place) for overlay in self.overlays]
        for number in range(raw.MOST_OVERLAYS if self.source else 0):
            start = raw.OVERLAYS + number * raw.OVERLAY.size
            name, _, _, x, y = raw.OVERLAY.unpack_from(head, start)
            if name[0] and (name.partition(b"\0")[0].decode(SHIFT_JIS, "replace"), (x, y)) not in kept:
                head[start : start + raw.OVERLAY.size] = bytes(raw.OVERLAY.size)
        return bytes(head)

    def new_scale(self):
        """The scale as it's written, which is a whole number that's below 0 if things are bigger on the paper."""
        larger = self.scale < 1
        near = max(1, min(FURTHEST, round(1 / self.scale if larger else self.scale)))
        if not math.isclose(near, 1 / self.scale if larger else self.scale, rel_tol=1e-6):
            self.note(
                f"scale-changed: The scale became {f'{near}:1' if larger else f'1:{near}'}, as MTcad only has whole numbers"
            )
        return -near if larger and near > 1 else near

    def window(self):
        """The part of the drawing to show, which is all of it."""
        points = [point for item in self.items for point in _reach(item)]
        if not points:
            wide, high = (round(length * self.scale / self.step) for length in tables.SHEETS[A4][1])
            return 0, 0, min(wide, FURTHEST), min(high, FURTHEST)
        xs, ys = zip(*points, strict=True)
        more = round(max(max(xs) - min(xs), max(ys) - min(ys)) * MARGIN) + 1
        sides = min(xs) - more, min(ys) - more, max(xs) + more, max(ys) + more
        return tuple(max(-FURTHEST, min(FURTHEST, side)) for side in sides)

    def names(self):
        """The names of the layers and of the groups of them. Any that hasn't changed stays as it was."""
        old = self.source.names if self.source else b""
        names = bytearray(old if len(old) == raw.NAMES else raw.NAMES)
        was = self.before.layers if self.before else {}
        for number, layer in self.new.layers.items():
            if layer.name != (was[number].name if number in was else ""):
                names[number * raw.NAME : (number + 1) * raw.NAME] = self.name(layer.name)
        if self.lists == (self.before.layer_lists if self.before else {}):
            return bytes(names)
        if len(self.lists) > raw.LISTS:
            self.note(f"group-lost: MTcad only has {raw.LISTS} groups of layers, so some were left out")
        names[raw.SWITCHES :] = bytes(raw.NAMES - raw.SWITCHES)
        for number, (name, layers) in enumerate(itertools.islice(self.lists.items(), raw.LISTS)):
            for layer in layers:
                if layer in range(raw.LAYERS):
                    names[raw.MEMBERS + number * raw.STATE + layer // 8] |= 1 << layer % 8
            start = raw.LIST_NAMES + number * raw.NAME
            names[start : start + raw.NAME] = self.name(name)
        return bytes(names)

    def name(self, name):
        """A name in as many bytes as there's room for, without half a letter at its end."""
        letters, room = name.encode(SHIFT_JIS, "replace"), raw.NAME - 1
        if len(letters) > room:
            self.note(f"name-lost: A name was cut to {room} letters, or half as many Japanese ones")
            letters = letters[:room].decode(SHIFT_JIS, "ignore").encode(SHIFT_JIS)
        return letters.ljust(raw.NAME, b"\0")


_UNITS = {name: number for number, (name, _) in tables.UNITS.items()}


def _is_copy(item):
    return item.kind == raw.TEXT and len(item.more) > 1 and item.about[4] == raw.COPY


def _parents(objects):
    """The number of what each object is in, or None."""
    found, left = {}, [(item, None) for item in objects]
    while left:
        item, parent = left.pop()
        found[item.id] = parent
        left += [(child, item.id) for child in item.children]
    return found


def _spelled(item):
    """An object whose texts only have signs in them that MTcad has, where there's another way to write them."""
    children = [_spelled(child) for child in item.children]
    shapes = []
    for shape in item.shapes:
        if isinstance(shape, Text):
            text = shape.text
            for sign, other in SPELLED.items():
                text = text.replace(sign, other)
            shape = shape if text == shape.text else replace(shape, text=text)
        shapes.append(shape)
    pairs = itertools.chain(zip(children, item.children, strict=True), zip(shapes, item.shapes, strict=True))
    return item if all(new is old for new, old in pairs) else replace(item, shapes=shapes, children=children)


def _is_upright(text):
    """Whether its letters stand under each other."""
    rows = text.text.split("\n")
    return len(rows) > 1 and max(map(len, rows)) == 1 and text.length > 0 and text.height > 0


def _sizes(text):
    """The width and height of the place of each letter, and then the gap, as one that isn't across."""
    count, spacing = max(map(len, text.text.split("\n"))) or 1, max(text.letter_spacing, TIGHTEST)
    wide = (text.length or text.width * count) / (count + (count - 1) * spacing)
    return [(wide, text.height / tables.CAPITAL), (wide * spacing, 0)]


def _bottom(text):
    """The bottom of the places of its letters."""
    x, y = turned((0, -tables.UNDER * text.height / tables.CAPITAL), text.angle)
    return text.position[0] + x, text.position[1] + y


def _point_colours(original):
    """The colours of points, by their objects, as only what's drawn for them has one."""
    found = {}
    for item in original.everything():
        fills = (shape.fill for shape in item.drawn or () if isinstance(shape, Area))
        if item.shapes and isinstance(item.shapes[0], Marker) and (fill := next(fills, None)):
            colour = fill.colour
            number = colour.number if original.palette == tables.PALETTE else None
            found[item.id] = Colour(number) if number else BY_LAYER
    return found


def _points(shape):
    """Points that show how far a shape goes and how many decimals it needs."""
    if isinstance(shape, Arc):
        reach = shape.radius
        return [tuple(place + side * reach for place in shape.centre[:2]) for side in (-1, 1)]
    if isinstance(shape, Text):
        return [_bottom(shape)]
    return [point[:2] for point in getattr(shape, "places", ())]


def _reach(item):
    """The corners of what a record draws."""
    x, y, *more = item.values
    if item.kind == raw.LINE:
        return [(x, y), tuple(more[:2])]
    if item.kind == raw.CIRCLE:
        return [(x - more[0], y - more[0]), (x + more[0], y + more[0])]
    long = item.about[1] * more[0] if item.kind == raw.TEXT and item.more else 0
    cos, sin = (turn(math.radians(more[2] / DEGREE)) for turn in (math.cos, math.sin))
    away = item.about[2] // 3 / 2 * long if long else 0
    return [(round(x + part * cos), round(y + part * sin)) for part in (-away, long - away)]
