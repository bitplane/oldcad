"""Turns what's in a file from GFA-Draft into a general drawing.

The file only has straight lines and single letters, and some groups that say what they are. A circle in one of those is
a circle again here, letters that follow each other are one text, and the lines and the number of a dimension are one too.
"""

import itertools
import math
from dataclasses import replace

from oldcad.formats.gfadraft import document as raw
from oldcad.formats.gfadraft import letters
from oldcad.formats.gfadraft.document import Group
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Colour, Dimension, Ellipse, Line, Lines, Marker, Pen, Text, named
from oldcad.shared import atari

PROGRAM = "GFA-Draft"
INK = Colour(1, atari.BLACK)
GUIDE, CONSTRUCTION, DIMENSION, HATCHING, SYMBOL = "guide line", "construction line", "dimension", "hatching", "symbol"
WORDS = {raw.ROUND: "circle", raw.OVAL: "ellipse", raw.FIGURE: "text", raw.ENTRY: "entry", raw.BOX: "rectangle"}
WORDS |= {raw.CURVE: "spline", raw.LINES: HATCHING}
NAMES = {raw.LINES: b"\x01\0ngth\0\0", raw.FIGURE: b"\x04length"}  # of the two groups of a dimension
CODE = "line code"
NEAR = 1.6  # steps that a corner can be from the curve that it's on
SMOOTH = 15  # degrees that the chords of a curve turn at most. With more, somebody wanted corners
FEWEST_RULES = 4  # lines that make a hatching
FEWEST = 6  # corners of a line that's taken for a curve
EVEN = 1.6  # times more that one of its chords can turn than another
FURTHER = 2 / 48  # millimetres that a letter can be from where the one before ends
SLANTED = 3.0, 0.4  # millimetres that an arrow of a dimension is long, and half as wide
CROSSED = math.sqrt(2)  # and how far a cross goes each way
MOST_SPACES = 5
CLOSEST, FURTHEST = 0.5, 1.6  # times the usual that letters can be apart in one text


def convert(document):
    """What's in a file, in millimetres on the paper."""
    return _Converter(document).run()


