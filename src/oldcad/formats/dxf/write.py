"""Writes any drawing as a DXF file."""

import itertools
import math
import re
from dataclasses import replace
from decimal import Decimal

from oldcad.errors import FormatError
from oldcad.formats.dxf import tables
from oldcad.formats.dxf import text as lettering
from oldcad.formats.dxf.convert import convert
from oldcad.formats.dxf.document import Document
from oldcad.model import drawing
from oldcad.model.shapes import (
    BY_LAYER,
    Arc,
    Area,
    Bezier,
    BSpline,
    Colour,
    Conic,
    Ellipse,
    Fill,
    Hatch,
    Line,
    Marker,
    Outline,
    Pen,
    Picture,
    Place,
    Reference,
    Text,
)
from oldcad.model.solids import Mesh
from oldcad.shared import curves, dimensions, geometry, pixels, triangles, windows
from oldcad.shared.colours import distance
from oldcad.shared.extent import millimetre, points_of
from oldcad.shared.facing import from_direction
from oldcad.shared.hiding import normal_of
from oldcad.shared.sheets import one
from oldcad.shared.simplify import DOT, FAINT, Limits, at_real_size, simplify

VERSIONS = {"r12": "AC1009", "2007": "AC1021"}
DEFAULT = "r12"
FURTHEST = 1e14
R12_NAME = 31  # letters in a name
TEXT_HEIGHT = 2.5  # millimetres on paper, for a dimension that doesn't say
ANSI31 = 3.175  # millimetres between the lines of the usual hatch
MOST_DASHES = 12  # in a style
MODEL, PAPER = "*Model_Space", "*Paper_Space"


def _length(text):
    return dimensions.length_of(text) / dimensions.LETTER


def _bends(shape):
    """Whether it's lines and arcs from end to end, which a polyline can have."""
    if not isinstance(shape, Outline) or not all(isinstance(part, (Line, Arc)) for part in shape.parts):
        return False
    ends = [curves.flatten(part, math.inf) for part in shape.parts]
    if any(len(point) > 2 and point[2] for points in ends for point in (points[0], points[-1])):
        return False
    size = max((abs(value) for points in ends for value in points[0]), default=0)
    return all(math.dist(a[-1], b[0]) <= 1e-6 * size for a, b in itertools.pairwise(ends))


def _keeps_old(shape):
    return isinstance(shape, Arc) or _bends(shape)


def _keeps_new(shape):
    if isinstance(shape, Picture):
        return bool(shape.name and pixels.size_of(shape.data))
    if isinstance(shape, (Bezier, BSpline, Conic, Ellipse)):
        return not shape.pen.width
    return _keeps_old(shape)


def _limits(version, unit):
    old = version == "r12"
    shapes = (Arc, Area, Line, Marker, Mesh, Reference, Text)
    return Limits(
        saved_views=True,
        program="DXF R12" if old else "DXF 2007",
        unit=unit,
        shapes=shapes if old else (*shapes, Hatch),
        styles=None,
        weights=(1,) if old else tuple(range(1, 7)),
        layers=32000,
        letters="utf-8",  # as any letter can be written as its number
        text=250 if old else 2000,
        length_of=_length,
        slants=True,
        mirrored_text=True,
        bold=True,
        wide_lines=True,
        heights=True,
        furthest=FURTHEST,
        keeps=_keeps_old if old else _keeps_new,
        holes=True,
    )


def write(original, version=None):
    """The bytes of a file, and notes on what it couldn't hold.

    R12 is the version that nearly every program reads, old or new. 2007 is for newer ones, and keeps
    curves, hatches, line weights and exact colours. A drawing that came from a DXF and hasn't been
    changed is written just as it was, unless it's asked for a version.
    """
    if version is None and isinstance(original.source, Document) and convert(original.source) == original:
        return original.source.data, []
    version = str(version or DEFAULT).lower()
    if version not in VERSIONS:
        raise FormatError(f"There's no DXF version {version} to write. There's {' or '.join(VERSIONS)}")
    papers, lost = [], []
    if one(original) is not original:
        original, papers, lost = _apart(original, version)
    if original.unit in drawing.UNITS:
        original = at_real_size(original)
    unit = original.unit if original.unit in drawing.UNITS else ""
    if original.front and original.views:
        unit = unit or original.front.unit
    if version == "r12" and unit:
        # The file can't say, and most programs take the numbers to be one of these.
        unit = "mm" if unit in ("mm", "cm", "m", "km") else "in"
    measured = dimensions.with_symbols(original, TEXT_HEIGHT)
    new = simplify(measured, _limits(version, unit))
    for note in lost:
        new.note(note)
    writer = _Writer(new, original, version, [_on_paper(paper, new, version) for paper in papers])
    return writer.run(), new.notes


def _apart(original, version):
    """The drawing itself, its sheets and notes. Before R2000 there can only be one sheet."""
    itself, papers = windows.apart(original)
    first = original.in_front or 0
    notes = []
    if version == "r12" and len(papers) > 1:
        notes = [drawing.Note("sheet-lost: DXF R12 only has one sheet, so the others were left out", len(papers) - 1)]
        papers, first = [papers[first]], 0
    for place, paper in enumerate(papers):
        paper.active, paper.open = place == first, place == first and original.front is not None
    return itself, papers, notes


def _on_paper(paper, new, version):
    """A sheet with its objects as simple as the version needs, and its own symbols and layers among the others."""
    unit = paper.sheet.unit if paper.sheet.unit in ("mm", "in") else "mm"
    if version == "r12":
        unit = new.unit or unit  # as there's no way to say that it has another
    old = replace(
        paper.drawing, layers={key: replace(layer, scale=None) for key, layer in paper.drawing.layers.items()}
    )
    made = simplify(dimensions.with_symbols(old, TEXT_HEIGHT), _limits(version, unit))
    for note in made.notes:
        new.note(note)
    layers = {}
    for number, layer in made.layers.items():
        known = next((key for key, other in new.layers.items() if replace(other, number=number) == layer), None)
        known = known if number not in new.layers or new.layers[number] != layer else number
        if known is None:
            known = number if number not in new.layers else max(new.layers) + 1
            new.layers[known] = replace(layer, number=known)
        layers[number] = known
    used, left = set(), list(made.objects)
    symbols = {symbol.id: symbol for symbol in made.symbols}
    while left:
        for item in _tree(left.pop()):
            for shape in item.shapes:
                target = getattr(shape, "target", None)
                if target in symbols and target not in used:
                    used.add(target)
                    left.append(symbols[target])
    others = [item.id for item in new.everything()]
    free = itertools.count(max([*others, *symbols], default=0) + 1)
    numbers = {number: next(free) for number in used}

    def moved(item):
        shapes = [
            replace(shape, target=numbers[shape.target]) if getattr(shape, "target", None) in numbers else shape
            for shape in item.shapes
        ]
        shapes = [replace(shape, layer=layers[shape.layer]) if shape.layer in layers else shape for shape in shapes]
        children = [moved(child) for child in item.children]
        return replace(
            item, id=numbers.get(item.id, item.id), layer=layers.get(item.layer), shapes=shapes, children=children
        )

    new.symbols += [moved(symbols[number]) for number in sorted(used)]
    paper.drawing, paper.unit = old, unit
    paper.objects = [moved(item) for item in made.objects]
    for window in paper.windows:
        window.layer = layers.get(window.frame.layer, window.frame.layer) if window.frame else None
        if window.layer is not None and window.layer not in new.layers:
            window.layer = next(iter(new.layers), None)
    return paper


def _tree(item):
    yield item
    for child in item.children:
        yield from _tree(child)


