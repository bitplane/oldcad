"""Turns a general drawing into a metafile that Easy-Draw can open.

It only opens what it could have made itself: each figure is an area and the line around it, between two
marks. A drawing that came from there keeps its settings, and whatever hasn't changed keeps its calls.
"""

import math
from dataclasses import dataclass, replace

from oldcad.formats.gem import document as raw
from oldcad.formats.gem import tables
from oldcad.formats.gem.convert import ARROW, PAGE, ROUND, SQUARE, Figure, convert
from oldcad.formats.gem.document import Document, Record
from oldcad.model.drawing import UNITS, Sheet, View
from oldcad.model.shapes import Arc, Area, Colour, Ellipse, Fill, Line, Outline, Pen, Reference, Text
from oldcad.shared import atari, curves, parts
from oldcad.shared.extent import around
from oldcad.shared.simplify import Limits, simplify, with_a_view

MOST_POINTS = 128  # in one line, which is what GEM can take
MOST_LETTERS = 120  # in one line of text
FURTHEST = 32000  # from the middle of the page, in units
SHADOW = 90  # units that one goes to the right and down
NEAR = 3  # units that a thing can be off and still be in line with another
MARGIN = 0.95  # how much of the page a drawing takes up, at most
VERSION = 226
WIDE = 10  # units for each dot of a pen
ROOM = 1.15  # for how much wider letters can be than they are here
LETTER = 0.6  # sizes, for how wide a letter usually is
# What there is before the first figure, as Easy-Draw writes it.
START = (
    Record(raw.MODE, (), (1,), 1),
    Record(raw.LINE_TYPE, (), (1,), 1),
    Record(raw.LINE_WIDTH, ((1, 0),), (), 1),
    Record(raw.LINE_COLOUR, (), (1,), 1),
    Record(raw.ENDS, (), (0, 0), 1),
    Record(raw.MARKER_TYPE, (), (1,), 1),
    Record(raw.MARKER_HEIGHT, ((1, 1),), (), 1),
    Record(raw.MARKER_COLOUR, (), (1,), 1),
    Record(raw.LETTER_ANGLE, (), (0,), 1),
    Record(raw.FONT, (), (1,), 1),
    Record(raw.TEXT_COLOUR, (), (1,), 1),
    Record(raw.ALIGN, (), (0, 0), 1),
    Record(raw.EFFECTS, (), (0,), 1),
    Record(raw.POINTS, (), (12,), 1),
    Record(raw.INTERIOR, (), (1,), 1),
    Record(raw.STYLE, (), (1,), 1),
    Record(raw.AREA_COLOUR, (), (1,), 1),
    Record(raw.EDGE, (), (1,), 1),
)
# Places in the settings of the page: how many figures and texts there are, its size, and how far apart the grid is.
FIGURES, TEXTS, PAPER, GRID = 2, 3, 4, 13
SETTINGS = (raw.PAGE, VERSION, 0, 0, 0, 0, 1, 0, 0, 7, 1, 1, 0, 228, 0, 0, 1, 1, 1, 0, 1, 1, *[-21846, 21845] * 8)
# The settings that each kind of call needs, in the order that Easy-Draw writes them.
ORDER = {
    "area": (raw.MODE, raw.INTERIOR, raw.STYLE, raw.USER_PATTERN, raw.AREA_COLOUR, raw.EDGE),
    "line": (raw.LINE_TYPE, raw.LINE_WIDTH, raw.ENDS, raw.LINE_COLOUR),
    "text": (raw.TEXT_COLOUR, raw.MODE, raw.FONT, raw.POINTS, raw.EFFECTS),
    "": (),
}
_LINES_AROUND = raw.ARC, raw.ELLIPSE_ARC, raw.ROUNDED
_STYLES = {dots: number for number, dots in reversed(atari.DOTS.items())}
_LINES = {atari.dashes(mask): number for number, mask in atari.LINES.items()}


