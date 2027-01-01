"""Turns a general drawing into a First CADD 1.0 file."""

import itertools
import math
from dataclasses import replace

from oldcad.formats.firstcadd import document as raw
from oldcad.formats.firstcadd import places, tables
from oldcad.formats.firstcadd.convert import SHOWN, convert
from oldcad.formats.firstcadd.document import Document, Record
from oldcad.model.shapes import Arc, Bezier, BSpline, Conic, Ellipse, Line, Marker, Reference, Spline, Text
from oldcad.shared import curves, geometry, lettering
from oldcad.shared.fonts.risccad import FONT
from oldcad.shared.simplify import Limits, at_real_size, simplify

CURVES = Spline, Bezier, BSpline, Conic, Ellipse
OWN_FONT = b"OLDCAD"  # the name of the one that new letters are in
DEFINITIONS = 255  # that the program has room for, of components and also of letters
CURVE_POINTS = 100  # in one curve that's written here. It's fine with 300, and got stuck with 1000
FINENESS = 2000  # how many times smaller than a curve its errors have to be
SHARP = math.radians(30)  # a turn that makes a corner and not a curve
SAME = 1e-6  # how far off a number can be and still be the same, as a part of the biggest

LIMITS = Limits(
    program="First CADD 1.0",
    unit="in",
    shapes=(Arc, Line, Marker, Reference, Text),
    styles=((), *tables.LINE_TYPES.values()),
    in_dots=True,
    palette=tables.COLOURS,
    paper=tables.COLOURS[tables.PAPER],
    layers=256,
    first_layer=0,
    layer_name=0,
    hides_layers=False,
    length_of=lambda text: ((len(text) - 1) * tables.STEP + tables.LETTER) / tables.LETTER if text else 0,
    aligns=("left",),
    mirrored_text=True,
    furthest=raw.FURTHEST,
    keeps=lambda shape: isinstance(shape, CURVES),
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was. A component or a
    font stays one if there's nothing new beside it.
    """
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    if before and replace(before, notes=original.notes) == original:
        return source.to_bytes(), []
    same = _unchanged(before, original) if before and before.unit == original.unit else set()
    shown = {item.id for item in original.objects if item.word == SHOWN and item.id in same}
    only_shown = bool(shown) and len(shown) == len(original.objects)
    if not only_shown:
        same -= shown
    limits = replace(LIMITS, keeps_copy=_Copies(original).fits)
    new = simplify(at_real_size(original), limits, same=same)
    if len(new.symbols) > DEFINITIONS:
        shapes = tuple(kind for kind in LIMITS.shapes if kind is not Reference)
        same = {item.id for item in original.objects if item.id in same and not _has_copy(item)}
        new = simplify(at_real_size(original), replace(limits, shapes=shapes), same=same)
        new.symbols = []
    return _Writer(original, new, source, same, only_shown).run(), new.notes


def _unchanged(before, original):
    """The numbers of the objects and symbols that are as they were in the file, and still mean the same."""
    were = {item.id: item for item in (*before.objects, *before.symbols)}
    names = {item.id: item.name for item in before.symbols}
    now = {item.id: item.name for item in original.symbols}

    def is_same(item):
        parts = [item, *item.children]
        if item.layer in original.layers and not original.layers[item.layer].visible:
            return False
        targets = {shape.target for part in parts for shape in part.shapes if isinstance(shape, Reference)}
        return were.get(item.id) == item and all(now.get(target) == names.get(target) for target in targets)

    return {item.id for item in (*original.objects, *original.symbols) if is_same(item)}


def _has_copy(item):
    return any(isinstance(shape, Reference) for shape in item.shapes)


class _Copies:
    """Which copies the program would draw as they are, as it doesn't stretch curves or anything that's turned."""

    def __init__(self, original):
        self.symbols = {item.id: item for item in original.symbols}
        self.about = {}

    def fits(self, target, place):
        across, up = place.scale
        rounds, turned = self.known(target)
        if rounds and not math.isclose(across, up, rel_tol=SAME):
            return False
        return not turned or math.isclose(across, up, rel_tol=SAME) and not place.mirrored

    def known(self, symbol):
        """Whether there's anything round in a symbol, and anything turned, however deep it is."""
        if symbol.id not in self.about:
            self.about[symbol.id] = False, False  # for one that's in itself
            rounds = turned = False
            left = [symbol]
            while left:
                item = left.pop()
                left += item.children
                rounds = rounds or item.word in ("polygon", "curve") or bool(item.place and not item.place.even)
                turned = turned or bool(item.place and math.sin(item.place.angle))
                for shape in item.shapes:
                    if isinstance(shape, Reference):
                        turned = turned or not _is_level(shape.place.angle)
                        if shape.target in self.symbols:
                            inner = self.known(self.symbols[shape.target])
                            rounds, turned = rounds or inner[0], turned or inner[1]
                    elif isinstance(shape, Text):
                        turned = turned or not _is_level(shape.angle)
                    else:
                        rounds = rounds or not isinstance(shape, (Line, Marker))
            self.about[symbol.id] = rounds, turned
        return self.about[symbol.id]


def _is_level(angle):
    return abs(math.remainder(angle, math.tau)) < SAME


class _Writer:
    def __init__(self, original, new, source, same, only_shown):
        self.new, self.source, self.same, self.only_shown = new, source, same, only_shown
        self.known = {item.id: item for item in original.everything()}
        self.letters = {}  # the records of each definition, by name
        self.components = {}
        self.numbers = {}  # of the components, by name
        self.names = {}  # of the components, by the number of the symbol
        self.order = {}  # of the definitions in the file that the drawing came from
        self.in_symbol = False
        if source:
            self.collect(source)

    def collect(self, source):
        """Find the definitions of the letters in the file that the drawing came from, and of its components."""
        members = None
        for record in source.records:
            if record.kind in raw.STARTS:
                known = self.letters if record.kind == raw.LETTER else self.components
                members = []
                known.setdefault(record.name, members)
                self.order.setdefault((record.kind, record.name), len(self.order))
            if members is not None:
                members.append(record)
            if record.kind in raw.STARTS.values():
                members = None

    def run(self):
        new, was = self.new, self.components
        self.components = {}
        taken = set()
        for symbol in new.symbols:
            # One that's the same keeps its name, whatever that is.
            name = symbol.name.encode("latin-1", "replace")
            if symbol.id in self.same and name in was and name not in taken:
                self.names[symbol.id] = name
                taken.add(name)
        for symbol in new.symbols:
            if symbol.id not in self.names:
                self.names[symbol.id] = self.name(symbol, taken)
                taken.add(self.names[symbol.id])
        self.numbers = {self.names[symbol.id]: number for number, symbol in enumerate(new.symbols, 1)}
        self.in_symbol = True
        for symbol in new.symbols:
            name, number = self.names[symbol.id], self.numbers[self.names[symbol.id]]
            if symbol.id in self.same:
                self.components[name] = [self.numbered(record, number) for record in was[name]]
                continue
            members = [record for item in symbol.children or [symbol] for record in self.item(item)]
            members = [
                record if record.kind == raw.PLACED_COMPONENT else replace(record, component=number)
                for record in members
            ]
            start, end = (
                Record(kind, component=number, points=[(0, 0)]) for kind in (raw.COMPONENT, raw.COMPONENT_END)
            )
            self.components[name] = [replace(start, name=name), *members, end]
        self.in_symbol = False
        loose = [] if self.only_shown else [record for item in new.objects for record in self.item(item)]
        used = {record.name for record in itertools.chain(loose, *self.components.values())}
        letters = [found for name, found in self.letters.items() if self.only_shown or name in used]
        if len(letters) > DEFINITIONS:
            new.note(
                f"text-lost: First CADD 1.0 only has room for {DEFINITIONS} different letters, and leaves the rest out"
            )
        # The ones that were in the file already stay in the same order.
        definitions = sorted(
            (*self.components.values(), *letters), key=lambda found: self.order.get(_key(found), math.inf)
        )
        records = [record for found in definitions for record in found] + loose
        document = Document(records, bool(self.source and self.source.for_pc))
        if document.for_pc or document.is_font:
            document.end = b""
        elif self.source and self.source.end:
            document.end = self.source.end
        return document.to_bytes()

    def numbered(self, record, number):
        """A record from a component, with the number that this has now."""
        if record.kind == raw.PLACED_COMPONENT:
            number = self.numbers.get(record.name, 0)
        return replace(record, component=number)

    def name(self, symbol, taken):
        """A name that can be typed in the program, which makes everything into capitals."""
        letters = "".join(letter if letter.isalnum() else "_" for letter in symbol.name.upper()).encode(
            "ascii", "replace"
        )
        plain = letters.replace(b"?", b"_") or b"PART"
        short, number = plain[: raw.LONGEST_NAME], 1
        while short in taken:
            number += 1
            end = b"%d" % number
            short = plain[: raw.LONGEST_NAME - len(end)] + end
        if symbol.name and short.decode() != symbol.name:
            self.new.note(
                "symbol-changed: The names of some symbols were changed, as they have up to 12 letters, all capitals"
            )
        return short

    def item(self, item):
        """The records for an object that's been cut down to what there is."""
        if item.id in self.same:
            found = item.source if isinstance(item.source, list) else [item.source]
            return [self.numbered(record, 0) if record.kind == raw.PLACED_COMPONENT else record for record in found]
        found = [record for shape in item.shapes for record in self.shape(shape, item)]
        found += [record for child in item.children for record in self.item(child)]
        layer = 0 if self.in_symbol else item.layer or 0
        return [replace(record, layer=layer) for record in found]

    def shape(self, shape, item):
        layer = item.layer or 0
        if isinstance(shape, Marker):
            # The colour isn't in the shape, but in the sign that was drawn for it.
            old = self.known.get(item.id)
            ours = old and isinstance(old.source, Record) and old.drawn
            colour = self.colour(ours[0].pen.colour if ours else None, layer)
            return [Record(raw.POINT, colour=colour, points=[point[:2]]) for point in shape.points]
        if isinstance(shape, Reference):
            return [self.copy(shape, layer)]
        look = {"colour": self.colour(shape.pen.colour, layer), "style": _style(shape.pen)}
        if isinstance(shape, Text):
            return self.text(shape, look)
        if isinstance(shape, Arc):
            return [_arc(shape, look)]
        if isinstance(shape, Ellipse) and abs(shape.end - shape.start) >= math.tau * (1 - 1e-9):
            return [_ellipse(shape, look)]
        if isinstance(shape, CURVES):
            return self.curve(shape, look)
        return self.line(shape, look, item)

    def copy(self, shape, layer):
        name = self.names[shape.target]
        across, up = shape.place.scale
        scale = across, -up if shape.place.mirrored else up
        points = [shape.place.origin[:2], scale, (math.degrees(shape.place.angle) % 360, 0)]
        colour = self.colour(shape.colour, layer)
        return Record(raw.PLACED_COMPONENT, component=self.numbers[name], colour=colour, points=points, name=name)

    def line(self, shape, look, item):
        points = [point[:2] for point in shape.points]
        points = [point for number, point in enumerate(points) if not number or point != points[number - 1]]
        if len(points) == 1:
            points *= 2
        if shape.closed and len(points) == 4:
            return [Record(raw.RECTANGLE, points=points, **look)]
        if shape.closed and not self.in_symbol and (record := _polygon(points, look)):
            return [record]
        if item.word == "curve" and (found := self.old_curve(points, item)):
            return [Record(raw.CURVE, points=found, **look)]
        if shape.closed and len(points) > 2:
            points.append(points[0])
        if len(points) > 2:
            self.new.note("line-changed: A line with corners became single lines")
        return [Record(raw.LINE, points=list(pair), **look) for pair in itertools.pairwise(points)]

    def old_curve(self, points, item):
        """The points of a curve that came from the program and was only moved, turned or scaled."""
        old = self.known.get(item.id)
        if not old or not isinstance(old.source, Record) or old.source.kind != raw.CURVE:
            return None
        places_of = places.corners(old.source.points)
        if places_of[-1] != len(points) - 1:
            return None
        found = [points[place] for place in places_of]
        again = places.curve(found)
        size = _size(points)
        same = len(again) == len(points) and all(map(lambda a, b: math.dist(a, b) <= 1e-4 * size, again, points))
        return found if same else None

    def curve(self, shape, look):
        """Curves that go through enough of the points of any other kind of curve."""
        tolerance = _size(curves.flatten(shape, math.inf)) / FINENESS or 1e-9
        points = curves.flatten(shape, tolerance / 4)
        self.new.note(
            "curve-changed: A curve goes through points of the old one, and the program bends it between them",
            tolerance,
        )
        found = []
        for run in _runs(points):
            for start in range(0, len(run) - 1, CURVE_POINTS - 1):
                part = _fewest(run[start : start + CURVE_POINTS], tolerance)
                found.append(Record(raw.LINE if len(part) == 2 else raw.CURVE, points=part, **look))
        return found

    def text(self, shape, look):
        """One record for each letter, and the definitions of the letters."""
        font = shape.font.encode("latin-1", "replace")
        codes = [ord(letter) for letter in shape.text]
        if not all(font + bytes([code]) in self.letters for code in codes):
            if font != OWN_FONT:
                self.new.note("text-changed: The letters of a text are in a font of oldcad's, which is in the file")
            font = OWN_FONT
            for letter in shape.text:
                self.define(letter)
        cos, sin = math.cos(shape.angle), math.sin(shape.angle)
        size = shape.width / tables.LETTER
        scale = size, -shape.height if shape.mirrored else shape.height
        turn = math.degrees(shape.angle) % 360, 0
        found = []
        for number, code in enumerate(codes):
            along = number * size * tables.STEP
            place = shape.position[0] + along * cos, shape.position[1] + along * sin
            name = font + bytes([code])
            found.append(Record(raw.PLACED_LETTER, detail=code, points=[place, scale, turn], name=name, **look))
        return found

    def define(self, letter):
        """Put one of our own letters in the file."""
        name, code = OWN_FONT + letter.encode(), ord(letter)
        if name in self.letters:
            return
        font = lettering.KNOWN[FONT]
        lines = [
            Record(raw.LINE, detail=code, points=[(x / font.width * tables.LETTER, y / font.height) for x, y in pair])
            for stroke in font.letters.get(letter, font.letters["?"] if not letter.isspace() else ())
            for pair in itertools.pairwise(stroke)
        ]
        start, end = (Record(kind, detail=code, points=[(0, 0)]) for kind in (raw.LETTER, raw.LETTER_END))
        self.letters[name] = [replace(start, name=name), *lines, end]

    def colour(self, colour, layer):
        if colour is None or colour.number is None:
            colour = (
                self.new.layers[layer].colour
                if layer in self.new.layers
                else self.new.layers[min(self.new.layers)].colour
            )
        return colour.number


def _key(definition):
    return definition[0].kind, definition[0].name


def _style(pen):
    return next((number for number, dots in tables.LINE_TYPES.items() if dots == tuple(pen.dots)), 0)


def _arc(shape, look):
    x, y = shape.centre[:2]
    turn = shape.end - shape.start

    def at(angle):
        return x + shape.radius * math.cos(angle), y + shape.radius * math.sin(angle)

    if abs(turn) >= math.tau * (1 - 1e-9):
        return Record(raw.CIRCLE, points=[(x, y), at(shape.start)], **look)
    points = [at(shape.start + turn * part) for part in (0, 0.5, 1)]
    if shape.radius * (1 - math.cos(turn / 2)) <= SAME * max(abs(value) for point in points for value in point):
        # The program can't find the circle for something this flat.
        return Record(raw.LINE, points=points[::2], **look)
    return Record(raw.ARC, points=points, **look)


def _ellipse(shape, look):
    x, y = shape.centre[:2]
    cos, sin = math.cos(shape.angle), math.sin(shape.angle)
    across, up = shape.radii
    along, over = (across * cos, across * sin), (-up * sin, up * cos)
    points = [(x + way * a, y + way * b) for a, b in (along, over) for way in (-1, 1)]
    return Record(raw.ELLIPSE, points=points, **look)


def _polygon(points, look):
    """A regular polygon, if the corners make one."""
    sides = len(points)
    if not 3 <= sides <= 255:
        return None
    centre = tuple(math.fsum(values) / sides for values in zip(*points, strict=True))
    near = SAME * max(abs(value) for point in points for value in point)
    for corners in (points, [points[0], *points[:0:-1]]):
        there = places.polygon(centre, points[0], sides)
        if all(map(lambda a, b: math.dist(a, b) <= near, corners, there)):
            return Record(raw.POLYGON, detail=sides, points=[centre, points[0]], **look)
    return None


def _size(points):
    return max((math.dist(points[0], point) for point in points), default=0)


def _runs(points):
    """The parts of a line between its corners, as a curve would round them off."""
    run = points[:1]
    for number, point in enumerate(points[1:], 1):
        if point[:2] == run[-1][:2]:
            continue
        if len(run) > 1:
            (ax, ay), (bx, by), (cx, cy) = run[-2][:2], run[-1][:2], point[:2]
            turn = math.atan2(cy - by, cx - bx) - math.atan2(by - ay, bx - ax)
            if abs(math.remainder(turn, math.tau)) > SHARP:
                yield run
                run = run[-1:]
        run.append(point[:2])
    if len(run) > 1:
        yield run


def _fewest(points, tolerance):
    """As few of the points as it takes for the program's curve to be close enough to them all."""
    for step in (32, 16, 8, 4, 2):
        chosen = points[:-1:step] + points[-1:]
        if step < len(points) and geometry.follows(points, places.curve(chosen), tolerance):
            return chosen
    return points
