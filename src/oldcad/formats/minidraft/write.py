"""Turns a general drawing into a MiniDraft file."""

import math
import struct
from dataclasses import replace
from unicodedata import normalize

from oldcad.formats.minidraft import document as raw
from oldcad.formats.minidraft import letters
from oldcad.formats.minidraft.convert import (
    BIGGEST,
    FONTS,
    GUIDES,
    OVER,
    PLAIN,
    PROGRAM,
    REPLACE,
    SEE_THROUGH,
    WIDEST,
    convert,
)
from oldcad.formats.minidraft.document import Document, Header, Record
from oldcad.formats.multicad import letters as later
from oldcad.formats.multicad import tables
from oldcad.formats.multicad.write import LIMITS as LATER
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Area, Ellipse, Fill, Line
from oldcad.shared import atari, curves, geometry, parts, ruling
from oldcad.shared.atari import BOLD, DOTS, HOLLOW, ITALIC, PATTERN, UNDERLINED, encode
from oldcad.shared.black_and_white import INK, PAPER, in_black_and_white
from oldcad.shared.ends import ARROW, arrow_size
from oldcad.shared.extent import around
from oldcad.shared.fonts import atari as system
from oldcad.shared.lettering import KNOWN
from oldcad.shared.simplify import at_real_size, nearest_style, simplify

MOST_POINTS = 128  # in one line or area. The program crashed when a file had more
MOST = 119000  # bytes that there's room for
FURTHEST = 32767
WIDE = 3  # dots, for lines that have a width in another program's drawing. Any wider ones are areas, which are as wide at every zoom
MARGIN = 0.95  # how much of the sheet a drawing takes up, at most
LONGER = 1.02  # how much longer a text can be than it was
ROUGH = 0.75  # dots that the end of an arc can be from its place, as its angles are in tenths of a degree
USUAL = 0x20  # a mark that every text in the program's own letters has
BLACK = 8  # the pattern that's all dots


def _once(dashes):
    """Dashes and gaps without the second half, if that's the same as the first."""
    half = len(dashes) // 2
    return dashes[:half] if half % 2 == 0 and dashes[:half] == dashes[half:] else dashes


_STYLES = {_once(dots): number for number, dots in reversed(atari.DASHES.items())}
_FILLS = {dots: style for style, dots in reversed(DOTS.items())}
_SYSTEM = {font.name: (font, made) for made, font in FONTS.items()}

