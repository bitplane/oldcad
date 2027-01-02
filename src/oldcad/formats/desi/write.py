"""Turns a general drawing into a DESI-III binary export.

What came from one and hasn't changed keeps its records. Everything else becomes the same few kinds of object, on a
sheet of paper that it fits on, in the newest version.
"""

import math
import struct
from dataclasses import replace

from oldcad.formats.desi import dimensions, letters, own, tables
from oldcad.formats.desi import document as raw
from oldcad.formats.desi.convert import PROGRAM, Frame, convert
from oldcad.formats.desi.document import Document, Element, Sheet, element
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Area, Dimension, Ellipse, Fill, Line, Reference, Text
from oldcad.shared import curves, native, ruling
from oldcad.shared.extent import around
from oldcad.shared.simplify import Limits, at_real_size, nearest_style, simplify

# A drawing belongs to a project, whose code is in front of the drawing's name. The program only brings in those of
# projects that it has. This is the one that it comes with. Without the name, the drawing ends up in a nameless project.
CODE, PROJECT = "mpt", b"0Learn"
NAMELESS = "Drawing"
MOST_NAME = raw.NAME - len(CODE) - 1
MARGIN = 10  # millimetres of paper around a drawing that isn't on a sheet
FURTHEST = 1e6
STEPS = 1, 2, 5  # of scales, for a drawing that doesn't have one
MOST_LETTERS = 4.5  # millimetres that the letters of dimensions can be on the paper
WIDER = 1.1  # times longer than it should be that a text can get before its letters have to be smaller
REPLACED = str.maketrans({"\\": "/", "_": "-", "^": "'", ">": "»"})
OWN_UNITS = {"mm": 1, "cm": 2, "in": 5, "ft": 6}  # and their numbers in the program
ANCHORS = {"left": 3, "centre": 6, "right": 9}
ROUND_ENDS = 1e-6
RIGHT = math.pi / 2


def _whole_degrees(angle):
    return abs(math.degrees(angle) - round(math.degrees(angle))) < 1e-6


def _keeps_fill(fill):
    """Whether it's lines at whole numbers of degrees, which can cross others at right angles."""
    if not ruling.is_ruled(fill) or len(ruling.pairs(fill)) > 2:
        return False
    (angle, apart), (other, second) = ruling.pairs(fill)[0], ruling.pairs(fill)[-1]
    crossed = abs(math.cos(other - angle)) < 1e-6 and math.isclose(apart, second)
    return _whole_degrees(angle) and apart > 0 and (crossed or len(ruling.pairs(fill)) == 1)


def _length_of(text):
    """How long a text is without its margins, in widths of a letter."""
    return (letters.length_of(_plain(text)) * letters.STEPS - 2) / letters.WIDTH