def _number(value):
    """A number without an exponent, as many old programs don't know them."""
    if not math.isfinite(value):
        raise ValueError
    text = format(Decimal(f"{value:.15g}"), "f")
    return text if "." in text else f"{text}.0" if text != "-0" else "0.0"


class _Writer:
    def __init__(self, new, original, version, papers=()):
        self.new = new
        self.old = version == "r12"
        self.version = version
        self.page = "cp1252" if self.old else "utf-8"
        self.paper = original.paper
        self.used = None  # the colours of everything, once they're needed
        # How many of the new units there are in one of the old, for what hasn't been scaled already.
        unit_size = drawing.UNITS.get(original.unit, 1) / drawing.UNITS.get(new.unit, 1) if new.unit else 1
        self.millimetre = millimetre(original) * unit_size
        self.unit_size = self.original_unit = unit_size
        self.handle = 0
        self.lines = {}  # the names of styles, by their dashes
        self.fonts = {}
        self.blocks = []  # names, with what's in them
        self.marks = 0
        self.symbols = {symbol.id: symbol for symbol in new.symbols}
        self.box = None
        self.owner = "0"
        self.pictures = {}  # the numbers of their files, by name and size, and who uses each
        self.sizes = {}  # the names of the styles of dimensions, by how tall their letters are
        self.papers = papers
        self.on_paper = False
        self.hidden = None  # the layer for windows without an edge
        used = {item.layer for item in new.everything()} | {next(iter(new.layers), None)}
        used |= {item.layer for paper in papers for thing in paper.objects for item in _tree(thing)}
        used |= {window.layer for paper in papers for window in paper.windows}
        new.layers = {number: layer for number, layer in new.layers.items() if layer.name or number in used}
        self.layers = self.names({number: layer.name or f"LAYER{number}" for number, layer in new.layers.items()})
        plain = {symbol.id: symbol.name.lstrip("*") or "SYMBOL" for symbol in new.symbols if symbol.word != "dimension"}
        self.names_of = self.names(plain)
        if any(window.frame is None for paper in papers for window in paper.windows):
            self.hidden = self.names({0: "WINDOWS"}, ("0", *self.layers.values()))[0]

    def run(self):
        self.table_handles = {name: self.next() for name in ("VPORT", "LTYPE", "LAYER", "STYLE", "VIEW", "UCS",
                                                            "APPID", "DIMSTYLE", "BLOCK_RECORD")}  # fmt: skip
        self.records = {name: self.next() for name in (MODEL, PAPER)}
        for number, name in self.names_of.items():
            symbol = self.symbols[number]
            self.block(name, lambda symbol=symbol: self.objects(symbol.children, inside=True))
        self.owner = self.records[MODEL]
        entities = self.objects(self.new.objects)
        names = (f"{PAPER}{number}" for number in itertools.count())
        for paper in self.papers:
            paper.block = PAPER if paper.active else next(names)
            paper.record = self.records.setdefault(paper.block, None) or self.next()
            self.records[paper.block] = paper.record
            paper.entities = self.sheet(paper)
            entities += paper.entities if paper.active else []
        if self.old and self.new.unit:
            self.new.note(f"unit-info: DXF R12 can't say what unit it's in, and the numbers are in {self.new.unit}")
        self.sizes = self.sizes or {TEXT_HEIGHT * self.millimetre: "STANDARD"}
        self.letters = next(iter(self.sizes))
        self.box = self.box or (0, 0, 0, 0)
        found = [*self.head(), *self.tables(), *self.all_blocks()]
        found += [(0, "SECTION"), (2, "ENTITIES"), *entities, (0, "ENDSEC")]
        if not self.old:
            found += self.dictionaries()
        found.append((0, "EOF"))
        found[self.seed] = (5, f"{self.handle + 1:X}") if not self.old else found[self.seed]
        return "".join(f"{code:>3}\r\n{self.value(value)}\r\n" for code, value in found).encode(self.page, "replace")

    @staticmethod
    def value(value):
        return _number(value) if isinstance(value, float) else str(value)

    def next(self):
        self.handle += 1
        return f"{self.handle:X}"

    def names(self, wanted, used=("0",)):
        """Names that the version can have, all different and not used."""
        found, used = {}, {name.casefold() for name in used}
        changed = False
        for number, name in wanted.items():
            if self.old:
                plain = "".join(
                    letter if letter.isascii() and (letter.isalnum() or letter in "$_-") else "_" for letter in name
                ).upper()[:R12_NAME]
            else:
                plain = "".join("_" if letter in '<>/\\":;?*|=`,' or letter < " " else letter for letter in name)[:255]
            plain = plain.strip() or "_"
            changed |= plain.casefold() != name.casefold()
            short, count = plain, 1
            while short.casefold() in used and not (name == "0" and count == 1 and "0" not in found.values()):
                count += 1
                end = f"-{count}"
                short = plain[: (R12_NAME if self.old else 255) - len(end)] + end
            used.add(short.casefold())
            found[number] = short
        if changed:
            self.new.note(f"name-changed: Some names were changed to ones that DXF {self.version.upper()} can have")
        return found

    # What each thing looks like.

    def colour(self, colour):
        """The pairs for a colour."""
        if colour.by == "symbol":
            return [(62, tables.BY_BLOCK)]
        if colour.by:
            return []
        rgb = self.new.rgb(colour)
        number = self.nearest(rgb, colour.number)
        found = [(62, number)]
        if rgb and number != tables.WHITE and tables.COLOURS[number] != tuple(rgb):
            if self.old:
                self.new.note("colour-changed: A colour became the nearest one there is")
            else:
                found.append((420, rgb[0] << 16 | rgb[1] << 8 | rgb[2]))
        return found

    def uses(self, rgb):
        """Whether anything in the drawing has a colour."""
        if self.used is None:
            things = [(item.layer, shape) for item in self.new.everything() for shape in item.shapes]
            looks = [(layer, getattr(shape, look, None)) for layer, shape in things for look in ("pen", "fill")]
            self.used = {self.new.rgb(look.colour, layer) for layer, look in looks if look}
        return rgb in self.used

    def nearest(self, rgb, number=None):
        """The number of a colour, where 7 is black on white and white on black."""
        colours = tables.COLOURS
        if rgb is None:
            return tables.WHITE
        rgb = tuple(rgb)
        if self.new.palette is colours and number is not None and 0 < number < 256:
            return number
        black, white = distance(self.paper, (0, 0, 0)), distance(self.paper, (255, 255, 255))
        if rgb in ((0, 0, 0), (255, 255, 255)):
            if (rgb == (0, 0, 0)) == (black > white):
                return tables.WHITE
            # On a paper between the two, both can show. The program's own is black or white, and only 7 shows on either.
            if min(black, white) > FAINT and not self.uses((255 - rgb[0],) * 3):
                return tables.WHITE
            return 250 if rgb == (0, 0, 0) else 255
        return min((n for n in range(1, 256) if n != tables.WHITE), key=lambda n: distance(colours[n], rgb))

    def style(self, dashes):
        """The name of the style with some dashes."""
        if not dashes:
            return "CONTINUOUS" if self.old else "Continuous"
        if len(dashes) % 2:
            dashes *= 2
        if len(dashes) > MOST_DASHES:
            self.new.note("dash-changed: A line with a long pattern of dashes only has the start of it")
            dashes = dashes[:MOST_DASHES]
        key = tuple(float(f"{length:.6g}") for length in dashes)
        return self.lines.setdefault(key, f"DASHES{len(self.lines) + 1}")

    def font(self, name, bold=False):
        """The name of the style for a font."""
        if (name, bold) not in self.fonts:
            standard = name.upper() in ("", "STANDARD")
            wanted = (tables.BOLD_FONT if standard else name) + " Bold" if bold else name
            known = {"standard", *self.fonts.values()}
            self.fonts[name, bold] = "STANDARD" if standard and not bold else self.names({0: wanted}, known)[0]
        return self.fonts[name, bold]

    def entity(self, kind, layer, pen=None, colour=None, tags=(), sub=""):
        """The pairs that every entity starts with, and then its own."""
        name = "0" if layer is None else self.layers.get(layer, "0")
        colour = colour or (pen.colour if pen else BY_LAYER)
        found = [(0, kind)]
        if not self.old:
            found += [(5, self.next()), (330, self.owner), (100, "AcDbEntity")]
        found += [(67, 1)] if self.on_paper else []
        found.append((8, name))
        if pen and any(pen.dashes):
            found.append((6, self.style(tuple(pen.dashes))))
        found += self.colour(colour)
        if not self.old:
            if pen and pen.weight > 1:
                wanted = pen.weight * DOT * 100
                found.append((370, min(tables.LINE_WEIGHTS, key=lambda weight: abs(weight - wanted))))
            if sub:
                found.append((100, sub))
        found += [tag for tag in tags if tag[0] != 100 or not self.old]
        return found

    def point(self, code, point, grow=True):
        x, y, z = (*map(float, point), 0.0)[:3]
        if grow and self.owner == self.records[MODEL]:
            left, low, right, high = self.box or (x, y, x, y)
            self.box = min(left, x), min(low, y), max(right, x), max(high, y)
        return [(code, x), (code + 10, y), (code + 20, z)]

    # The parts of the file.

    def objects(self, items, inside=False):
        found = []
        for item in items:
            for shape in item.shapes:
                layer = item.layer if shape.layer is None else shape.layer
                if layer is None and not inside:
                    layer = next(iter(self.new.layers), None)
                try:
                    found += self.shape(shape, layer)
                except (ValueError, OverflowError, ZeroDivisionError):
                    self.new.note(
                        f"object-lost: A {type(shape).__name__.lower()} without a sensible place or size was left out"
                    )
        return found

    def sheet(self, paper):
        """What's on a sheet: the window for the paper itself, the others and then the rest."""
        before = self.owner, self.unit_size, self.millimetre
        self.owner, self.on_paper = paper.record, True
        per = drawing.UNITS[paper.sheet.unit] / drawing.UNITS[paper.unit]
        self.unit_size, self.millimetre = per, 1 / drawing.UNITS[paper.unit]
        paper.size = tuple(float(length * per) for length in paper.sheet.size)
        wide, high = paper.size
        itself = windows.Window((wide / 2, high / 2), (wide, high), high, (0, 0, wide, high), None)
        found = self.viewport(itself, 1, 1.0, None)
        for number, window in enumerate(paper.windows, 2):
            found += self.viewport(window, number, per, window.layer if window.frame else self.hidden)
        found += self.objects(paper.objects)
        self.owner, self.unit_size, self.millimetre = before
        self.on_paper = False
        return found

    def viewport(self, window, number, per, layer):
        """A window. `per` is how many of the file's units there are in one of the sheet's."""
        unit = self.original_unit if number > 1 else 1
        box = tuple(value * unit for value in window.box)
        middle, high, _, way, twist = _look(drawing.SavedView(box=box, turn=_grown(window.turn, unit)))
        (x, y), (wide, tall) = (tuple(float(value * per) for value in pair) for pair in (window.centre, window.size))
        place = [*self.point(10, (x, y)), (40, wide), (41, tall)]
        if self.old:
            lens = [(1040, 50.0), (1040, 0.0), (1040, 0.0)]
            modes = [(1070, value) for value in (0, 100, 1, 0, 0, 0, 0, 0)]
            grid = [(1040, value) for value in (0.0, 0.0, 0.0, 1.0, 1.0, 1.0, 1.0)]
            tags = [
                *place, (68, number), (69, number), (1001, "ACAD"), (1000, "MVIEW"), (1002, "{"), (1070, 16),
                (1010, 0.0), (1020, 0.0), (1030, 0.0), (1010, way[0]), (1020, way[1]), (1030, way[2]),
                (1040, math.radians(twist)), (1040, float(high)), (1040, middle[0]), (1040, middle[1]), *lens, *modes, *grid,
                (1070, 0), (1002, "{"), (1002, "}"), (1002, "}"),
            ]  # fmt: skip
        else:
            tags = [
                *place, (68, number), (69, number), (12, middle[0]), (22, middle[1]), (13, 0.0), (23, 0.0),
                (14, 1.0), (24, 1.0), (15, 1.0), (25, 1.0), (16, way[0]), (26, way[1]), (36, way[2]),
                (17, 0.0), (27, 0.0), (37, 0.0), (42, 50.0), (43, 0.0), (44, 0.0), (45, float(high)), (50, 0.0),
                (51, twist), (72, 1000), (90, 32768), (1, ""), (281, 0), (71, 1), (74, 0),
                (110, 0.0), (120, 0.0), (130, 0.0), (111, 1.0), (121, 0.0), (131, 0.0), (112, 0.0), (122, 1.0),
                (132, 0.0), (79, 0), (146, 0.0),
            ]  # fmt: skip
        pen = window.frame.shapes[0].pen if window.frame else None
        name = layer if isinstance(layer, str) else None
        found = self.entity("VIEWPORT", None if name else layer, pen, tags=tags, sub="AcDbViewport")
        if name:
            found[next(at for at, tag in enumerate(found) if tag[0] == 8)] = (8, name)
        return found

    def shape(self, shape, layer):
        make = {
            Arc: self.arc,
            Area: self.area,
            BSpline: self.spline,
            Bezier: self.bezier,
            Conic: self.conic,
            Ellipse: self.ellipse,
            Hatch: self.hatch,
            Line: self.line,
            Marker: self.marker,
            dimensions.Measured: self.dimension,
            Mesh: self.mesh,
            Outline: self.outline,
            Picture: self.picture,
            Reference: self.reference,
            Text: self.text,
        }[type(shape)]
        return make(shape, layer)

    def line(self, shape, layer):
        points = [a for a, b in zip(shape.points, [None, *shape.points], strict=False) if a != b]
        if len(points) == 1:
            points *= 2
        if len(points) == 2 and not shape.pen.width:
            return self.entity(
                "LINE", layer, shape.pen, tags=[*self.point(10, points[0]), *self.point(11, points[1])], sub="AcDbLine"
            )
        heights = {point[2] if len(point) > 2 else 0 for point in points}
        if len(heights) > 1:
            if shape.pen.width:
                self.new.note("width-changed: A wide line that isn't level became a thin one")
            return self.polyline_in_space(points, shape.closed, shape.pen, layer)
        return self.polyline([(point, 0) for point in points], shape.closed, shape.pen, layer)

    def polyline(self, corners, closed, pen, layer):
        """A flat line with corners, each with how much the side after it bulges."""
        height = float(corners[0][0][2]) if len(corners[0][0]) > 2 else 0.0
        width = float(pen.width)
        flags = closed | (128 if any(pen.dashes) else 0)
        if not self.old:
            tags = [(90, len(corners)), (70, flags), (43, width)] + ([(38, height)] if height else [])
            for point, bulge in corners:
                tags += self.point(10, point[:2])[:2] + ([(42, float(bulge))] if bulge else [])
            return self.entity("LWPOLYLINE", layer, pen, tags=tags, sub="AcDbPolyline")
        tags = [(66, 1), (10, 0.0), (20, 0.0), (30, height), (70, flags)]
        found = self.entity("POLYLINE", layer, pen, tags=tags + [(40, width), (41, width)] * bool(width))
        for point, bulge in corners:
            tags = self.point(10, (*point[:2], height)) + ([(42, float(bulge))] if bulge else [])
            found += self.entity("VERTEX", layer, tags=tags)
        return found + self.entity("SEQEND", layer)

    def polyline_in_space(self, points, closed, pen, layer):
        owner = self.owner
        tags = [(66, 1), (10, 0.0), (20, 0.0), (30, 0.0), (70, 8 | closed)]
        found = self.entity("POLYLINE", layer, pen, tags=tags, sub="AcDb3dPolyline")
        inside = found[1][1]
        for point in points:
            self.owner = owner
            place = self.point(10, point)
            self.owner = inside if not self.old else owner
            tags = [(100, "AcDb3dPolylineVertex"), *place, (70, 32)]
            found += self.entity("VERTEX", layer, tags=tags, sub="AcDbVertex")
        found += self.entity("SEQEND", layer)
        self.owner = owner
        return found

    def round_corners(self, x, y, reach):
        self.point(10, (x - reach, y - reach))
        self.point(10, (x + reach, y + reach))

    def arc(self, shape, layer):
        if shape.radius <= 0:
            raise ValueError
        start, end = sorted((shape.start, shape.end))
        if shape.pen.width:
            return self.outline(Outline([shape], shape.pen), layer)
        tags = [*self.point(10, shape.centre, False), (40, float(shape.radius))]
        self.round_corners(*shape.centre[:2], shape.radius)
        if end - start >= math.tau * (1 - 1e-9):
            return self.entity("CIRCLE", layer, shape.pen, tags=tags, sub="AcDbCircle")
        tags += [(100, "AcDbArc"), *((code, math.degrees(at) % 360) for code, at in ((50, start), (51, end)))]
        return self.entity("ARC", layer, shape.pen, tags=tags, sub="AcDbCircle")

    @staticmethod
    def bulges(outline):
        """The corners of lines and arcs that are joined, with a bulge after each."""
        corners, last = [], None
        for part in outline.parts:
            if isinstance(part, Line):
                points = curves.flatten(part, 1)
                corners += [(point, 0) for point in points[:-1]]
                last = points[-1]
                continue
            turn = max(-math.tau, min(math.tau, part.end - part.start))
            steps = 2 if abs(turn) > math.pi * 1.01 else 1

            def on(at, part=part):
                x, y = part.centre[:2]
                return (x + part.radius * math.cos(at), y + part.radius * math.sin(at), *part.centre[2:])

            for step in range(steps):
                corners.append((on(part.start + turn * step / steps), math.tan(turn / steps / 4)))
            last = on(part.start + turn)
        size = max(abs(value) for value in last) or 1
        closed = math.dist(last, corners[0][0]) <= 1e-9 * size
        if not closed:
            corners.append((last, 0))
        return corners, closed

    def outline(self, shape, layer):
        corners, closed = self.bulges(shape)
        return self.polyline(corners, closed or shape.closed, shape.pen, layer)

    def ellipse(self, shape, layer):
        (long, short), angle = map(abs, shape.radii), shape.angle
        start, end = sorted((shape.start, shape.end))
        if not long or not short:
            raise ValueError
        if short > long:
            long, short, angle = short, long, angle + math.pi / 2
            start, end = start - math.pi / 2, end - math.pi / 2
        whole = end - start >= math.tau * (1 - 1e-9)
        start = 0.0 if whole else start % math.tau
        end = math.tau if whole else end % math.tau
        self.round_corners(*shape.centre[:2], long)
        tags = [
            *self.point(10, shape.centre),
            *self.point(11, (long * math.cos(angle), long * math.sin(angle)), False),
            *self.point(210, (0, 0, 1), False),
            (40, short / long),
            (41, start),
            (42, end),
        ]
        return self.entity("ELLIPSE", layer, shape.pen, tags=tags, sub="AcDbEllipse")

    def bezier(self, shape, layer):
        degree = max(1, shape.degree)
        count = (len(shape.points) - 1) // degree
        if not count:
            raise ValueError
        knots = [number for number in range(count + 1) for _ in range(degree)]
        spline = BSpline(shape.points[: count * degree + 1], shape.pen, degree, (0, *knots, count))
        return self.spline(spline, layer)

    def conic(self, shape, layer):
        points = [shape.start, shape.corner, shape.end]
        return self.spline(BSpline(points, shape.pen, 2, (0, 0, 0, 1, 1, 1), (1, shape.weight, 1)), layer)

    def spline(self, shape, layer):
        points, degree = shape.points, min(shape.degree, len(shape.points) - 1)
        if degree < 1:
            raise ValueError
        knots = shape.knots or tuple(range(len(points) + degree + 1))
        if len(knots) != len(points) + degree + 1:
            return self.line(Line(points, shape.pen), layer)
        points, weights, knots = _clamped(points, shape.weights, tuple(knots), degree)
        flat = not any(len(point) > 2 and point[2] for point in points)
        tags = [
            *self.point(210, (0, 0, 1), False),
            (70, 8 * flat + 4 * bool(weights)),
            (71, degree),
            (72, len(knots)),
            (73, len(points)),
            (74, 0),
            *((40, float(knot)) for knot in knots),
            *((41, float(weight)) for weight in weights),
        ]
        for point in points:
            tags += self.point(10, point)
        return self.entity("SPLINE", layer, shape.pen, tags=tags, sub="AcDbSpline")

    def picture(self, shape, layer):
        """A link to the file that it's from, as a DXF can't have the pixels."""
        self.new.note("picture-info: The pictures are in files of their own, which the DXF only has the names of")
        wide, high = pixels.size_of(shape.data)
        for corner in shape.corners:
            self.point(10, corner)
        known, users = self.pictures.setdefault((shape.name, wide, high), (self.next(), []))
        user = self.next()
        tags = [
            (90, 0),
            *self.point(10, shape.place.origin),
            *self.point(11, tuple(length / wide for length in shape.place.x), False),
            *self.point(12, tuple(length / high for length in shape.place.y), False),
            *self.point(13, (wide, high), False)[:2],
            (340, known),
            (70, 3),  # it shows, and at any angle
            *((280, 0), (281, 50), (282, 50), (283, 0)),
            (360, user),
            *((71, 1), (91, 2), (14, -0.5), (24, -0.5), (14, wide - 0.5), (24, high - 0.5)),
        ]
        found = self.entity("IMAGE", layer, tags=tags, sub="AcDbRasterImage")
        users.append((user, found[1][1]))
        return found

    def marker(self, shape, layer):
        if shape.kind in ("attribute", "empty text"):
            return []
        found = []
        for point in shape.points:
            found += self.entity("POINT", layer, tags=self.point(10, point), sub="AcDbPoint")
        return found

    def text(self, shape, layer):
        text = lettering.coded(shape.text, self.page)
        if not text.strip() or shape.height <= 0:
            return []
        across = {"left": 0, "centre": 1, "right": 2}[shape.align]
        length = dimensions.length_of(shape.text) * shape.width / dimensions.LETTER
        away = -length * across / 2
        x, y = shape.position[:2]
        start = x + away * math.cos(shape.angle), y + away * math.sin(shape.angle), *shape.position[2:]
        wide = shape.width / dimensions.LETTER / shape.height
        slant = math.degrees(shape.slant)
        self.point(10, (start[0] + length * math.cos(shape.angle), start[1] + length * math.sin(shape.angle)))
        tags = [
            *self.point(10, start),
            (40, float(shape.height)),
            (1, text),
            (50, math.degrees(shape.angle) % 360),
            (41, min(100.0, max(0.01, wide))),
            *([(51, max(-85.0, min(85.0, slant)) % 360)] if slant else []),
            (7, self.font(shape.font, shape.bold)),
            *([(71, 4)] if shape.mirrored else []),
            *([(72, across), *self.point(11, shape.position)] if across else []),
            (100, "AcDbText"),
        ]
        return self.entity("TEXT", layer, shape.pen and Pen(colour=shape.pen.colour), tags=tags, sub="AcDbText")

    def solid(self, corners, layer, colour):
        a, b, c, d = (*corners, corners[-1])[:4]
        tags = [tag for code, point in ((10, a), (11, b), (12, d), (13, c)) for tag in self.point(code, point)]
        return self.entity("SOLID", layer, colour=colour, tags=tags, sub="AcDbTrace")

    def area(self, shape, layer):
        found, pen, fill = [], shape.pen, shape.fill
        around = []
        for edge in shape.boundaries if pen else ():
            if isinstance(edge, list):
                around += self.line(Line(edge, pen, not shape.open), layer)
            else:
                around += self.shape(replace(edge, pen=pen), layer)
        colour = self.mixed(fill)
        lines = self.pattern(fill)
        if colour is None and not lines and not fill.marks:
            return around
        edges = [edge for edge in shape.boundaries if edge]
        flat = curves.boundaries(replace(shape, boundaries=edges), self.fineness(edges))
        flat = [points for points in flat if len(points) > 2]
        if not flat:
            return around
        if any(len({point[2] if len(point) > 2 else 0 for point in points}) > 1 for points in flat):
            return self.face(flat, layer, colour or fill.colour) + around
        if colour:
            if self.old:
                found += self.filled(flat, layer, colour)
            else:
                found += self.hatched(edges, flat, layer, colour)
        for angle, spacing in lines:
            found += self.hatch(Hatch(edges, spacing, angle, Pen(colour=fill.colour)), layer, flat)
        if fill.marks:
            marks = geometry.repeated_marks(
                [[p[:2] for p in points] for points in flat], fill.marks, self.millimetre, 200000
            )
            thin = Pen(colour=fill.colour)
            found += self.together(lambda: [tag for line in marks for tag in self.line(Line(line, thin), layer)], layer)
        return found + around

    def fineness(self, edges):
        points = [point for edge in edges for point in curves.flatten(edge, math.inf)]
        size = max((max(values) - min(values) for values in zip(*(p[:2] for p in points), strict=True)), default=0)
        return size / 1000 or 1

    def mixed(self, fill):
        """The one colour that a fill looks like from far away, or None if it's only lines or nothing."""
        if fill.lines or fill.marks:
            back = fill.back and self.new.rgb(fill.back)
            if not back or tuple(back) == tuple(self.paper):
                return None
            return fill.back
        cover = (
            0.5
            if fill.shade
            else sum(row.bit_count() for row in fill.dots) / (8 * len(fill.dots))
            if fill.dots
            else fill.cover
        )
        rgb = self.new.rgb(fill.colour) if not fill.colour.by else None
        if cover >= 1:
            if rgb and tuple(rgb) == tuple(self.paper) and self.new.palette is not tables.COLOURS:
                self.new.note("fill-info: An area that's the colour of the paper doesn't hide what's behind it")
                return None
            return fill.colour
        self.new.note("fill-changed: A pattern became an even colour")
        if rgb is None:
            if fill.colour.by:
                return fill.colour
            rgb = (0, 0, 0) if sum(self.paper) > 382 else (255, 255, 255)
        back = fill.back and self.new.rgb(fill.back) or self.paper
        mixed = tuple(round(a * cover + b * (1 - cover)) for a, b in zip(rgb, back, strict=True))
        return None if mixed == tuple(self.paper) else Colour(rgb=mixed)

    def pattern(self, fill):
        return [(angle, spacing * self.millimetre) for angle, spacing in fill.lines]

    def filled(self, flat, layer, colour):
        """An area as pieces with four corners, which are the only ones that R12 can fill."""
        height = flat[0][0][2:]
        if len(flat) == 1 and len(flat[0]) <= 4 and _is_convex(flat[0]):
            return self.solid(flat[0], layer, colour)
        pieces = triangles.pieces(flat)
        if pieces is None:
            self.new.note("fill-lost: An area with too many corners wasn't filled")
            return []

        def make():
            return [tag for piece in pieces for tag in self.solid([(*p, *height) for p in piece], layer, colour)]

        return make() if len(pieces) == 1 else self.together(make, layer)

    def together(self, make, layer):
        """A symbol without a name, which is how R12 keeps the parts of a fill in one piece."""
        self.marks += 1
        name = f"*X{self.marks}"
        box, owner = self.box, self.owner
        self.block(name, make, grow=True)
        inner, self.box, self.owner = self.box, box, owner
        if inner and owner == self.records[MODEL]:
            self.point(10, inner[:2])
            self.point(10, inner[2:])
        return self.entity("INSERT", layer, tags=[(2, name), *self.point(10, (0, 0), False)], sub="AcDbBlockReference")

    def block(self, name, make, grow=False):
        record = self.next()
        owner, box, paper = self.owner, self.box, self.on_paper
        self.on_paper = False
        if grow:
            # Its size is wanted, so it's measured as if it was in the drawing.
            self.box = None
            before, self.records[MODEL] = self.records[MODEL], record
        self.owner = record
        entities = make()
        if grow:
            self.records[MODEL] = before
        else:
            self.box = box
        self.owner, self.on_paper = owner, paper
        self.blocks.append((name, record, entities))

    def edge_tags(self, edge, points):
        """One boundary of a hatch."""
        corners = [(point, 0) for point in points]
        if not isinstance(edge, list) and (_bends(edge) or isinstance(edge, Arc)):
            corners, _ = self.bulges(edge if isinstance(edge, Outline) else Outline([edge], edge.pen))
        bulges = any(bulge for _, bulge in corners)
        tags = [(72, int(bulges)), (73, 1), (93, len(corners))]
        for point, bulge in corners:
            tags += self.point(10, point[:2])[:2] + ([(42, float(bulge))] if bulges else [])
        return [*tags, (97, 0)]

    def hatched(self, edges, flat, layer, colour, lines=(), pen=None):
        """An area that's filled with a colour or lines."""
        kept = [edge for edge in edges if len(curves.boundaries(Area([edge], Fill()), self.fineness([edge]))[0]) > 2]
        height = flat[0][0][2:] or (0,)
        tags = [
            *self.point(10, (0, 0, *height), False),
            *self.point(210, (0, 0, 1), False),
            # Some programs only know the patterns that they have themselves, and all of them have this one.
            (2, "ANSI31" if lines else "SOLID"),
            (70, int(not lines)),
            (71, 0),
            (91, len(kept)),
        ]
        for number, (edge, points) in enumerate(zip(kept, flat, strict=True)):
            tags += [(92, 3 if not number else 2), *self.edge_tags(edge, points)]
        tags += [(75, 0), (76, 0 if lines else 1)]
        if lines:
            angle, spacing = lines[0]
            size = spacing * drawing.UNITS.get(self.new.unit, 1) / ANSI31
            tags += [(52, (math.degrees(angle) - 45) % 360), (41, size), (77, 0), (78, len(lines))]
            for angle, spacing in lines:
                x, y = flat[0][0][:2]
                step = -spacing * math.sin(angle), spacing * math.cos(angle)
                tags += [(53, math.degrees(angle) % 360), (43, float(x)), (44, float(y)), (45, step[0]), (46, step[1])]
                dashes = [float(length if not n % 2 else -length) for n, length in enumerate(pen.dashes)] if pen else []
                tags += [(79, len(dashes)), *((49, length) for length in dashes)]
        tags += [(98, 0)]
        return self.entity("HATCH", layer, colour=colour, tags=tags, sub="AcDbHatch")

    def hatch(self, shape, layer, flat=None):
        edges = [edge for edge in shape.boundaries if edge]
        flat = flat or [points for points in curves.boundaries(shape, self.fineness(edges)) if len(points) > 2]
        if not flat or shape.spacing <= 0:
            raise ValueError
        if self.old:
            plain = [[point[:2] for point in points] for points in flat]
            height = flat[0][0][2:]
            lines = geometry.hatch_lines(plain, shape.spacing, shape.angle, geometry.MOST_CORNERS)

            def make():
                found = [Line([(*point, *height) for point in line], shape.pen) for line in lines]
                return [tag for line in found for tag in self.line(line, layer)]

            return self.together(make, layer) if lines else []
        return self.hatched(edges, flat, layer, shape.pen.colour, [(shape.angle, shape.spacing)], shape.pen)

    def face(self, flat, layer, colour):
        points = [(*point, 0)[:3] for point in geometry.join_holes(flat)]
        return self.pieces_of(points, [True] * len(points), layer, colour)

    def pieces_of(self, points, sides, layer, colour):
        """A face with any number of corners as ones with up to four, whose cuts don't show."""
        found = []
        for corners, own in triangles.fan(points, normal_of(points) or (0, 0, 1)):
            shown = [real and sides[number] for number, real in zip(corners, own, strict=True)]
            corners = [points[number] for number in corners]
            if len(corners) == 3:
                corners, shown = [*corners, corners[2]], [*shown[:2], True, shown[2]]
            hidden = sum(1 << place for place, show in enumerate(shown) if not show)
            tags = [tag for number, point in enumerate(corners) for tag in self.point(10 + number, point)]
            tags += [(70, hidden)] if hidden else []
            found += self.entity("3DFACE", layer, colour=colour, tags=tags, sub="AcDbFace")
        return found

    def mesh(self, shape, layer):
        colour = shape.fill.colour if shape.fill else BY_LAYER
        rgb = shape.fill and self.new.rgb(colour, layer)
        if shape.pen and (not rgb or tuple(rgb) in (tuple(self.paper), (0, 0, 0), (255, 255, 255))):
            colour = shape.pen.colour
        found = []
        for face, sides in zip(shape.faces, shape.sides(), strict=True):
            if len(face) > 2:
                points = [(*shape.points[place], 0)[:3] for place in face]
                found += self.pieces_of(points, sides if shape.pen else [True] * len(face), layer, colour)
        return found

    def reference(self, shape, layer):
        name = self.names_of.get(shape.target)
        if name is None:
            raise ValueError
        place = shape.place
        across, up = place.scale
        if not across or not up:
            raise ValueError
        tags = [
            (2, name),
            *self.point(10, place.origin),
            (41, float(across)),
            (42, float(-up if place.mirrored else up)),
            (43, float(math.hypot(*place.z)) or 1.0),
            (50, math.degrees(place.angle) % 360),
        ]
        self.measure_symbol(self.symbols[shape.target], place)
        return self.entity("INSERT", layer, colour=shape.colour, tags=tags, sub="AcDbBlockReference")

    def measure_symbol(self, symbol, place):
        """Make room for what's in a symbol."""
        if self.owner != self.records[MODEL]:
            return
        points = [point for item in symbol.children for shape in item.shapes for point in points_of(shape)]
        points = [point for point in points if all(map(math.isfinite, point))]
        if points:
            xs, ys = zip(*(point[:2] for point in points), strict=True)
            for x in (min(xs), max(xs)):
                for y in (min(ys), max(ys)):
                    self.point(10, place.point((x, y)))

    def dimension(self, shape, layer):
        """A dimension, whose picture is in a symbol of its own."""
        measured = shape.dimension
        measure = dimensions.measure_of(measured)
        children = self.symbols[shape.target].children
        items = [
            replace(
                item,
                layer=layer if item.layer is None else item.layer,
                shapes=[curves.moved(part, shape.place, self.fineness_of(part)) for part in item.shapes],
            )
            for item in children
        ]
        self.marks += 1
        name = f"*D{self.marks}"
        self.block(name, lambda: self.objects(items, inside=True))
        self.measure_symbol(drawing.Object(0, "", children=items), Place())
        place = Place(
            *(tuple(v * self.unit_size for v in axis) for axis in ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)))
        )
        place = place.inside(shape.place)
        points = {code: place.point(point) for code, point in measure.points.items()}
        texts = [part for item in items for part in item.shapes if isinstance(part, Text)]
        height = max((text.height for text in texts), default=measured.style["height"] * max(place.scale))
        height = float(f"{height or TEXT_HEIGHT * self.millimetre:.4g}")
        style = self.sizes.setdefault(height, f"SIZE{len(self.sizes) + 1}" if self.sizes else "STANDARD")
        middle = texts[0].position if texts else points[10]
        kind = measure.type
        angle = math.degrees(measure.angle + place.angle) % 360
        text = lettering.coded(measured.text.replace("\n", " "), self.page) if measured.text else ""
        value = (
            measure.value if kind in (dimensions.ANGULAR, dimensions.THREE_POINT) else measure.value * place.scale[0]
        )
        tags = [
            (2, name),
            *self.point(10, points[10]),
            *self.point(11, middle),
            (70, kind | 32 | 64 * measure.across | 128 * bool(texts)),
            *([(1, text)] if text else []),
            *([] if self.old else [(42, float(value))]),
            (3, style),
        ]
        subs = {
            dimensions.ROTATED: "AcDbAlignedDimension",
            dimensions.ALIGNED: "AcDbAlignedDimension",
            dimensions.ANGULAR: "AcDb2LineAngularDimension",
            dimensions.DIAMETER: "AcDbDiametricDimension",
            dimensions.RADIUS: "AcDbRadialDimension",
            dimensions.THREE_POINT: "AcDb3PointAngularDimension",
            dimensions.ORDINATE: "AcDbOrdinateDimension",
        }
        tags.append((100, subs[kind]))
        for code, point in points.items():
            if code != 10:
                tags += self.point(code, point)
        if kind in (dimensions.DIAMETER, dimensions.RADIUS):
            tags.append((40, 0.0))
        if kind == dimensions.ROTATED:
            tags += [(50, angle), (100, "AcDbRotatedDimension")]
        return self.entity("DIMENSION", layer, colour=shape.colour, tags=tags, sub="AcDbDimension")

    @staticmethod
    def fineness_of(shape):
        points = points_of(shape)
        size = max((max(values) - min(values) for values in zip(*(p[:2] for p in points), strict=True)), default=0)
        return size / 1000 or 1

    def head(self):
        left, low, right, high = self.box
        found = [(0, "SECTION"), (2, "HEADER")]
        if self.new.unit:
            found.append((999, f"oldcad unit: {self.new.unit}"))
        self.seed = 0
        settings = [("$ACADVER", (1, VERSIONS[self.version]))]
        settings.append(("$DWGCODEPAGE", (3, "ansi_1252" if self.old else "ANSI_1252")))
        if not self.old:
            settings += [("$HANDSEED", (5, "FFFF")), ("$INSUNITS", (70, tables.UNITS.get(self.new.unit, 0)))]
            settings.append(("$MEASUREMENT", (70, int(self.new.unit not in ("in", "ft", "yd", "mi")))))
        corner, far = [(10, left), (20, low)], [(10, right), (20, high)]
        settings += [
            ("$INSBASE", (10, 0.0), (20, 0.0), (30, 0.0)),
            ("$EXTMIN", *corner, (30, 0.0)),
            ("$EXTMAX", *far, (30, 0.0)),
            ("$LIMMIN", *corner),
            ("$LIMMAX", *far),
            ("$LTSCALE", (40, 1.0)),
            ("$TEXTSTYLE", (7, "STANDARD")),
            ("$TEXTSIZE", (40, self.letters)),
            ("$LUNITS", (70, 2)),
            ("$LUPREC", (70, 4)),
            ("$AUNITS", (70, 0)),
            ("$FILLMODE", (70, 1)),
            ("$CLAYER", (8, "0")),
            ("$DIMASZ", (40, self.letters)),
            ("$DIMTXT", (40, self.letters)),
            ("$DIMSCALE", (40, 1.0)),
            ("$DIMEXO", (40, self.letters / 4)),
            ("$DIMEXE", (40, self.letters / 2)),
            ("$DIMTAD", (70, 1)),
        ]
        settings += self.paper_settings()
        for name, *values in settings:
            found.append((9, name))
            found += [(code, float(value) if isinstance(value, float) else value) for code, value in values]
            if name == "$HANDSEED":
                self.seed = len(found) - 1
        return [*found, (0, "ENDSEC")]

    def paper_settings(self):
        """Whether the paper shows, and where its edges are."""
        for paper in self.papers:
            if paper.active:
                wide, high = paper.size
                corner, far = [(10, 0.0), (20, 0.0)], [(10, wide), (20, high)]
                return [
                    ("$TILEMODE", (70, int(not paper.open))),
                    ("$PLIMMIN", *corner),
                    ("$PLIMMAX", *far),
                    ("$PEXTMIN", *corner, (30, 0.0)),
                    ("$PEXTMAX", *far, (30, 0.0)),
                ]
        return []

    def saved_views(self):
        """A row for each, whose names can't have spaces in the older versions."""
        rows, used = [], set()
        for number, saved in enumerate(self.new.saved_views, 1):
            (x, y, _), high, ratio, way, twist = _look(saved)
            name = re.sub(r"[^\w$-]+", "_", saved.name.upper(), flags=re.ASCII).strip("_")[:31] or f"VIEW{number}"
            while name in used:
                name = f"{name[:25]}_{number}"
            used.add(name)
            row = [
                (2, name), (70, 0), (40, high), (10, x), (20, y), (41, high * ratio), (11, way[0]), (21, way[1]),
                (31, way[2]), (12, 0.0), (22, 0.0), (32, 0.0), (42, 50.0), (43, 0.0), (44, 0.0), (50, twist), (71, 0),
            ]  # fmt: skip
            rows.append(("AcDbViewTableRecord", None, row))
        return rows

    def table(self, name, rows):
        """A table, given the kind, name and pairs of each of its rows."""
        handle = self.table_handles[name]
        found = [(0, "TABLE"), (2, name)]
        if not self.old:
            found += [(5, handle), (330, "0"), (100, "AcDbSymbolTable")]
        found.append((70, len(rows)))
        if name == "DIMSTYLE" and not self.old:
            found += [(100, "AcDbDimStyleTable"), (71, 0)]
        for sub, own, tags in rows:
            found.append((0, name))
            if not self.old:
                found += [(105 if name == "DIMSTYLE" else 5, own or self.next()), (330, handle)]
                found += [(100, "AcDbSymbolTableRecord"), (100, sub)]
            found += tags
        return [*found, (0, "ENDTAB")]

    def tables(self):
        left, low, right, high = self.box
        size = max(right - left, high - low) or 1.0
        middle = (left + right) / 2, (low + high) / 2
        middle, size, ratio, twist = (*middle, 0.0), size * 1.1, 1.4, 0.0
        way = 0.0, 0.0, 1.0
        if self.new.last_view:
            middle, size, ratio, way, twist = _look(self.new.last_view)
        view = [
            (2, "*ACTIVE"), (70, 0), (10, 0.0), (20, 0.0), (11, 1.0), (21, 1.0), (12, middle[0]), (22, middle[1]),
            (13, 0.0), (23, 0.0), (14, 1.0), (24, 1.0), (15, 0.0), (25, 0.0), (16, way[0]), (26, way[1]), (36, way[2]),
            (17, 0.0), (27, 0.0), (37, 0.0), (40, size), (41, ratio), (42, 50.0), (43, 0.0), (44, 0.0), (50, 0.0),
            (51, twist), (71, 0), (72, 100), (73, 1), (74, 1), (75, 0), (76, 0), (77, 0), (78, 0),
        ]  # fmt: skip
        found = [(0, "SECTION"), (2, "TABLES"), *self.table("VPORT", [("AcDbViewportTableRecord", None, view)])]
        layers = []
        colours = []
        for number, layer in self.new.layers.items():
            tags = self.colour(layer.colour if not layer.colour.by else Colour())
            colour = tags[0][1] or tables.WHITE
            tags[0] = (62, colour if layer.visible else -colour)
            colours.append((self.layers[number], tags))
        if not any(name == "0" for name, _ in colours):
            colours.insert(0, ("0", [(62, tables.WHITE)]))
        if self.hidden:
            colours.append((self.hidden, [(62, -tables.WHITE)]))
        solid = self.style(())
        for name, tags in colours:
            tags = [(2, name), (70, 0), *tags, (6, solid)]
            layers.append(("AcDbLayerTableRecord", None, tags))
        lines = [(solid, "Solid line", ())]
        lines += [(name, " ".join(["__", " "] * (len(dashes) // 2)), dashes) for dashes, name in self.lines.items()]
        if not self.old:
            lines = [("ByBlock", "", ()), ("ByLayer", "", ()), *lines]
        rows = []
        for name, about, dashes in lines:
            tags = [(2, name), (70, 0), (3, about), (72, 65), (73, len(dashes)), (40, float(sum(dashes)))]
            for place, length in enumerate(dashes):
                tags.append((49, -length if place % 2 else length))
                tags += [] if self.old else [(74, 0)]
            rows.append(("AcDbLinetypeTableRecord", None, tags))
        found += self.table("LTYPE", rows)
        found += self.table("LAYER", layers)
        styles = []
        bold = {
            style: font if font.upper() not in ("", "STANDARD") else tables.BOLD_FONT
            for (font, heavy), style in self.fonts.items()
            if heavy
        }
        for name in dict.fromkeys(["STANDARD", *self.fonts.values()]):
            tags = [
                (2, name),
                (70, 0),
                (40, 0.0),
                (41, 1.0),
                (50, 0.0),
                (71, 0),
                (42, self.letters),
                (3, "txt"),
                (4, ""),
            ]
            if name in bold:
                tags += [(1001, tables.AUTOCAD), (1000, bold[name]), (1071, tables.BOLD | tables.SWISS)]
            styles.append(("AcDbTextStyleTableRecord", None, tags))
        found += self.table("STYLE", styles)
        found += [*self.table("VIEW", self.saved_views()), *self.table("UCS", [])]
        found += self.table("APPID", [("AcDbRegAppTableRecord", None, [(2, "ACAD"), (70, 0)])])
        rows = []
        for size, name in self.sizes.items():
            tags = [(2, name), (70, 0)]
            if self.old:
                tags += [(3, ""), (4, ""), (5, ""), (6, ""), (7, "")]
            tags += [(40, 1.0), (41, size), (42, size / 4), (43, size * 1.5), (44, size / 2), (140, size), (141, 0.0)]
            tags += [(144, 1.0), (147, size / 4), (73, 0), (74, 0), (77, 1), (78, 8)]
            rows.append(("AcDbDimStyleTableRecord", None, tags))
        found += self.table("DIMSTYLE", rows)
        if not self.old:
            records = [(name, handle) for name, handle in self.records.items()]
            records += [(name, handle) for name, handle, _ in self.blocks]
            self.layouts = {handle: self.next() for handle in self.records.values()} if self.papers else {}
            rows = [
                ("AcDbBlockTableRecord", handle, [(2, name), (340, self.layouts.get(handle, "0"))])
                for name, handle in records
            ]
            found += self.table("BLOCK_RECORD", rows)
        return [*found, (0, "ENDSEC")]

    def all_blocks(self):
        found = [(0, "SECTION"), (2, "BLOCKS")]
        blocks = self.blocks
        if not self.old:
            inside = {paper.block: paper.entities for paper in self.papers if not paper.active}
            blocks = [*((name, handle, inside.get(name, [])) for name, handle in self.records.items()), *blocks]
        for name, record, entities in blocks:
            start, end = [(0, "BLOCK")], [(0, "ENDBLK")]
            for tags, sub in ((start, "AcDbBlockBegin"), (end, "AcDbBlockEnd")):
                if not self.old:
                    tags += [(5, self.next()), (330, record), (100, "AcDbEntity")]
                    tags += [(67, 1)] if name.startswith(PAPER) else []
                tags.append((8, "0"))
                tags += [] if self.old else [(100, sub)]
            anonymous = name.startswith("*") and name not in self.records
            start += [(2, name), (70, int(anonymous)), (10, 0.0), (20, 0.0), (30, 0.0), (3, name)]
            start += [] if self.old else [(1, "")]
            found += [*start, *entities, *end]
        return [*found, (0, "ENDSEC")]

    def dictionaries(self):
        root, group = self.next(), self.next()
        found = [(0, "SECTION"), (2, "OBJECTS")]
        found += [(0, "DICTIONARY"), (5, root), (330, "0"), (100, "AcDbDictionary"), (281, 1)]
        found += [(3, "ACAD_GROUP"), (350, group)]
        files = self.next() if self.pictures else None
        found += [(3, "ACAD_IMAGE_DICT"), (350, files)] if files else []
        sheets = self.next() if self.papers else None
        found += [(3, "ACAD_LAYOUT"), (350, sheets)] if sheets else []
        found += [(0, "DICTIONARY"), (5, group), (330, root), (100, "AcDbDictionary"), (281, 1)]
        if files:
            found += [(0, "DICTIONARY"), (5, files), (330, root), (100, "AcDbDictionary"), (281, 1)]
            for place, (known, _) in enumerate(self.pictures.values(), 1):
                found += [(3, f"PICTURE{place}"), (350, known)]
        found += self.layout_objects(root, sheets) if sheets else []
        for (name, wide, high), (known, users) in self.pictures.items():
            found += [(0, "IMAGEDEF"), (5, known), (102, "{ACAD_REACTORS"), (330, files)]
            found += [(330, user) for user, _ in users]
            found += [(102, "}"), (330, files), (100, "AcDbRasterImageDef"), (90, 0), (1, name)]
            found += [(10, float(wide)), (20, float(high)), (11, 1 / wide), (21, 1 / wide), (280, 1), (281, 0)]
            for user, image in users:
                found += [(0, "IMAGEDEF_REACTOR"), (5, user), (330, image)]
                found += [(100, "AcDbRasterImageDefReactor"), (90, 2), (330, image)]
        return [*found, (0, "ENDSEC")]

    def layout_objects(self, root, sheets):
        """The list of the sheets, and how big each is. The drawing itself is in it too."""
        rows = [("Model", MODEL, None)]
        names = self.names(
            {at: paper.sheet.name or f"Layout{at}" for at, paper in enumerate(self.papers, 1)}, ("Model",)
        )
        rows += [(names[at], paper.block, paper) for at, paper in enumerate(self.papers, 1)]
        found = [(0, "DICTIONARY"), (5, sheets), (330, root), (100, "AcDbDictionary"), (281, 1)]
        for name, block, _ in rows:
            found += [(3, name), (350, self.layouts[self.records[block]])]
        for order, (name, block, paper) in enumerate(rows):
            record = self.records[block]
            inches = paper.unit == "in" if paper else self.new.unit in ("in", "ft", "yd", "mi")
            wide, high = paper.size if paper else (0.0, 0.0)
            per = drawing.UNITS["in"] if inches else 1
            found += [(0, "LAYOUT"), (5, self.layouts[record]), (330, sheets), (100, "AcDbPlotSettings"), (1, "")]
            found += [(2, "none_device"), (4, ""), (6, ""), (40, 0.0), (41, 0.0), (42, 0.0), (43, 0.0)]
            found += [(44, wide * per), (45, high * per), (46, 0.0), (47, 0.0), (48, 0.0), (49, 0.0), (140, 0.0)]
            found += [(141, 0.0), (142, 1.0), (143, 1.0), (70, 688 if paper else 1712), (72, int(not inches)), (73, 0)]
            found += [(74, 5 if paper else 3), (7, ""), (75, 16), (147, 1.0), (148, 0.0), (149, 0.0)]
            found += [(100, "AcDbLayout"), (1, name), (70, 1), (71, order)]
            found += [(10, 0.0), (20, 0.0), (11, wide or 12.0), (21, high or 9.0), (12, 0.0), (22, 0.0), (32, 0.0)]
            found += [(14, 0.0), (24, 0.0), (34, 0.0), (15, wide), (25, high), (35, 0.0), (146, 0.0)]
            found += [(13, 0.0), (23, 0.0), (33, 0.0), (16, 1.0), (26, 0.0), (36, 0.0), (17, 0.0), (27, 1.0), (37, 0.0)]
            found += [(76, 0), (330, record)]
        return found


def _grown(turn, size):
    """The same way to look at something that's in another unit."""
    return turn and replace(turn, origin=tuple(value * size for value in turn.origin))


def _is_convex(points):
    turns = []
    for number, b in enumerate(points):
        a, c = points[number - 1], points[(number + 1) % len(points)]
        turns.append((b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0]))
    return all(turn >= 0 for turn in turns) or all(turn <= 0 for turn in turns)


def _clamped(points, weights, knots, degree):
    """A B-spline whose first and last points are its ends, as not every program knows what to do with others."""
    lifted = [(*(value * w for value in p), w) for p, w in zip(points, weights or (1,) * len(points), strict=True)]
    for _ in range(2):
        # A knot is put in at the start until it's there often enough, and then the same is done from the other end.
        at = knots[degree]
        while knots.count(at) < degree + 1 and any(knot < at for knot in knots):
            span = max(place for place, knot in enumerate(knots) if knot <= at)
            new = lifted[: span - degree + 1]
            for place in range(span - degree + 1, span + 1):
                size = knots[min(place + degree, len(knots) - 1)] - knots[place]
                part = (at - knots[place]) / size if size else 0
                before, after = lifted[place - 1], lifted[min(place, len(lifted) - 1)]
                new.append(tuple(p + (q - p) * part for p, q in zip(before, after, strict=True)))
            lifted = [*new, *lifted[span:]]
            knots = (*knots[: span + 1], at, *knots[span + 1 :])
        extra = next(place for place, knot in enumerate(knots) if knot >= at)
        extra += knots.count(at) - degree - 1
        lifted, knots = lifted[max(0, extra) :], knots[max(0, extra) :]
        lifted, knots = lifted[::-1], tuple(-knot for knot in reversed(knots))
    points = [tuple(value / w for value in values) for *values, w in lifted]
    return points, tuple(w for *_, w in lifted) if weights else (), tuple(knot - knots[0] for knot in knots)


def _look(view):
    """The middle of a view, its height, how much wider it is, the way to its eye and its twist in degrees."""
    left, low, right, high = view.box
    turn = view.turn or Place()
    way = turn.x[2], turn.y[2], turn.z[2]
    usual = from_direction(way)
    across, up = ([axis[place] for axis in (turn.x, turn.y, turn.z)] for place in (0, 1))
    twist = math.atan2(
        *(sum(a * b[0] for a, b in zip(row, (usual.x, usual.y, usual.z), strict=True)) for row in (up, across))
    )
    middle = (left + right) / 2 - turn.origin[0], (low + high) / 2 - turn.origin[1], 0.0
    return middle, high - low, (right - left) / (high - low), way, round(math.degrees(twist), 9) % 360
