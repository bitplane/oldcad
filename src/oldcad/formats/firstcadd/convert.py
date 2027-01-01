"""Turns what's in a First CADD file into a general drawing."""

import math

from oldcad.formats.firstcadd import document as raw
from oldcad.formats.firstcadd import places, tables
from oldcad.formats.firstcadd.places import Copy
from oldcad.model import drawing
from oldcad.model.shapes import Colour, Line, Lines, Marker, Place, Reference, Text

KINDS = {
    raw.POINT: "point",
    raw.LINE: "line",
    raw.RECTANGLE: "rectangle",
    raw.POLYGON: "polygon",
    raw.CIRCLE: "circle",
    raw.ARC: "arc",
    raw.ELLIPSE: "ellipse",
    raw.CURVE: "curve",
}
COMPONENT, LETTERS = "component", "text"
SHOWN = "definition"  # the kind of what's there to see in a file that only has definitions
NEAR = 1e-4  # how far a letter can be from the end of the one before, in sizes of the letter
MOST = 2000000  # points in all the copies that are worked out here
CURVE = 20  # pieces between two points of a curve, more or less
ACROSS = 16  # letters of a font in a row
UNKNOWN = "\ufffd"


def convert(document):
    """Damaged parts are dealt with when the file is read, so there's nothing left to be strict about."""
    return _Converter(document).run()


class _Converter:
    def __init__(self, document):
        self.document = document
        self.letters, self.components, self.loose = {}, {}, []
        members = self.loose
        for record in document.records:
            if record.kind in raw.STARTS:
                # The program keeps the first if there are two of the same name.
                known = self.letters if record.kind == raw.LETTER else self.components
                members = []
                known.setdefault(record.name, members)
            elif record.kind in raw.STARTS.values():
                members = self.loose
            else:
                members.append(record)
        self.count = 0
        self.cost = 0
        self.about = {}  # what matters about each component when it's copied
        self.numbers = {}  # of the symbols, by name

    def run(self):
        self.new = new = drawing.Drawing(
            program="First CADD",
            objects=[],
            unit="in",
            paper=tables.COLOURS[tables.PAPER],
            palette=tables.COLOURS,
            problem=self.document.problem,
            source=self.document,
        )
        self.numbers = {name: number for number, name in enumerate(self.components, 1)}
        self.count = len(self.numbers)
        for name, members in self.components.items():
            children = self.objects(members, name)
            symbol = drawing.Object(self.numbers[name], COMPONENT, name=_text(name), children=children)
            new.symbols.append(symbol)
        new.objects = self.objects(self.loose)
        if not self.loose:
            new.objects = self.shown()
        layers = {item.layer for item in new.objects} | {0}
        new.layers = {number: drawing.Layer(number, Colour(tables.BLACK)) for number in sorted(layers)}
        return new

    def shown(self):
        """What to look at in a file for a component or a font, which only has definitions in it."""
        used = {record.name for members in self.components.values() for record in members}
        found = []
        for name in self.components:
            if name not in used:
                shape = Reference(_text(name), target=self.numbers[name], colour=Colour(tables.BLACK))
                found.append(self.object(SHOWN, [shape], None))
        for number, name in enumerate(self.letters if not self.components else ()):
            down, along = divmod(number, ACROSS)
            origin = along * tables.STEP, -down * tables.LINE_SPACING
            record = raw.Record(raw.PLACED_LETTER, detail=name[-1] if name else 0, name=name)
            record.points = [origin, (1, 1), (0, 0)]
            item = self.text([record], None)
            item.word, item.source = SHOWN, None
            found.append(item)
        return found

    def object(self, kind, shapes, source, drawn=None):
        self.count += 1
        layer = 0 if source is None else source[0].layer if isinstance(source, list) else source.layer
        worked_out = drawn is not None
        return drawing.Object(self.count, kind, layer, shapes=shapes, drawn=drawn, worked_out=worked_out, source=source)

    def objects(self, records, inside=None):
        """The things in the drawing, or in a component, whose members always go on the layer of the copy."""
        found = []
        for row in _rows(records):
            record = row[0]
            if record.kind == raw.PLACED_LETTER:
                item = self.text(row, inside)
            elif record.kind == raw.PLACED_COMPONENT:
                item = self.copy(record, inside)
            else:
                shape = places.shape(record.kind, record.points, record.detail, tables.pen(record.colour, record.style))
                if record.kind == raw.POINT:
                    item = self.object(KINDS[record.kind], [Marker("point", list(record.points))], record, [shape])
                else:
                    item = self.object(KINDS[record.kind], [shape] if shape else [], record)
            if inside is not None:
                item.layer = None
            found.append(item)
        return found

    def copy(self, record, inside):
        name, copy = record.name, Copy.of(record)
        place = Place.at(copy.origin, copy.scale, math.radians(copy.angle))
        shape = Reference(
            _text(name), place, self.numbers.get(name), Colour(tables.pen(record.colour, 0).colour.number)
        )
        if name not in self.components:
            self.new.note("symbol-lost: A component that isn't in the file was left out")
        elif inside is not None and inside in self.names_in(name):
            self.new.note("symbol-lost: A component that has itself in it was left out")
            shape.target = None
        elif self.differs(name, copy):
            drawn = self.drawn(record, Copy())
            if self.cost <= MOST:
                return self.object(COMPONENT, [shape], record, drawn)
            self.new.note("scale-info: Some stretched copies may have the wrong curves, as there are so many")
        return self.object(COMPONENT, [shape], record)

    def text(self, row, inside):
        """The letters that follow on from each other, as one text."""
        first = row[0]
        copy, pen = Copy.of(first), tables.pen(first.colour, first.style)
        across, up = copy.scale
        slant = math.radians(copy.slant)
        width = abs(across) * tables.LETTER * math.cos(slant)
        shape = Text(
            copy.origin,
            "".join(map(_letter, row)),
            _text(_font(first)),
            abs(up),
            abs(width),
            math.radians(copy.angle) + (math.pi if across < 0 else 0),
            math.atan2(across * math.sin(slant), up) if slant else 0,
            line_spacing=tables.LINE_SPACING,
            proportional=False,
            mirrored=(across < 0) != (up < 0),
            pen=pen,
            length=abs(across) * (len(row) - 1) * tables.STEP + abs(width),
        )
        if all(record.name not in self.letters for record in row):
            self.new.note("text-changed: The letters of a text aren't in the file, so they're not the right ones")
            return self.object(LETTERS, [shape], row)
        drawn = _together([part for record in row for part in self.drawn(record, Copy())])
        if self.cost > MOST:
            self.new.note("text-lost: Some letters were left out, as there are so many")
        return self.object(LETTERS, [shape], row, drawn)

    def names_in(self, name):
        return self.known(name)[0]

    def known(self, name):
        """The names of everything in a component, and whether it has points, anything round, or anything turned."""
        if name in self.about:
            return self.about[name]
        names, seen = set(), [name]
        points = rounds = turned = False
        while seen:
            one = seen.pop()
            if one in names:
                continue
            names.add(one)
            for record in self.components.get(one) or self.letters.get(one) or ():
                points = points or record.kind == raw.POINT
                rounds = rounds or record.kind not in (*raw.PLACED, raw.POINT, raw.LINE, raw.RECTANGLE)
                if record.kind in raw.PLACED:
                    turned = turned or bool(math.remainder(record.points[2][0], 360))
                    seen.append(record.name)
        self.about[name] = names, points, rounds, turned
        return self.about[name]

    def differs(self, name, copy):
        """Whether a copy isn't only the component moved, scaled and turned, but has to be worked out again."""
        _, points, rounds, turned = self.known(name)
        if points and (copy.scale != (1, 1) or copy.angle % 90):
            return True
        return rounds and not copy.even or turned and not math.isclose(*copy.scale, rel_tol=1e-6)

    def drawn(self, record, outer, within=()):
        """What the program draws for a copy, with everything where it is in the drawing."""
        name, copy = record.name, Copy.of(record).inside(outer)
        letter = record.kind == raw.PLACED_LETTER
        found = []
        for member in () if name in within else (self.letters if letter else self.components).get(name, ()):
            self.cost += 1 + len(member.points) * (CURVE if member.kind == raw.CURVE else 1)
            if self.cost > MOST:
                break
            if member.kind in raw.PLACED:
                found += self.drawn(member, copy, (*within, name))
                continue
            # Letters have the looks of the text. On the screen the members of a component have the line type of the
            # copy, but on paper they have their own.
            looks = record if letter else member
            pen = tables.pen(looks.colour, looks.style)
            found.append(places.shape(member.kind, list(map(copy.point, member.points)), member.detail, pen))
        return _together(found)