LIMITS = Limits(
    program=PROGRAM,
    unit="mm",
    shapes=(Line, Arc, Ellipse, Text, Reference, Area),
    styles=tables.DASHES,
    fills=(
        Fill(),
        Fill(rules=ruling.ruled([(math.pi / 4, 1)])),
        Fill(rules=ruling.ruled([(math.pi / 4, 1), (3 * math.pi / 4, 1)])),
    ),
    palette=tables.PALETTE,
    paper=tables.PAPER,
    layers=raw.LAYERS,
    layer_name=raw.LAYER_NAME,
    letters="utf-8",
    text=raw.LETTERS - 4,
    length_of=_length_of,
    slants=(0, letters.SLANT),
    underlines=True,
    even=True,
    spacing=True,
    furthest=FURTHEST * 1000,
    keeps_fill=_keeps_fill,
    keeps=lambda shape: isinstance(shape, Dimension) and isinstance(shape.style, own.Ours),
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    original = native.given_back(original, Document)
    if before and before == original:
        return source.to_bytes(), []
    if before and source.version != b"03" and not source.problem and _only_first_differs(before, original):
        return _changed(source, before, original)
    return _new(original)


def _only_first_differs(before, original):
    """Whether the paper and all other drawings in the file are as they were."""
    if (before.unit, before.front, before.views) != (original.unit, original.front, original.views):
        return False
    names = [sheet.header.name for sheet in before.source.sheets]
    if not before.views or len(set(names)) < len(names):
        return False

    def others(found):
        objects = [item for item in found.objects if item.view != 1]
        return objects, {number: layer for number, layer in found.layers.items() if number > raw.LAYERS}

    return others(before) == others(original)


def _changed(source, before, original):
    """A file with the records of everything that's as it was."""
    were = {item.id: item for item in (*before.objects, *before.symbols)}
    first = [item for item in original.objects if item.view == 1]
    same = {item.id for item in (*first, *original.symbols) if were.get(item.id) == item}
    layers = {number: layer for number, layer in original.layers.items() if number <= raw.LAYERS}
    views = {1: original.views[1]}
    plain = at_real_size(replace(original, objects=first, layers=layers, views=views))
    name = before.views[1].name
    main = next(sheet for sheet in source.sheets if sheet.header.name == name)
    frame = Frame(main.header)
    if source.version not in raw.OLD:  # which have other kinds
        plain = own.remade(plain, same, lambda view: frame.size)
    new = simplify(plain, _limits(original.unit), same=same)
    writer = _Writer(new, frame, source.version, {item.id: item.name for item in before.symbols})
    known = {item.id: item.source for item in before.symbols}
    made = {name: writer.sheet(main.header, new.objects)}
    for symbol in new.symbols:
        if symbol.id not in same:
            header = known[symbol.id].header if symbol.id in known else None
            made[writer.names[symbol.id]] = writer.symbol(symbol, header)
    sheets = [made.pop(sheet.header.name, sheet) for sheet in source.sheets]
    return replace(source, sheets=[*sheets, *made.values()]).to_bytes(), new.notes


def _limits(unit):
    return replace(LIMITS, unit=unit if unit in OWN_UNITS else "mm")


def _unit(new):
    return OWN_UNITS[new.unit], drawing.UNITS[new.unit]


def _new(original):
    plain = at_real_size(original)
    # The program only imports the first drawing of a file, so that has to do without the symbols.
    limits = _limits(original.unit)
    limits = replace(limits, shapes=tuple(kind for kind in limits.shapes if kind is not Reference))
    new = simplify(plain, limits)
    size, scale, origin = _paper(original, plain, new)
    if any(isinstance(shape, Dimension) for item in plain.everything() for shape in item.shapes):
        # What can be a dimension depends on how big it is on the paper.
        def on_paper(view):
            inside = view if plain.front else None
            unit = drawing.UNITS.get(inside and inside.unit or plain.unit, 1)
            return unit / (inside.scale or 1) if inside else unit * scale

        new = simplify(own.remade(plain, (), on_paper), limits)
    names = [view.name for view in original.views.values() if view.open and view.name]
    name = f"{CODE}={_short(names[0] if names else NAMELESS, MOST_NAME)}"
    header = raw.header(raw.encode(name), PROJECT, size, scale, _unit(new), origin)
    sheet = _Writer(new, Frame(header), raw.NEWEST, {}).sheet(header, new.objects)
    return Document(raw.NEWEST, [sheet], raw.marker() * 2).to_bytes(), new.notes


def _paper(original, plain, new):
    """The size of the sheet, the scale on it and where 0,0 is, in millimetres."""
    unit = drawing.UNITS[new.unit]
    if original.front:
        size = tuple(length * drawing.UNITS[original.front.unit] for length in original.front.size)
        if plain.front:
            return size, 1, (0, 0)  # as everything is where it was on the sheet
        (view,) = original.views.values()
        zoom = unit / view.scale
        corner = (value * drawing.UNITS[original.front.unit] for value in view.corner)
        return size, 1 / view.scale, tuple(a * zoom + b for a, b in zip(view.origin, corner, strict=True))
    left, bottom, right, top = around(new)
    wide, high = right - left, top - bottom
    scales = [layer.scale for layer in plain.layers.values() if layer.scale]
    most = [length - 2 * MARGIN for length in tables.SHEETS["A3"]]
    fits = min(most[0] / (wide or 1), most[1] / (high or 1))
    scale = 1 / scales[0] if scales else _nice(fits)
    tall = 0 if scales else own.letters_of(plain) * drawing.UNITS.get(plain.unit, 1)
    if tall and not MOST_LETTERS / 2.5 <= tall * scale <= MOST_LETTERS:
        # The program's dimensions have letters of a few millimetres, so the paper's made to suit those if it can.
        other = _nice(MOST_LETTERS / tall)
        largest = max(tables.SHEETS.values(), key=max)
        room = [length - 2 * MARGIN for length in sorted(largest, reverse=True)]
        if wide * other <= room[0] and high * other <= room[1]:
            scale = other
    needed = wide * scale + 2 * MARGIN, high * scale + 2 * MARGIN
    fits = (size for size in tables.SHEETS.values() if size[0] >= needed[0] - 1e-6 and size[1] >= needed[1] - 1e-6)
    size = next(fits, tuple(map(math.ceil, needed)))
    return (
        size,
        scale,
        tuple((a - (b + c) * scale) / 2 for a, b, c in zip(size, (left, bottom), (right, top), strict=True)),
    )


def _nice(scale):
    """The next scale down that people use."""
    if not 1e-6 < scale < 1e6:
        return 1
    power = 10.0 ** math.floor(math.log10(scale))
    return max(step * power for step in STEPS if step * power <= scale * (1 + 1e-9))


def _plain(text):
    """A text in the letters that the program has."""
    found = text.translate(REPLACED).replace("\t", " ")
    return "".join(
        letter if raw.encode(letter) and letters.length_of(letter + "I") > letters.length_of("I") else "?"
        for letter in found
    )


def _short(name, most):
    """A name without its project's code, which the new one gets again."""
    return _plain(name.removeprefix(f"{CODE}=")).replace("=", "-")[:most].strip() or NAMELESS


class _Writer:
    def __init__(self, new, frame, version, names):
        self.new, self.frame, self.version, self.names = new, frame, version, names
        self.taken = set(names.values())
        self.name_symbols()

    def name_symbols(self):
        """A name for each symbol, as they're drawings too."""
        for symbol in self.new.symbols:
            if symbol.id not in self.names:
                most = MOST_NAME if self.version == raw.NEWEST else raw.OLD_NAME
                start = f"{CODE}=" if self.version == raw.NEWEST else ""
                plain, number = _short(symbol.name, most), 1
                name = start + plain
                while name in self.taken:
                    number += 1
                    name = f"{start}{plain[: most - len(str(number)) - 1]}-{number}"
                self.names[symbol.id] = name
                self.taken.add(name)

    def symbol(self, symbol, header=None):
        if header is None:
            name, size = raw.encode(self.names[symbol.id]), tables.SHEETS["A3"]
            header = raw.header(name, PROJECT, size, self.frame.scale, _unit(self.new), (0, 0))
            header = replace(header, version=self.version)
        frame, self.frame = self.frame, Frame(header, self.frame.size)
        found = self.sheet(header, symbol.children)
        self.frame = frame
        return found

    def sheet(self, header, objects):
        elements = [found for item in objects for found in self.object(item)]
        data = bytearray(header.data)
        used = shown = 0
        for found in elements:
            used |= found.mask
        for number, layer in self.new.layers.items():
            struct.pack_into(f"{raw.LAYER_NAME}s", data, 190 + (number - 1) * raw.LAYER_NAME, self.layer_name(layer))
            shown |= layer.visible << number - 1
        active, picked, seen, _ = header.masks
        every = 2**raw.LAYERS - 1
        seen &= shown
        picked = shown & ~seen
        active = active if active & shown else shown & -shown or 1
        struct.pack_into("<4I", data, 78, active, picked & every, seen, used)
        if elements:
            struct.pack_into("<4f", data, 102, *_around(elements))
        return Sheet.new(replace(header, data=bytes(data)), elements, self.version)

    def layer_name(self, layer):
        return (raw.encode(_plain(layer.name)) if layer.name else b"").ljust(raw.LAYER_NAME)

    def object(self, item):
        if item.source and all(isinstance(part, Element) for part in item.source):
            return item.source
        found = []
        for shape in item.shapes:
            layer = item.layer if shape.layer is None else shape.layer
            found += self.shape(shape, layer or 1)
        return found + [part for child in item.children for part in self.object(child)]

    # Shapes.

    def at(self, point):
        return tuple(value * self.frame.size + start for value, start in zip(point[:2], self.frame.origin, strict=True))

    def number(self, colour, layer):
        """The pen of a colour, or 0 if it's the same as the paper."""
        rgb = self.new.rgb(colour, layer)
        if rgb == tables.PAPER:
            self.new.note("colour-lost: Something in the colour of the paper was left out")
            return 0
        return tables.COLOURS.index(rgb) + 1 if rgb in tables.COLOURS else len(tables.COLOURS)

    def shape(self, shape, layer):
        if isinstance(shape, Reference):
            return self.reference(shape, layer)
        if isinstance(shape, Area):
            return self.area(shape, layer)
        number = self.number(shape.pen.colour, layer)
        if not number:
            return []
        if isinstance(shape, Text):
            return self.text(shape, layer, number)
        if isinstance(shape, Dimension):
            return [self.dimension(shape, layer, number)]
        dashes = nearest_style(shape.pen.dashes, tables.DASHES) if any(shape.pen.dashes) else ()
        return self.edge(shape, layer, number, pattern=tables.DASHES.index(dashes) + 1)

    def dimension(self, shape, layer, number):
        found = shape.style.element([self.at(point) for point in shape.places], shape.text, layer, number)
        drawn = dimensions.drawn(found)
        points = [*drawn.ends, *(point for line in drawn.lines for point in line), *(text[0] for text in drawn.texts)]
        data = bytearray(found.data)
        struct.pack_into("<4f", data, 154, *_box(points))
        return Element(bytes(data))

    def edge(self, shape, layer, number, **looks):
        if isinstance(shape, list):
            shape = Line(shape, None, True)
        if isinstance(shape, Line):
            return self.line(shape, layer, number, looks)
        return self.round(shape, layer, number, looks)

    def line(self, shape, layer, number, looks):
        points, most = [self.at(point) for point in shape.places], raw.MOST_POINTS
        if len(points) > most:
            points += points[:1] if shape.closed else []
            pieces = [points[start : start + most] for start in range(0, len(points) - 1, most - 1)]
            return [found for some in pieces for found in self.pieces(some, False, layer, number, looks)]
        return self.pieces(points, shape.closed, layer, number, looks)

    def pieces(self, points, closed, layer, number, looks):
        """A line with few enough points for one object."""
        box = _box(points)
        if len(points) == 2:
            return [element(raw.LINE, layer, number, second=points[0], third=points[1], box=box, **looks)]
        # A curve without steps between its points is straight lines.
        counts = {"closed": int(closed), "count": len(points), "steps": 0}
        first, rest = points[: raw.IN_FIRST], points[raw.IN_FIRST :]
        found = []
        for kind, some in ((raw.CURVE, first), (raw.MORE, rest[1:])):
            packed = b"".join(struct.pack("<2f", *point) for point in some).ljust(64, b"\0")
            data = element(kind, layer, number, points=packed, box=box, **counts, **looks).data
            if rest:  # both of them have the ninth point
                data = data[:106] + struct.pack("<2f", *rest[0]) + bytes(12) + data[126:]
            found.append(Element(data))
        return found

    def round(self, shape, layer, number, looks):
        """A circle or an ellipse, or a part of one. A part that's filled is cut off straight."""
        sweep = shape.end - shape.start
        whole = abs(sweep) >= math.tau - ROUND_ENDS
        start, turn, ratio, kind = shape.start, 0, 1, raw.ARC
        if isinstance(shape, Arc):
            radius = abs(shape.radius)
        else:
            (radius, up), turn, kind = map(abs, shape.radii), shape.angle, raw.ELLIPSE
            if up > radius:
                radius, up, turn, start = up, radius, turn + RIGHT, start - RIGHT
            ratio = up / radius if radius else 1
        if not radius * self.frame.size > 1e-4 or not ratio > 1e-4:
            points = curves.flatten(shape, 1)
            far = max(points, key=lambda point: math.dist(point, points[0]))
            near = max(points, key=lambda point: math.dist(point, far))
            return self.line(Line([near, far]), layer, number, {"pattern": looks.get("pattern", 1)})
        if sweep < 0:
            start, sweep = start + sweep, -sweep
        if looks.get("hatch_width") and not whole:
            kind += raw.SEGMENT - raw.ARC
        box = _box([self.at(point) for point in curves.flatten(shape, max(radius, 1e-9) / 100)])
        sizes = {"radius": radius * self.frame.size, "start": start % math.tau, "sweep": math.tau if whole else sweep}
        place = self.at(shape.centre)
        return [element(kind, layer, number, turn=turn % math.tau, ratio=ratio, third=place, box=box, **sizes, **looks)]

    def area(self, shape, layer):
        fill, pen = shape.fill, shape.pen
        number = self.number(fill.colour, layer)
        edge = self.number(pen.colour, layer) if pen else number
        if not number:
            return self.edge(shape.boundaries[0], layer, edge) if pen and edge else []
        if ruling.pairs(fill):
            degrees, distance = round(math.degrees(ruling.pairs(fill)[0][0])) % 180, ruling.pairs(fill)[0][1]
            hatch = degrees + 1000 * (len(ruling.pairs(fill)) - 1)
            distance = max(distance, tables.width(number) + raw.FULL)
        else:
            hatch, distance = 0, tables.width(number) - raw.FULL
        looks = {"hatch": hatch, "hatch_width": number, "distance": distance, "shift": 0.0}
        found = []
        for boundary in shape.boundaries:
            if isinstance(boundary, (Arc, Ellipse)):
                found += self.edge(boundary, layer, edge or number, **looks)
                continue
            # A curve could be filled too, but the program doesn't plot that. The lines between these two are only an
            # area's edge, and aren't drawn.
            sides = self.sides(boundary, layer, edge or number)
            if not sides:
                continue
            looks["box"] = _around(sides)
            found += [element(raw.AREA, layer, number, **looks), *sides, element(raw.AREA_END, layer, number, **looks)]
            found += self.edge(boundary, layer, edge) if edge and pen else []
        return found

    def sides(self, boundary, layer, number):
        """The edge of an area in single lines, as the program has it."""
        points = [self.at(point) for point in (boundary.points if isinstance(boundary, Line) else boundary)]
        return [
            found
            for pair in zip(points, points[1:] + points[:1], strict=True)
            if pair[0] != pair[1]
            for found in self.pieces(pair, False, layer, number, {})
        ]

    def reference(self, shape, layer):
        place, scale = shape.place, shape.place.scale[0]
        number = self.number(shape.colour, layer) or 1
        name = raw.encode(self.names[shape.target]).ljust(64)
        mirrors = (-1 if place.mirrored else 1), 1
        where = self.at(place.origin)
        turned = (scale, place.angle % math.tau)
        made = element(
            raw.SYMBOL, layer, number, name=name, second=turned, third=where, mirrors=mirrors, box=(*where, *where)
        )
        return [made]

    def text(self, shape, layer, number):
        said = _plain(shape.text).strip("\n")
        if said != shape.text:
            self.new.note("text-lost: DESI-III doesn't have some of the letters")
        if any(start in said for start in letters.FRAMES):
            self.new.note("text-changed: Brackets become a frame around what's in them")
        if not said.strip():
            return []
        step = shape.height * self.frame.size / letters.HEIGHT
        wanted = step * letters.STEPS
        usual = (letters.length_of(said) * letters.STEPS - 2) * step
        if shape.length and usual > shape.length * self.frame.size * WIDER:
            wanted *= shape.length * self.frame.size / usual
        size = (
            min(range(len(tables.SIZES)), key=lambda place: abs(math.log(tables.SIZES[place] / wanted)))
            if wanted > 0
            else 0
        )
        height = tables.SIZES[size]
        if abs(height - wanted) > 1e-3 * height or not math.isclose(wanted, step * letters.STEPS):
            self.new.note("text-changed: A text has the nearest size there is")
        step, lean = height / letters.STEPS, math.tan(letters.SLANT) if shape.slant else 0
        along = {"left": -1 - lean, "centre": (letters.STEPS / 2 - 1) * lean, "right": 1 + (letters.STEPS - 1) * lean}
        along, cos, sin = along[shape.align] * step, math.cos(shape.angle), math.sin(shape.angle)
        x, y = self.at(shape.position)
        where = x + along * cos + step * sin, y + along * sin - step * cos
        words = raw.encode(said + (tables.UNDERLINE if shape.underlined else ""))
        wide = letters.length_of(said, shape.slant) * height
        left = {"left": 0, "centre": -wide / 2, "right": -wide}[shape.align]
        corners = [(u, v) for u in (left, left + wide) for v in (0, height)]
        box = _box([(where[0] + u * cos - v * sin, where[1] + u * sin + v * cos) for u, v in corners])
        looks = {
            "text_colour": number,
            "text_size": size + 1,
            "zone": ANCHORS[shape.align],
            "font": int(bool(shape.slant)),
        }
        angle = shape.angle % math.tau
        made = element(
            raw.TEXT, layer, number, text=words.ljust(raw.LETTERS), angle=angle, third=where, box=box, **looks
        )
        return [made]


def _box(points):
    xs, ys = zip(*points, strict=True)
    return min(xs), min(ys), max(xs), max(ys)


def _around(elements):
    return _box([found.box[place : place + 2] for found in elements for place in (0, 2)])