WIDTH = KNOWN[letters.LINE].width
LIMITS = replace(
    LATER,
    program="MiniDraft",
    styles=None,
    in_dots=False,
    dashes=1000,
    real_dashes=True,
    weights=tuple(range(1, WIDEST + 1, 2)),
    layers=2,
    layer_name=0,
    hides_layers=True,
    text=255,
    length_of=lambda text: later.length(text, letters.LINE) / WIDTH,
    points=MOST_POINTS,
    slants=(0, system.LEAN),
    underlines=True,
    bold=True,
    furthest=math.inf,
    keeps=lambda thing: isinstance(thing, Arc) or isinstance(thing, Ellipse) and not parts.untilted(thing).angle,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was. A block stays
    one, and anything else becomes a drawing.
    """
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    if before and before == original:
        return source.to_bytes(), []
    same = set()
    if before and (before.unit, before.front, before.views) == (original.unit, original.front, original.views):
        were = {item.id: item for item in before.objects}
        same = {item.id for item in original.objects if were.get(item.id) == item}
    else:
        source = None
    plain, coloured = in_black_and_white(at_real_size(original), same)
    plain, hidden = _with_guides(plain)
    new = simplify(plain, replace(LIMITS, unit="" if original.unit not in drawing.UNITS else "mm"), same=same)
    if coloured:
        new.note("colour-changed: Its colours are black and white, as the Atari's screen was")
    if len({found.layer for found in original.walk(hidden=True)}) > 1 + hidden:
        new.note("layer-changed: The layers were put together, as MiniDraft only has guides")
    if hidden and not source:
        new.note("layer-changed: What was on hidden layers became guides, which MiniDraft doesn't show or print")
    paper = _Paper(new, source)
    records = _Records(new, paper, same).run()
    data = Document(paper.header, records).to_bytes()
    if len(data) - raw.HEADER > MOST:
        new.note(f"file-info: It takes up {len(data) - raw.HEADER} bytes, and MiniDraft only has room for about {MOST}")
    return data, new.notes


def _with_guides(original):
    """The drawing with one layer for what there is to see and one for the rest, and whether there's any of that."""
    hidden = {number for number, layer in original.layers.items() if not layer.visible}
    scales = {number: layer.scale for number, layer in original.layers.items()}
    used = set()

    def on(number):
        used.add(GUIDES if number in hidden else PLAIN)
        return GUIDES if number in hidden else PLAIN

    def inside(item, outer=None):
        layer = outer if item.layer is None else item.layer
        shapes, drawn = (
            some
            and [
                _dark(shape) if shape.layer is None else replace(_dark(shape), layer=on(shape.layer)) for shape in some
            ]
            for some in (item.shapes, item.drawn)
        )
        children = [inside(child, layer) for child in item.children]
        scale = item.scale or scales.get(item.layer)
        number = None if item.layer is None else on(item.layer)
        return replace(item, layer=number, shapes=shapes, drawn=drawn, children=children, scale=scale)

    objects, symbols = ([inside(item) for item in some] for some in (original.objects, original.symbols))
    scale = next(filter(None, scales.values()), None)
    layers = {PLAIN: drawing.Layer(PLAIN, INK, scale=scale)}
    if GUIDES in used:
        layers[GUIDES] = drawing.Layer(GUIDES, INK, visible=False, scale=scale)
    return replace(original, objects=objects, symbols=symbols, layers=layers), GUIDES in used


def _dark(shape):
    """An area with white dots on black the other way round, with black ones on white, as the program only has those."""
    fill = getattr(shape, "fill", None)
    if not fill or fill.back != INK or fill.colour != PAPER or ruling.is_ruled(fill):
        return shape
    dots = bytes(255 - row for row in fill.dots)
    return replace(shape, fill=Fill(INK, cover=1 - fill.cover, back=PAPER, dots=dots))


class _Paper:
    """Where things go in the file, and how many dots there are to each of the drawing's units."""

    def __init__(self, new, source):
        self.scale = 1
        if source:
            self.header = source.header
            self.away = self.header.origin if self.header else (0, 0)
            return
        left, bottom, right, top = around(new)
        wide, high = right - left, top - bottom
        # Each dot is one of the printer's, which gives the most room.
        self.header = Header(columns=248, dots=1438, pins=1)
        if high > wide:
            self.header = replace(self.header, columns=247, landscape=0)
        room = [side / self.header.dot for side in self.header.sheet]
        if new.program != PROGRAM or not self.fits(wide, high, room):
            self.scale = self.best(wide, high, room)
        if new.unit:
            new.note(f"unit-changed: MiniDraft doesn't have units, and one of its dots is {1 / self.scale:g} mm here")
        elif self.scale != 1:
            new.note(
                f"scale-changed: It's {self.scale:g} times bigger"
                if self.scale > 1
                else f"scale-changed: It's {1 / self.scale:g} times smaller"
            )
        middle = (left + right) / 2, (bottom + top) / 2
        self.away = tuple(
            _whole(corner + side / 2 - place * self.scale)
            for corner, side, place in zip(self.header.corner, room, middle, strict=True)
        )
        if all(abs(place) <= FURTHEST for place in self.away):
            self.header.origin = self.away

    def fits(self, wide, high, room):
        return wide * self.scale <= room[0] * MARGIN and high * self.scale <= room[1] * MARGIN

    def best(self, wide, high, room):
        """The most dots for each unit that it fits on the sheet with. It's a round number, or one part of that."""
        if not max(wide, high):
            return 1
        for power in range(9, -31, -1):
            for step in (5, 2, 1):
                self.scale = step * 10**power if power >= 0 else 1 / ({5: 2, 2: 5, 1: 10}[step] * 10 ** (-power - 1))
                if self.fits(wide, high, room):
                    return self.scale
        return self.scale

    @property
    def millimetre(self):
        """How many of the drawing's units there are to one on paper."""
        return 1 / ((self.header or Header()).dot or Header().dot) / self.scale

    def at(self, point):
        x, y = (_whole(value * self.scale + more) for value, more in zip(point[:2], self.away, strict=True))
        return _near(x), _near(y)


class _TooFar(Exception):
    pass


def _whole(value):
    return math.floor(value + 0.5) if abs(value) < 1e15 else 10**15


def _near(value):
    if abs(value) > FURTHEST:
        raise _TooFar
    return value


class _Records:
    """Makes the records of a file."""

    def __init__(self, new, paper, same):
        self.new, self.paper, self.same = new, paper, same
        self.found = []

    def run(self):
        for item in self.new.objects:
            if item.id in self.same:
                self.found.append(item.source)
                continue
            self.was = item.source if isinstance(item.source, Record) else None
            for shape in item.shapes:
                self.guide = int((item.layer if shape.layer is None else shape.layer) == GUIDES)
                try:
                    self.shape(shape)
                except _TooFar:
                    self.new.note("object-lost: Something was too far away for MiniDraft, and was left out")
        return self.found

    def add(self, kind, numbers, look, text=b""):
        spare = b""
        if kind in (raw.LABEL, raw.TEXT):
            spare = bytes((1 + len(text)) % 2)
        self.found.append(Record(kind, tuple(map(_near, numbers)), bytes(look), self.guide, text, spare))

    def long(self, length):
        """How many dots long something is, and at least one."""
        return max(1, _whole(abs(length) * self.paper.scale))

    @property
    def fine(self):
        """How far short lines can be from a curve."""
        return 0.25 / self.paper.scale

    def shape(self, shape):
        if isinstance(shape, Area):
            self.area(shape)
        elif not hasattr(shape, "text"):
            self.stroke(shape)
        elif self.guide:
            self.new.note("text-lost: A hidden text was left out, as MiniDraft can't have one as a guide")
        else:
            self.text(shape)

    # Lines.

    def look(self, pen):
        """The width and style of a line. One that's too wide for the program has no style."""
        width = pen.width * self.paper.scale if pen.width else pen.weight
        if width > WIDEST + 1 or pen.width and width > WIDE and self.new.program != PROGRAM:
            return width, None
        width = 2 * _whole((width - 1) / 2) + 1 if width > 1 else 1
        dashes = pen.dots
        if any(pen.dashes):
            size = self.paper.scale * (self.paper.millimetre if pen.on_paper else 1)
            dashes = tuple(length * size for length in pen.dashes)
        if not any(dashes):
            return width, 1
        if width > 1:
            self.new.note("dash-lost: A wide line lost its dashes")
            return width, 1
        dashes = _once(dashes)
        near = nearest_style(dashes, _STYLES, sized=True)
        if near != dashes:
            self.new.note("dash-changed: A line has the nearest style there is")
        return width, _STYLES[near]

    def stroke(self, shape):
        pen, ends = shape.pen, getattr(shape, "ends", ("", ""))
        width, style = self.look(pen)
        if style is None:
            self.wide(shape)
            return
        if any(ends):
            usual = arrow_size(width, 1)[0] / self.paper.scale
            sizes = zip(ends, shape.end_sizes, strict=True)
            if not all(not end or end == "arrow" and (not size or 0.5 < size / usual < 2) for end, size in sizes):
                self.stroke(replace(shape, ends=("", ""), end_sizes=(0, 0)))
                for part in parts.line_ends(shape, self.paper.millimetre):
                    self.area(replace(part, pen=None, fill=Fill(part.fill.colour)))
                return
        # The gaps in a line cover what's behind them if it isn't see-through.
        mode = REPLACE if style == 1 else SEE_THROUGH
        look = [width, _ink(pen.colour), style, *(ARROW if end == "arrow" else 0 for end in ends), mode]
        if isinstance(shape, Line):
            self.line(shape, look)
        else:
            self.curve(parts.untilted(shape), look)

    def wide(self, shape):
        pen = shape.pen
        if any(pen.dashes) or any(pen.dots):
            self.new.note("dash-lost: A wide line lost its dashes")
        width = pen.width or pen.weight / self.paper.scale
        thin = replace(pen, width=0, weight=1, dashes=(), dots=())
        for points in curves.strokes(replace(shape, pen=thin), self.fine):
            for start in range(0, max(1, len(points) - 1), MOST_POINTS // 2 - 2):
                edge = geometry.widen(points[start : start + MOST_POINTS // 2 - 1], width)
                if edge:
                    self.area(Area([edge[:-1] if edge[0] == edge[-1] else edge], Fill(pen.colour)))

    def line(self, shape, look):
        points = [self.paper.at(point) for point in shape.places]
        points = [point for place, point in enumerate(points) if not place or point != points[place - 1]]
        if shape.closed and look[0] == look[2] == 1 and parts.is_box(points):
            self.box(points, _hollow(look[1]))
            return
        points = [*points, points[0]] if shape.closed and len(points) > 1 else points
        points = points * 2 if len(points) == 1 else points
        kind = raw.LINE if len(points) == 2 and (not self.was or self.was.kind != raw.POLYLINE) else raw.POLYLINE
        self.add(kind, [value for point in points for value in point], look)

    def curve(self, shape, look):
        """A circle or an ellipse, or part of one."""
        turn = shape.end - shape.start
        whole = abs(turn) >= math.tau * (1 - 1e-6)
        radii = (shape.radius,) if isinstance(shape, Arc) else shape.radii
        size = max(map(abs, radii)) * self.paper.scale
        rough = not whole and (size * math.radians(0.05) > ROUGH or abs(turn) < math.radians(0.5))
        if rough or size > FURTHEST or isinstance(shape, Ellipse) and shape.angle:
            self.new.note("curve-changed: A curve became short lines", self.fine)
            for points in curves.strokes(shape, self.fine):
                for start in range(0, len(points) - 1, MOST_POINTS - 1):
                    some = points[start : start + MOST_POINTS]
                    last = start + MOST_POINTS >= len(points)
                    ends = look[3] if not start else 0, look[4] if last else 0
                    self.line(Line(some, shape.pen), [*look[:3], *ends, look[5]])
            return
        kind = raw.ARC if isinstance(shape, Arc) else raw.ELLIPSE_ARC
        if whole and look[0] == look[2] == 1 and not any(look[3:5]) and not (self.was and self.was.kind == kind):
            self.round(shape, _hollow(look[1]))
            return
        angles = shape.start, shape.end
        if turn < 0:
            angles, look = angles[::-1], [*look[:3], look[4], look[3], look[5]]
        start, end = (0, 0) if whole else map(_tenths, angles)
        self.add(kind, [*self.paper.at(shape.centre), *map(self.long, radii), start, end or 3600], look)

    # Areas.

    def round(self, shape, look):
        radii = (shape.radius,) if isinstance(shape, Arc) else shape.radii
        kind = raw.CIRCLE if isinstance(shape, Arc) else raw.ELLIPSE
        self.add(kind, [*self.paper.at(shape.centre), *map(self.long, radii)], look)

    def box(self, points, look):
        (left, bottom), (right, top) = (tuple(map(way, *points)) for way in (min, max))
        self.add(raw.BOX, [left, bottom, right - left, top - bottom], look)

    def area(self, shape):
        fill, pen = shape.fill, shape.pen
        colour = _ink(fill.colour)
        (interior, style), mode = _FILLS.get(fill.dots, (PATTERN, BLACK)), REPLACE
        if fill.dots:
            mode = REPLACE if fill.back else SEE_THROUGH
        elif not colour:
            interior, colour = HOLLOW, _ink(pen.colour) if pen else 1
        around = pen and _ink(pen.colour) == colour and self.look(pen) == (1, 1) and not shape.open
        look = interior, colour, style, int(bool(around)), mode, 0
        edge = shape.boundaries[0]
        edge = edge if isinstance(edge, list) else parts.untilted(edge)
        self.edge(edge, look)
        if pen and not around:
            self.stroke(replace(edge, pen=pen) if not isinstance(edge, list) else Line(edge, pen, not shape.open))

    def edge(self, edge, look):
        if not isinstance(edge, list):
            whole = abs(edge.end - edge.start) >= math.tau * (1 - 1e-6)
            size = edge.radius if isinstance(edge, Arc) else max(edge.radii)
            if whole and not getattr(edge, "angle", 0) and size * self.paper.scale <= FURTHEST:
                self.round(edge, look)
                return
            self.new.note("curve-changed: A curve became short lines", self.fine)
            edge = curves.flatten(edge, self.fine)
            edge = edge[:-1] if math.dist(edge[0], edge[-1]) < 1e-9 else edge
        for points in geometry.cut_up(edge, MOST_POINTS - 1) if len(edge) >= MOST_POINTS else [edge]:
            points = [self.paper.at(point) for point in points]
            if parts.is_box(points) and not (self.was and self.was.kind == raw.POLYGON):
                self.box(points, look)
            else:
                self.add(raw.POLYGON, [value for point in points for value in point], look[:5])

    # Texts.

    def text(self, shape):
        if not shape.text.strip() or shape.height <= 0:
            return
        said, colour = bytes(encode(shape.text)), _ink(shape.pen.colour)
        if self.label(shape, said, colour):
            return
        if shape.underlined:
            for line in parts.underlines(shape):
                self.stroke(line)
        if shape.slant:
            self.new.note("text-changed: A text lost its slant")
        if shape.bold:
            self.new.note("text-changed: A bold text became an ordinary one")
        was = self.was if self.was and self.was.kind == raw.TEXT else None
        # The letters that are only lines have the brackets the wrong way round.
        name = shape.font if shape.font in (letters.FILLED, letters.LINE) else letters.LINE
        if not was and set(shape.text) & set("()"):
            name = letters.FILLED
        if set(shape.text) - {" "} - set(KNOWN[name].letters):
            self.new.note("text-lost: MiniDraft doesn't have some of the letters")
            shape = replace(shape, text="".join(_plain(letter, KNOWN[name].letters) for letter in shape.text))
            said = bytes(encode(shape.text))
        grid = shape.height / KNOWN[name].height
        usual = later.length(shape.text, name) * grid
        if shape.length and usual > shape.length * LONGER:
            grid *= shape.length * LONGER / usual
            if usual > shape.length * LONGER**2:
                self.new.note("text-changed: Some texts are smaller, as MiniDraft's letters are wider")
        size = min(FURTHEST, max(1, _whole(grid * self.paper.scale * 100)))
        up = letters.UNDER * size / 100 / self.paper.scale * (-1 if shape.mirrored else 1)
        x, y = shape.position[0] + up * math.sin(shape.angle), shape.position[1] - up * math.cos(shape.angle)
        style = USUAL | (OVER if shape.mirrored else 0)
        interior, pattern = (was.look[1], was.look[3]) if was else (PATTERN, BLACK)
        font = 1 if name == letters.FILLED else 3
        look = style, interior, colour, pattern, font, REPLACE
        self.add(raw.TEXT, [*self.paper.at((x, y)), _tenths(shape.angle), size], look, said)

    def label(self, shape, said, colour):
        """Write a text in the Atari's own letters, if it can be one."""
        if shape.font not in _SYSTEM or shape.mirrored:
            return False
        font, made = _SYSTEM[shape.font]
        height, quarters = shape.height * self.paper.scale / font.height * made, shape.angle / (math.pi / 2)
        best = max(1, _whole(height))
        if abs(quarters - round(quarters)) > 1e-6 or best > made * BIGGEST or abs(height - best) > 0.1 * height:
            return False
        if next((least for least in FONTS if best >= least), min(FONTS)) != made:
            return False
        style = BOLD * shape.bold | ITALIC * bool(shape.slant) | UNDERLINED * shape.underlined
        if self.was and self.was.kind == raw.LABEL:
            style |= self.was.look[3] & ~(BOLD | ITALIC | UNDERLINED)
        up = font.under * min(best / made, BIGGEST) / self.paper.scale
        x, y = shape.position[0] + up * math.sin(shape.angle), shape.position[1] - up * math.cos(shape.angle)
        look = struct.pack(">H4B", round(quarters) % 4 * 900, best, style, colour, REPLACE)
        self.add(raw.LABEL, self.paper.at((x, y)), look, said)
        return True


def _ink(colour):
    return 0 if colour == tables.PAPER or colour.rgb == tables.WHITE else 1


def _hollow(colour):
    """The look of an area that's only a line round what's behind it."""
    return HOLLOW, colour, 1, 1, SEE_THROUGH, 0


def _plain(letter, known):
    """A letter without its accent, if the one with it isn't there."""
    return letter if letter in known else "ss" if letter == "ß" else normalize("NFD", letter)[0]


def _tenths(angle):
    return round(math.degrees(angle) * 10) % 3600
