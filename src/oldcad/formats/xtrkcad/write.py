"""Turns a general drawing into an XTrkCad plan.

Whatever came from one and hasn't changed keeps its lines, so tracks stay tracks. Everything else becomes the lines,
arcs and texts that the program draws scenery with. It makes an object for each line itself, but one with many of them
opens and is saved as it was, and the unregistered program can't draw any more once there are 50 objects.
"""

import itertools
import math
import re
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.xtrkcad import document as raw
from oldcad.formats.xtrkcad import tables
from oldcad.formats.xtrkcad.convert import convert
from oldcad.formats.xtrkcad.document import Document
from oldcad.model.shapes import BY_LAYER, Arc, Area, Fill, Line, Lines, Marker, Pen, Place, Text
from oldcad.shared import curves, geometry, parts
from oldcad.shared.extent import around
from oldcad.shared.simplify import Limits, at_real_size, simplify

ROOM = 96, 48  # inches, for a new plan
MARGIN = 2  # from its corner to a drawing that has to be moved
LARGEST = 1200  # inches that a new drawing can go
LEAST_TEXT = 6  # points. A drawing with smaller texts is made bigger, as their sizes are whole numbers
FINE = 0.002  # inches that short lines can be from a curve
MOST_STROKES = 600  # in one object, which is as many as the program was given to open
MOST = 32000  # objects, as Windows 3.1 counts up to 32767
MOST_DASHES = 2000  # in one line
WIDEST = 32000
STEPS = [step * 10**power for power in range(30) for step in (1, 2, 5)]
ROUND = math.tau * (1 - 1e-9)

LIMITS = Limits(
    program="XTrkCad",
    about=("title", "comment"),
    unit="in",
    shapes=(Arc, Area, Line, Lines, Marker, Text),
    styles=None,
    weights=tuple(range(1, 101)),
    fills=(Fill(BY_LAYER),),
    paper=tables.WHITE,
    first_layer=0,
    layers=10,  # which is as many as there are in the test files
    layer_name=0,
    text=135,  # the longest that the program has saved for us
    letters=raw.LETTERS,
    aligns=("left",),
    length_of=lambda text: tables.width(text) / tables.LETTER,
    turned_text=(0,),
    wide_lines=True,
    several=True,
    holes=True,
)
HEAD = b"#XTrkCad Version: 1.1.2, Date: Sat Feb 01 12:00:00 1997", b"", b"VERSION 4"


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    source = original.source if isinstance(original.source, Document) else None
    if source and source.library:  # which only gives a plan, as that's the kind of file this makes
        source = None
    before = convert(source) if source else None
    if before and before == original and not source.problem:
        return source.data, []
    if before and before.unit != original.unit:
        source = before = None
    were = {item.id: item for item in before.objects} if before else {}
    # Something that's only on another layer is the same too.
    same = {item.id for item in original.objects if item.id in were and _as_it_was(item, were[item.id])}
    new = simplify(at_real_size(original), LIMITS, same=same)
    return _Writer(new, source, were, same).run(), new.notes


def _as_it_was(item, old):
    if item == old:
        return True
    return item.source.known and item.layer is not None and item == replace(old, layer=item.layer)


def _number(value):
    found = f"{value:.6f}"
    return "0.000000" if found == "-0.000000" else found


def _line(*values):
    words = (
        value if isinstance(value, str) else _number(value) if isinstance(value, float) else str(value)
        for value in values
    )
    return " ".join(words).encode(raw.LETTERS, "replace") + b"\r\n"


