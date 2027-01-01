"""Turns what's in an MTcad file into a general drawing."""

import itertools
import math

from oldcad.errors import FormatError
from oldcad.formats.mtcad import document as raw
from oldcad.formats.mtcad import tables
from oldcad.formats.mtcad.document import (
    BASE,
    BITMAP,
    CIRCLE,
    COPY,
    DEGREE,
    DOWNWARDS,
    DRAWING,
    FILE,
    LETTERS,
    LINE,
    MORE,
    SHIFT_JIS,
    TEXT,
    Document,
)
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Area, Colour, Fill, Line, Marker, Pen, Picture, Place, Reference, Text
from oldcad.shared import looking
from oldcad.shared.beside import NOT_HERE, linked

ALIGNS = "left", "centre", "right"
WHOLE = 360 * DEGREE
DEEPEST = 2  # drawings in drawings, as the program ignores any more
OVERLAID = DEEPEST + 1  # how deep the drawings are that are shown with this one, which have no copies or links
MOST_LINKED = 200000  # objects in linked drawings, for each size that they're used at, and lines of linked texts
MOST_LINES = 5000  # of a linked text
RED = 4  # the colour of the box where something's missing
KINDS = {COPY: "copy", DRAWING: "linked drawing", FILE: "linked text", BITMAP: "linked picture"}


def convert(document):
    return _Drawing(document).run()


def pen_of(colour, style=0):
    name = "" if style < len(tables.STYLES) else f"number {style}"
    return Pen(dots=() if name else tables.STYLES[style], colour=colour_of(colour), name=name)


def colour_of(number):
    return Colour(number, tables.PALETTE[number] if 0 < number < tables.COLOURS else tables.WHITE)


