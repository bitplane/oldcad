"""Turns a general drawing into a file for Campus CAD, Campus Draft or Technobox's Drafter.

They have lines, arcs, texts, dimensions, hatchings and symbols. A line with more corners becomes several, as it does
when somebody draws one in the program, and a group becomes a symbol.
"""

import itertools
import math
import struct
from dataclasses import replace

from oldcad.formats.campus import document as raw
from oldcad.formats.campus import figures, letters
from oldcad.formats.campus.convert import PROGRAM, WORDS, convert
from oldcad.formats.campus.document import Document, Layer, Record, packed_all
from oldcad.model.shapes import Arc, Area, Line, Lines, Text
from oldcad.shared import atari, dimensions
from oldcad.shared.copies import copies_as_groups
from oldcad.shared.dimensions import towards, way_to
from oldcad.shared.ruling import Hatch
from oldcad.shared.scales import paper_for
from oldcad.shared.simplify import DOT, Limits, at_real_size, simplify
from oldcad.shared.writer import Writer

VERSIONS = {"cad": raw.CAD, "dra": raw.DRAFT, "tdr": raw.DRAFTER}
SHEETS = (210, 148), (297, 210), (420, 297), (594, 420), (841, 594), (1189, 841)
LETTERS = 3.5  # millimetres, that the text of a dimension is high if it doesn't say
ROUGH = 0.02  # millimetres on paper that short lines can be from a curve
SOLID = 0.35  # millimetres between the lines of a filled area
MOST_RULES = 400  # of those in one area
MOST_LETTERS = 200
LONGER = 1.1  # times longer than it should be that a text can get before its letters have to be smaller
SMALLEST = 0.7  # times, and no smaller than that
STYLES = {dots: number for number, dots in atari.DASHES.items() if dots and number < atari.OWN_LINE}
STYLES |= {dots[:2]: number for dots, number in STYLES.items() if dots[:2] == dots[2:]}
BLACK, USUAL, MOST_PENS = 1, 1, 8  # pens. The programs let you pick 8 of them
MOST_LAYERS = 99


LIMITS = Limits(
    program=PROGRAM,
    unit="mm",
    shapes=(Line, Lines, Arc, Area, Hatch, Text),
    styles=tuple(STYLES),
    in_dots=True,
    weights=tuple(range(1, 100)),
    paper=atari.WHITE,
    layers=MOST_LAYERS,
    layer_name=0,
    text=MOST_LETTERS,
    letters="utf-8",
    length_of=len,
    slants=True,
    underlines=True,
    wide_pens=True,
    wide_lines=True,
    spacing=True,
    holes=True,
    ends=True,
    several=True,
    groups=True,
    rules=True,
    dimensions=("linear", "aligned", "diameter", "radius", "angle"),
    keeps_fill=lambda fill: True,
)
WITHOUT_GROUPS = replace(LIMITS, groups=False)  # as Campus Draft draws a symbol in a drawing, and then stops


