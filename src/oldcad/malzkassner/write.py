"""Turns a general drawing into a Malz++Kassner CAD file.

What came from one keeps its tables, and whatever hasn't changed keeps its records. Anything else gets a new
sheet with one coordinate system, whose scale is the drawing's.
"""

import itertools
import math
import re
from dataclasses import dataclass, replace

from oldcad import curves, geometry, parts, raster
from oldcad.drawing import UNITS
from oldcad.dxf.dimensions import ALIGNED, ANGULAR, DIAMETER, RADIUS, ROTATED, THREE_POINT, measure_of, written
from oldcad.malzkassner import dimensions, tables
from oldcad.malzkassner import document as raw
from oldcad.malzkassner.convert import GUIDES, PROGRAM, convert, spline
from oldcad.malzkassner.document import HEADS, Document, Record, Section, colour_of, quoted
from oldcad.malzkassner.document import written as number
from oldcad.shapes import (
    Arc,
    Area,
    Bezier,
    Colour,
    Dimension,
    Ellipse,
    Fill,
    Line,
    Lines,
    Marker,
    Outline,
    Pen,
    Place,
    Reference,
    Text,
)
from oldcad.simplify import DOT, Limits, at_real_size, simplify

FURTHEST = 1e9  # in the drawing's unit
MOST_POINTS = 3000  # in a line, as the program doesn't open bigger objects
MOST_NAME = 63  # letters in the name of a layer or a block
MOST_PIECES = 3000  # of all the edges of an area
MOST_LETTERS = 8000  # in a text
MOST_DASHES = 32  # dashes and gaps in a line type
WHITE, BLACK = (255, 255, 255), (0, 0, 0)
PALE = 230  # red, green and blue that are all more than this can't be seen on white
PAIRS = 2  # lines in a hatching have a point at each end
SHEETS = (210, 297), (297, 420), (420, 594), (594, 841), (841, 1189)
FORMATS = {(210, 297): 1, (297, 420): 2, (420, 594): 6, (594, 841): 9}  # the program's numbers for those
UPRIGHT, SIDEWAYS = 1, 2
SCALES = 1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000  # times smaller that things usually are on paper
USED = 0.9  # how much of a sheet a drawing can take up
ALIGNS = {"left": 0, **{name: number for number, name in tables.ALIGNS.items()}}
STROKED = "Arial"  # for the fonts of programs that make their letters out of lines
LINE_END = "\r\n"
# The settings of each kind of dimension. The first two are how many decimals it has, and whether the program works
# out the number by itself.
SETTINGS = {
    dimensions.DISTANCE: (2, 1, 0, 0, 0, 1, 2, 1, 2, 1, 1, 1, 0, 0, 0, 10, 0, 1),
    dimensions.RADIUS: (2, 1, 0, 0, 0, 1, 2, 0, 0, 0, 0, 1, 1, 2, 0, 10, 0, 1),
    dimensions.DIAMETER: (2, 1, 0, 0, 0, 1, 2, 1, 2, 1, 1, 1, 1, 0, 0, 10, 0, 1),
    dimensions.ANGLE: (2, 1, 0, 0, 0, 1, 2, 1, 2, 1, 1, 1, 0, 0, 0, 10, 0, 1),
}
TYPES = {
    ALIGNED: dimensions.DISTANCE,
    ROTATED: dimensions.DISTANCE,
    RADIUS: dimensions.RADIUS,
    DIAMETER: dimensions.DIAMETER,
    ANGULAR: dimensions.ANGLE,
    THREE_POINT: dimensions.ANGLE,
}


@dataclass
class _Ours:
    """The style of a dimension that the program has. Its last points are the place and the size of the text."""

    kind: str
    font: str
    colour: Colour
    head: int = tables.ARROW
    lines: tuple = (1, 1)  # whether there's one from each end of what's measured
    gap: float = 0  # before those start
    long: float = 0  # how big the arrowheads were


def _keeps(thing):
    if isinstance(thing, Dimension):
        return isinstance(thing.style, _Ours)
    if isinstance(thing, Bezier):
        return thing.degree == 3 or thing.degree == 4 and _through(thing) is not None
    if isinstance(thing, Outline):
        return all(
            isinstance(part, (Line, Arc, Ellipse)) or isinstance(part, Bezier) and part.degree == 3
            for part in thing.parts
        )
    return False


def _through(curve):
    """The points of a curve like the ones that the program draws through points, or None if it's something else."""
    points = curve.points[::4]
    if len(points) < 3 or len(curve.points) % 4 != 1 or any(a == b for a, b in itertools.pairwise(points)):
        return None
    size = max(math.dist(points[0], point) for point in points)
    same = all(math.dist(a, b) <= 1e-7 * size for a, b in zip(curve.points, spline(points), strict=True))
    return points if same else None