class _Writer:
    def __init__(self, new, source, were, same):
        self.new, self.source, self.were, self.same = new, source, were, same
        self.lines = []
        self.count = 0
        self.size = 1
        # The program knows a track by this number, and so do the ones that it's joined to.
        self.kept = {item.id for item in new.objects if item.id in same}
        self.numbers = (number for number in itertools.count(1) if number not in self.kept)
        self.room = ROOM

    def run(self):
        if not self.source:
            self.fit()
        for item in self.new.objects:
            if item.id in self.same:
                self.lines += self.as_it_was(item)
                self.count += 1
            else:
                if item.id in self.were and self.were[item.id].source.kind in raw.TRACKS:
                    self.new.note("line-changed: A track that was changed is only lines now")
                self.add(item)
            if self.count > MOST:
                raise FormatError(f"XTrkCad would need more than {MOST} objects for this")
        return Document(head=self.head(), records=[raw.Record("", self.lines)]).to_bytes()

    def as_it_was(self, item):
        """The lines of something from the file, whose neighbours and layer may have changed."""
        first, *rest = item.source.lines
        if item.source.known:
            first = re.sub(
                rb"^(\w+ +)\S+( +)\S+", lambda found: b"%s%d%s%d" % (found[1], item.id, found[2], item.layer), first
            )
        if item.source.kind in raw.TRACKS:
            rest = [self.end(line) for line in rest]
        return [first, *rest]

    def end(self, line):
        """The end of a track, which isn't joined to anything if that has gone or is only lines now."""
        found = re.match(rb"(\s+)T +(\d+) +", line)
        if not found or int(found[2]) in self.kept:
            return line
        return found[1] + b"E " + line[found.end() :]

    def head(self):
        layers = self.new.layers
        if self.source and not self.source.room:
            if any(not layer.visible for layer in layers.values()):
                self.new.note("layer-changed: Every layer shows now, as an export doesn't say which are hidden")
            return self.source.head
        mask = self.source.mask if self.source else -1
        for number, layer in layers.items():
            mask = mask | 1 << number if layer.visible else mask & ~(1 << number)
        current = self.source.current if self.source else 0
        if not mask >> max(0, current) & 1:
            # The program shows the one that it draws on.
            current = next((number for number in range(LIMITS.layers) if mask >> number & 1), current)
        layers = _line("LAYERS", mask, current)
        titles = {b"TITLE1 ": self.new.title, b"TITLE2 ": self.new.comment}
        titles = {word: word + " ".join(text.split()).encode("utf-8") + b"\r\n" for word, text in titles.items()}
        if self.source:
            old = dict(zip(titles, self.source.titles, strict=True))
            same = [word for word, text in old.items() if titles[word][7:-2].decode() == text.strip()]
            known = {word: line for word, line in titles.items() if word not in same} | {b"LAYERS ": layers}
            return [known.get(line[:7], line) for line in self.source.head]
        room = " x ".join(f"{length:.1f}" for length in self.room)
        head = [line + b"\r\n" for line in HEAD]
        return [*head, *titles.values(), _line("ROOMSIZE", room), _line("SCALE", "N"), layers]

    def fit(self):
        """Make the room big enough for a new drawing, and move that into it if it isn't there already."""
        if not any(item.shapes for item in self.new.objects):
            return
        left, bottom, right, top = (length / 25.4 for length in around(self.new))
        long = max(right - left, top - bottom)
        texts = [shape.height for item in self.new.objects for shape in item.shapes if isinstance(shape, Text)]
        least = min((height for height in texts if height > 0), default=0) / tables.CAPITAL * tables.POINTS
        size = 1
        if long > LARGEST:
            smaller = next((step for step in STEPS if long <= LARGEST * step), STEPS[-1])
            self.new.note(f"scale-changed: It's {smaller:g} times smaller, to fit in a room")
            size = 1 / smaller
        elif 0 < least < LEAST_TEXT:
            bigger = [step for step in STEPS if long * step <= LARGEST]
            size = next((step for step in bigger if least * step >= LEAST_TEXT), max(bigger, default=1))
            if size > 1:
                self.new.note(f"scale-changed: It's {size:g} times bigger, as the sizes of texts are whole numbers")
        self.size = size
        inside = min(left, bottom) * size >= 0 and max(right, top) * size <= LARGEST
        x, y = (0, 0) if inside else (MARGIN - left * size, MARGIN - bottom * size)
        place = Place.at((x, y), (size, size))
        for item in self.new.objects:
            item.shapes = [curves.moved(shape, place, FINE) for shape in item.shapes]
        needs = right * size + x + MARGIN, top * size + y + MARGIN
        self.room = tuple(max(least, math.ceil(need)) for least, need in zip(ROOM, needs, strict=True))

    # What goes in it.

    def add(self, item):
        """The objects for one of the drawing's. All its lines are in one if they're on the same layer."""
        self.strokes = []
        for shape in item.shapes:
            layer = item.layer if shape.layer is None else shape.layer
            layer = min(self.new.layers, default=0) if layer is None else layer
            if self.strokes and layer != self.layer or isinstance(shape, (Text, Marker)):
                self.finish()
            self.layer = layer
            if isinstance(shape, Text):
                self.text(shape)
            elif isinstance(shape, Area):
                self.area(shape)
            elif isinstance(shape, Marker):
                self.marker(item, shape)
            else:
                self.line(shape)
        self.finish()

    def finish(self):
        """Make an object of the lines there are so far."""
        if self.strokes:
            first = _line(raw.DRAW, next(self.numbers), self.layer, 0, 0, 0, 0.0, 0.0, 0.0)
            self.lines += [first, *self.strokes, b"\tEND\r\n"]
            self.count += 1
        self.strokes = []

    def rgb(self, colour):
        return tables.stored(self.new.rgb(colour, self.layer) or tables.BLACK)

    def width(self, pen):
        if pen.width:
            found = pen.width * tables.DOTS
        else:
            # As wide as it would be with the whole room on the screen.
            found = pen.weight * tables.ZOOM * max(1, self.room[0] / ROOM[0]) if pen.weight > 1 else 0
        return min(WIDEST, math.floor(found + 0.5))

    def drawn(self, *values):
        self.strokes.append(b"\t" + _line(*values))
        if len(self.strokes) >= MOST_STROKES:
            self.finish()

    def line(self, shape):
        look = self.rgb(shape.pen.colour), self.width(shape.pen)
        if isinstance(shape, Arc) and not any(shape.pen.dashes):
            self.arc(parts.untilted(shape), look)
            return
        lines = [[point[:2] for point in points] for points in curves.strokes(shape, FINE)]
        for points in self.dashes(lines, shape.pen.dashes):
            if len(points) == 1:
                points = points * 2
            for a, b in itertools.pairwise(points):
                if a != b or len(points) == 2:
                    self.drawn(raw.LINE, *look, *map(float, (*a, *b)))

    def dashes(self, lines, pattern):
        """The lines themselves, or all their dashes, as the program doesn't have any."""
        if not any(pattern):
            return lines
        length = sum(math.dist(a, b) for points in lines for a, b in itertools.pairwise(points))
        if length / sum(pattern) * len(pattern) > MOST_DASHES:
            self.new.note("dash-lost: A line with too many dashes doesn't have any")
            return lines
        return geometry.split_dashes(lines, pattern, MOST_DASHES)

    def arc(self, shape, look):
        # It always goes clockwise, from a bearing.
        start, sweep = max(shape.start, shape.end), abs(shape.end - shape.start)
        if not (shape.radius > 0 and sweep):
            return
        whole = sweep >= ROUND
        start = 0.0 if whole else math.degrees(math.pi / 2 - start) % 360
        self.drawn(
            raw.ARC, *look, *map(float, (shape.radius, *shape.centre[:2], start, 360 if whole else math.degrees(sweep)))
        )

    def area(self, shape):
        """The edges of an area, as there's nothing to fill one with."""
        fill = self.new.rgb(shape.fill.colour, self.layer)
        if not shape.pen and fill == tables.WHITE:
            self.new.note("fill-lost: An area that's the colour of the paper was left out")
            return
        self.new.note("fill-changed: A filled area is only its edges")
        pen = shape.pen or Pen(colour=shape.fill.colour)
        for edge in shape.boundaries:
            closed = not (shape.pen and shape.open)
            self.line(Line(edge, pen, closed) if isinstance(edge, list) else replace(edge, pen=pen))

    def marker(self, item, shape):
        if shape.kind == "note":
            note = item.attributes.get("text")
            words = str(note.value).split("\n") if note else []
            count = sum(len(line) + 1 for line in words)
            x, y = shape.places[0][:2]
            self.lines += [
                _line(raw.NOTE, next(self.numbers), self.layer, 0, 0, float(x), float(y), count),
                *(line.encode(raw.LETTERS, "replace") + b"\r\n" for line in words),
                b"    END\r\n",
            ]
            self.count += 1
        elif shape.kind == "point":
            self.line(Line(shape.places[:1] * 2, Pen()))
        else:
            self.new.note("marker-lost: A mark for the screen was left out")

    def text(self, shape):
        if not shape.text.strip() or not shape.height:
            return
        size = shape.height / tables.CAPITAL
        x, y = shape.position[:2]
        number = min(WIDEST, max(1, math.floor(size * tables.POINTS + 0.5)))
        place = float(x), float(y - size * tables.LIFT)
        self.lines.append(
            _line(raw.TEXT, next(self.numbers), self.layer, 0, 0, 0, *place, raw.quoted(shape.text), number)
        )
        self.count += 1