def _together(shapes):
    """The shapes, with the lines that follow each other and have the same pen as one."""
    found = []
    for shape in filter(None, shapes):
        if isinstance(shape, Line) and len(shape.points) == 2:
            shape = Lines([shape.points], shape.pen)
        if isinstance(shape, Lines) and found and isinstance(found[-1], Lines) and found[-1].pen == shape.pen:
            found[-1].lines += shape.lines
        else:
            found.append(shape)
    return found


def _rows(records):
    """The records, with letters that make a line of text together."""
    row = []
    for record in records:
        if row and not _follows(row[-1], record):
            yield row
            row = []
        row.append(record)
    if row:
        yield row


def _follows(before, record):
    """Whether it's the next letter of the same text."""
    if before.kind != raw.PLACED_LETTER or record.kind != raw.PLACED_LETTER:
        return False
    looks = [(one.layer, one.colour, one.style, _font(one), one.points[1:]) for one in (before, record)]
    if looks[0] != looks[1]:
        return False
    copy, size = Copy.of(before), max(map(abs, before.points[1]))
    there = Copy(copy.origin, copy.scale, copy.angle).point((tables.STEP, 0))
    # Numbers have 24 bits, so further from 0 they're less exact.
    return math.dist(there, record.points[0]) <= NEAR * size + 1e-6 * max(map(abs, there))


def _font(record):
    """The name of the font, which is before the letter in the name of each of its letters."""
    return record.name[:-1] if record.name[-1:] == bytes([record.detail]) else record.name


def _letter(record):
    letter = chr(record.detail)
    return letter if letter.isprintable() else UNKNOWN


def _text(name):
    return name.decode("latin-1")
