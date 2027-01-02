"""Turns a general drawing into a file for GFA-Draft or GFA-Draft plus.

They only have straight lines and letters, and no scales: what's in the file is the sheet at its real size. Curves are
the short lines that the program would draw them with, in the same kinds of group, so it still knows what they are.
"""

import itertools
import math
from dataclasses import replace

from oldcad.errors import CannotWrite
from oldcad.formats.gfadraft import document as raw
from oldcad.formats.gfadraft import letters, own
from oldcad.formats.gfadraft.convert import CODE, CONSTRUCTION, HATCHING, PROGRAM, WORDS, convert
from oldcad.formats.gfadraft.document import Document, Group
from oldcad.model.shapes import Arc, Area, Dimension, Ellipse, Line, Lines, Pen, Text
from oldcad.shared import atari, curves, dimensions, geometry, lettering, native, parts, ruling
from oldcad.shared.copies import copies_as_groups
from oldcad.shared.ruling import Hatch
from oldcad.shared.scales import paper_for
from oldcad.shared.simplify import DOT, Limits, at_real_size, nearest_style, simplify

SHEETS = (297, 210), (420, 297), (594, 420), (841, 594), (1189, 841)
LETTERS = 3.5  # millimetres, that a text usually is high on paper
ROUGH = 0.03  # millimetres on paper that short lines can be from a curve
COARSE = 0.03, 0.1, 0.3, 1  # the same, each for when there's too much with the one before
CHORDS = 36  # of a circle in the program
SOLID = 0.35  # millimetres between the lines of a filled area
MOST_RULES = 300  # of those in one area
MOST_RECORDS = 21000  # in a level. All three programs opened one with this many
ALONE = WORDS[raw.ENTRY], WORDS[raw.BOX], WORDS[raw.CURVE]  # what has a group with only one thing in it
SQUARE = math.radians(1)  # that the turn of a text can be off before its letters become lines
CLOSEST = 0.75  # times what's usual that letters can be apart before they have to be smaller
SMALLEST = 0.6  # times, and no smaller than that
TALLER = 1.25  # times that a letter can be off before it becomes lines too
LIMITS = Limits(
    program=PROGRAM,
    unit="mm",
    shapes=(Line, Lines, Arc, Ellipse, Area, Hatch, Text),
    styles=raw.PLUS_3.styles[1:],
    in_dots=True,
    weights=tuple(range(1, 14)),
    paper=atari.WHITE,
    layers=raw.LEVELS,
    layer_name=0,
    hides_layers=False,
    text=250,
    letters="utf-8",
    length_of=len,
    slants=True,
    mirrored_text=True,
    bold=True,
    wide_pens=True,
    wide_lines=True,
    spacing=True,
    holes=True,
    ends=True,
    several=True,
    groups=True,
    keeps=lambda shape: isinstance(shape, Dimension) and isinstance(shape.style, own.Made),
    keeps_fill=lambda fill: True,
)


def write(original, version=None):
    """The bytes of a file, and notes on what it couldn't hold. There's only one, with everything on one level."""
    return _write(original, version)[0]


def write_files(original, version=None):
    """The bytes of each level's file, by what their names end in, and notes.

    Whatever was read from files like these and hasn't changed is written just as it was. Only a drawing that had several
    levels gets more than one.
    """
    (_, notes), levels = _write(original, version, True)
    return {f".{number - 1:03}": data for number, data in levels.items()}, notes


def _write(original, version, apart=False):
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    original = native.given_back(original, Document)
    kind = raw.PROGRAMS[version] if version else source.kind if source else raw.PLUS_3
    apart = apart and bool(source and source.levels)
    if before and before == replace(original, format=before.format) and kind is source.kind:
        if apart:
            levels = {1: source.data} | {number: level.data for number, level in source.levels.items()}
            return (source.data, []), levels
        if not source.levels:
            return (source.data, []), {1: source.data}
    return _Writer(original, source, before, kind, apart).run()