def keeps(thing):
    """Whether something odd can stay as it is."""
    if isinstance(thing, Outline):
        arc = parts.arc_of(thing)
        return bool(arc and not arc.angle or parts.box_of(thing))
    if isinstance(thing, Ellipse):
        return not thing.angle
    if isinstance(thing, Reference):
        return thing.target is None and thing.name.lower().endswith(".img") and thing.place.square
    return isinstance(thing, Arc) or isinstance(thing, Line) and len(thing.points) + thing.closed <= MOST_POINTS


def _fills():
    """Every pattern, on white and with nothing behind it."""
    for back in (Colour(0, atari.WHITE), None):
        yield from (atari.fill(*style, Colour(1, atari.BLACK), back) for style in atari.DOTS)


LIMITS = Limits(
    program="Easy-Draw",
    unit="mm",
    shapes=(Line, Arc, Ellipse, Area, Text),
    styles=((), *(style for style in _LINES if style)),
    weights=tuple(range(1, 10)),
    fills=tuple(_fills()),
    palette=atari.PENS,
    paper=atari.WHITE,
    layers=1,
    layer_name=0,
    hides_layers=False,
    text=MOST_LETTERS,
    letters="utf-8",
    aligns=("left",),
    length_of=lambda text: tables.width(text) / LETTER,
    points=MOST_POINTS,
    turned_arcs=False,
    turned_text=False,
    slants=(0, tables.SLANT),
    underlines=True,
    bold=True,
    wide_lines=True,
    ends=True,
    several=True,
    groups=True,
    keeps=keeps,
    keeps_fill=lambda fill: bool(fill.dots) and not fill.lines and not fill.marks,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    source, same = original.source if isinstance(original.source, Document) else None, set()
    if source:
        before = convert(source, tolerant=True)
        if before == original:
            return source.to_bytes(), []
        # Anything but Easy-Draw's own files has to be made afresh for it, and so does another page.
        ours = before.program == original.program == "Easy-Draw" and before.front and not source.problem
        if ours and (before.unit, before.front, before.views) == (original.unit, original.front, original.views):
            were = {item.id: item for item in before.objects}
            same = {item.id for item in original.objects if were.get(item.id) == item}
        else:
            source = None
    paper, drawing = _Paper(source), original
    if not source:
        original = with_a_view(original)
        drawing = paper.choose(original)
    new = simplify(drawing, LIMITS, same=same)
    for text in paper.notes:
        new.note(text)
    builder = _Builder(new, paper, source)
    builder.objects(new.objects, same)
    return builder.document(source).to_bytes(), new.notes


class _Paper:
    """The page, and where things go on it."""

    def __init__(self, source):
        self.notes, self.shrunk, self.offset = [], 1, (0, 0)
        self.header = source.header if source else None

    def choose(self, original):
        """Find a page for a drawing. If the drawing doesn't have a sheet, it's put on one."""
        if original.front:
            self.for_sheet(original)
            return original
        box = around(original)
        needed = [high - low for low, high in zip(box[:2], box[2:], strict=True)]
        known = {layer.scale for layer in original.layers.values() if layer.scale}
        known |= {item.scale for item in original.everything() if item.scale}
        if len(known) == 1:
            scale = known.pop()
            number, fits = self.least([length / scale for length in needed])
            if not fits:
                self.notes.append(f"scale-changed: It's too big for Easy-Draw's paper at 1:{scale:g}, so it's smaller")
                scale = 0
        else:
            scale = 0
        if not scale:
            number = 0 if needed[1] >= needed[0] else 3
            room = [length / 10 * MARGIN for length in tables.PAGES[number][0]]
            least = max(need / length for need, length in zip(needed, room, strict=True))
            steps = (step * 10**power for power in range(-6, 30) for step in (1, 2, 5))
            scale = next(step for step in steps if step >= min(least, 1)) if least > 1 or 0 < least < 0.1 else 1
            if least > 1:
                scale = next(s * 10**p for p in range(30) for s in (1, 2, 5) if s * 10**p >= least)
            elif 0 < least < 0.1:
                scale = next(10**-p for p in range(1, 7) if p == 6 or 10 ** -(p + 1) < least)
        if scale != 1:
            self.notes.append(f"scale-changed: It's at 1:{scale:g} on the page")
        self.use(number)
        unit = UNITS.get(original.unit, 1)
        half = [length / 20 * scale for length in tables.PAGES[number][0]]
        middle = [(low + high) / 2 for low, high in zip(box[:2], box[2:], strict=True)]
        origin = tuple((length - place) / unit for length, place in zip(half, middle, strict=True))
        sheet = Sheet("", tuple(length / 10 for length in tables.PAGES[number][0]), "mm")
        objects = [replace(item, view=PAGE, scale=None) for item in original.objects]
        turn = next((view.turn for view in original.views.values() if view.turn), None)
        view = View(scale=scale, origin=origin, unit=original.unit if original.unit in UNITS else "mm", turn=turn)
        return replace(original, sheets=[sheet], views={PAGE: view}, objects=objects)

    def least(self, needed):
        """The number of the smallest page with room for something, and whether there is one."""
        sizes = [(size[0] * size[1], number) for number, (size, _, _) in enumerate(tables.PAGES)]
        for _, number in sorted(sizes):
            if all(need <= length / 10 for need, length in zip(needed, tables.PAGES[number][0], strict=True)):
                return number, True
        return 2 if needed[1] >= needed[0] else 5, False

    def for_sheet(self, original):
        """The page that's most like a sheet, and how its middle gets to the middle of that."""
        wanted = original.millimetres
        for place in (0, 2):
            for number, page in enumerate(tables.PAGES):
                size = [length / 10 for length in page[0]] if not place else page[2]
                if all(abs(a - b) < 1 for a, b in zip(size, wanted, strict=True)):
                    self.use(number)
                    page = [length / 10 for length in page[0]]
                    self.offset = tuple((a - b) / 2 for a, b in zip(page, wanted, strict=True))
                    return
        number, fits = self.least(wanted)
        self.use(number)
        page = [length / 10 for length in tables.PAGES[number][0]]
        if not fits:
            self.shrunk = min(a / b for a, b in zip(page, wanted, strict=True))
            self.notes.append("place-changed: The sheet is smaller, as Easy-Draw doesn't have paper that big")
        self.offset = tuple((a - b * self.shrunk) / 2 for a, b in zip(page, wanted, strict=True))

    def use(self, number):
        self.number = number
        size, (right, low), _ = tables.PAGES[number]
        size = tables.WRONG_SIZE if size == tables.PAGES[5][0] else size
        self.header = (-1, raw.WHOLE, 101, raw.FROM_TOP, 0, 0, 0, 0, *size, -right, low, right, -low, *[0] * 10)

    @property
    def steps(self):
        """How many units there are to a millimetre, across and up."""
        left, bottom, right, top = self.header[10:14]
        size = self.header[8:10]
        if size == tables.WRONG_SIZE:
            size = tables.PAGES[5][0]
        return (right - left) * 10 / size[0], (top - bottom) * 10 / size[1]

    def at(self, point):
        """A place in the file's units, from one in millimetres from the bottom left of the sheet."""
        found = []
        for value, away, step, start in zip(point, self.offset, self.steps, self.header[10:12], strict=False):
            found.append(_whole((value * self.shrunk + away) * step + start))
        return tuple(found)

    def long(self, length):
        return max(1, _whole(length * self.shrunk * self.steps[0]))


def _whole(value):
    return math.floor(min(max(value, -FURTHEST), FURTHEST) + 0.5)


@dataclass
class _Shape:
    """What Easy-Draw calls a figure: an edge, and what's in it and on it."""

    kind: str
    points: tuple
    values: tuple = ()
    fill: Fill | None = None
    pen: Pen | None = None
    ends: tuple = (SQUARE, SQUARE)
    shadow: Fill | None = None

    @property
    def edge(self):
        return self.kind, self.points, self.values

    def is_shadow_of(self, other):
        if self.pen or not self.fill or self.fill.dots or (self.kind, self.values) != (other.kind, other.values):
            return False
        moved = tuple((x + SHADOW, y + SHADOW) for x, y in other.points[:1]) + other.points[1:]
        if self.kind in ("box", "rounded", "closed"):
            moved = tuple((x + SHADOW, y + SHADOW) for x, y in other.points)
        near = zip(self.points, moved, strict=False)
        return len(self.points) == len(moved) and all(math.dist(a, b) <= NEAR for a, b in near)


class _Builder:
    """Makes the records of a file."""

    def __init__(self, new, paper, source):
        self.new, self.paper = new, paper
        self.records = []
        self.settings = {record.call: record for record in START}
        self.figures = self.texts = self.count = 0
        self.images = False

    # What's in the file.

    def document(self, source):
        first = [record for record in source.records[: len(START)]] if source else []
        usual = [record.call for record in START]
        first = first if [record.call for record in first] == usual else list(START)
        records = [record for record in source.records if record.extra == raw.PAGE] if source else []
        settings = list(records[0].values if records and len(records[0].values) == len(SETTINGS) else SETTINGS)
        settings[FIGURES], settings[TEXTS] = min(self.count, 32767), min(self.texts, 32767)
        header = list(self.paper.header)
        if source:
            kinds = [record for record in source.records if record.extra in (raw.KIND, raw.METRIC, raw.INCHES)]
        else:
            settings[PAPER], kind = self.paper.number, raw.INCHES
            if self.paper.number >= tables.METRIC_PAGES:
                settings[GRID], kind = 360, raw.METRIC
            kinds = [Record(raw.ESCAPE, (), values, raw.EXTRA) for values in ((raw.KIND, 3), (kind, 0))]
        points = [point for record in self.records for point in _reach(record)]
        if points:
            xs, ys = zip(*points, strict=True)
            header[4:8] = (_whole(value) for value in (min(xs), min(ys), max(xs), max(ys)))
        else:
            header[4:8] = min(header[10], header[12]), min(header[11:14:2]), max(header[10:13:2]), max(header[11:14:2])
        header[14] = header[14] & ~1 | self.images
        settings = [Record(raw.ESCAPE, (), tuple(settings), raw.EXTRA)]
        return Document(tuple(header), [*first, *kinds, *settings, *self.records])

    def add(self, call, points=(), values=(), sub=raw.EXTRA):
        self.records.append(Record(call, tuple(points), tuple(values), sub))

    def extra(self, *values):
        self.add(raw.ESCAPE, (), values)

    def set(self, call, *values, points=()):
        """Change a setting, if it isn't like that already."""
        old = self.settings.get(call)
        if not old or (old.points, old.values) != (tuple(points), values):
            self.add(call, points, values)
            self.settings[call] = self.records[-1]

    def objects(self, items, same=(), inside=False):
        """Add some objects, and say how many figures, texts and groups they became."""
        count = 0
        for item in items:
            if item.id in same:
                count += self.again(item)
                continue
            before, members = self.figures, 0
            shapes = self.joined(item.shapes)
            for group in shapes:
                members += self.texts_in(group) if isinstance(group, list) else self.figure(group)
            members += self.objects(item.children, inside=True)
            if members > 1:
                self.extra(raw.GROUP, members)
                self.count += 1
                if not inside:
                    self.extra(raw.GROUP_START, self.figures - before)
                members = 1
            count += members
        return count

    def again(self, item):
        """The calls of an object that's still the same."""
        if item.children:
            before = self.figures
            count = sum(self.again(child) for child in item.children)
            self.extra(raw.GROUP, count)
            self.count += 1
            if item in self.new.objects:
                self.extra(raw.GROUP_START, self.figures - before)
            return 1
        source = item.source
        if not isinstance(source, Figure):
            return 0
        records = list(source.records)
        if records[0].extra == raw.FIGURE:
            self.records.append(records.pop(0))
            self.figures += 1
            points = next((len(record.points) for record in records if record.call == raw.LINE), 0)
            is_open = next((record.values[1:] for record in records if record.extra == raw.OPEN), None)
            self.count += 1 if is_open is None else 1 + math.ceil((points - (is_open == (0,))) / 2)
        else:
            self.count += 1
            self.texts += item.word == "text"
        wanted = dict(source.settings)
        for record in records:
            if record.call in raw.SETTINGS:
                wanted[record.call] = record
                continue
            # Easy-Draw forgets how an area is filled if the settings of its line come before it.
            for call in ORDER[_drawn_with(record)]:
                if call in wanted:
                    self.set(call, *wanted[call].values, points=wanted[call].points)
            self.records.append(record)
            self.images |= record.call == raw.ESCAPE and record.sub == raw.IMAGE
            if record.extra == raw.NO_LINE:
                self.settings.pop(raw.LINE_TYPE, None)
        return 1

    # From shapes to figures.

    def joined(self, shapes):
        """The figures for some shapes, where an area and the line around it are one, and a list for each text."""
        found = []
        for shape in shapes:
            if isinstance(shape, Text):
                self.with_text(shape, found)
                continue
            if isinstance(shape, Reference):
                found.append(self.image(shape))
                continue
            last = found[-1] if found and isinstance(found[-1], _Shape) else None
            made = self.made(shape)
            if made is None:
                continue
            opened = last and last.kind == "closed" and made.kind == "open" and last.points[:-1] == made.points
            if last and made.pen and not made.fill and not last.pen and (last.edge == made.edge or opened):
                last.pen, last.ends = made.pen, made.ends
                last.kind, last.points = made.kind, made.points
            elif last and last.is_shadow_of(made):
                made.shadow = last.fill
                found[-1] = made
            else:
                found.append(made)
        return found

    def image(self, shape):
        place = shape.place
        corners = [self.paper.at(place.point(corner)) for corner in ((0, 0), (1, 1))]
        xs, ys = zip(*corners, strict=True)
        return _Shape("image", ((min(xs), min(ys)), (max(xs), max(ys))), (1, 0, 0, 0, 0, *atari.encode(shape.name)))

    def made(self, shape):
        """The figure for a shape, or None if there's nothing to see."""
        if isinstance(shape, Area):
            edge = shape.boundaries[0] if shape.boundaries else []
            if isinstance(edge, list):
                edge = Line(edge, None, not shape.open)
            made = self.edge(edge, True)
            if made:
                made.fill, made.pen = shape.fill, shape.pen
            return made
        made = self.edge(shape, False)
        if made:
            made.pen = shape.pen
            if isinstance(shape, (Line, Arc)) and not _whole_turn(shape):
                made.ends = tuple({"": SQUARE, "arrow": ARROW}.get(end, ROUND) for end in shape.ends)
        return made

    def edge(self, edge, filled):
        paper = self.paper
        if isinstance(edge, Outline):
            if box := parts.box_of(edge):
                (left, low), (right, high) = paper.at(box[:2]), paper.at(box[2:4])
                return _Shape("rounded", ((left, low), (right, high)))
            arc = parts.arc_of(edge)
            if arc and not arc.angle:
                return self.round(arc, "wedge")
            edge = Line(self.flat(edge), None, edge.closed)
        if isinstance(edge, (Arc, Ellipse)):
            whole = _whole_turn(edge)
            if (whole or not filled) and (isinstance(edge, Arc) or not edge.angle):
                return self.round(edge, "whole" if whole else "arc")
            edge = Line(self.flat(edge), None, filled or whole)
        points = [paper.at(point) for point in edge.points]
        if edge.closed and len(points) > 1 and points[0] == points[-1]:
            points.pop()
        if edge.closed and len(points) == 4:
            level = all(a[0] == b[0] or a[1] == b[1] for a, b in zip(points, [*points[1:], points[0]], strict=True))
            (left, high), (right, low) = (tuple(map(way, zip(*points, strict=True))) for way in (min, max))
            if level and left < right and high < low and len(set(points)) == 4:
                return _Shape("box", ((left, low), (right, high)))
        if len(points) < 2 or filled and len(points) < 3:
            return None
        if edge.closed and len(points) > 2:
            return _Shape("closed", (*points, points[0]))
        return _Shape("line" if len(points) == 2 else "open", tuple(points))

    def flat(self, edge):
        points = curves.flatten(edge, 0.01)
        if len(points) > MOST_POINTS - 1:
            points = curves.flatten(edge, 0.2)
        self.new.note("curve-changed: A curve became short lines")
        return points[:: math.ceil(len(points) / (MOST_POINTS - 1))]

    def round(self, arc, kind):
        radii = (arc.radius, arc.radius) if isinstance(arc, Arc) else arc.radii
        start, end = sorted((arc.start, arc.end))
        angles = [round(math.degrees(angle) * 10) % 3600 for angle in (start, end)]
        if kind != "whole" and angles[0] == angles[1]:
            if end - start < math.pi:
                return None
            kind = "whole"
        radii = tuple(self.paper.long(abs(radius)) for radius in radii)
        return _Shape(kind, (self.paper.at(arc.centre), radii), (0, 3600) if kind == "whole" else tuple(angles))

    # Figures.

    def figure(self, figure):
        self.figures += 1
        self.count += 1
        points = figure.points
        self.extra(raw.FIGURE)
        if figure.kind == "image":
            self.set(raw.MODE, 1)
            self.add(raw.ESCAPE, points, figure.values, raw.IMAGE)
            self.images = True
            self.extra(raw.FIGURE_END)
            return 1
        if figure.shadow:
            self.extra(raw.SHADOW)
            self.set(raw.MODE, 1)
            self.set(raw.INTERIOR, atari.FULL)
            self.set(raw.STYLE, 1)
            self.set(raw.AREA_COLOUR, self.number(figure.shadow.colour))
            self.inside(replace(figure, points=self.shifted(figure)))
        if figure.kind == "wedge":
            self.extra(raw.SLICE, 0)
        if figure.kind in ("open", "closed"):
            self.extra(raw.OPEN, int(figure.kind == "open"))
            corners = len(points) - (figure.kind == "closed")
            self.count += math.ceil(corners / 2)
        if figure.fill:
            self.colour_area(figure.fill)
            self.set(raw.EDGE, 0)
            self.inside(figure)
        elif figure.kind not in ("line", "arc"):
            self.extra(raw.CLEAR_FILL, 0)
            self.set(raw.INTERIOR, atari.HOLLOW)
        else:
            self.set(raw.MODE, 1)
        if figure.pen:
            self.around(figure)
        else:
            self.extra(raw.NO_LINE)
            self.settings.pop(raw.LINE_TYPE, None)  # as the next one has no line either if this isn't there again
        self.extra(raw.FIGURE_END)
        if figure.shadow:
            self.extra(raw.SHADOW_END)
        return 1

    def shifted(self, figure):
        many = figure.points if figure.kind in ("box", "rounded", "closed", "open") else figure.points[:1]
        moved = tuple((_whole(x + SHADOW), _whole(y + SHADOW)) for x, y in many)
        return moved + figure.points[len(moved) :]

    def number(self, colour):
        """The number of a colour, which is one of the palette's by now."""
        if colour.by:
            colour = next(iter(self.new.layers.values())).colour if self.new.layers else colour
        return colour.number if colour.number in range(len(atari.PENS)) else 1

    def colour_area(self, fill):
        """Set what the next area is filled with."""
        number = self.number(fill.colour)
        if not fill.dots:
            self.set(raw.MODE, 1)
            # The program has its white as a solid area, and the other colours as a pattern that's all dots.
            style = (atari.PATTERN, atari.BLACK_STYLE) if number else (atari.FULL, 1)
            self.set(raw.INTERIOR, style[0])
            self.set(raw.STYLE, style[1])
            self.set(raw.AREA_COLOUR, number)
            return
        if not fill.back:
            self.extra(raw.CLEAR_FILL, 0)
        elif self.number(fill.back):
            self.new.note("fill-changed: A pattern is on white, and not on its own colour")
        self.set(raw.MODE, 1 if fill.back else 2)
        interior, style = _STYLES.get(bytes(fill.dots), (atari.OWN_PATTERN, None))
        self.set(raw.INTERIOR, interior)
        if style:
            self.set(raw.STYLE, style)
        else:
            self.set(raw.USER_PATTERN, *atari.rows_of(fill.dots))
        self.set(raw.AREA_COLOUR, number)

    def inside(self, figure):
        kind, points = figure.kind, figure.points
        if kind in ("open", "closed"):
            self.add(raw.AREA, points)
            return
        sub = {"box": raw.BAR, "rounded": raw.FILLED_ROUNDED, "whole": raw.ELLIPSE, "wedge": raw.ELLIPSE_PIE}[kind]
        self.add(raw.SHAPE, points, figure.values if kind == "wedge" else (), sub)

    def around(self, figure):
        """The line of a figure."""
        kind, points, pen = figure.kind, figure.points, figure.pen
        self.set(raw.LINE_TYPE, self.style(pen))
        wide = self.paper.long(pen.width) if pen.width else WIDE * round(pen.weight) if pen.weight > 1 else 1
        self.set(raw.LINE_WIDTH, points=((wide, 0),))
        self.set(raw.ENDS, *(figure.ends if kind in ("line", "open", "arc") else (ROUND, ROUND)))
        self.set(raw.LINE_COLOUR, self.number(pen.colour))
        if kind == "box":
            (left, low), (right, high) = points
            points = (left, low), (right, low), (right, high), (left, high), (left, low)
        if kind in ("whole", "wedge", "arc"):
            self.add(raw.SHAPE, points, figure.values, raw.ELLIPSE_ARC)
            if kind == "wedge":
                self.set(raw.ENDS, SQUARE, SQUARE)
                (x, y), (across, up) = points
                start, end = (
                    (_whole(x + across * math.cos(angle)), _whole(y - up * math.sin(angle)))
                    for angle in (math.radians(value / 10) for value in figure.values)
                )
                self.add(raw.LINE, (start, (x, y), end))
        elif kind == "rounded":
            self.add(raw.SHAPE, points, (), raw.ROUNDED)
        else:
            self.add(raw.LINE, points)

    def style(self, pen):
        """The number of the line type with these dashes, however long they are."""
        total = sum(pen.dashes)
        if not total:
            return atari.SOLID
        for style, number in _LINES.items():
            same = len(style) == len(pen.dashes)
            shares = zip(style, pen.dashes, strict=False)
            if same and all(math.isclose(a / sum(style), b / total, abs_tol=1e-3) for a, b in shares):
                return number
        return atari.SOLID

    # Texts.

    def with_text(self, shape, found):
        """Put a text in with the one before if they're lines of the same block, or else in a new one."""
        if not shape.text.strip() or not shape.height:
            return
        font, look = self.font(shape)
        text = atari.decode(atari.encode(shape.text))
        if text != shape.text:
            self.new.note("text-lost: Easy-Draw doesn't have some of the letters")
        size = self.size(shape, text, font)
        point = self.paper.at(shape.position)
        length = self.paper.long(shape.length) if shape.length else 0
        usual = tables.width(text, font) * size * 25.4 / 72 * self.paper.steps[0]
        # Letters that don't fit are put on another line, or lost.
        spaced = shape.letter_spacing > 0 and length > usual * ROOM
        if not spaced and not usual / ROOM <= length <= usual * ROOM:
            length = _whole(usual)
        line = point, text, length, spaced, (font, size, look, shape.pen.colour)
        block = found[-1] if found and isinstance(found[-1], list) else None
        if block and block[0][4] == line[4] and abs(block[0][0][0] - point[0]) <= NEAR:
            step = tables.SIZES[size][1] * self.paper.steps[0] / tables.WHOLE_STEPS
            if math.isclose(point[1] - block[-1][0][1], step, rel_tol=0.1):
                block.append(line)
                return
        found.append([line])

    def font(self, shape):
        """The number of the font, and a number for its looks."""
        name, _, looks = shape.font.partition(",")
        font = next((number for number, known in tables.FONTS.items() if known == name and number > 1), tables.SWISS)
        look = sum(bit for bit, word in tables.NAMED.items() if word in looks.split())
        look |= atari.BOLD * shape.bold
        return font, look | atari.ITALIC * (shape.slant > 0) | atari.UNDERLINED * shape.underlined

    def size(self, shape, text, font):
        """The nearest size that there's a font for, whose letters aren't longer than they were."""
        wanted = shape.height * self.paper.shrunk / tables.CAPITALS * 72 / 25.4
        size = min(tables.SIZES, key=lambda size: abs(size - wanted))
        longest = shape.length * self.paper.shrunk * 1.15 * 72 / 25.4
        while longest and size > min(tables.SIZES) and tables.width(text, font) * size > longest:
            size = max(other for other in tables.SIZES if other < size)
        if abs(size - wanted) > 0.5:
            self.new.note("text-changed: A text has the nearest size there is")
        return size

    def texts_in(self, block):
        """One block of text, whose lines have the same look."""
        self.texts += 1
        self.count += 1
        font, size, look, colour = block[0][4]
        self.set(raw.TEXT_COLOUR, self.number(colour))
        self.set(raw.MODE, 2)
        self.set(raw.FONT, font)
        self.set(raw.POINTS, size)
        self.set(raw.EFFECTS, look)
        zoom = self.paper.steps[0] / tables.WHOLE_STEPS
        down, step = (length * zoom for length in tables.SIZES[size])
        (x, y), spaced = block[0][0], any(line[3] for line in block)
        wide = max(line[2] for line in block)
        high = down + len(block) * step
        self.extra(
            raw.BLOCK,
            int(spaced),
            x,
            _whole(y - down),
            min(wide if spaced else _whole(wide * ROOM * 1.2), 32767),
            _whole(high),
        )
        for number, (point, text, length, *_) in enumerate(block):
            if number:
                self.extra(raw.NEW_LINE, -32768)
            self.add(raw.SHAPE, (point, (length, 0)), (0, 1, *atari.encode(text)), raw.SPACED)
        self.extra(raw.BLOCK_END, 0)
        return 1


def _whole_turn(edge):
    if isinstance(edge, (Arc, Ellipse)):
        return abs(edge.end - edge.start) >= math.tau * (1 - 1e-6)
    return edge.closed


def _drawn_with(record):
    """Which settings a call uses."""
    if record.extra == raw.BLOCK or record.call == raw.TEXT or record.call == raw.SHAPE and record.sub == raw.SPACED:
        return "text"
    if record.call == raw.LINE or record.call == raw.SHAPE and record.sub in _LINES_AROUND:
        return "line"
    return "area" if record.call in (raw.AREA, raw.SHAPE) else ""


def _reach(record):
    """The corners of what a record draws."""
    if record.call == raw.SHAPE and raw.ELLIPSE <= record.sub <= raw.ELLIPSE_PIE:
        (x, y), (across, up) = record.points[:2]
        return (x - across, y - up), (x + across, y + up)
    if record.call == raw.SHAPE and record.sub == raw.SPACED:
        return ()
    if record.extra == raw.BLOCK and len(record.values) > 5:
        _, _, x, y, wide, high = record.values[:6]
        return (x, y), (x + wide, y + high)
    if record.call in (raw.LINE, raw.AREA, raw.SHAPE) or record.call == raw.ESCAPE and record.sub == raw.IMAGE:
        return record.points
    return ()