LIMITS = Limits(
    program=PROGRAM,
    unit="",
    shapes=(Line, Lines, Arc, Ellipse, Area, Text, Marker, Reference),
    fills=(Fill(),),
    weights=tuple(range(1, 100)),
    layers=10000,
    layer_name=MOST_NAME,
    text=1000,
    letters="cp1252",
    length_of=lambda text: tables.length_of(text) / tables.LETTER,
    line_spacing=True,
    points=MOST_POINTS,
    slants=True,
    mirrored_text=True,
    underlines=True,
    wide_pens=True,
    dashes=MOST_DASHES,
    ends=True,
    holes=True,
    furthest=FURTHEST,
    keeps=_keeps,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    if before and before == original:
        return source.to_bytes(), []
    if before and (source.head.startswith(HEADS[-1]) or not _same_sheet(before, original)):
        # What's new would be wrong in an older file, and in one whose places all mean something else.
        source = before = None
    same = _unchanged(before, original) if before else set()
    plain = replace(
        original,
        objects=[_with_dimensions(item, same) for item in original.objects],
        symbols=[_with_dimensions(item, same) for item in original.symbols],
    )
    real = at_real_size(plain)
    # What's in views on a sheet gets the size that it is there, unless there's only one that shows everything.
    on_sheet = bool(original.sheet and original.views) and real is plain
    limits = LIMITS if not on_sheet and original.unit in tables.NAMES.values() else replace(LIMITS, unit="mm")
    new = simplify(real, replace(limits, first_layer=min((1, *original.layers))), same=same)
    return _Writer(original, new, source, before, same, on_sheet).run(), new.notes


def _same_sheet(before, original):
    if before.problem or (before.unit, before.sheet, before.views) != (original.unit, original.sheet, original.views):
        return False
    scales = {layer.scale for drawing in (before, original) for layer in drawing.layers.values()}
    return len(scales) < 2


def _unchanged(before, original):
    """The numbers of the objects and symbols that can keep their records."""
    were = {item.id: item for item in (*before.objects, *before.symbols)}
    names = {item.id: item.name for item in original.symbols}
    renamed = {item.id for item in before.symbols if names.get(item.id) != item.name}

    def usable(item):
        targets = {shape.target for shape in item.shapes if isinstance(shape, Reference)}
        return not targets & renamed and all(map(usable, item.children))

    return {
        item.id
        for item in (*original.objects, *original.symbols)
        if item.source is not None and were.get(item.id) == item and usable(item)
    }


def _with_dimensions(item, same):
    """An object whose dimensions are ones that this program has, if they can be, whatever it came from."""
    if item.id in same:
        return item
    children = [_with_dimensions(child, same) for child in item.children]
    alone = len(item.shapes) == 1 and isinstance(item.shapes[0], Dimension) and item.drawn != []
    if alone and (found := _as_ours(item.shapes[0], item.drawn or ())):
        return replace(item, shapes=[found], drawn=None, children=children)
    return replace(item, children=children) if children else item


def _as_ours(shape, drawn):
    """A dimension with the points that the program would need, or None if it can't have one that looks like it."""
    measure = measure_of(shape)
    texts = [part for part in drawn if isinstance(part, Text)]
    if not measure or measure.type not in TYPES or drawn and len(texts) != 1:
        return None
    kind, points = TYPES[measure.type], {code: point[:2] for code, point in measure.points.items()}
    found = _Drawn(drawn, texts[0]) if drawn else None
    pen = replace(shape.pen, dashes=(), dots=())
    if kind == dimensions.ANGLE:
        centre, start, end = measure.arc
        on = points[10] if measure.type == THREE_POINT else points.get(16, points[14])
        radius = math.dist(centre, on)
        sides = [(centre[0] + radius * math.cos(turn), centre[1] + radius * math.sin(turn)) for turn in (start, end)]
        roles, middle = ("corner", "start", "end", "line"), on
        if found and not found.round(centre, on, sides):
            return None
        places = [centre, *(found.starts if found else sides), on]
    elif kind == dimensions.DISTANCE:
        a, b, on = (points[code] for code in (13, 14, 10))
        way = math.atan2(b[1] - a[1], b[0] - a[0])
        if measure.type == ROTATED and abs(math.sin(way - measure.angle)) > 1e-6:
            return None  # as the program's always go along what they measure
        up = -math.sin(way), math.cos(way)
        high = _dot(up, _from(a, on))
        ends = [(x + high * up[0], y + high * up[1]) for x, y in (a, b)]
        places, roles = [a, b, ends[0]], ("first", "second", "line")
        middle = _middle(*ends)
        if found and not found.straight(ends, (a, b)):
            return None
    else:
        first, edge = points[10], points[15]
        centre = first if kind == dimensions.RADIUS else _middle(first, edge)
        places, roles = [centre, edge, centre], ("centre", "edge", "")
        middle = _middle(centre, edge) if kind == dimensions.RADIUS else centre
        if found and not (found.radius(places) if kind == dimensions.RADIUS else found.diameter(places)):
            return None
    if found:
        text = texts[0]
        said, style = text.text, _Ours(kind, text.font, text.pen.colour, found.head, found.lines, found.gap, found.long)
        places += [found.place, (0, 0), (text.height / tables.CAPITAL, 0)]
    else:
        said, style = shape.text or written(measure, 2), _Ours(kind, STROKED, shape.pen.colour)
        places += [middle, (0, 0), (0, 0)]
    return Dimension(shape.kind, places, 0, said, pen, style, roles=(*roles, "", "", ""), layer=shape.layer)


class _Drawn:
    """What another program drew for a dimension, to find out whether this one would draw about the same."""

    def __init__(self, drawn, text):
        self.text, self.fits = text, True
        self.near = text.height / 10
        self.segments, self.arcs, self.filled = [], [], []
        for part in drawn:
            if isinstance(part, Line):
                points = [point[:2] for point in (*part.points, *part.points[:1] * part.closed)]
                self.segments += [pair for pair in itertools.pairwise(points) if pair[0] != pair[1]]
            elif isinstance(part, Arc):
                self.arcs.append(part)
            elif isinstance(part, Area) and all(isinstance(edge, list) for edge in part.boundaries):
                self.filled += [[point[:2] for point in edge] for edge in part.boundaries]
            elif not isinstance(part, Text):
                self.fits = False
        self.head, self.lines, self.gap, self.long = tables.NOTHING, (0, 0), 0, 0
        self.starts = []
        length = text.length or len(text.text) * text.width
        along = {"left": 0.5, "centre": 0, "right": -0.5}[text.align] * length
        x, y = text.position[:2]
        self.place = x + along * math.cos(text.angle), y + along * math.sin(text.angle)

    def on_line(self, point, way):
        """The segments along a line, as where they start and end on it. They're taken away from the others."""
        up = -way[1], way[0]
        found, left = [], []
        for pair in self.segments:
            if all(abs(_dot(up, _from(point, end))) < self.near for end in pair):
                found.append(sorted(_dot(way, _from(point, end)) for end in pair))
            else:
                left.append(pair)
        self.segments = left
        return found

    def written(self, on, way):
        """Whether the text goes along a line, and that doesn't cross it."""
        text, angle = self.text, math.atan2(way[1], way[0])
        up = -math.sin(text.angle), math.cos(text.angle)
        high = _dot(up, _from(on, self.place))
        plain = not (text.on_paper or text.mirrored) and text.height > 0 and len(text.text.splitlines()) == 1
        turned = math.cos(text.angle) < -1e-6 or abs(math.cos(text.angle)) <= 1e-6 and math.sin(text.angle) < 0
        return (
            self.fits
            and plain
            and not turned
            and abs(math.sin(text.angle - angle)) < 0.01
            and (high > 0 or high < -text.height)
        )

    def up_to(self, points, ends):
        """Whether there are lines from what's measured, and how far from that they start."""
        lines, gaps = [], []
        for point, end in zip(points, ends, strict=True):
            long = math.dist(point, end)
            found = self.on_line(point, _way(point, end)) if long > self.near else []
            lines.append(int(bool(found)))
            if found:
                gaps.append(max(0, min(start for start, _ in found)))
        self.lines, self.gap = tuple(lines), min(gaps, default=0)

    def heads(self, tips):
        """What's on the ends of the line. False if there's something else as well."""
        if self.filled:
            self.head = tables.ARROW
            self.long = max(min(max(math.dist(tip, point) for point in edge) for tip in tips) for edge in self.filled)
            return not self.segments
        if not self.segments:
            return True
        far = [min(max(math.dist(end, tip) for end in pair) for tip in tips) for pair in self.segments]
        if all(any(math.dist(_middle(*pair), tip) < self.near for tip in tips) for pair in self.segments):
            self.head, self.long = tables.SLASH, max(far) * tables.HEAD / tables.STROKE
            return True
        ending = [any(math.dist(end, tip) < self.near for tip in tips for end in pair) for pair in self.segments]
        self.head = tables.OPEN if all(ending) else tables.HOLLOW
        self.long = max((long for long, ends in zip(far, ending, strict=True) if ends), default=0)
        return max(far) < 1.01 * self.long  # as the other lines only join those

    def straight(self, ends, points):
        way, long = _way(*ends), math.dist(*ends)
        found = self.on_line(ends[0], way)
        if not found or min(found)[0] > self.near or max(end for _, end in found) < long - self.near or self.arcs:
            return False
        reached = 0
        for start, end in sorted(found):
            if start - reached > self.near:
                return False
            reached = max(reached, end)
        self.up_to(points, ends)
        return self.written(ends[0], way) and self.heads(ends)

    def radius(self, places):
        """The program's line goes from the circle to anywhere else, with the arrowhead on the circle."""
        centre, edge, _ = places
        way, radius = _way(centre, edge), math.dist(centre, edge)
        found = self.on_line(centre, way)
        if not found or self.arcs:
            return False
        start, end = min(found)[0], max(end for _, end in found)
        if min(abs(start - radius), abs(end - radius)) > self.near:
            return False
        other = start if abs(end - radius) < self.near else end
        places[2] = centre[0] + way[0] * other, centre[1] + way[1] * other
        return self.written(centre, way) and self.heads([edge])

    def diameter(self, places):
        centre, edge, _ = places
        way, radius = _way(centre, edge), math.dist(centre, edge)
        up = -way[1], way[0]
        for pair in list(self.segments):
            high = _dot(up, _from(centre, pair[0]))
            if abs(high - _dot(up, _from(centre, pair[1]))) > self.near:
                continue
            middle = centre[0] + high * up[0], centre[1] + high * up[1]
            ends = [(middle[0] + side * radius * way[0], middle[1] + side * radius * way[1]) for side in (-1, 1)]
            points = [(centre[0] + side * radius * way[0], centre[1] + side * radius * way[1]) for side in (-1, 1)]
            segments = self.segments
            if self.straight(ends, points):
                places[2] = middle
                return True
            self.segments = segments
        return False

    def round(self, centre, on, sides):
        radius, lines = math.dist(centre, on), []
        if not self.arcs or any(
            math.dist(arc.centre[:2], centre) > self.near or abs(arc.radius - radius) > self.near for arc in self.arcs
        ):
            return False
        for side in sides:
            way = _way(centre, side)
            found = self.on_line(centre, way)
            # It can start on either side of the arc.
            start = max((min(found)[0], max(found)[1]), key=lambda far: abs(far - radius)) if found else radius
            lines.append(int(bool(found)))
            self.starts.append((centre[0] + way[0] * start, centre[1] + way[1] * start) if start > self.near else side)
        self.lines = tuple(lines)
        out = _way(centre, self.place)
        at = centre[0] + radius * out[0], centre[1] + radius * out[1]
        return self.written(at, (-out[1], out[0])) and self.heads(sides)


def _dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def _from(a, b):
    return b[0] - a[0], b[1] - a[1]


def _way(a, b):
    long = math.dist(a, b) or 1
    return (b[0] - a[0]) / long, (b[1] - a[1]) / long


def _middle(a, b):
    return (a[0] + b[0]) / 2, (a[1] + b[1]) / 2


class _Writer:
    def __init__(self, original, new, source, before, same, on_sheet):
        self.original, self.new, self.source, self.before, self.same = original, new, source, before, same
        self.symbols = {item.id: item for item in new.symbols}
        self.paper = UNITS.get(new.unit, 1)
        self.sheet, self.scale, self.origin = self.find_sheet(on_sheet)
        self.size = self.paper / self.scale  # millimetres on paper that something 1 long has
        self.names, self.blocks, self.doing = {}, [], []
        self.coloured = {}
        self.inside = False  # a symbol, where places are from its own origin
        rows = source.rows("LINE") if source else []
        self.line_rows = rows[1:]
        self.patterns = {
            tuple(raw.number(field) for field in row[4:]): raw.whole(row[1]) for row in self.line_rows if len(row) > 4
        }
        self.new_patterns = []

    def run(self):
        for symbol in self.new.symbols:
            if symbol.id in self.same:
                self.names[symbol.id] = symbol.name
        # What a copy makes of a symbol is only written if a changed one needs it.
        looks = {item.id for item in self.before.symbols if item.source is None} if self.before else ()
        for symbol in self.new.symbols:
            if symbol.id not in looks:
                self.block(symbol.id)
        objects = [record for item in self.new.objects for record in self.object(item)]
        sections = [] if self.source else self.new_sections()
        for section in self.source.sections if self.source else ():
            if section.name in (raw.BLOCKS, raw.OBJECTS):
                continue
            if section.name == "LAYER":
                section = _section("LAYER", self.layer_rows())
            elif section.name == "LINE" and self.new_patterns:
                rows = [_flat(row) for row in self.line_rows]
                section = _section("LINE", [f"{len(rows) + len(self.new_patterns)}", *rows, *self.new_patterns])
            sections.append(section)
        last = sections.pop() if sections and sections[-1].name == "EXIT" else Section("EXIT", f"=EXIT=;{LINE_END}")
        if self.new_patterns and not any(section.name == "LINE" for section in sections):
            place = next((place for place, one in enumerate(sections) if one.name == "LAYER"), len(sections))
            sections.insert(place, _section("LINE", [f"{len(self.new_patterns)}", *self.new_patterns]))
        if self.blocks:
            sections.append(_records(raw.BLOCKS, self.blocks))
        library = self.source and not self.source.section(raw.OBJECTS) and self.source.section("LIBRARY")
        if objects or not library:
            sections.append(_records(raw.OBJECTS, objects))
        head = self.source.head if self.source else HEADS[0] + LINE_END * 2
        return Document(head, [*sections, last]).to_bytes()

    # The sheet and the tables.

    def find_sheet(self, on_sheet):
        """The size of the sheet in millimetres, how many times smaller things are on it, and where 0, 0 is from its middle."""
        original = self.original
        scales = [layer.scale for layer in self.new.layers.values() if layer.scale]
        if original.sheet:
            size = original.millimetres
            view = next(iter(original.views.values()), None) if not on_sheet else None
            scale = view.scale if view else 1 if on_sheet or not scales else scales[0]
            corner = [-length / 2 for length in size]
            if view:
                paper = UNITS[original.sheet.unit]
                shift = [a * self.paper / scale + b * paper for a, b in zip(view.origin, view.corner, strict=True)]
                corner = [a + b for a, b in zip(corner, shift, strict=True)]
            return size, scale, tuple(corner)
        flat = replace(
            self.new, sheet=None, views={}, layers={}, objects=[replace(item, scale=None) for item in self.new.objects]
        )
        box = [length * self.paper for length in raster.frame(flat).box] if self.new.objects else (0, 0, 100, 100)
        if self.new.objects:
            # That box is in the drawing's own unit, whatever it takes a millimetre to be.
            box = [length / UNITS.get(self.new.unit, 1) for length in box]
        return self.fitted(box, scales[0] if scales else None)

    def fitted(self, box, smaller):
        """A sheet that everything fits on, with it in the middle, for a drawing that doesn't have one."""
        left, bottom, right, top = box
        across, up = right - left, top - bottom
        found = None
        for scale in (smaller,) if smaller else SCALES:
            for sides in SHEETS if smaller else SHEETS[:2]:
                size = sides[::-1] if across >= up else sides
                if not found and across <= USED * size[0] * scale and up <= USED * size[1] * scale:
                    found = size, scale
        if not found:
            size = SHEETS[-1][::-1] if across >= up else SHEETS[-1]
            scale = smaller or max(across / size[0], up / size[1]) / USED
            found = size, scale
            if smaller:
                found = tuple(max(length / scale / USED, 1) for length in (across, up)), scale
        size, scale = found
        return size, scale, (-(left + right) / 2 / scale, -(bottom + top) / 2 / scale)

    def new_sections(self):
        wide, high = (number(length) for length in self.sheet)
        turned = self.sheet[0] > self.sheet[1]
        sides = tuple(sorted(round(length, 6) for length in self.sheet))
        page = f"{number(FORMATS.get(sides, 0))},{SIDEWAYS if turned else UPRIGHT},{wide},{high}"
        unit = next((code for code, name in tables.NAMES.items() if name == self.new.unit), 1)
        x, y = self.origin
        grid = number(10 * self.scale / self.paper)
        system = f",,{number(1 / self.scale)},,,{number(x)},{number(y)},{unit},1,,,4,1,{grid},{grid},1,{grid},{grid}"
        title = quoted(f"1:{self.scale:.6g}" if self.scale >= 1 else f"{1 / self.scale:.6g}:1")
        return [
            _section("DRAWING", ['"","","","","",""']),
            _section("PAGE", [page]),
            _section("SYSTEM", ["1", f"{title},1,{LINE_END}{system}"]),
            _section("LAYER", self.layer_rows()),
            _section("WINDOW", ["5", *["1,,,,,1"] * 5]),
        ]

    def layer_rows(self):
        old = {}
        rows = self.source.rows("LAYER") if self.source else []
        for row in rows[1:]:
            if len(row) > 2 and row[0].startswith('"'):
                old[raw.whole(row[1])] = row
        known = self.before.layers if self.before else {}
        found = []
        for index, layer in self.new.layers.items():
            if not index:
                continue
            row, was = old.get(index), known.get(index)
            if not row and was == layer:
                continue  # as it isn't in the table, but things are on it
            if row and was and (was.name, was.visible) == (layer.name, layer.visible):
                found.append(_flat(row))
                continue
            look = row[2:-1] if row else ["", "", "", "//", "//", ".25", "", "8704", ""] * 2
            state = raw.whole(row[-1]) if row else tables.USUAL_LAYER
            state = state | tables.SHOWN if layer.visible else state & ~tables.SHOWN
            found.append(_flat([quoted(layer.name or f"Ebene {index}"), str(index), *look, number(state)]))
        current = rows[0][2] if rows and len(rows[0]) > 2 else ""
        if current not in map(str, self.new.layers):
            current = str(next((index for index in self.new.layers if index), ""))
        return [f"{len(found)},,{current}", *found]

    def pattern(self, pen):
        """The number of the line type with a pen's dashes, which are written in 1/100 of its width."""
        if not any(pen.dashes):
            return 0
        lengths = pen.dashes * 2 if len(pen.dashes) % 2 else pen.dashes
        width = max(pen.width, tables.THINNEST)
        lengths = tuple(max(1.0, float(f"{length / width * 100:.6g}")) for length in lengths)
        for known, index in self.patterns.items():
            if len(known) == len(lengths) and all(
                math.isclose(a, b, rel_tol=1e-4) for a, b in zip(known, lengths, strict=True)
            ):
                return index
        index = max((*self.patterns.values(), 0)) + 1
        self.patterns[lengths] = index
        self.new_patterns.append(
            f'"{index}",{index},{LINE_END}{len(lengths) // 2},,{",".join(number(length) for length in lengths)}'
        )
        return index

    # Symbols.

    def block(self, target):
        """Write a symbol, after the ones that are in it. Gives its name, or None if it can't be used here."""
        if target in self.doing:
            return None
        symbol = self.symbols[target]
        done = target in self.names and target not in self.same
        if done or any(record is symbol.source for record in self.blocks):
            return self.names[target]
        self.doing.append(target)
        if target in self.same:
            self.names[target] = symbol.name
            for item in _all(symbol):
                for shape in item.shapes:
                    if isinstance(shape, Reference) and shape.target in self.symbols:
                        self.block(shape.target if shape.target in self.same else self.plain(shape))
            self.blocks.append(symbol.source)
        else:
            name = (symbol.name or f"Block {target}")[:MOST_NAME]
            taken = {name.lower() for name in self.names.values()} | {
                item.name.lower() for item in self.new.symbols if item.id in self.same
            }
            tries = itertools.chain((name,), (f"{name[: MOST_NAME - 6]}-{count}" for count in itertools.count(2)))
            name = self.names[target] = next(one for one in tries if one.lower() not in taken)
            before, self.inside = self.inside, True
            members = self.object(symbol)
            self.inside = before
            box = "1e+300,1e+300,-1e+300,-1e+300"
            text = f"|BLK|{LINE_END},2,,,,//,//,.25,,{tables.SOLID},,{quoted(name)},{LINE_END}{box};{LINE_END}"
            self.blocks.append(Record(raw.BLOCK, f"{text},999,,;{LINE_END}", members, f",999;{LINE_END}"))
        self.doing.pop()
        return self.names[target]

    def plain(self, shape):
        """The number of the symbol that a copy says how it looks, as that's in the file too."""
        return next((item.id for item in self.new.symbols if item.id in self.same and item.name == shape.name), None)

    def takes_colour(self, target):
        """Whether anything in a symbol has the colour of its copy, or of the layer that the copy is on."""
        if target not in self.coloured:
            self.coloured[target] = found = set()
            for item in _all(self.symbols[target]):
                for shape in item.shapes:
                    layer = item.layer if shape.layer is None else shape.layer
                    looks = [getattr(shape, "pen", None), getattr(shape, "fill", None)]
                    colours = [look.colour for look in looks if look]
                    if isinstance(shape, Reference) and shape.target in self.symbols:
                        inner = self.takes_colour(shape.target)
                        colours += [shape.colour] * ("symbol" in inner) + [Colour(by="layer")] * ("layer" in inner)
                    found.update(colour.by for colour in colours if _handed(colour, layer))
        return self.coloured[target]

    # Objects.

    def object(self, item):
        if item.id in self.same and item.source is not None:
            for part in _all(item):
                for shape in part.shapes:
                    if isinstance(shape, Reference) and shape.target in self.symbols:
                        target = shape.target if shape.target in self.same else self.plain(shape)
                        if target is not None:
                            self.block(target)
            return [item.source]
        found = []
        for shape in item.shapes:
            layer = item.layer if shape.layer is None else shape.layer
            found += self.shape(shape, layer)
        for child in item.children:
            found += self.object(child)
        return found

    def at(self, point):
        x, y = point[:2]
        left, bottom = (0, 0) if self.inside else self.origin
        return x * self.size + left, y * self.size + bottom

    def point(self, tag, point):
        return self.spot(tag, self.at(point))

    def spot(self, tag, point):
        """The row for a point that's in millimetres already."""
        return f",{tag or ''},3,1,{','.join(number(round(value, 10)) for value in point)};"

    def rgb(self, colour, layer):
        if colour.by == "symbol":
            colour = Colour(by="layer")
        rgb = self.new.rgb(colour, layer) or BLACK
        if self.original.paper == WHITE:
            return rgb
        # The paper is always white here, so what's that colour wouldn't show any more.
        found = WHITE if rgb == self.original.paper else BLACK if min(rgb) > PALE else rgb
        if found != rgb:
            self.new.note("Something has another colour, because the paper does")
        return found

    def look(self, mode, fill, pen, layer):
        """The fields that say how something looks. What it's in can only change the colours that say so."""
        kept = 0
        if self.inside or self.source:
            kept = tables.ALL
            for colour, bit in (fill, tables.OWN_FILL), (pen.colour, tables.OWN_COLOUR):
                if self.inside and _handed(colour, layer):
                    kept &= ~bit
        width = pen.width or (pen.weight * DOT if pen.weight > 1 else 0)
        fields = [kept, 0, mode, colour_of(self.rgb(fill, layer)), colour_of(self.rgb(pen.colour, layer)), width]
        fields += [self.pattern(replace(pen, width=width))]
        return ",".join(field if isinstance(field, str) else number(field) for field in fields)

    def record(self, kind, look, layer, rows):
        kind_number = number(tables.NUMBERS[kind])
        first = f"|OBJ {kind}|{LINE_END},,{look},{tables.SOLID},{number(layer or 0)},{kind_number};{LINE_END}"
        return Record(kind, first + "".join(row + LINE_END for row in rows) + f",999,,;{LINE_END}")

    def drawn(self, kind, pen, layer, rows, fill=None):
        """A record for something that's lines, and is filled as well if there's a fill."""
        mode = tables.CONTOUR if not fill else tables.BOTH if pen else tables.FILLED
        look = self.look(mode, fill.colour if fill else Colour(rgb=(0, 0, 0)), pen or Pen(colour=fill.colour), layer)
        return self.record(kind, look, layer, rows)

    def shape(self, shape, layer):
        name = type(shape).__name__.lower()
        return getattr(self, "add_" + name)(shape, layer)

    def add_line(self, shape, layer):
        points = [point[:2] for point in shape.points]
        if any(shape.ends) and not shape.closed:
            return self.with_ends(shape, layer)
        if len(points) == 2 and not shape.closed:
            rows = [self.point(tables.START, points[0]), self.point(tables.END, points[1])]
            return [self.drawn("Line", shape.pen, layer, rows)]
        if shape.closed and points[0] == points[-1]:
            points = points[:-1]
        kind = "Surface" if shape.closed and len(points) > 2 else "Curve"
        return [self.drawn(kind, shape.pen, layer, self.edge(points))]

    def with_ends(self, shape, layer):
        """A line or an arc with arrowheads. The program's are always as big as its pen is wide."""
        pen = shape.pen
        size = tables.HEAD * max(pen.width, tables.THINNEST)
        kinds = {"": tables.NOTHING, "arrow": tables.ARROW, "bullet": tables.DOT}
        wanted = {"arrow": size, "bullet": size * tables.DOT_SIZE * 2 / tables.HEAD}
        fits = all(
            not end or math.isclose(long * self.size, wanted[end], rel_tol=0.01)
            for end, long in zip(shape.ends, shape.end_sizes, strict=True)
        )
        plain = replace(shape, ends=("", ""), end_sizes=(0, 0))
        whole = isinstance(shape, Arc) and abs(shape.end - shape.start) >= math.tau - 1e-9
        if whole or not fits or any(pen.dashes) and not isinstance(shape, (Line, Arc)):
            pieces = [plain, *parts.line_ends(shape, 1 / self.size)]
            return [record for piece in pieces for record in self.shape(piece, layer)]
        first, last = (number(kinds[end]) for end in shape.ends)
        arrows = f",{tables.ARROWS},,,{first},,{last},;"
        if isinstance(shape, Arc):
            return [self.drawn("LineCurved", pen, layer, [*self.arc_rows(plain), arrows])]
        return [self.drawn("LineStr", pen, layer, [*self.edge([point[:2] for point in shape.points]), arrows])]

    def add_lines(self, shape, layer):
        pairs = [line for line in shape.lines if len(line) == PAIRS]
        found = [
            record
            for line in shape.lines
            if len(line) > PAIRS
            for record in self.add_line(Line(line, shape.pen), layer)
        ]
        for start in range(0, len(pairs), MOST_POINTS // PAIRS):
            lines = pairs[start : start + MOST_POINTS // PAIRS]
            rows = [
                self.point(tag, point)
                for line in lines
                for tag, point in zip((tables.START, tables.END), line, strict=True)
            ]
            found.append(self.drawn("Hatch", shape.pen, layer, rows))
        return found

    def arc_rows(self, shape):
        """The rows for a circle or an arc."""
        x, y = self.at(shape.centre)
        radius = abs(shape.radius) * self.size
        rows = [self.spot(tables.CENTRE, (x, y))]
        if abs(shape.end - shape.start) >= math.tau - 1e-9:
            return [*rows, self.spot(tables.RADIUS, (x + radius, y))]
        ends = [(x + radius * math.cos(angle), y + radius * math.sin(angle)) for angle in (shape.start, shape.end)]
        rows += [self.spot(tables.RADIUS, ends[0]), *(self.spot(tables.SWEEP, end) for end in ends)]
        return [*rows, _round(shape)]

    def add_arc(self, shape, layer, fill=None):
        if any(shape.ends):
            return self.with_ends(shape, layer)
        whole = abs(shape.end - shape.start) >= math.tau - 1e-9
        return [self.drawn("Circle" if whole else "CircArc", shape.pen, layer, self.arc_rows(shape), fill)]

    def ellipse_rows(self, shape):
        x, y = self.at(shape.centre)
        cos, sin = math.cos(shape.angle), math.sin(shape.angle)
        across, up = (abs(radius) * self.size for radius in shape.radii)

        def on(angle):
            a, b = across * math.cos(angle), up * math.sin(angle)
            return x + a * cos - b * sin, y + a * sin + b * cos

        rows = [
            self.spot(tables.CENTRE, (x, y)),
            self.spot(tables.HALF_AXIS, (x + across * cos, y + across * sin)),
            self.spot(tables.HALF_AXIS, (x - up * sin, y + up * cos)),
        ]
        if abs(shape.end - shape.start) >= math.tau - 1e-9:
            return rows
        return [*rows, self.spot(tables.SWEEP, on(shape.start)), self.spot(tables.SWEEP, on(shape.end)), _round(shape)]

    def add_ellipse(self, shape, layer, fill=None):
        whole = abs(shape.end - shape.start) >= math.tau - 1e-9
        if not all(shape.radii):
            return self.add_line(Line(curves.flatten(shape, 1 / self.size), shape.pen), layer)
        return [self.drawn("Ellipse" if whole else "ElliArc", shape.pen, layer, self.ellipse_rows(shape), fill)]

    def add_bezier(self, shape, layer):
        if points := _through(shape) if shape.degree == 4 else None:
            return [self.drawn("Spline", shape.pen, layer, self.edge(points))]
        found = []
        most = MOST_POINTS // 3 * 3
        for start in range(0, len(shape.points) - 3, most):
            piece = replace(shape, points=shape.points[start : start + most + 1])
            found.append(self.drawn("Curve", shape.pen, layer, self.edge(piece)))
        return found

    def add_outline(self, shape, layer):
        rows = self.edge(shape)
        if len(rows) > MOST_POINTS:
            return [record for part in shape.parts for record in self.shape(replace(part, pen=shape.pen), layer)]
        return [self.drawn("Surface" if shape.closed else "Curve", shape.pen, layer, rows)]

    def edge(self, edge):
        """The rows for a list of points or a curve."""
        if isinstance(edge, list):
            return [self.point(tables.END if place else tables.START, point) for place, point in enumerate(edge)]
        pieces = edge.parts if isinstance(edge, Outline) else [edge]
        rows, last = [], None
        for piece in pieces:
            start = _ends(piece)[0]
            if not rows:
                rows.append(self.point(tables.START, start))
            elif math.dist(last, start) * self.size > 1e-6:
                rows.append(self.point(tables.END, start))
            rows += self.piece(piece)
            last = _ends(piece)[1]
        return rows

    def piece(self, piece):
        """The rows for part of an edge, without where it starts."""
        if isinstance(piece, Line):
            points = [*piece.points, piece.points[0]] if piece.closed else piece.points
            return [self.point(tables.END, point) for point in points[1:]]
        if isinstance(piece, Bezier):
            tags = itertools.cycle((tables.LEAVE, tables.ARRIVE, tables.END))
            return [self.point(tag, point) for tag, point in zip(tags, piece.points[1:], strict=False)]
        if isinstance(piece, Ellipse):
            return self.piece(_as_bezier(piece))
        turn = piece.end - piece.start
        # Something that ends where it starts needs to be in two parts.
        steps = 2 if abs(turn) > 0.99 * math.tau else 1
        rows = []
        for step in range(1, steps + 1):
            angle = piece.start + turn * step / steps
            on = tuple(
                c + abs(piece.radius) * f(angle) for c, f in zip(piece.centre, (math.cos, math.sin), strict=False)
            )
            half = abs(turn) / steps / 2
            height = math.cos(half) / math.sin(half) / 2 if half else 0
            height = 0 if abs(height) < 1e-12 else math.copysign(1, turn) * height
            rows += [self.point(tables.ARC, on), f",{tables.BEND},2,2,{1 if turn >= 0 else -1},{number(height)};"]
        return rows

    def add_area(self, shape, layer):
        if shape.open and shape.pen:
            lines = [replace(shape, pen=None)]
            lines += [
                Line(edge, shape.pen) if isinstance(edge, list) else replace(edge, pen=shape.pen)
                for edge in shape.boundaries
            ]
            return [record for part in lines for record in self.shape(part, layer)]
        if len(shape.boundaries) == 1 and isinstance(shape.boundaries[0], (Arc, Ellipse)):
            edge = shape.boundaries[0]
            if abs(edge.end - edge.start) >= math.tau - 1e-9 and (isinstance(edge, Arc) or all(edge.radii)):
                rows = self.arc_rows(edge) if isinstance(edge, Arc) else self.ellipse_rows(edge)
                return [
                    self.drawn("Circle" if isinstance(edge, Arc) else "Ellipse", shape.pen, layer, rows, shape.fill)
                ]
        rows = [row for edge in shape.boundaries for row in self.edge(edge)]
        if len(rows) <= MOST_PIECES:
            return [self.drawn("Surface", shape.pen, layer, rows, shape.fill)]
        self.new.note("An area with too many corners was cut up")
        edges = curves.boundaries(shape, 0.01 / self.size)
        groups = geometry.separate(edges)
        pieces = [part for group in groups for part in geometry.cut_up(geometry.join_holes(group), MOST_PIECES - 1)]
        found = [
            self.drawn("Surface", None, layer, self.edge(list(points)), shape.fill)
            for points in pieces
            if len(points) > 2
        ]
        for edge in edges if shape.pen else ():
            closed = [*edge, edge[0]]
            for start in range(0, len(closed) - 1, MOST_POINTS - 1):
                found += self.add_line(Line(closed[start : start + MOST_POINTS], shape.pen), layer)
        return found

    def add_marker(self, shape, layer):
        count = {"point": 1, **{name: many for name, (_, many) in GUIDES.items()}}.get(shape.kind)
        if count is None or len(shape.points) < count:
            self.new.note("A mark for the screen was left out")
            return []
        if shape.kind == "point":
            return [
                self.drawn("Mark", Pen(colour=Colour(rgb=BLACK)), layer, [self.point(tables.PLACE, shape.points[0])])
            ]
        kind, many = GUIDES[shape.kind]
        tags = {"GeoLine": (tables.START, tables.END), "GeoCircle": (tables.CENTRE, tables.RADIUS)}
        tags = tags.get(kind, (tables.CENTRE, tables.HALF_AXIS, tables.HALF_AXIS))
        rows = [self.point(tag, point) for tag, point in zip(tags, shape.points[:many], strict=True)]
        return [self.drawn(kind, Pen(width=0.1, on_paper=True, colour=Colour(rgb=tables.GUIDE)), layer, rows)]

    def add_reference(self, shape, layer):
        name = self.block(shape.target) if shape.target in self.symbols else None
        if name is None:
            self.new.note("A symbol that isn't in the file was left out")
            return []
        x, y = self.at(shape.place.origin)
        flags, colour = 0, "//"
        if taken := self.takes_colour(shape.target):
            wanted = shape.colour if "symbol" in taken else Colour(by="layer")
            flags = tables.OWN_FILL | tables.OWN_COLOUR if not (self.inside and _handed(wanted, layer)) else 0
            colour = colour_of(self.rgb(wanted, layer))
            if len(taken) > 1 and self.new.rgb(wanted, layer) != self.new.rgb(Colour(by="layer"), layer):
                self.new.note("All of a symbol that hasn't a colour of its own has the one of the copy")
        across, up = (",".join(number(value) for value in axis[:2]) for axis in (shape.place.x, shape.place.y))
        text = LINE_END.join(
            (
                "|INS|",
                f',1,{number(flags)},,,{colour},{colour},,,{tables.SOLID},{number(layer or 0)},"*",',
                f"{quoted(name)},",
                f"{across},",
                f"{up},",
                f"{number(x)},{number(y)};",
                ",999,,;",
                "",
            )
        )
        return [Record(raw.INSERT, text)]

    # Texts.

    def font(self, name, underlined=False):
        """The rows for a font, and whether it's a bold one."""
        bold = name.endswith(dimensions.BOLD)
        name = name.removesuffix(dimensions.BOLD)
        if self.original.program != PROGRAM and name.lower() not in tables.FONTS:
            self.new.note("The letters are in another font, as Windows doesn't have theirs")
            name = STROKED
        weight = tables.HEAVY if bold else tables.PLAIN
        return f"1,{number(tables.UNDERLINED * underlined)},{weight},{quoted(name[:31])},"

    def add_text(self, shape, layer):
        if not shape.text.strip() or not shape.height > 0 or not shape.width > 0:
            return []
        if raw.NEW_LINE in shape.text:
            # The program starts a new line there.
            self.new.note(f"{PROGRAM} doesn't have some of the letters")
        rows = shape.text.replace(raw.NEW_LINE, "?").split("\n")
        up = shape.height * self.size / tables.CAPITAL
        wide = shape.width * self.size / tables.LETTER
        spacing = shape.letter_spacing * tables.LETTER
        if shape.length and spacing:
            # The space between the letters is part of how long it is, so they're narrower than that.
            longest = max(tables.length_of(row) for row in rows)
            whole = max(tables.length_of(row) + spacing * max(0, len(row) - 1) for row in rows)
            wide *= longest / whole if whole > 0 else 1
        lean = math.tan(shape.slant)
        cos, sin = math.cos(shape.angle), math.sin(shape.angle)
        side = -1 if shape.mirrored else 1
        across = wide * cos, wide * sin
        upright = up * (lean * cos - side * sin), up * (lean * sin + side * cos)
        between = shape.line_spacing * tables.CAPITAL
        found, start = [], 0
        if shape.underlined and not tables.even(across, upright):
            found = [record for line in parts.underlines(shape) for record in self.shape(line, layer)]
            shape = replace(shape, underlined=False)
        while start < len(rows):
            count = len(rows) - start
            while count > 1 and sum(map(len, rows[start : start + count])) + count > MOST_LETTERS:
                count = (count + 1) // 2
            down = start * between
            x, y = self.at(shape.position)
            place = x - down * upright[0], y - down * upright[1]
            colour = shape.pen.colour
            words = quoted(raw.NEW_LINE.join(rows[start : start + count])[:MOST_LETTERS])
            look = self.look(tables.FILLED, colour, Pen(colour=colour), layer)
            text = [
                f",{tables.TEXT},8,{MOST_LETTERS},{words};",
                f",{tables.FONT},,,{self.font(shape.font, shape.underlined)}",
                f"{look},{tables.SOLID},{number(layer or 0)},",
                *(f"{number(a)},{number(b)}," for a, b in (across, upright, place)),
                f"{number(spacing)},4,{number(between)},{number(ALIGNS[shape.align])};",
            ]
            found.append(self.record("StdText", look, layer, text))
            start += count
        return found

    def add_dimension(self, shape, layer):
        style, points = shape.style, [self.at(point) for point in shape.points]
        *points, place, low, high = points
        size = math.dist(low, high)
        settings = list(SETTINGS[style.kind])
        if not size:
            # Nobody knows how it was drawn, so the text goes over the middle of the line.
            size, settings[2], settings[3] = tables.TEXT_SIZE, 1, 1
        words = self.measured(shape, style.kind, points, settings)
        settings[5] = settings[7] = style.head
        if style.kind == dimensions.RADIUS:
            settings[7] = tables.NOTHING
        else:
            settings[9:11] = style.lines
        settings[16] = style.gap * self.size
        if style.long and not math.isclose(
            style.long * self.size, tables.HEAD * max(shape.pen.width, tables.THINNEST), rel_tol=0.1
        ):
            self.new.note("The arrowheads of a dimension have the size that the program gives them")
        if style.kind == dimensions.DISTANCE:
            a, b, on = points
            tagged = [(tables.START, a), (tables.END, b), (0, b), (0, on), (0, place), (0, place), (0, place)]
        elif style.kind == dimensions.ANGLE:
            corner, start, end, on = points
            tagged = [(tables.START, corner), (tables.END, start), (tables.START, corner), (tables.END, end)]
            tagged += [(0, on), (0, place), (0, place)]
        else:
            centre, edge, on = points
            tagged = [(tables.CENTRE, centre), (tables.RADIUS, edge), (0, edge), (0, on), (0, place), (0, place)]
        look = self.look(tables.CONTOUR, Colour(rgb=(0, 0, 0)), shape.pen, layer)
        own = self.look(tables.FILLED, style.colour, Pen(colour=style.colour), layer)
        rows = [self.spot(tag, point) for tag, point in tagged]
        for part, text in enumerate((*words, "", "")):
            rows.append(f",{tables.TEXT},8,{-250 if part == 1 else 250},{quoted(text[:250])};")
        rows += [
            f",{tables.NUMBER_FONT},,,{self.font(style.font)}",
            f"{own},{tables.SOLID},{number(layer or 0)},{number(size)},{number(size * tables.SMALLER)},",
            ",4,1,",
            ",".join(number(value) for value in settings) + ";",
        ]
        return [self.record(style.kind, look, layer, rows)]

    def measured(self, shape, kind, points, settings):
        """What a dimension says, as what's before the number, that, and what's after it.

        If the number is what the program would work out, it can, and else it's told not to.
        """
        a, b = points[:2]
        value = math.dist(a, b) / self.size
        if kind == dimensions.DIAMETER:
            value *= 2
        elif kind == dimensions.ANGLE:
            value = math.degrees(_sweep(*points[:4]))
        said = shape.text
        for places in (2, 3, 4, 1, 0):
            text = f"{value:.{places}f}"
            text = text.rstrip("0").rstrip(".") if places else text
            # It can't be only part of a longer number.
            alone = rf"(?<![\d.,]){re.escape(text.replace('.', ','))}(?![.,]?\d)"
            if found := re.search(alone, said):
                settings[0] = places
                return said[: found.start()], found[0], said[found.end() :]
        settings[1] = 0
        return "", said, ""


def _handed(colour, layer):
    """Whether something in a symbol gets its colour from the copy, or from the layer that this is on."""
    return colour.by == "symbol" or bool(colour.by) and not layer


def _sweep(corner, start, end, on):
    """The angle from one side to the other, past a point."""
    start, end, on = (math.atan2(y - corner[1], x - corner[0]) for x, y in (start, end, on))
    turn = (end - start) % math.tau
    return turn if (on - start) % math.tau <= turn else math.tau - turn


def _round(shape):
    return f",{tables.WAY},2,1,{1 if shape.end >= shape.start else -1};"


def _ends(piece):
    """Where part of an edge starts and ends."""
    if isinstance(piece, Line):
        return piece.points[0][:2], (piece.points[0] if piece.closed else piece.points[-1])[:2]
    if isinstance(piece, Bezier):
        return piece.points[0][:2], piece.points[-1][:2]
    points = curves.flatten(piece, math.inf)
    return points[0][:2], points[-1][:2]


def _as_bezier(shape):
    """Part of an ellipse as Bézier curves, which are too short for anybody to see the difference."""
    turn = shape.end - shape.start
    steps = max(1, math.ceil(abs(turn) / (math.pi / 8)))
    step = turn / steps
    reach = 4 / 3 * math.tan(step / 4)
    points = [(math.cos(shape.start), math.sin(shape.start))]
    for place in range(steps):
        a, b = shape.start + step * place, shape.start + step * (place + 1)
        points += [
            (math.cos(a) - reach * math.sin(a), math.sin(a) + reach * math.cos(a)),
            (math.cos(b) + reach * math.sin(b), math.sin(b) - reach * math.cos(b)),
            (math.cos(b), math.sin(b)),
        ]
    place = Place.at(shape.centre[:2], shape.radii, shape.angle)
    return Bezier([place.point(point) for point in points], shape.pen)


def _all(item):
    yield item
    for child in item.children:
        yield from _all(child)


def _flat(row):
    """The fields of a row of a table, with the program's line ends if it has several parts."""
    head, rest = row[:2], row[2:]
    if len(rest) == 19:
        return LINE_END.join((",".join(head) + ",", ",".join(rest[:9]) + ",", ",".join(rest[9:])))
    return f"{','.join(head)},{LINE_END}{','.join(rest)}"


def _section(name, rows):
    text = "".join(f"{row};{LINE_END}" for row in rows)
    return Section(name, f"={name}=;{LINE_END}{text}=END=;{LINE_END * 2}")


def _records(name, records):
    return Section(name, f"={name}=;{LINE_END}", records, f"|END|{LINE_END},999;{LINE_END}=END=;{LINE_END * 2}")