class _Converter:
    def __init__(self, document):
        self.document, self.kind, self.numbers = document, document.kind, itertools.count(1)
        self.new = drawing.Drawing(PROGRAM, [], "mm", atari.WHITE, palette=atari.PENS, source=document)
        self.new.problem = document.problem

    def run(self):
        new = self.new
        for number, level in ((1, self.document), *self.document.levels.items()):
            self.zero = 0 if level.is_symbol else self.kind.zero
            self.signed = self.kind is raw.FIRST and not level.is_symbol
            self.sizes, self.here = self.document.sizes, None
            new.layers[number] = drawing.Layer(number, INK, scale=1)
            new.objects += self.objects(level.members, number)
            new.problem = new.problem or level.problem
        return new

    def made(self, word, layer, records, *shapes, **more):
        return drawing.Object(next(self.numbers), word, layer, shapes=list(shapes), source=tuple(records), **more)

    # Places.

    def point(self, record):
        """Where a record is, in millimetres."""
        return tuple(self.long(value) for value in record[1:])

    def long(self, value):
        value = value - 65536 if self.signed and value > 32767 else (value - self.zero) % 65536
        return round(value / raw.STEPS, 4)

    def record(self, code, point):
        """A record for a place where there wasn't one."""
        return code, *(round(value * raw.STEPS) + self.zero & 65535 for value in point)

    # What's in it.

    def objects(self, members, layer):
        found, place = [], 0
        while place < len(members):
            one, end = members[place], place + 1
            if isinstance(one, Group):
                figure = members[end] if end < len(members) else None
                if _is(one, raw.LINES) and isinstance(figure, Group) and _is(figure, raw.FIGURE):
                    made = self.dimension([one, figure], one.members, figure.members, layer)
                    found.append(made or self.group(one, layer))
                    end += bool(made)
                else:
                    found.append(self.group(one, layer))
            elif raw.is_letter(one[0]):
                number = (one[0] & raw.LETTER) // 2
                while end < len(members) and self.goes_on(members[place:end], members[end]):
                    end += 1
                if number == raw.MIDDLE:
                    found += self.middle(members[place:end], layer)
                else:
                    found += self.texts(members[place:end], layer)
            elif made := self.old_dimension(members, place, layer) or self.old_hatching(members, place, layer):
                made, end = made
                found.append(made)
            else:
                while end < len(members) and self.goes_on(members[place:end], members[end]):
                    end += 1
                found += self.line(members[place:end], layer)
            place = end
        return [item for item in found if item]

    def goes_on(self, so_far, record):
        """Whether the next record belongs to the same thing."""
        if isinstance(record, Group):
            return False
        first, last, code = so_far[0][0], so_far[-1], record[0]
        if raw.is_letter(first):
            if first & raw.LETTER == 2 * raw.MIDDLE:
                # The chords of an arc come after its middle.
                return bool(code & raw.IS_LINE) and bool(code & raw.IS_DRAWN) == (len(so_far) > 1)
            ended = last[0] & raw.LETTER == 2 * raw.END_OF_TEXT
            return (
                raw.is_letter(code) and not ended and code & raw.LETTER not in (2 * raw.MIDDLE, 2 * raw.START_OF_TEXT)
            )
        if raw.is_letter(code):
            return False
        pen = next((one[0] for one in so_far if one[0] & raw.IS_DRAWN), None)
        if code & raw.IS_DRAWN:
            return pen is None or pen == code
        # Shapes that were turned start again at each corner, from where the line before ended.
        return pen == code | raw.IS_DRAWN and not pen >> raw.GUIDE and record[1:] == last[1:]

    def line(self, records, layer, word=""):
        """A line with all its corners, or nothing if the pen only went somewhere."""
        code = next((one[0] for one in records if one[0] & raw.IS_DRAWN), None)
        before, self.here = self.here, records[-1][1:]
        if code is None:
            return []
        if records[0][0] & raw.IS_DRAWN:
            records = [(code & ~raw.IS_DRAWN, *(before or records[0][1:])), *records]
        points = [point for point, _ in itertools.groupby(map(self.point, records))]
        if len(points) == 1:
            points *= 2
        if code >> raw.GUIDE:
            return [self.made(GUIDE, layer, records, Marker(GUIDE, [points[0], points[-1]]))]
        if not word and len(points) > FEWEST:
            # Most of the curves in the older programs are only lines, which all turn by the same.
            for oval in (False, True):
                if made := self.curve(records, layer, oval, records, True):
                    return [made]
        closed = len(points) > 3 and points[0] == points[-1]
        line = Line(points[:-1] if closed else points, self.pen(code), closed)
        word = word or ("line" if code >> raw.WIDTH & 15 else CONSTRUCTION)
        made = self.made(word, layer, records, line)
        if number := code >> raw.CODE & 7:
            made.attributes[CODE] = drawing.Attribute(number + 1)
        return [made]

    def pen(self, code):
        """How a line looks. The usual width of 0.3 mm is only a line, as is none at all."""
        wide = code >> raw.WIDTH & 15
        width = round(wide * raw.THICKNESS, 2) if wide > 1 else 0
        return Pen(dots=self.kind.styles[code >> raw.STYLE & 3], width=width, on_paper=bool(width), colour=INK)

    def group(self, group, layer, deep=0):
        """What's in a group, which can have a curve in it or be a symbol."""
        records = list(group.records)
        kind = group.kind
        alone = kind in (raw.ROUND, raw.OVAL) and all(isinstance(member, tuple) for member in group.members)
        if alone and (made := self.curve(group.members, layer, kind == raw.OVAL, records)):
            return made
        if _is(group, raw.LINES):
            word = DIMENSION  # without its number
        else:
            word = WORDS.get(kind, SYMBOL)
        name = ""
        if word == SYMBOL:
            name = (group.first + group.last).split(b"\0")[0].decode("latin-1").strip()
        inner = self.objects(group.members, layer)
        if not inner:
            return None
        if kind == raw.LINES and all(type(one.shapes[0]) is Line for one in inner if one.shapes):
            looks = [one.shapes[0] for one in inner]
            if all(line.pen == looks[0].pen and not line.closed for line in looks):
                return self.made(word, layer, records, Lines([line.points for line in looks], looks[0].pen))
        if len(inner) == 1 and word != SYMBOL and not inner[0].children:
            only = inner[0]
            only.word, only.source = word, tuple(records)
            return only
        return self.made(word, layer, records, children=inner, name=name)

    # Curves.

    def middle(self, records, layer):
        """What comes after the middle of a circle: the chords of a part of one, or nothing."""
        if len(records) > 2 and (made := self.curve(records, layer, False, records)):
            return [made]
        centre = self.made("middle", layer, records[:1], Marker("centre", [self.point(records[0])]))
        return [centre, *(self.line(records[1:], layer) if len(records) > 1 else [])]

    def curve(self, members, layer, oval, records, even=False):
        """The circle or ellipse that some chords are part of, or None if they don't make one. With `even`, they have to
        turn by about the same too."""
        marks = [self.point(one) for one in members if raw.is_letter(one[0])]
        chords = [one for one in members if one[0] & raw.IS_LINE]
        codes = {one[0] for one in chords[1:]}
        if len(marks) > 1 or len(chords) < 3 or len(codes) != 1 or chords[0][0] & raw.IS_DRAWN:
            return None
        (code,) = codes
        if not code & raw.IS_DRAWN:
            return None
        points = list(map(self.point, chords))
        near = NEAR / raw.STEPS
        centre = marks[0] if marks else None
        if oval and not marks and points[0] == points[-1]:
            centre = tuple(round((min(values) + max(values)) / 2, 4) for values in zip(*points, strict=True))
        elif not oval and not marks:
            centre = _middle_of(points)
        if not centre:
            return None
        if oval:
            radii = _radii(points, centre, near)
        else:
            radius = sum(math.dist(centre, point) for point in points) / len(points)
            far = max(abs(math.dist(centre, point) - radius) for point in points)
            radii = (radius, radius) if far < near else None
        if not radii:
            return None
        ways = [math.atan2((y - centre[1]) / radii[1], (x - centre[0]) / radii[0]) for x, y in points]
        turns = [math.remainder(b - a, math.tau) for a, b in itertools.pairwise(ways)]
        turn = sum(turns)
        if max(map(abs, turns)) > math.radians(SMOOTH) or min(turns) * max(turns) < 0:
            return None
        # The last one can be shorter, as it goes to wherever somebody wanted the end.
        if even and max(map(abs, turns)) > EVEN * min(map(abs, turns[1:-1])):
            return None
        whole = points[0] == points[-1]
        start = ways[0] if turn > 0 else ways[-1]
        ends = (0, math.tau) if whole else (start % math.tau, start % math.tau + abs(turn))
        radii = tuple(round(radius, 3) for radius in radii)
        pen = self.pen(code)
        shape = Ellipse(centre, radii, 0, *ends, pen) if oval else Arc(centre, radii[0], *ends, pen)
        self.here = chords[-1][1:]
        word = WORDS[raw.OVAL if oval else raw.ROUND] if whole else "arc"
        line = Line(points[:-1] if whole else points, pen, whole)
        return self.made(word, layer, records, shape, drawn=[line], exact=True)

    # Texts.

    def texts(self, records, layer):
        """Letters as the lines of text that they make. Each has its own place, and spaces aren't always there."""
        shown, before = [], []  # what's in each line, with the records that don't show
        for record in records:
            letter = letters.decode((record[0] & raw.LETTER) // 2)
            if record[0] & raw.LETTER in (2 * raw.START_OF_TEXT, 2 * raw.END_OF_TEXT) or not letter.strip():
                (shown[-1].records if shown else before).append(record)
                continue
            if not self.sizes[record[0] >> raw.SIZE]:
                self.new.note("text-lost: There are letters without a size")
                continue
            place = self.point(record)
            if not shown or not shown[-1].add(letter, place, record):
                shown.append(_Row(self.kind, self.sizes, letter, place, record))
        if shown:
            shown[0].records[:0] = before
        return [self.made("text", layer, row.records, row.text()) for row in shown]

    # Dimensions.

    def dimension(self, groups, lines, figure, layer):
        """A dimension, with the lines and the number that the program drew for it."""
        if len(lines) < 2 or any(isinstance(one, Group) for one in lines) or lines[1][0] & 3 != 3:
            return None
        ends = [self.point(one) for one in lines[:2]]
        texts = self.texts([one for one in figure if isinstance(one, tuple)], layer)
        if ends[0] == ends[1] or len(texts) != 1:
            return None
        drawn = [
            made.shapes[0] for made in [*self.objects(lines[:2], layer), *self.objects([lines[1], *lines[2:]], layer)]
        ]
        drawn = _whole_ends(drawn)
        (text,) = texts[0].shapes
        records = raw.flat(groups)
        shape = Dimension("aligned", named(("first", "second"), ends), 0, text.text, Pen(colour=INK))
        return self.made(DIMENSION, layer, records, shape, drawn=[*drawn, text])

    def old_dimension(self, members, place, layer):
        """The dimension that starts at a place and where it ends, in the programs that don't put its lines in a group."""
        if self.kind is raw.PLUS_3:
            return None
        rest = []
        for one in members[place : place + 10]:
            if isinstance(one, Group) or raw.is_letter(one[0]):
                break
            rest.append(one)
        end = place + len(rest)
        figure = members[end] if end < len(members) else None
        if [one[0] for one in rest[:2]] != [1, 3] or len(rest) not in (2, 6, 10) or figure is None:
            return None
        tips = [self.point(one) for one in rest[:2]]
        size = (len(rest) - 2) // 2
        heads = [rest[2 : 2 + size], rest[2 + size :]] if size else []
        if size and not all(_is_head([self.point(one) for one in head], tips) for head in heads):
            return None
        if isinstance(figure, Group):
            groups = [*rest, figure] if _is(figure, raw.FIGURE) else None
            figure, end = figure.members, end + 1
        elif size and self.kind is raw.FIRST:
            first = end
            while end < len(members) and not isinstance(members[end], Group) and raw.is_letter(members[end][0]):
                end += 1
            groups = figure = members[first:end]
            said = "".join(letters.decode((one[0] & raw.LETTER) // 2) for one in figure)
            groups = [*rest, *figure] if said.strip().replace(".", "", 1).isdigit() else None
        else:
            groups = None
        made = groups and self.dimension(groups, rest, figure, layer)
        return (made, end) if made else None

    def old_hatching(self, members, place, layer):
        """The thin lines all going one way that start at a place, in the program that has no groups for them."""
        if self.kind is not raw.FIRST:
            return None
        lines, way, end = [], None, place
        while end + 1 < len(members) and not any(isinstance(one, Group) for one in members[end : end + 2]):
            pair = members[end : end + 2]
            if pair[0][0] >> raw.STYLE or [one[0] & 3 for one in pair] != [1, 3] or pair[1][0] >> raw.STYLE:
                break
            a, b = map(self.point, pair)
            angle = way if a == b and way is not None else math.atan2(b[1] - a[1], b[0] - a[0])
            near = 2 * NEAR / raw.STEPS / max(math.dist(a, b), NEAR / raw.STEPS)
            if way is not None and abs(math.remainder(angle - way, math.pi)) > near + 0.01:
                break
            way = angle if way is None and a != b else way
            lines.append([a, b])
            end += 2
        if len(lines) < FEWEST_RULES:
            return None
        self.here = members[end - 1][1:]
        return self.made(HATCHING, layer, members[place:end], Lines(lines, self.pen(raw.IS_LINE))), end


def _is(group, kind):
    """Whether it's one of the two groups of a dimension, whose name goes on at the end of it."""
    return (group.first + group.last).rstrip(b"\0 ") == NAMES[kind].rstrip(b"\0")


def _whole_ends(lines):
    """The lines of a dimension, where the later program has both halves of a line across an end, and all three sides of
    an arrow, on their own."""
    found = []
    for line in lines:
        last, points = found[-1].points if found else [], line.points
        if len(last) == len(points) == 2 and last[0] == points[0]:
            (x, y), (ax, ay), (bx, by) = last[0], last[1], points[1]
            if math.hypot(ax + bx - 2 * x, ay + by - 2 * y) < NEAR * 2 / raw.STEPS:
                found[-1] = replace(line, points=[last[1], points[1]])
            else:
                found[-1] = replace(line, points=[last[1], last[0], points[1]])
        elif len(last) == 3 and len(points) == 2 and {last[0], last[2]} == {*points}:
            found[-1] = replace(line, points=last, closed=True)
        else:
            found.append(line)
    return found


def _is_head(points, tips):
    """Whether it's an arrow or a cross at one of the ends of a dimension line."""
    if len(points) == 2:
        middle = [(a + b) / 2 for a, b in zip(*points, strict=True)]
        return min(math.dist(middle, tip) for tip in tips) < 0.05
    return points[0] == points[3] and points[1] in tips


def _middle_of(points):
    """The middle of the circle through three of some points that are far apart, or None if they're on a line."""
    last = len(points) * 2 // 3 if points[0] == points[-1] else len(points) - 1
    (ax, ay), (bx, by), (cx, cy) = points[0], points[last // 2], points[last]
    bx, by, cx, cy = bx - ax, by - ay, cx - ax, cy - ay
    area = 2 * (bx * cy - by * cx)
    if abs(area) < 1e-6:
        return None
    b, c = bx * bx + by * by, cx * cx + cy * cy
    return round(ax + (cy * b - by * c) / area, 4), round(ay + (bx * c - cx * b) / area, 4)


def _radii(points, centre, near):
    """How wide and high the level ellipse through some points is, or None if there isn't one."""
    squares = [((x - centre[0]) ** 2, (y - centre[1]) ** 2) for x, y in points]
    xx, xy, yy = (sum(a[i] * a[j] for a in squares) for i, j in ((0, 0), (0, 1), (1, 1)))
    x, y = (sum(a[i] for a in squares) for i in (0, 1))
    area = xx * yy - xy * xy
    if area < 1e-9 * max(1, xx * yy):
        return None
    across, up = (x * yy - y * xy) / area, (y * xx - x * xy) / area
    if across <= 0 or up <= 0:
        return None
    radii = 1 / math.sqrt(across), 1 / math.sqrt(up)
    off = max(abs(math.hypot(a * across**0.5, b * up**0.5) - 1) for a, b in (map(math.sqrt, pair) for pair in squares))
    return radii if off * min(radii) < near else None


class _Row:
    """Letters that follow each other."""

    def __init__(self, kind, sizes, letter, place, record):
        self.kind, self.font, self.look, self.records = kind, letters.font_of(kind), record[0] & ~raw.LETTER, [record]
        self.size = sizes[record[0] >> raw.SIZE]
        self.said, self.start = letter, place
        self.turn = (4 - (record[0] >> raw.TURN & 3)) % 4
        # The older programs have a third set of letters, which looks as if it was turned.
        self.free = self.turn == 3 and kind is not raw.PLUS_3
        self.mirrored = bool(record[0] & raw.MIRRORED)
        self.places = []  # how far along each letter would usually be, and is
        self.stretch = 1  # how much further apart the letters are than the program has them

    def way(self):
        """Which way the letters follow each other."""
        turn = self.turn + 2 * self.mirrored
        return round(math.cos(turn * math.pi / 2)), round(math.sin(turn * math.pi / 2))

    def add(self, letter, place, record):
        """Take another letter, if it's where it should be after some spaces."""
        if record[0] & ~raw.LETTER != self.look:
            return False
        away = place[0] - self.start[0], place[1] - self.start[1]
        if self.free and len(self.said) == 1 and abs(away[1]) < FURTHER and away[0] > 0:
            self.turn = 0  # as it goes along
        cos, sin = self.way()
        along, up = away[0] * cos + away[1] * sin, away[1] * cos - away[0] * sin
        if abs(up) > FURTHER:
            return False
        for spaces in range(MOST_SPACES):
            said = self.said + " " * spaces + letter
            there = letters.starts(self.kind, said)[0][-1] * self.size
            if abs(there * self.stretch - along) < FURTHER * (1 + 0.5 * len(said)):
                break
            if along <= 0 or there * CLOSEST > along:
                return False
            stretch = along / max(there, 1e-9)
            if stretch < FURTHEST and all(abs(one * stretch - other) < FURTHER for one, other in self.places):
                # The ones before it are as far apart as well.
                self.stretch = stretch
                break
        else:
            return False
        self.places.append((there, along))
        self.said, self.free = said, False
        self.records.append(record)
        return True

    def text(self):
        if self.free:
            self.turn = 0  # as there's only one letter, and nobody turns those this way much
        angle = (self.turn + 2 * self.mirrored) * math.pi / 2
        base = letters.BASE / letters.HEIGHT * self.size * (-1 if self.mirrored else 1)
        place = (
            round(self.start[0] - base * math.sin(angle), 4),
            round(self.start[1] + base * math.cos(angle), 4),
        )
        length, width = (
            size * self.size for size in (letters.starts(self.kind, self.said)[1], letters.WIDTH / letters.HEIGHT)
        )
        length = (length - width) * self.stretch + width
        return Text(
            place,
            self.said,
            self.font,
            self.size,
            width,
            angle % math.tau,
            mirrored=self.mirrored,
            bold=bool(self.look >> raw.SECOND_SET & 1),
            length=length,
            letter_spacing=(self.stretch - 1) * letters.STEP / letters.WIDTH,
            pen=Pen(colour=INK),
        )