def write(original, version=None):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was.
    """
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    kind = VERSIONS[version] if version else source.kind if source and source.kind in VERSIONS.values() else raw.CAD
    if before and before == replace(original, format=before.format) and (not version or kind == source.kind):
        return source.data, []
    return _Writer(original, source, before, kind).run()


class _Writer(Writer):
    program, shows_paper, letters = PROGRAM, False, LETTERS
    measures = dimensions.ROTATED, dimensions.ALIGNED, dimensions.DIAMETER, dimensions.RADIUS, dimensions.THREE_POINT
    measures += (dimensions.ANGULAR,)

    def __init__(self, original, source, before, kind):
        self.original, self.kind, self.same, self.notes = original, kind, {}, []
        self.paper = paper_for(original, SHEETS, SHEETS[1], LETTERS)
        alike = before and source.head and (before.sheets, before.views) == (original.sheets, original.views)
        self.source, self.ours = source if alike else None, bool(before)
        if alike:
            were = {item.id: item for item in before.objects}
            self.same = {
                item.id: item.source
                for item in original.objects
                if were.get(item.id) == item
                and (kind == source.kind or item.source.kind not in (raw.SYMBOL, raw.PLAIN_ANGLE))
            }
        self.scale = 1 / self.paper.scale
        self.move = tuple(-place * self.scale if place else 0 for place in self.paper.corner)
        if self.paper.chosen:
            self.notes.append(f"scale-changed: It's at 1:{self.paper.scale:g} on the sheet")
        self.pens = {}

    def run(self):
        self.millimetre, self.rough = 1 / self.scale, ROUGH / self.scale
        plain = self.with_dimensions(copies_as_groups(self.original), self.same, self.on_paper)
        limits = WITHOUT_GROUPS if self.kind == raw.DRAFT else LIMITS
        self.new = simplify(at_real_size(plain), limits, ROUGH / self.scale, same=self.same)
        for note in self.notes:
            self.new.note(note)
        order = [layer.number for layer in self.source.layers] if self.source else []
        self.records = {number: [] for number in [*order, *sorted(self.new.layers)] if number in self.new.layers}
        for item in self.new.objects:
            if item.id in self.same:
                self.on(item.layer).append(item.source)
            else:
                for number, records in self.made(item, item.layer).items():
                    self.on(number).extend(records)
        head = raw.START + struct.pack(">2H", self.kind, 0) + packed_all((self.scale, *self.paper.size))
        return Document(head, self.layers()).to_bytes(), self.new.notes

    def on_paper(self, item):
        """How long a millimetre on the sheet is for something, in the drawing's unit."""
        view = self.original.views.get(item.view) if self.paper.whole else None
        return (view.scale if view else self.paper.scale) / dimensions.UNITS.get(self.original.unit, 1)

    def on(self, layer):
        """The records of a layer, or of the first one for something that isn't on any."""
        return self.records[layer if layer in self.records else min(self.records)]

    def layers(self):
        """The layers, where number 1 has the sheet and the scale, and one has to be the one to draw on."""
        found = []
        was = {layer.number: layer for layer in self.source.layers} if self.source else {}
        shown = [number for number in self.records if self.new.layers[number].visible]
        active = next((number for number in shown if number in was and was[number].state == raw.ACTIVE), None)
        active = active if active is not None else next((number for number in shown if number), None)
        home = 1 if 1 in self.records else min(self.records)
        for number, records in self.records.items():
            state = raw.ACTIVE if number == active else raw.VISIBLE if number in shown else raw.HIDDEN
            head = bytes((raw.LAYER_TAG, state, raw.LAYER.size, 0)) + struct.pack(">2I", 0, number)
            sheet = (packed_all(self.paper.size) if number == home else bytes(8)) + packed_all((self.scale,))
            if self.kind == raw.CAD:
                sheet = bytes(1) + sheet[1:]  # as the program writes it
            head += packed_all(self.move) + bytes(8) + sheet
            found.append(Layer(number, state, was[number].head if number in was else head, records))
        return found

    # Objects.

    def made(self, item, layer):
        """The records for an object, by their layers. Everything in a group becomes one symbol on each of those."""
        layer = layer if item.layer is None else item.layer
        found = {}
        self.found = found
        self.word = item.word
        for shape in item.shapes:
            self.shape(shape, layer if shape.layer is None else shape.layer)
        if not item.children:
            return found
        for child in item.children:
            for number, records in self.made(child, layer).items():
                found.setdefault(number, []).extend(records)
        name = letters.encode(" ".join((item.name or item.word).split()))[:14]
        return {number: [self.symbol(name, records)] for number, records in found.items() if records}

    def symbol(self, name, records):
        box = _box(records)
        if self.kind == raw.DRAFTER:
            data = bytes((raw.SYMBOL, raw.NAMED, 38, 0)) + bytes(4) + packed_all(box * 2)
            return Record(data[:38], records)  # the program's own stop before the last two bytes too
        body = bytes(4) + packed_all(box) + name + bytes(2 - len(name) % 2)
        return Record(bytes((raw.SYMBOL, raw.NORMAL, len(body) + 4, 0)) + body, records)

    def add(self, kind, layer, pen, body, style=atari.SOLID):
        if len(body) + 4 > raw.LONGEST:
            raise AssertionError("A record is too long")
        number = self.pen_for(pen, layer)
        self.found.setdefault(layer, []).append(Record(bytes((kind, 1, len(body) + 4, number << 3 | style)) + body))

    def pen_for(self, pen, layer):
        """The number of a pen, where each colour and width gets its own, and any after the last one the nearest."""
        rgb, known = tuple(self.new.rgb(pen.colour, layer) or atari.BLACK), self.pens
        if self.ours and rgb == atari.BLACK and 0 < (pen.colour.number or 0) < 32:
            return pen.colour.number
        width = round(pen.width if pen.on_paper else pen.width * self.scale, 2) or round(
            max(0, pen.weight - 1) * DOT, 2
        )
        look = rgb, width
        if look not in known:
            if len(known) < MOST_PENS:
                known[look] = len(known) + 1
            else:
                known[look] = known[min(known, key=lambda other: (math.dist(other[0], rgb), abs(other[1] - width)))]
            if rgb != atari.BLACK:
                self.new.note("colour-changed: Colours became the numbers of pens, which are all black on the screen")
            if width:
                self.new.note("width-changed: Widths became the numbers of pens, as the file doesn't have any")
        return known[look]

    def at(self, point):
        """A place in millimetres on the sheet."""
        return tuple(value * self.scale + move for value, move in zip(point[:2], self.move, strict=True))

    def shape(self, shape, layer):
        if isinstance(shape, Lines) and self.word == WORDS[raw.HATCH]:
            self.hatching(shape.lines, shape.pen, layer)
        else:
            super().shape(shape, layer)

    def line(self, points, pen, layer):
        places, style = [self.at(point) for point in points], self.style(pen.dots, STYLES, atari.SOLID)
        kept = [a for a, b in itertools.pairwise([*places, None]) if a != b]
        for start, end in itertools.pairwise(kept if len(kept) > 1 else kept * 2):
            self.add(raw.LINE, layer, pen, packed_all((*start, *end)), style)

    def arc(self, shape, layer):
        start, end = sorted((shape.start, shape.end))
        turn = min(math.degrees(end - start), 360)
        centre = self.at(shape.centre)
        first = figures.towards(centre, start, shape.radius * self.scale)
        self.add(
            raw.ARC,
            layer,
            shape.pen,
            packed_all((*centre, *first, 0, 0, turn)),
            self.style(shape.pen.dots, STYLES, atari.SOLID),
        )

    def text(self, shape, layer):
        rows = shape.text.split("\n")
        lean = min(max(raw.UPRIGHT - round(math.degrees(shape.slant)), 5), 175)
        high = shape.height / math.sin(math.radians(lean))
        longest = max(rows, key=len)
        fits = _fitted(longest, high, shape.length)
        if fits < 0.99 * high:
            self.new.note("text-changed: Some letters are smaller, as each one takes up as much as it's high")
        for number, row in enumerate(rows):
            if not row.strip():
                continue
            self.check(row)
            along = {"left": 0, "centre": -0.5, "right": -1}[shape.align] * len(row) * fits
            down = number * shape.line_spacing * shape.height
            place = figures.towards(shape.position, shape.angle, along)
            place = figures.towards(place, shape.angle - math.pi / 2, down)
            places = *self.at(place), _degrees(shape.angle), fits * self.scale
            look = raw.UNDERLINED if shape.underlined else 0
            body = packed_all(places) + struct.pack(">2H", lean, look) + _ended(row)
            self.add(raw.TEXT, layer, replace(shape.pen, width=0, weight=1), body)

    def check(self, text):
        if letters.decode(letters.encode(text)) != text:
            self.new.note("text-lost: Campus CAD doesn't have some of the letters")

    def fits(self, item):
        style = item.shapes[0].style
        if (
            style.arrow_size
            and abs(style.arrow_size / figures.LENGTH - 1) > 0.2
            and {*style.arrows} <= {"arrow", "open"}
        ):
            self.notes.append("dimension-changed: The arrows of dimensions have the size that the program gives them")
        return item

    def dimension(self, shape, layer):
        """One of the program's own dimensions, which has every line of it but the arrows."""
        style, measure = shape.style, dimensions.measure_of(shape)
        places = {name: self.at(point) for name, point in shape.points.items()}
        tips = [self.at(tip) for tip in measure.tips]
        ends = [figures.ENDS.get(kind, figures.NOTHING) for kind in style.arrows]
        if style.outside:
            ends = [figures.OUTSIDE if kind == figures.ARROW else kind for kind in ends]
        kind, turn = raw.POINTS, 0
        way, out = way_to(*tips), [figures.INSET * (end == figures.OUTSIDE) for end in ends]
        line = [towards(tips[0], way, -out[0]), towards(tips[1], way, out[1])]
        if shape.kind == "radius":
            points, ends = [places["edge"], places.get("line end", places["centre"])], [ends[1], figures.NOTHING]
        elif shape.kind == "diameter" and "corner" in places:
            kind = raw.ROUND
            if math.dist(places["corner"], tips[0]) < math.dist(places["corner"], tips[1]):
                line, ends = line[::-1], ends[::-1]
            points, ends = [places["line"], places["corner"], places["line end"], *line[::-1]], ends[::-1]
        elif shape.kind == "diameter":
            points = line
        elif shape.kind == "angle":
            turn, sides = measure.value, [places["start"], places["end"]]
            # Campus Draft stops at an angle without sides, so there they're only as long as they have to be.
            kind = raw.ANGLE if any(style.sides) or self.kind != raw.CAD else raw.PLAIN_ANGLE
            points = [places["corner"], tips[0]]
            if kind == raw.ANGLE:  # which has the end first
                points, ends = [sides[1], tips[1], sides[0], tips[0], places["corner"], tips[0]], ends[::-1]
        else:
            kind, points = raw.LENGTH, []
            for point, tip, there in zip((places["first"], places["second"]), tips, style.sides, strict=True):
                past = style.past if there and math.dist(point, tip) > 1e-9 else 0
                points += [point if there else tip, towards(tip, way_to(point, tip), past)]
            points += line
        texts, numbers = [shape.text], style.numbers
        if numbers.more or numbers.less:
            texts += [f"{numbers.more:+g}", f"{-numbers.less:+g}"]
        for text in texts:
            self.check(text)
        middle, angle = places["text"], way_to(places["text"], places["text end"])
        length = 2 * math.dist(middle, places["text end"])
        height = _fitted(shape.text, style.height, length)
        start = towards(middle, angle, -height * len(shape.text) / 2)
        start = towards(start, angle - math.pi / 2, height / 2)
        body = packed_all((*start, _degrees(angle), height))
        body += struct.pack(">2H", raw.UPRIGHT, raw.LIMITED if len(texts) > 1 else 0) + bytes(ends)
        body += packed_all(itertools.chain(*points))
        if turn:
            body += packed_all((math.degrees(turn),))
        room = (raw.LONGEST - 4 - len(body)) // len(texts) - 2
        body += b"".join(_ended(text[:room]) for text in texts)
        self.add(kind, layer, replace(shape.pen, width=0, weight=1), body)

    def hatching(self, lines, pen, layer):
        """Lines that are one thing."""
        outside, self.found = self.found, {}
        for points in lines:
            self.line(points, pen, layer)
        members, self.found = self.found.get(layer), outside
        if members:
            data = bytes((raw.HATCH, 1, 24, 0)) + bytes(4) + packed_all(_box(members))
            self.found.setdefault(layer, []).append(Record(data, members))


def _fitted(text, height, length):
    """How high the letters are for a text to be about as long as it should, as each one takes up as much as it's high."""
    usual = len(text) * height
    return height if not length or usual <= length * LONGER else max(length * LONGER / len(text), height * SMALLEST)


def _ended(text):
    """A text with the 0 that ends it, and another if it needs that to be even."""
    data = letters.encode(text)
    return data + bytes(2 - len(data) % 2)


def _degrees(angle):
    """An angle from 0 up to a whole turn, without the last few figures."""
    return round(math.degrees(angle) % 360, 5) % 360


def _box(records):
    """The corners of a box around some records."""
    places = []
    for record in records:
        values = record.numbers
        if record.kind == raw.ARC:
            radius = math.dist(values[:2], values[2:4])
            values = [values[0] - radius, values[1] - radius, values[0] + radius, values[1] + radius]
        elif record.kind == raw.TEXT:
            values = record.letters[:2]
        elif record.kind in raw.GROUPS:
            values = raw.numbers(record.data[raw.BOX : raw.NAME])
        elif len(values) % 2:
            values = values[:-1]
        places += zip(values[::2], values[1::2], strict=True)
    xs, ys = zip(*places, strict=True)
    return min(xs), min(ys), max(xs), max(ys)
