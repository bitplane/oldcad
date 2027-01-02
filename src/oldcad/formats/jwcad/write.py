"""Turns a general drawing into a Jw_cad file."""

import itertools
import math
import struct
from collections import Counter
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.jwcad import document as raw
from oldcad.formats.jwcad import tables
from oldcad.formats.jwcad.convert import CURVE, FIRST, LAST, MIDDLE, convert
from oldcad.formats.jwcad.document import ANGLE, GROUPS, LAYERS, LETTERS, Document
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Ellipse, Line, Marker, Text
from oldcad.shared.simplify import Limits, simplify

LETTERS_IN_ONE = 200  # in one text, though it shows some longer ones too
SMALLEST_SCALE = 0.01  # the program has 100:1 to 1:30,000
BIGGEST_SCALE = 30000
WHOLE = 5  # the first scale that has to be a whole number
SCALES = [step * power for power in (0.01, 0.1, 1, 10, 100, 1000, 10000) for step in (1, 2, 5)][:-1]
SMOOTH = math.radians(40)  # how far a curve turns from one of its lines to the next, at most
USUAL_SCALE = 100
FURTHEST = 1e7  # millimetres on the sheet, as its numbers are short
PRINTED = tuple(style for number, style in tables.STYLES.items() if number < tables.HELPER)
# What it writes for letters that it doesn't have.
SPELLED = str.maketrans({"²": "^u2", "³": "^u3", "¹": "^u1", "Ø": "φ", "ø": "φ", "⌀": "φ"})
SEGMENT = 0x4B78  # of its memory, where it had the letters of the texts. Any would do
REAL_SIZES = (
    "scale-info: What's in a view is the size that it is on the sheet"  # which isn't so, as a scale is only for looking
)
POINT = "point"
HELPER = "helper point"
SAME = 1e-6
TENTHS = 10  # to a millimetre, for the sizes of letters
NEW_SETTINGS = (
    "0,0,0,0,0,3,2,1,1,100,0,3,2,1,5,5,5,10,0,0,0,0,1,2,3,10,10,0,0,1,518,0",
    "0.5,0.0,3.0,15.0,1,1,0,1,0,1,0.0,0.0,0.0,0.0,0.0,0.0,0,0,0,1000.000,1000.000,100.000,200.000,300.000,500.000,0,0,1",
    "4B78:0000,4B78:0000,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,36,-23.45,0,0,-1,215,0",
)