def base_of(number, wide, high):
    """Where one of the nine base points is in a box, from its left bottom."""
    return wide * (number // 3) / 2, high * (number % 3) / 2


def turned(point, angle):
    cos, sin = math.cos(angle), math.sin(angle)
    return point[0] * cos - point[1] * sin, point[0] * sin + point[1] * cos


class _Drawing:
    """The new drawing, and the other ones that are in it."""

    def __init__(self, document):
        self.document, self.beside = document, document.beside
        self.numbers = itertools.count(1)
        self.linked = {}  # the numbers of symbols, by the name and the size
        self.files, self.others = {}, {}
        self.left = MOST_LINKED
        self.new = drawing.Drawing(
            "MTcad",
            [],
            document.unit[0],
            paper=tables.BLACK,
            palette=tables.PALETTE,
            problem=document.problem,
            source=document,
        )
        # How long a millimetre on the paper is.
        self.paper = document.scale / drawing.UNITS[self.new.unit]

    def run(self):
        size = self.document.unit[1]
        main = _Objects(self, self.document, (size, size), 0)
        self.new.objects = main.run() + main.overlays()
        self.new.groups = main.groups
        self.layers()
        box = tuple(place * size for place in raw.WINDOW.unpack_from(self.document.head, raw.SEEN))
        looking.add(self.new, "", box, last=True)
        return self.new

    def layers(self):
        document = self.document
        used = {item.layer for item in document.items}
        for number, name, layers in document.layer_lists:
            name = name or f"Group {number + 1}"
            while name in self.new.layer_lists:
                name += "'"
            self.new.layer_lists[name] = layers
            used.update(layers)
        for number in range(256):
            name = document.layer_name(number)
            if name or number in used:
                shown = document.shown(number)
                self.new.layers[number] = drawing.Layer(number, colour_of(7), name, shown, shown, document.scale)

    def file(self, name):
        """What's in another file, or None if it isn't there."""
        if name.lower() not in self.files:
            self.files[name.lower()] = linked(self.beside, name) if name else None
        return self.files[name.lower()]

    def other(self, name):
        """Another drawing, or None if it isn't there or can't be read."""
        if name.lower() not in self.others:
            try:
                data = self.file(f"{name}.dra")
                self.others[name.lower()] = data and Document.parse(data)
            except FormatError:
                self.others[name.lower()] = None
        return self.others[name.lower()]

    def room(self, more):
        """Whether there's room for more from other files."""
        if more > self.left:
            self.new.note("object-lost: There's too much in the linked files, so some of them aren't shown")
            return False
        self.left -= more
        return True

    def symbol(self, name, document, size, deep):
        """The number of a symbol with what's in another drawing, at one size, or None if there's too much."""
        key = name.lower(), size, deep
        if key not in self.linked:
            if not self.room(len(document.items) + 1):
                return None
            symbol = drawing.Object(next(self.numbers), "drawing", name=name)
            symbol.children = _Objects(self, document, size, deep).run()
            self.new.symbols.append(symbol)
            self.linked[key] = symbol.id
        return self.linked[key]


class _Objects:
    """The objects that the records of one drawing become. A step of its numbers has a size across and one up."""

    def __init__(self, outer, document, size, deep):
        self.outer, self.document, self.size, self.deep = outer, document, size, deep
        self.note = outer.new.note
        self.paper = outer.paper
        self.groups = []
        self.firsts = {}  # the number of the object with the first part of each group
        self.copies = []

    def run(self):
        items = [item for item in self.document.items if not item.deleted]
        if self.deep:
            # What's hidden in another drawing stays hidden, whatever is shown here.
            items = [item for item in items if self.document.shown(item.layer)]
        found, members = [], {}
        for number, run in itertools.groupby(items, key=lambda item: item.group):
            objects = [self.object(item) for item in run]
            if number and len(objects) > 1:
                objects = [drawing.Object(next(self.outer.numbers), "group", children=objects)]
            if number:
                self.firsts.setdefault(number, objects[0].id)
                members.setdefault(number, []).append(objects[0].id)
            found += objects
        self.groups = [drawing.Group(str(number), ids) for number, ids in members.items() if len(ids) > 1]
        self.point_copies()
        return found

    def object(self, item):
        number = next(self.outer.numbers)
        kind, shapes, drawn = "", [], None
        try:
            if item.kind == LINE:
                kind, shapes = "line", self.line(item)
            elif item.kind == CIRCLE:
                kind, shapes, drawn = self.circle(item)
            elif item.kind == TEXT:
                kind, shapes, drawn = self.writing(item)
            elif item.kind == MORE:
                kind = "text"
                raise FormatError("Part of a text has nothing before it")
            else:
                raise FormatError(f"A record is of kind {item.kind}, and nobody knows what that is")
        except FormatError as error:
            self.note(f"object-lost: {error}")
        # In another drawing, the layer that counts is the one of its link.
        layer = None if self.deep else item.layer
        made = drawing.Object(number, kind or "unknown", layer, shapes=shapes, drawn=drawn, source=item)
        made.worked_out = drawn is not None
        if kind == KINDS[COPY] and shapes:
            self.copies.append((item.group, item.copied[0], made))
        return made

    def at(self, x, y):
        return x * self.size[0], y * self.size[1]

    def pen(self, item):
        if tables.OWN <= item.colour < tables.COLOURS:
            self.note(
                "colour-info: Colours 8 to 15 are set in the program and not in the file, so they're what it starts with"
            )
        return pen_of(item.colour, item.style if item.kind != TEXT else 0)

    def line(self, item):
        x1, y1, x2, y2, _ = item.values
        return [Line([self.at(x1, y1), self.at(x2, y2)], self.pen(item))]

    def circle(self, item):
        x, y, radius, start, end = item.values
        centre, pen = self.at(x, y), self.pen(item)
        if not radius:
            dot = Arc(centre, tables.DOT * self.paper, 0, math.tau, Pen(colour=pen.colour))
            return "point", [Marker("point", [centre])], [Area([dot], Fill(pen.colour), Pen(colour=pen.colour))]
        long = (end - start) % WHOLE or WHOLE
        first = math.radians(start / DEGREE)
        # Its size is the one across, however much it's stretched the other way.
        size = abs(radius * self.size[0])
        arc = Arc(centre, size, first, first + math.radians(long / DEGREE), pen)
        return "circle" if long == WHOLE else "arc", [arc], None

    # What has a text

    def writing(self, item):
        kind = item.about[4]
        if kind == LETTERS:
            return "text", self.text(item, item.text), None
        if kind not in KINDS:
            raise FormatError(f"A text is of kind {kind}, and nobody knows what that is")
        if kind == COPY:
            shapes, drawn = self.copy(item), None
        else:
            shapes, drawn = {DRAWING: self.link, FILE: self.file, BITMAP: self.bitmap}[kind](item)
        return KINDS[kind], shapes, drawn

    def look(self, item):
        """The place, turn, width, height and gap of a text."""
        x, y, wide, high, angle = item.values
        across, up = map(abs, self.size)
        return self.at(x, y), math.radians(angle / DEGREE), wide * across, high * up, item.about[0] * across

    def text(self, item, text):
        """A text, where every letter has a place that's as wide as the others'."""
        place, angle, wide, high, gap = self.look(item)
        base, downwards = item.about[2] & BASE, item.about[2] & DOWNWARDS
        if not text.strip() or wide <= 0 or high <= 0:
            return []
        if base > 8:
            raise FormatError("A text has a base point that nobody knows")
        font = item.about[3]
        font = tables.FONTS[font] if font < len(tables.FONTS) else f"number {font}"
        looks = {"font": font, "proportional": False, "pen": self.pen(item), "height": tables.CAPITAL * high}
        if downwards:
            step = high + (item.about[0] * abs(self.size[1]))
            x, y = base_of(base, high + (len(text) - 1) * step, wide)
            # Each letter is turned to the left, and is the next line of a text.
            along = high * (1 - tables.UNDER) - x
            dx, dy = turned((along, wide / 2 - y), angle)
            looks |= {"align": "centre", "line_spacing": step / looks["height"], "length": wide}
            looks["angle"] = angle + math.pi / 2
            return [Text((place[0] + dx, place[1] + dy), "\n".join(text), width=wide / 2, **looks)]
        dx, dy = turned((0, tables.UNDER * high - base_of(base, 0, high)[1]), angle)
        looks |= {"align": ALIGNS[base // 3], "letter_spacing": gap / wide}
        looks["length"] = max(wide, len(text) * (wide + gap) - gap)
        return [Text((place[0] + dx, place[1] + dy), text, width=wide / 2, angle=angle, **looks)]

    def corner(self, item):
        """The left bottom of something with a box, which is turned with it, and the size of that."""
        place, angle, *_ = self.look(item)
        wide, high = self.at(*item.about[5:7])
        back = turned(base_of(item.about[2] & BASE, wide, high), angle)
        return (place[0] - back[0], place[1] - back[1]), angle, wide, high

    def box(self, item, pen, crossed=True):
        """What stands in the place of something that isn't there."""
        corner, angle, wide, high = self.corner(item)
        corners = [turned(point, angle) for point in ((0, 0), (wide, 0), (wide, high), (0, high))]
        a, b, c, d = ((corner[0] + x, corner[1] + y) for x, y in corners)
        return [Line([a, b, c, d], pen, closed=True)] + ([Line([a, c], pen), Line([b, d], pen)] if crossed else [])

    def link(self, item):
        """Another drawing. The program makes it fit the scale of this one, each time that it starts."""
        name, *sizes = item.text.split(",")
        try:
            across = float(sizes[0]) if sizes else 1
            up = float(sizes[1]) if len(sizes) > 1 else across
        except ValueError:
            across = up = math.nan
        if not (0 < abs(across) < 1e6 and 0 < abs(up) < 1e6):
            name, across, up = item.text, 1, 1
        document, target = self.outer.other(name), None
        if document and self.deep >= DEEPEST:
            return [], None
        if document:
            fit = self.document.scale / document.scale
            if fit != 1:
                self.note(
                    "scale-info: A linked drawing has another scale, and is made to fit, as the program does when it starts"
                )
            size = self.size[0] * across * fit, self.size[1] * up * fit
            target = self.outer.symbol(name, document, size, self.deep + 1)
        if target is None:
            if not document:
                self.note(f"object-lost: The linked drawing {name} isn't there")
            return [Reference(name)], self.box(item, pen_of(RED))
        (x, y), angle, *_ = self.corner(item)
        left, low = self.at(*item.values[2:4])
        return [Reference(name, Place.at((x - left, y - low), angle=angle), target)], None

    def file(self, item):
        """The lines of a text file."""
        name, data = item.text, self.outer.file(item.text)
        if data is None:
            self.note(f"text-lost: The linked text {name} isn't there")
            return [Reference(name)], self.box(item, pen_of(RED))
        gap, letters, tab = item.lines
        rows = _rows(data.decode(SHIFT_JIS, "replace"), letters, tab, min(item.about[7], MOST_LINES))
        if not self.outer.room(len(rows)):
            return [Reference(name)], self.box(item, pen_of(RED))
        corner, angle, _, high = self.corner(item)
        step = (item.values[2] if item.about[2] & DOWNWARDS else item.values[3]) + gap
        found = []
        for number, row in enumerate(rows):
            down = turned((0, high), angle)
            top = corner[0] + down[0], corner[1] + down[1]
            for shape in self.text(item.at_top_left(), row):
                x, y, _, _, turn = item.values
                more = turned((0, -number * step * self.size[1]), math.radians(turn / DEGREE))
                start = self.at(x, y)
                shape.position = tuple(
                    value + other - begin + off
                    for value, other, begin, off in zip(shape.position, top, start, more, strict=True)
                )
                found.append(shape)
        return found, None

    def bitmap(self, item):
        corner, angle, wide, high = self.corner(item)
        data = self.outer.file(item.text) or b""
        if not data:
            self.note(NOT_HERE)
        return [Picture(Place.at(corner, (wide, high), angle), data, item.text)], None

    def copy(self, item):
        """A copy of a group, whose shapes aren't in the file again."""
        if self.deep == OVERLAID:
            return []
        group, _, dx, dy = item.copied
        x, y, *_, angle = item.values
        angle = math.radians(angle / DEGREE)
        x, y = self.at(x, y)
        across, up = self.at(dx, dy)
        back = turned((x - across, y - up), angle)
        return [Reference(str(group), Place.at((x - back[0], y - back[1]), angle=angle))]

    def point_copies(self):
        """Tell every copy which object it's of, unless that has the copy itself in it."""
        inside, users = {}, {}
        for own, group, _ in self.copies:
            if own and group not in inside.setdefault(own, set()):
                inside[own].add(group)
                users.setdefault(group, []).append(own)
        clear = [group for group in self.firsts if not inside.get(group)]
        done = {*clear, *(group for group in users if group not in self.firsts)}
        clear = list(done)
        while clear:
            group = clear.pop()
            for own in users.get(group, ()):
                inside[own].discard(group)
                if not inside[own] and own not in done:
                    done.add(own)
                    clear.append(own)
        for own, group, made in self.copies:
            if group not in self.firsts:
                self.note("symbol-lost: A copy has nothing that it's a copy of")
                made.drawn = []
            elif own and own not in done and group not in done:
                self.note("symbol-lost: A copy is part of what it's a copy of, so it was left out")
                made.drawn = []
            else:
                made.shapes[0].target = self.firsts[group]

    def overlays(self):
        """The drawings that are shown with this one, at the size that their numbers are."""
        found = []
        for overlay in self.document.overlays:
            document = self.outer.other(overlay.name)
            target = document and self.outer.symbol(overlay.name, document, self.size, OVERLAID)
            if not document:
                self.note(f"object-lost: The overlay {overlay.name} isn't there")
            reference = Reference(overlay.name, Place.at(self.at(*overlay.place)), target)
            made = drawing.Object(next(self.outer.numbers), "overlay", shapes=[reference], source=overlay)
            made.scale = self.document.scale
            made.visible = bool(overlay.shown)
            made.drawn = None if target else []
            found.append(made)
        return found


def _rows(text, letters, tab, most):
    """The lines of a text file, cut where they're too long. A Japanese letter counts as two."""
    found = []
    for line in text.split("\x1a")[0].splitlines()[:most]:
        row, place = "", 0
        for letter in line:
            wide = tab - place % tab if letter == "\t" and tab else len(letter.encode(SHIFT_JIS, "replace"))
            if letters > 0 and place + wide > letters and row:
                found.append(row)
                row, place = "", 0
            row += " " * wide if letter == "\t" else letter
            place += wide
        found.append(row)
    return found[:most]