class _Writer:
    def __init__(self, original, source, before, kind, apart):
        self.original, self.kind, self.apart, self.same, self.notes = original, kind, apart, {}, []
        self.symbol = source if source and source.is_symbol and kind is source.kind else None
        sheets = [size for size in SHEETS if max(size) <= kind.widest]
        self.paper = paper_for(original, sheets, SHEETS[0], LETTERS)
        # The dimensions of a symbol, and its places, are only its own.
        if before and source.kind is kind and source.sizes == kind.sizes and not self.symbol:
            were = {item.id: item for item in before.objects}
            self.same = {item.id: item.source for item in original.objects if were.get(item.id) == item}
        self.scale = 1 / self.paper.scale
        self.move = tuple(-place * self.scale if place else 0 for place in self.paper.corner)
        self.fit()
        self.rough = ROUGH

    def fit(self):
        """Make a sheet that's too big for the program smaller, so that everything is still on it."""
        size = max(self.paper.size)
        if size > self.kind.widest:
            less = self.kind.widest / size
            self.scale, self.move = self.scale * less, tuple(place * less for place in self.move)
        if abs(self.scale - 1) > 1e-9:
            self.notes.append(f"scale-changed: It's at 1:{1 / self.scale:g} on the sheet")
        if self.scale != 1 or any(self.move):
            self.same = {}

    def run(self):
        plain = self.with_dimensions(copies_as_groups(self.original))
        plain = at_real_size(plain)
        self.new = simplify(plain, LIMITS, ROUGH / self.scale, same=self.same)
        for note in self.notes:
            self.new.note(note)
        clean = list(self.new.notes)
        for self.rough in COARSE:
            self.new.notes[:] = clean
            if self.rough != COARSE[0]:
                self.new.note("curve-changed: Curves have fewer corners, so that it all fits")
            levels = self.levels()
            most = max(map(len, levels.values()))
            if most <= MOST_RECORDS:
                break
        if most > raw.MOST // self.kind.unit - 1:
            raise CannotWrite(f"It has {most} points and letters on a level, which is more than GFA-Draft has room for")
        if most > MOST_RECORDS:
            self.new.note("file-info: It's more than the program has room for on one level")
        made = {number: raw.made(self.kind, records, bool(self.symbol)) for number, records in levels.items()}
        return (made[min(made)], self.new.notes), made

    def levels(self):
        """The records of each level."""
        found = {number: [] for number in sorted(self.new.layers)} if self.apart else {1: []}
        for item in self.new.objects:
            records = self.same[item.id] if item.id in self.same else [*raw.flat(self.made(item, item.layer))]
            found[item.layer if self.apart and item.layer in found else min(found)] += records
        if not self.apart and len({item.layer for item in self.new.objects}) > 1:
            self.new.note("layer-changed: Everything is on one level, as each of them is a file of its own")
        return found

    # Dimensions.

    def with_dimensions(self, original):
        """A drawing with the program's own dimensions, which only go along what they measure."""
        size = dimensions.UNITS.get(original.unit, 1)

        def make(item):
            view = original.views.get(item.view) if self.paper.whole else None
            paper = (view.scale if view else 1 / self.scale) / size
            return own.made(item, LETTERS * paper, paper, self.notes.append)

        return dimensions.remade(original, self.same, make, placed=False)

    # Objects.

    def made(self, item, layer):
        """The records and groups for an object."""
        layer = layer if item.layer is None else item.layer
        outside, self.found = getattr(self, "found", None), []
        self.code = self.line_code(item)
        self.thin = item.word in (CONSTRUCTION, HATCHING)
        for shape in item.shapes:
            self.shape(shape, layer if shape.layer is None else shape.layer, item.word)
        found, self.found = self.found, outside
        alone = len(item.shapes) == 1 and not item.children and item.word in ALONE
        for child in item.children:
            found += self.made(child, layer)
        if not (item.children or alone) or not found:
            return found
        kind = next((number for number, word in WORDS.items() if word == item.word and number != raw.LINES), None)
        if kind:
            return [Group(bytes((kind, 0, 0, 0)), members=found)]
        name = "".join(letter for letter in (item.name or item.word).upper() if letter.isascii() and letter.isalnum())
        name = ((name or "GROUP")[:4] + ".SYM").encode().ljust(8, b"\0")[:8]
        return [Group(name[:4], name[4:], found)]

    @staticmethod
    def line_code(item):
        """The number that somebody gave to a line, for the program's lists."""
        value = item.attributes[CODE].value if CODE in item.attributes else None
        return (int(value) - 1 if str(value).isdigit() and 1 <= int(value) <= 8 else 0) << raw.CODE

    def at(self, point):
        """A place on the sheet, in steps."""
        return tuple(
            round((value * self.scale + move) * raw.STEPS) for value, move in zip(point[:2], self.move, strict=True)
        )

    def fits(self, place):
        return all(0 <= value <= self.kind.widest * raw.STEPS for value in place)

    def record(self, code, place):
        return code, *(value + self.kind.zero & 65535 for value in place)

    def pen(self, pen):
        """The number of a line, for how it looks."""
        width = pen.width if pen.on_paper else pen.width * self.scale
        width = width or max(0, pen.weight - 1) * DOT
        step = 0 if self.thin and not width else min(max(round(width / raw.THICKNESS), 1), 15)
        if width and abs(step * raw.THICKNESS - width) > 0.06:
            self.new.note("width-changed: Some lines got the nearest width of the program")
        styles = self.kind.styles
        style = styles.index(nearest_style(pen.dots, styles[1:])) if any(pen.dots) else 0
        return raw.IS_LINE | style << raw.STYLE | step << raw.WIDTH | self.code

    def unseen(self, colour, layer):
        """Whether something has the colour of the paper, as everything here is black."""
        rgb = self.new.rgb(colour, layer)
        if rgb is None or tuple(rgb) == atari.BLACK:
            return False
        if tuple(rgb) == atari.WHITE:
            self.new.note("object-info: What has the colour of the paper was left out, as it would be black")
            return True
        self.new.note("colour-changed: Everything is black")
        return False

    def shape(self, shape, layer, word=""):
        if isinstance(shape, Area):
            self.area(shape, layer)
        elif isinstance(shape, Text):
            self.text(shape, layer)
        elif isinstance(shape, Dimension):
            self.dimension(shape, layer)
        elif isinstance(shape, Hatch):
            self.rule(shape.boundaries, [(shape.angle, shape.spacing)], shape.pen, layer)
        elif isinstance(shape, Lines):
            self.hatching(shape.lines, shape.pen, layer, word == HATCHING)
        elif isinstance(shape, Arc | Ellipse):
            self.ends(shape, layer)
            self.curve(shape, layer)
        else:
            self.ends(shape, layer)
            closed = shape.closed and len(shape.places) > 2
            self.line([*shape.places, shape.places[0]] if closed else shape.places, shape.pen, layer)

    def ends(self, shape, layer):
        """Arrows, as what they're made of."""
        if any(getattr(shape, "ends", ())):
            for part in parts.line_ends(shape, 1 / self.scale):
                self.shape(replace(part, pen=replace(part.pen, width=0, weight=1) if part.pen else None), layer)

    def line(self, points, pen, layer):
        if self.unseen(pen.colour, layer):
            return
        code = self.pen(pen)
        for places in self.inside([self.at(point) for point in points]):
            self.found.append(self.record(code, places[0]))
            self.found += [self.record(code | raw.IS_DRAWN, place) for place in places[1:]]

    def inside(self, places):
        """The pieces of a line that are on the sheet, as there are no numbers for the rest."""
        places = [a for a, b in itertools.pairwise([*places, None]) if a != b]
        places = places if len(places) > 1 else places * 2
        if all(map(self.fits, places)):
            return [places]
        self.new.note("object-changed: What's beside the sheet was cut off")
        most, found = self.kind.widest * raw.STEPS, []
        for piece in geometry.clip_line(places, (0, 0, most, most)):
            piece = [tuple(min(max(round(value), 0), most) for value in place) for place in piece]
            if len(piece) > 1:
                found.append(piece)
        return found

    def curve(self, shape, layer):
        """A circle, an ellipse or a part of one, as a group of its chords."""
        if self.unseen(shape.pen.colour, layer):
            return
        oval = isinstance(shape, Ellipse)
        radii = [abs(radius) * self.scale for radius in (shape.radii if oval else (shape.radius,) * 2)]
        turn = min(abs(shape.end - shape.start), math.tau)
        if not turn or not max(radii):
            return
        whole = turn > math.tau - 1e-6
        step = 2 * math.acos(max(0, 1 - self.rough / max(radii))) if max(radii) > self.rough else math.tau
        count = max(math.ceil(turn / step), math.ceil(CHORDS * turn / math.tau), 2)
        count = CHORDS * math.ceil(count / CHORDS) if whole and count <= 4 * CHORDS else count
        tilt = shape.angle if oval else 0
        centre = self.at(shape.centre)
        start = min(shape.start, shape.end)
        places = []
        for number in range(count + 1):
            way = start + turn * number / count
            x, y = radii[0] * math.cos(way), radii[1] * math.sin(way)
            x, y = x * math.cos(tilt) - y * math.sin(tilt), x * math.sin(tilt) + y * math.cos(tilt)
            places.append((centre[0] + round(x * raw.STEPS), centre[1] + round(y * raw.STEPS)))
        if whole:
            places[-1] = places[0]
        code = self.pen(shape.pen)
        pieces = self.inside(places)
        members = [self.record(raw.MIDDLE * 2, centre)] if self.fits(centre) and len(pieces) == 1 else []
        for piece in pieces:
            members.append(self.record(code, piece[0]))
            members += [self.record(code | raw.IS_DRAWN, place) for place in piece[1:]]
        if members:
            self.found.append(Group(bytes((raw.OVAL if oval else raw.ROUND, 0, 0, 0)), members=members))

    # Texts.

    def text(self, shape, layer):
        if not shape.text.strip() or not shape.height or shape.height <= 0 or self.unseen(shape.pen.colour, layer):
            return
        said = letters.known(shape.text)
        if said != shape.text.replace("\n", " "):
            self.new.note("text-changed: Some of the letters became the nearest ones that the program has")
        high = shape.height * self.scale
        sizes = [size for size in self.kind.sizes if size]
        size = min(sizes, key=lambda size: abs(math.log(size / high)))
        turn = shape.angle / (math.pi / 2)
        if (
            abs(turn - round(turn)) * math.pi / 2 > SQUARE
            or abs(shape.slant) > SQUARE
            or max(size / high, high / size) > TALLER
        ):
            rows = "\n".join(map(letters.known, shape.text.split("\n")))
            self.as_lines(replace(shape, text=rows), layer)
            return
        if abs(size / high - 1) > 0.02:
            self.new.note("text-changed: Some texts got the nearest size that the program has")
        for number, row in enumerate(shape.text.split("\n")):
            self.row(shape, letters.known(row), number, size)

    def row(self, shape, row, number, size):
        """One line of a text. Its letters are as far apart as they have to be for it to be as long as it was."""
        row = row.rstrip()
        if not row:
            return
        starts, usual = letters.starts(self.kind, row)
        longest = max((letters.known(row) for row in shape.text.split("\n")), key=len).rstrip()
        length = (shape.length or 0) * self.scale * (len(row) / max(1, len(longest)) if "\n" in shape.text else 1)

        def stretched(size):
            """How much further apart the letters have to be than they usually are."""
            wide = size * letters.WIDTH / letters.HEIGHT  # of the last one, which stays as it is
            return (length - wide) / (usual * size - wide) if length > wide and len(row) > 1 else 1

        if stretched(size) < CLOSEST:
            high = shape.height * self.scale
            less = [other for other in self.kind.sizes if SMALLEST * high <= other < size]
            size = max((other for other in less if stretched(other) >= CLOSEST), default=min(less, default=size))
        usual, wide, stretch = usual * size, size * letters.WIDTH / letters.HEIGHT, stretched(size)
        stretch = stretch if abs(stretch - 1) > 0.03 else 1
        if stretch != 1:
            self.new.note("text-changed: The letters of some texts are smaller, or closer together or further apart")
        turn = round(shape.angle / (math.pi / 2)) % 4
        cos, sin = ((1, 0), (0, 1), (-1, 0), (0, -1))[turn]
        along = {"left": 0, "centre": -0.5, "right": -1}[shape.align] * ((usual - wide) * stretch + wide)
        down = number * shape.line_spacing * shape.height * self.scale + letters.BASE / letters.HEIGHT * size
        x, y = (value * self.scale + move for value, move in zip(shape.position[:2], self.move, strict=True))
        look = self.kind.sizes.index(size) << raw.SIZE | bool(shape.bold) << raw.SECOND_SET
        look |= (4 - (turn + 2 * bool(shape.mirrored)) % 4) % 4 << raw.TURN | raw.MIRRORED * bool(shape.mirrored)
        found = []
        for letter, code, start in zip(row, letters.encode(row), starts, strict=True):
            right = along + start * size * stretch
            place = x + right * cos + down * sin, y + right * sin - down * cos
            # A letter starts a bit below the line that it's on, which can be the edge of the sheet.
            place = tuple(max(round(value * raw.STEPS), 0) if value > -size / 5 else -1 for value in place)
            if letter == " ":
                continue
            if self.fits(place):
                found.append(self.record(look | code << 1, place))
            else:
                self.new.note("text-lost: Some letters were beside the sheet")
        if found and self.kind is raw.PLUS_3:
            # That's how the program knows where a text starts.
            found.insert(0, (look | raw.START_OF_TEXT << 1, 0, 0))
        self.found += found

    def as_lines(self, shape, layer):
        """A text that's turned or a size that the program doesn't have, as the lines of its letters."""
        font = letters.font_of(self.kind)
        rows = lettering.drawn(shape, font, self.new.note)
        if rows is None:
            return
        members, outside = [], self.found
        self.found = members
        self.thin = False
        for row in rows if isinstance(rows, list | tuple) else [rows]:
            pen = Pen(colour=shape.pen.colour, width=0.6 if shape.bold else 0, on_paper=True)
            for points in row.lines if isinstance(row, Lines) else [row.points]:
                self.line(points, pen, layer)
        self.found = outside
        if members:
            self.found.append(Group(bytes((raw.FIGURE, 0, 0, 0)), members=members))

    def dimension(self, shape, layer):
        """One of the program's own dimensions: its line, what's at the ends of that, and the number."""
        self.thin = True
        start, end, place, along, far = shape.places
        outside, self.found = self.found, []
        for points, edge in own.drawn(shape.style, *(self.exact(point) for point in (start, end))):
            code = raw.IS_LINE | (0 if self.kind is raw.PLUS_3 or not edge else 1 << raw.WIDTH)
            for pieces in self.inside([tuple(round(value * raw.STEPS) for value in point) for point in points]):
                self.found.append(self.record(code, pieces[0]))
                self.found += [self.record(code | raw.IS_DRAWN, other) for other in pieces[1:]]
        lines, self.found = self.found, []
        angle = dimensions.way_to(place, along)
        height = math.dist(place, along)
        width = height * letters.WIDTH / letters.HEIGHT
        look = {"length": math.dist(place, far), "bold": shape.style.bold, "pen": shape.pen}
        self.text(Text(place, shape.text, "", height, width, angle, **look), layer)
        figure, self.found = self.found, outside
        if len(figure) == 1 and isinstance(figure[0], Group):
            figure = figure[0].members
        if not lines or not figure:
            self.found += [*lines, *figure]
            return
        name = raw.LINES, raw.FIGURE
        groups = [Group(own.NAMES[number][:4], own.NAMES[number][4:]) for number in name]
        groups[0].members, groups[1].members = lines, figure
        if self.kind is raw.PLUS_3:
            self.found += groups
        elif self.kind is raw.PLUS_1:
            self.found += [*lines, groups[1]]
        else:
            self.found += [*lines, *figure]

    def exact(self, point):
        return tuple(value * self.scale + move for value, move in zip(point[:2], self.move, strict=True))

    # Areas.

    def area(self, shape, layer):
        """An area, as a hatching with close lines, and the lines round it."""
        fill = shape.fill
        if ruling.marks(fill) and not ruling.pairs(fill):
            self.new.note("fill-changed: A pattern became lines")
            edges = self.edges(shape.boundaries)
            lines = geometry.repeated_marks(edges, ruling.marks(fill), 1 / self.scale, geometry.MOST_CORNERS)
            self.hatching(lines, Pen(colour=fill.colour), layer)
        elif ruling.pairs(fill):
            lines = [(angle, spacing / self.scale) for angle, spacing in ruling.pairs(fill)]
            self.rule(shape.boundaries, lines, Pen(colour=fill.colour), layer)
        else:
            self.solid(shape, layer)
        if not shape.pen:
            return
        for boundary in shape.boundaries:
            if isinstance(boundary, Arc | Ellipse):
                self.curve(replace(boundary, pen=shape.pen), layer)
                continue
            points = [point[:2] for point in curves.flatten(boundary, self.rough / self.scale)]
            self.line(points if shape.open else [*points, points[0]], shape.pen, layer)

    def solid(self, shape, layer):
        rgb, fill = self.new.rgb(shape.fill.colour, layer), shape.fill
        if rgb is not None and tuple(rgb) == atari.WHITE:
            self.new.note("fill-info: An area that's the colour of the paper doesn't hide what's behind it")
            return
        edges = self.edges(shape.boundaries)
        if not edges:
            return
        self.new.note("fill-changed: A filled area has lines that are close together")
        across, up = (max(values) - min(values) for values in zip(*itertools.chain(*edges), strict=True))
        cover = fill.cover * (0.5 if fill.shade else 1)
        if fill.dots:
            cover = sum(byte.bit_count() for byte in fill.dots) / (8 * len(fill.dots))
        close = SOLID * max(1, self.rough / COARSE[1])
        spacing = max(close / self.scale / max(0.05, cover), min(across, up) / MOST_RULES)
        self.rule(shape.boundaries, [(0 if across >= up else math.pi / 2, spacing)], Pen(colour=fill.colour), layer)

    def edges(self, boundaries):
        rough = self.rough / self.scale
        edges = [[point[:2] for point in edge] for edge in curves.boundaries(Area(boundaries, None), rough)]
        return [edge for edge in edges if len(edge) > 2]

    def rule(self, boundaries, ways, pen, layer):
        """Lines all over an area, for angles and how far they're apart."""
        if edges := self.edges(boundaries):
            lines = [geometry.hatch_lines(edges, spacing, angle, geometry.MOST_CORNERS) for angle, spacing in ways]
            self.hatching(itertools.chain(*lines), pen, layer)

    def hatching(self, lines, pen, layer, thin=True):
        """Lines that are one thing."""
        outside, self.found, self.thin = self.found, [], self.thin or thin
        for points in lines:
            self.line(points, pen, layer)
        members, self.found = self.found, outside
        if members:
            self.found.append(Group(bytes((raw.LINES, 0, 0, 0)), members=members))