LIMITS = Limits(
    program="Jw_cad",
    unit="mm",
    shapes=(Arc, Ellipse, Line, Marker, Text),
    styles=PRINTED,
    in_dots=True,
    palette=tables.PENS[:7],
    paper=tables.BLACK,
    layers=GROUPS * LAYERS,
    first_layer=0,
    text=LETTERS_IN_ONE,
    letters=LETTERS,
    aligns=("left",),
    length_of=tables.places,
    wide_pens=True,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was. A figure
    stays one, and anything else becomes a drawing.
    """
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source, tolerant=True) if source and source.head else None
    if before and before == original:
        return source.to_bytes(), []
    return _Writer(original, source if before else None, before).run()


class _Writer:
    def __init__(self, original, source, before):
        self.original = original
        self.source = source
        self.before = before
        self.figure = bool(source and source.figure)
        # Other drawings don't get the pen and the line types that aren't printed.
        self.ours = source or original.palette == tables.PENS
        self.notes = drawing.Drawing("", [])
        # What was read can only stay as it is if the paper has too.
        kept = before and (before.unit, before.front, before.views) == (original.unit, original.front, original.views)
        self.kept = bool(kept)
        self.head = bytearray(source.head if source else _new_head())
        self.scales = list(source.scales) if self.kept and not self.figure else None
        self.sheet = source.sheet if self.kept and not self.figure else None
        self.names = {}  # of the groups

    def run(self):
        self.lines, self.arcs, self.texts, self.points, self.helpers = [], [], [], [], []
        found = self.simplified()
        waiting = []
        for item, size, move in found:
            if item.source is not None:
                self.keep(item.source)
                continue
            for shape in item.shapes:
                layer = item.layer if shape.layer is None else shape.layer
                layer = min(self.layers) if layer is None else layer
                if isinstance(shape, Text):
                    waiting.append((len(self.texts) + len(waiting), shape, layer, size, move))
                else:
                    self.shape(item, shape, layer, size, move)
        self.sizes(waiting)
        return self.document().to_bytes(), self.notes.notes

    def note(self, text, error=0):
        self.notes.note(text, error)

    # What goes where on the paper

    def simplified(self):
        """Every object in shapes that there are, with how big it gets on the paper and how far it's moved there."""
        original = replace(self.original, objects=[_spelled(item) for item in self.original.objects])
        original.symbols = [_spelled(item) for item in original.symbols]
        same = self.unchanged() if self.kept else []
        limits = LIMITS
        if self.ours:
            limits = replace(limits, styles=tuple(tables.STYLES.values()), palette=tables.PENS)
        if self.figure:
            new = self.simple(original, limits, same)
            self.layers = new.layers
            return [(item, 1, (0, 0)) for item in new.objects]
        apart = [] if self.kept else self.by_scale(original)
        if len(apart) > 1:
            return self.together(apart, limits)
        new = self.simple(original, limits, same)
        self.layers = new.layers
        self.group_names()
        if self.kept:
            return [(item, 1, (0, 0)) for item in new.objects]
        if original.front and original.views:
            scale = apart[0][0] if apart else self.usual_scale(original)
            self.scales = [self.possible(scale)] * GROUPS
            self.choose_sheet(*original.millimetres)
            size = scale / self.scales[0]
            return [(item, size, (0, 0)) for item in new.objects]
        size, move = self.fit(original, new)
        return [(item, size, move) for item in new.objects]

    def simple(self, original, limits, same=()):
        new = simplify(original, limits, same=same)
        for note in new.notes:
            if note.code != "scale-info":
                self.notes.note(note)
        for number in new.layers.keys() & original.layers.keys():
            # Several layers can have the same name here.
            new.layers[number] = replace(new.layers[number], name=original.layers[number].name)
        kept = set(same)
        return replace(new, objects=[item if item.id in kept else replace(item, source=None) for item in new.objects])

    def unchanged(self):
        """The numbers of the objects that are as they were in the file."""
        were = {item.id: item for item in self.before.objects}
        return [item.id for item in self.original.objects if were.get(item.id) == item and item.source is not None]

    def by_scale(self, original):
        """The drawing once for each scale that it has on the sheet, with only what's at that scale."""
        if not original.front or not original.views:
            return []
        if any(view.same_as is not None for view in original.views.values()):
            return []
        scales = {}
        for item in original.objects:
            view = original.views.get(_view(item))
            scales.setdefault(view.scale if view else 1, []).append(item)
        return [(scale, replace(original, objects=items)) for scale, items in sorted(scales.items())]

    def together(self, apart, limits):
        """Several scales on one sheet, each with groups of layers of its own."""
        self.layers, self.scales = {}, [USUAL_SCALE] * GROUPS
        found, group = [], 0
        for scale, part in apart:
            new = self.simple(part, limits)
            used = sorted({item.layer for item in new.objects})
            needed = -(-len(used) // LAYERS)
            if group + needed > GROUPS:
                raise FormatError("The drawing has too many layers at different scales for Jw_cad")
            places = {layer: group * LAYERS + place for place, layer in enumerate(used)}
            kept = self.possible(scale)
            self.scales[group : group + needed] = [kept] * needed
            for layer, place in places.items():
                self.layers[place] = replace(new.layers[layer], number=place)
            for item in new.objects:
                shapes = [replace(shape, layer=places.get(shape.layer)) for shape in item.shapes]
                found.append((replace(item, layer=places[item.layer], shapes=shapes), scale / kept, (0, 0)))
            group += needed
        self.note("scale-changed: Each scale has groups of layers of its own now")
        self.choose_sheet(*self.original.millimetres)
        return found

    def usual_scale(self, original):
        """The scale that the most of a drawing is at."""
        seen = Counter(found.view for found in original.walk() if found.view in original.views)
        views = original.views
        return views[seen.most_common(1)[0][0]].scale if seen else next(iter(views.values())).scale

    def possible(self, scale):
        """The nearest scale that there is. Real sizes stay the same, so things get another size on the paper."""
        near = min(max(scale, SMALLEST_SCALE), BIGGEST_SCALE)
        if near >= WHOLE - 0.25:
            near = math.floor(near + 0.5)
        elif near >= 1:
            near = round(2 * near) / 2
        else:
            near = 1 / round(1 / near)
        if not math.isclose(near, scale, rel_tol=SAME):
            self.note(f"scale-changed: The scale became {_ratio(near)}, as Jw_cad doesn't have {_ratio(scale)}")
            return near
        return near

    def choose_sheet(self, wide, high):
        """The smallest sheet that has room for one of another size."""
        by_size = sorted(tables.SHEETS.items(), key=lambda pair: pair[1][1])
        number, (name, size) = next(
            ((number, sheet) for number, sheet in by_size if wide <= sheet[1][0] + 1 and high <= sheet[1][1] + 1),
            by_size[-1],
        )
        if abs(size[0] - wide) > 1 or abs(size[1] - high) > 1:
            self.note(f"place-changed: The sheet is {name} now, as Jw_cad doesn't have its size")
        self.sheet = number

    def fit(self, original, new):
        """A scale and a sheet for a drawing without one, and how to get it there."""
        points = [point for item in new.objects for shape in item.shapes for point in _corners(shape)]
        xs, ys = zip(*points, strict=True) if points else ((0,), (0,))
        left, bottom, wide, high = min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)
        known = {layer.scale for layer in original.layers.values() if layer.scale}
        known |= {view.scale for view in original.views.values() if view.scale}
        sheets = sorted((sheet[1], number) for number, sheet in tables.SHEETS.items())
        if len(known) == 1:
            scale = self.possible(known.pop())
        else:
            across, up = tables.SHEETS[tables.USUAL_SHEET][1]
            fits = (scale for scale in SCALES if wide <= across * scale and high <= up * scale)
            scale = next(fits, BIGGEST_SCALE) if points else USUAL_SCALE
        room = ((size, number) for size, number in sheets if wide <= size[0] * scale and high <= size[1] * scale)
        if len({layer.scale for layer in original.layers.values() if layer.scale}) != 1 and points:
            room = (pair for pair in room if pair[0][0] >= tables.SHEETS[tables.USUAL_SHEET][1][0])
        size, self.sheet = next(room, sheets[-1])
        self.scales = [scale] * GROUPS
        inside = left >= 0 and bottom >= 0 and max(xs) <= size[0] * scale and max(ys) <= size[1] * scale
        if inside:
            return 1 / scale, (0, 0)
        middle = left + wide / 2, bottom + high / 2
        self.note("place-changed: It was moved to the middle of the sheet")
        return 1 / scale, tuple(length / 2 - place / scale for length, place in zip(size, middle, strict=True))

    # What's in the file

    def keep(self, source):
        """Something that hasn't changed, as it was in the file."""
        lists = {
            raw.Line: self.lines,
            raw.Arc: self.arcs,
            raw.Text: self.texts,
            raw.Point: self.points,
            raw.Helper: self.helpers,
        }
        for item in source if isinstance(source, tuple) else (source,):
            lists[type(item)].append(item)

    @property
    def dot(self):
        """How many millimetres there are to one of the file's units."""
        if self.figure:
            return 1
        dots = self.source.dots if self.source else raw.DOTS
        return tables.SHEETS.get(self.sheet, tables.SHEETS[tables.USUAL_SHEET])[1][0] / dots

    def place(self, point, size, move):
        x, y = (value * size + more for value, more in zip(point[:2], move, strict=True))
        if not (abs(x) < FURTHEST and abs(y) < FURTHEST):
            raise FormatError("Something is too far away for Jw_cad")
        return x / self.dot, y / self.dot

    def pen(self, colour, layer):
        """The number of a pen, or None for something in the colour of the paper."""
        if colour.by:
            colour = self.layers[layer].colour
        if colour.number:
            return colour.number
        self.note("colour-lost: Something in the colour of the paper was left out")
        return None

    def style(self, pen):
        numbers = {dots: number for number, dots in reversed(tables.STYLES.items())}
        return numbers.get(tuple(pen.dots), 1)

    def shape(self, item, shape, layer, size, move):
        if isinstance(shape, Marker):
            self.marker(item, shape, layer, size, move)
            return
        pen, style = self.pen(shape.pen.colour, layer), self.style(shape.pen)
        if pen is None:
            return
        if shape.pen.width:
            self.note("width-changed: A line lost its width")
        if isinstance(shape, Line):
            points = [self.place(point, size, move) for point in shape.places]
            points += points[:1] if shape.closed else []
            self.polyline(points, style, pen, layer, item.word == "curve")
            return
        radii = shape.radii if isinstance(shape, Ellipse) else (shape.radius, shape.radius)
        start, end = sorted((shape.start, shape.end))
        turn = shape.angle if isinstance(shape, Ellipse) else 0
        if radii[1] > radii[0]:
            radii, turn, start, end = radii[::-1], turn + math.pi / 2, start - math.pi / 2, end - math.pi / 2
        if not radii[0]:
            return
        angles = 0, 0
        if end - start < math.tau - SAME:
            angles = tuple(round(math.degrees(angle % math.tau) * ANGLE) for angle in (start, end))
            if angles[0] == angles[1]:
                self.note("curve-lost: A tiny arc was left out")
                return
        flatness = max(1, round(radii[1] / radii[0] * tables.ROUND))
        turned = round(math.degrees(turn % math.tau) * ANGLE) if flatness != tables.ROUND else 0
        if flatness == tables.ROUND and turn and any(angles):
            angles = tuple(round(angle + math.degrees(turn) * ANGLE) % (360 * ANGLE) for angle in angles)
        centre = self.place(shape.centre, size, move)
        radius = radii[0] * size / self.dot
        self.arcs.append(raw.Arc(centre, radius, flatness, (*angles, turned), style, pen, layer))

    def polyline(self, points, style, pen, layer, curve=False):
        """Lines, which are marked as a curve if that's what they look like."""
        points = [point for point, _ in itertools.groupby(points)]
        if len(points) == 1:
            self.points.append(raw.Point(points[0], layer, pen))
            return
        pairs = list(itertools.pairwise(points))
        smooth = len(pairs) > 2 and all(_turn(a, b, c) < SMOOTH for a, b, c in zip(points, points[1:], points[2:]))
        for number, (start, end) in enumerate(pairs):
            part = FIRST if not number else LAST if number == len(pairs) - 1 else MIDDLE
            self.lines.append(raw.Line(start, end, style, pen, layer, 0, (part & CURVE if curve or smooth else 0, 0)))

    def marker(self, item, shape, layer, size, move):
        if shape.kind != POINT:
            self.note("marker-lost: A mark for the screen was left out")
            return
        for point in shape.places:
            place = self.place(point, size, move)
            if item.word == HELPER and not self.figure and len(self.helpers) < raw.MOST_HELPERS:
                self.helpers.append(raw.Helper(place, layer))
            else:
                self.points.append(raw.Point(place, layer, self.point_pen(item, layer)))

    def point_pen(self, item, layer):
        """The pen of a point, which the shapes that it's drawn with have."""
        fills = (getattr(shape, "fill", None) for shape in self.drawn.get(item.id, ()))
        colour = next((fill.colour for fill in fills if fill), None)
        number = colour.number if colour and not colour.by else self.layers[layer].colour.number
        return number if number in range(1, len(tables.PENS)) else tables.USUAL_PEN

    @property
    def drawn(self):
        if self._drawn is None:
            self._drawn = {item.id: item.drawn or () for item in self.original.objects if self.ours}
        return self._drawn

    _drawn = None

    # Its texts

    def sizes(self, waiting):
        """Write the texts. There are only 10 sizes of letters, and each has a pen."""
        if self.figure:
            table, pens = list(tables.SIZES), list(tables.SIZE_PENS)
        else:
            old = self.source
            table = list(old.sizes) if old else list(tables.SIZES)
            pens = list(old.pens) if old else list(tables.SIZE_PENS)
        taken = {text.size for text in self.texts}
        if self.figure:
            taken |= set(range(11))  # as it only has the numbers of the sizes
        wanted = Counter()
        texts = []
        for place, shape, layer, size, move in waiting:
            pen = self.pen(shape.pen.colour, layer)
            if pen is None or not shape.text.strip() or not shape.height or not shape.length:
                continue
            ones = tables.length(shape.text, 1, max(0, shape.letter_spacing))
            zoom = size / self.on_paper(layer) * TENTHS
            wide = shape.length * zoom / ones
            look = wide, shape.height * zoom / tables.CAPITAL, wide * max(0, shape.letter_spacing)
            look = tuple(min(raw.LARGEST_SCALE, max(least, round(tenths))) for tenths, least in zip(look, (1, 1, 0)))
            wanted[look, pen] += 1
            texts.append((place, shape, layer, size, move, look, pen))
        slots = {}
        for (look, pen), _ in wanted.most_common():
            free = [slot for slot in range(1, 11) if slot not in taken]
            same = [slot for slot in range(1, 11) if table[slot] == look]
            slot = next((slot for slot in same if pens[slot] == pen), None)
            if slot is None and free:
                # The ones with this pen first, so that the usual sizes stay when they can.
                slot = min(free, key=lambda slot: (table[slot] != look, pens[slot] != pen, -slot))
                table[slot], pens[slot] = look, pen
            if slot is None:
                slot = min(range(1, 11), key=lambda slot: (_unlike(table[slot], look), pens[slot] != pen))
                if table[slot] != look:
                    self.note("text-changed: A text has the nearest of the 10 sizes of letters")
                if pens[slot] != pen:
                    self.note("text-changed: A text has the colour of the others of its size")
            taken.add(slot)
            slots[look, pen] = slot
        for place, shape, layer, size, move, look, pen in texts:
            # Between the ones that were kept, so that all of them are in the same order.
            self.texts.insert(place, self.text(shape, layer, size, move, slots[look, pen], table))
        self.table, self.pens = table, pens

    def on_paper(self, layer):
        """How long a millimetre on the paper is, in what's called millimetres in the file."""
        return (self.source.figure_scale or 1) if self.figure else 1

    def text(self, shape, layer, size, move, slot, table):
        width, height, gap = (tenths / TENTHS * self.on_paper(layer) for tenths in table[slot])
        cos, sin = math.cos(shape.angle), math.sin(shape.angle)
        x, y = (value * size + more for value, more in zip(shape.position[:2], move, strict=True))
        down = tables.UNDER * height
        start = x + down * sin, y - down * cos
        long = tables.length(shape.text, width, gap)
        end = start[0] + long * cos, start[1] + long * sin
        letters = shape.text.encode(LETTERS, "replace").replace(b"\0", b" ")
        ends = (self.place(point, 1, (0, 0)) for point in (start, end))
        return raw.Text(*ends, letters, slot, layer)

    # The rest of the file

    def group_names(self):
        for name, numbers in self.original.layer_lists.items():
            first = min(numbers, default=0)
            if first % LAYERS or sorted(numbers) != list(range(first, first + LAYERS)) or first >= GROUPS * LAYERS:
                self.note("layer-lost: A list of layers was left out, as it isn't one of the groups of 16")
                continue
            self.names[first // LAYERS] = name

    def document(self):
        """All of it, with the counts and the names."""
        source = self.source
        strings, texts = self.strings()
        parts = self.lines, self.arcs, texts, self.points
        if any(len(items) >= raw.MOST for items in parts):
            raise FormatError(f"The drawing has more than Jw_cad can count, which is {raw.MOST - 1} of each kind")
        lines, arcs, count, points = map(len, parts)
        head = self.head
        if self.figure:
            changes = {0: lines, 1: arcs, 2: points, 3: count, 7: len(strings), **self.preview()}
            _settings(head, 0, changes)
            return Document(bytes(head), *parts, b"", strings, source.rest)
        names = self.layer_names()
        head = self.new_scales()
        _settings(head, 0, {0: lines, 1: arcs, 2: count, 3: points, 4: len(self.helpers), 11: self.sheet})
        _settings(head, 2, {0: f"{SEGMENT:04X}:0000", 1: f"{SEGMENT:04X}:{len(strings):04X}"})
        if not self.source or self.helpers != self.source.helpers:
            for number, helper in enumerate(self.helpers, 1):
                room = raw.MOST_HELPERS + 1
                struct.pack_into("<f", head, raw.HELPERS + 4 * number, helper.place[0])
                struct.pack_into("<f", head, raw.HELPERS + 4 * (room + number), helper.place[1])
                head[raw.HELPERS + 8 * room + number] = helper.layer
        struct.pack_into("<11H", head, raw.PENS, *self.pens)
        struct.pack_into("<33H", head, raw.SIZES, *(look[part] for part in range(3) for look in self.table))
        self.states(head)
        return Document(bytes(head), *parts, names, strings, source.rest if source else b"")

    def strings(self):
        """The letters of the texts, one after another, and the texts with where theirs are."""
        found, texts, size = [], [], 0
        for text in self.texts:
            if size + len(text.letters) + 1 >= raw.MOST:
                self.note(f"text-changed: There are too many letters, as Jw_cad has room for {raw.MOST}")
                continue
            texts.append(replace(text, place=(size, 0 if self.figure else SEGMENT)))
            found.append(text.letters + b"\0")
            size += len(found[-1])
        return b"".join(found), texts

    def preview(self):
        """How a figure is made to fit in the list that it's picked from."""
        points = [point for line in self.lines for point in (line.start, line.end)]
        points += [point for text in self.texts for point in (text.start, text.end)]
        points += [point.place for point in self.points]
        for arc in self.arcs:
            points += [tuple(place + side * arc.radius for place in arc.centre) for side in (-1, 1)]
        if not points:
            return {}
        xs, ys = zip(*points, strict=True)
        wide, high = max(xs) - min(xs), max(ys) - min(ys)
        size = min(raw.PREVIEW[0] / (wide or 1), raw.PREVIEW[1] / (high or 1))
        margin = raw.PREVIEW_MARGIN + (raw.PREVIEW[0] - wide * size) / 2
        return {4: f"{margin:.6f}", 5: f"{raw.PREVIEW_MARGIN:.6f}", 6: f"{size:.6f}"}

    def new_scales(self):
        """The head with the scales in it, which makes it longer if one of them is small."""
        head = self.head
        fractions = any(scale < WHOLE for scale in self.scales)
        if self.source and self.kept and tuple(self.scales) == self.source.scales:
            return head
        size = 4 if self.source and self.source.fractions else 2
        after = head[raw.SCALES + GROUPS * size :]
        head[raw.FRACTIONS : raw.FRACTIONS + 1] = b"f" if fractions else b"."
        scales = struct.pack("<16f", *self.scales) if fractions else struct.pack("<16H", *map(round, self.scales))
        head = head[: raw.SCALES] + scales + after
        current = int(raw.settings_in(head, 0)[10])
        _settings(head, 0, {9: _number(self.scales[current // LAYERS % GROUPS])})
        return head

    def states(self, head):
        """Which layers are hidden, and which is drawn on."""
        start = raw.STATES + (GROUPS * 2 if head[raw.FRACTIONS] == ord("f") else 0)
        usable, shown = start, start + raw.STATE
        if self.before and self.kept:
            was = {number: layer.visible for number, layer in self.before.layers.items()}
        else:
            was = dict.fromkeys(range(GROUPS * LAYERS), True)
            head[start : start + 2 * raw.STATE] = b"\1" * (2 * raw.STATE)
        changed = {
            number: layer.visible
            for number, layer in self.layers.items()
            if layer.visible != was.get(number, bool(self.source is None or self.source.shown(number)))
        }
        for group in {number // LAYERS for number in changed}:
            if not head[shown + group] and any(
                self.layers[number].visible for number in changed if number // LAYERS == group
            ):
                # The group was hidden, so what's still hidden in it has to be so by itself.
                head[shown + group] = head[usable + group] = 1
                for number in range(group * LAYERS, (group + 1) * LAYERS):
                    head[shown + GROUPS + number] = head[usable + GROUPS + number] = 0
        for number, visible in changed.items():
            head[shown + GROUPS + number] = head[usable + GROUPS + number] = int(visible)
        if not changed:
            return
        # What's drawn on can't be hidden.
        current = int(raw.settings_in(head, 0)[10])
        for group in range(GROUPS):
            place = start + 2 * raw.STATE + group
            if not head[shown + GROUPS + head[place]]:
                layers = range(group * LAYERS, (group + 1) * LAYERS)
                free = next((number for number in layers if head[shown + GROUPS + number]), None)
                if free is None:
                    free = layers[0]
                head[place] = free
                if current // LAYERS == group:
                    current = free
        if not head[shown + GROUPS + current]:
            free = next((place for place in range(GROUPS * LAYERS) if head[shown + GROUPS + place]), current)
            head[shown + GROUPS + free] = head[usable + GROUPS + free] = 1
            head[start + 2 * raw.STATE + free // LAYERS] = current = free
        _settings(head, 0, {9: _number(self.scales[current // LAYERS]), 10: current})

    def layer_names(self):
        """The names of the layers and groups. Any that hasn't changed stays as it was."""
        names = bytearray(self.source.names if self.source else bytes(raw.NAMES))
        if len(names) < raw.NAMES:
            names = bytearray(raw.NAMES)
        old = self.before.layers if self.before else {}
        for number, layer in self.layers.items():
            if layer.name != (old[number].name if number in old else ""):
                start = number * raw.LAYER_NAME
                names[start : start + raw.LAYER_NAME] = self.name(layer.name, raw.LAYER_NAME)
        lists = self.before.layer_lists if self.before else {}
        if self.original.layer_lists != lists:
            for group in range(GROUPS):
                start = GROUPS * LAYERS * raw.LAYER_NAME + group * raw.GROUP_NAME
                name = self.name(self.names.get(group, ""), raw.GROUP_NAME)
                names[start : start + raw.GROUP_NAME] = name
        return bytes(names)

    def name(self, name, room):
        """A name in as many bytes as there's room for, without half a letter at its end."""
        letters = name.encode(LETTERS, "replace")
        if len(letters) > room:
            self.note(f"name-lost: A name was cut to {room} letters, or half as many Japanese ones")
            letters = letters[:room].decode(LETTERS, "ignore").encode(LETTERS)
        return letters.ljust(room, b"\0")


def _view(item):
    """The view that an object or the first thing in it is in."""
    while item.view is None and item.children:
        item = item.children[0]
    return item.view


def _spelled(item):
    """An object whose texts only have signs in them that Jw_cad has, where there's another way to write them."""
    changed = False
    shapes = []
    for shape in item.shapes:
        text = shape.text.translate(SPELLED) if isinstance(shape, Text) else None
        changed |= text is not None and text != shape.text
        shapes.append(shape if text is None or text == shape.text else replace(shape, text=text))
    children = [_spelled(child) for child in item.children]
    if not changed and all(new is old for new, old in zip(children, item.children, strict=True)):
        return item
    return replace(item, shapes=shapes, children=children)


def _corners(shape):
    """Points that show how far a shape goes."""
    if isinstance(shape, Text):
        x, y = shape.position[:2]
        cos, sin = math.cos(shape.angle), math.sin(shape.angle)
        ends = itertools.product((0, shape.length), (0, shape.height))
        return [(x + along * cos - up * sin, y + along * sin + up * cos) for along, up in ends]
    if isinstance(shape, (Arc, Ellipse)):
        reach = shape.radius if isinstance(shape, Arc) else max(shape.radii)
        return [tuple(place + side * reach for place in shape.centre[:2]) for side in (-1, 1)]
    return [point[:2] for point in shape.places]


def _turn(a, b, c):
    """How far a line turns at a corner."""
    turn = math.atan2(c[1] - b[1], c[0] - b[0]) - math.atan2(b[1] - a[1], b[0] - a[0])
    return abs(math.remainder(turn, math.tau))


def _unlike(one, other):
    """How different two sizes of letters are."""
    return sum(abs(math.log((a or 1) / (b or 1))) for a, b in zip(one[:2], other[:2], strict=True))


def _number(scale):
    return f"{scale:g}"


def _ratio(scale):
    return f"1:{_number(scale)}" if scale >= 1 else f"{_number(1 / scale)}:1"


def _settings(head, line, changes):
    """Change some of the settings, by their numbers."""
    parts = raw.settings_in(head, line)
    for number, value in changes.items():
        parts[number] = str(value).encode()
    text = b",".join(parts)
    start = raw.SETTINGS + line * raw.SETTING
    old = bytes(head[start : start + raw.SETTING - 1])
    head[start : start + raw.SETTING - 1] = (text + b"\0").ljust(raw.SETTING - 1, b" ")[: raw.SETTING - 1]
    if len(text) == len(old.split(b"\0")[0]):
        head[start : start + raw.SETTING - 1] = text + old[len(text) :]


def _new_head():
    """The head of an empty A3 drawing, as the program starts with."""
    head = bytearray(raw.HEAD)
    head[:40] = b"jw_cad(c)data.......a...m".ljust(40, b".")
    for line, text in enumerate(NEW_SETTINGS):
        start = raw.SETTINGS + line * raw.SETTING
        head[start : start + raw.SETTING] = (text.encode() + b"\0").ljust(raw.SETTING - 1, b" ") + b"\n"
    struct.pack_into("<11H", head, raw.PENS, *tables.SIZE_PENS)
    struct.pack_into("<33H", head, raw.SIZES, *(size[part] for part in range(3) for size in tables.SIZES))
    struct.pack_into("<16H", head, raw.SCALES, *[USUAL_SCALE] * GROUPS)
    head[raw.STATES : raw.CURRENT] = b"\1" * (raw.CURRENT - raw.STATES)
    head[raw.CURRENT :] = bytes(range(0, GROUPS * LAYERS, LAYERS))
    return head
