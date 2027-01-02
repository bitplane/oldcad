"""Makes a FelixCAD file from any drawing, or puts changes to one into the file that it came from."""

import itertools
import math
import re
import struct
from collections import Counter
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.felixcad import document as raw
from oldcad.formats.felixcad import settings, tables
from oldcad.formats.felixcad.convert import LAYOUT, MODEL, convert
from oldcad.formats.felixcad.document import Document, Record
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Arc, Area, Fill, Line, Marker, Outline, Pen, Reference, Text
from oldcad.model.solids import Mesh
from oldcad.shared import curves, dimensions, native, windows
from oldcad.shared.facing import from_direction
from oldcad.shared.sheets import one
from oldcad.shared.simplify import Limits, at_real_size, simplify

SCREEN = 4 / 3  # how many times wider than high the window is, more or less
MOST_CORNERS = 32767  # that a face of a mesh can point to
MOST_LEVELS = 5000  # corners of an area that's cut into faces
MOST_FACES = 50000  # in one area. Only a tangle of lines needs more
ODD_LETTERS = re.compile(r"[^0-9A-Z$_-]")
LETTERS = 2.5  # millimetres on paper, for a dimension that doesn't say how tall its text is
STRAIGHT = dimensions.ROTATED, dimensions.ALIGNED
# What a window has in its file, such as how long the lens is, apart from what's known.
WINDOW_START = 0, 0, 0, 0, 0, 0, 16
WINDOW_END = struct.unpack("<53H", struct.pack("<3d2H36x4d10x", 50, 0, 0, 0, 100, 1, 1, 10, 10))
FONTS = "TXT", "SIMPLEX", "COMPLEX", "ISO"


def _keeps(shape):
    """Polylines can have arcs in them, and an arc that's wide becomes one."""
    return isinstance(shape, Arc) or isinstance(shape, Outline) and all(isinstance(p, (Line, Arc)) for p in shape.parts)


LIMITS = Limits(
    program="FelixCAD",
    unit="",  # it's whatever the drawing has
    shapes=(Line, Arc, Area, Text, Reference, Marker, Mesh),
    styles=None,
    fills=(Fill(),),
    # The first number means the colour of the part that something is in, so nothing may be nearest to it.
    palette=(tables.COLOURS[tables.WHITE], *tables.COLOURS[1:]),
    paper=tables.PAPER,
    layers=32000,
    layer_name=31,
    text=255,
    letters="cp1252",
    length_of=lambda text: tables.length_of(text) / tables.LETTER,
    slants=True,
    mirrored_text=True,
    wide_lines=True,
    heights=True,
    keeps=_keeps,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold. Whatever hasn't changed is written just as it was."""
    original = native.given_back(original, Document)
    source = original.source if isinstance(original.source, Document) else None
    if source:
        before = convert(source, tolerant=True)
        if before == original:
            return source.original, []
        if source.problem:
            raise FormatError("The file that it came from was damaged, so the rest of it can't be written")
        return _Changer(original, before).run()
    return _Writer(original).run()


class _Writer:
    """Makes a new file, like the ones from version 3."""

    def __init__(self, original):
        self.original = original
        self.papers, self.lost = [], []
        self.next = 1
        self.records = {}  # the handle of each object that's still in one piece
        self.line_types = [raw.LineType("CONTINUOUS", "Solid Line")]
        self.styles = [raw.Style("STANDARD", "TXT.FSH")]
        self.layers = {}  # by the number in the general drawing
        self.names = {}  # of the parts, by the symbol's number
        self.scale = 1
        self.pictures = {}  # of dimensions, by the symbol's number
        self.sizes = Counter()  # how tall the texts of dimensions are

    def limits(self):
        return replace(
            LIMITS,
            # The layout is in millimetres if it isn't in inches, and both are in the same unit.
            unit=self.original.unit and ("in" if self.feet else "mm" if self.papers else self.unit),
        )

    @property
    def unit(self):
        return self.original.unit

    @property
    def feet(self):
        return self.original.unit in ("in", "ft")

    def run(self):
        if one(self.original) is not self.original:
            self.original, self.papers, self.lost = windows.apart(self.original, "FelixCAD")
        new = simplify(dimensions.with_symbols(at_real_size(self.original), LETTERS), self.limits())
        for note in self.lost:
            new.note(note)
        for paper in self.papers:
            unit = new.unit or (paper.sheet.unit if paper.sheet.unit in ("mm", "in") else "mm")
            made = simplify(dimensions.with_symbols(paper.drawing, LETTERS), replace(LIMITS, unit=unit))
            paper.join(new, made, unit)
        if new.unit and not self.feet:
            new.note("unit-lost: The file doesn't say what unit its numbers are in")
        used = {"0"}
        layers = [raw.Layer("0", status=0)]
        for number, layer in new.layers.items():
            if layer.name == "0" and "0" not in self.layers.values():
                self.layers[number] = 0
                layers[0] = self.layer(layer, 0, "0")
                continue
            self.layers[number] = len(layers)
            layers.append(self.layer(layer, len(layers), self.name(layer.name or f"LAYER{number}", used, new)))
        if any(window.frame is None for paper in self.papers for window in paper.windows):
            # Nobody sees what's on this, but what the windows show is still there.
            self.hidden = len(layers)
            layers.append(raw.Layer(self.name("WINDOWS", used, new), -tables.WHITE, self.hidden, status=0x40))
        self.name_symbols(new.symbols, {"0"}, new)
        parts = [self.part(symbol) for symbol in _inner_first(new.symbols)]
        entities = [entity for item in new.objects for entity in self.object(item)]
        values = settings.NEW | {
            "HANDSEED": self.next,
            "LUNITS": 4 if self.feet else 2,
            "LUPREC": 4 if self.feet else 2,
        }
        values |= self.look(new)
        for paper in self.papers:
            entities += self.layout(paper)
            wide, high = paper.size
            values |= {"PLIMMIN": (0.0, 0.0), "PLIMMAX": paper.size, "TILEMODE": int(not paper.open)}
            if paper.open:
                values |= {"VIEWCTR": (wide / 2, high / 2), "VIEWSIZE": max(high, wide / SCREEN) * 1.05}
                values["VIEWDIR"] = (0.0, 0.0, 1.0)
        values["HANDSEED"] = self.next
        if self.sizes:
            size = self.sizes.most_common(1)[0][0]
            # For when the program draws one again, as somebody stretches it.
            values |= {"DIMTXT": size, "DIMASZ": size, "DIMEXO": size / 4, "DIMEXE": size / 2, "DIMGAP": size / 4}
            values |= {"DIMTAD": 1, "DIMTIH": 0, "DIMTOH": 0}
        screen = raw.Screen(values["VIEWCTR"], values["VIEWDIR"], height=values["VIEWSIZE"], name="*ACTIVE")
        head = bytearray(raw.THUMBNAIL)
        head[:9] = b"\0\4FCAD 97"
        struct.pack_into("<I", head, 0x58, raw.THUMBNAIL)
        made = Document(
            4,
            bytes(head),
            tables={
                "settings": settings.pack(values),
                "screens": struct.pack("<I", 1) + screen.pack(),
                "line types": _table(self.line_types),
                "layers": _table(layers),
                "styles": _table(self.styles) + bytes(16),  # how many there are of four other things
            },
            parts=parts,
            entities=entities,
            marks={"entities": self.groups(new) + raw.NO_PROGRAMS},
        )
        return made.to_bytes(), new.notes

    def layout(self, paper):
        """What's on a sheet: the window for the paper itself, the others and then the rest."""
        wide, high = paper.size
        itself = windows.Window((wide / 2, high / 2), (wide, high), high, (0, 0, wide, high), None)
        found = [self.window(itself, 1, 1, 1, {})]
        size = UNITS.get(self.original.unit, 1) / UNITS[paper.unit] if self.original.unit else 1
        for number, window in enumerate(paper.windows, 2):
            layer = self.layers.get(window.layer, 0) if window.frame else self.hidden
            looks = {"layer": layer} if layer else {}
            pen = window.frame.shapes[0].pen if window.frame else None
            if pen and not pen.colour.by:
                looks["colour"] = self.colour(pen.colour)
            found.append(self.window(window, number, paper.per, size, looks))
        for entity in (entity for item in paper.objects for entity in self.object(item)):
            entity.values["paper"] = 1
            entity.values["flags"] |= raw.PAPER
            found.append(entity)
        return found

    def window(self, window, number, per, size, looks):
        """`per` is how many of the file's units there are in one of the sheet's, and `size` in one of the drawing's."""
        turn = window.turn and replace(window.turn, origin=tuple(value * size for value in window.turn.origin))
        middle, high, _, way, twist = windows.look(tuple(value * size for value in window.box), turn)
        return self.entity(
            raw.VIEWPORT,
            {**looks, "paper": 1},
            centre=_deep(tuple(value * per for value in window.centre)),
            width=float(window.size[0] * per),
            height=float(window.size[1] * per),
            status=number,
            number=number,
            unknown=WINDOW_START,
            target=(0.0, 0.0, 0.0),
            direction_of_view=_deep(way),
            twist=twist,
            view_height=float(high),
            view_centre=tuple(map(float, middle[:2])),
            unknown_2=WINDOW_END,
        )

    def layer(self, layer, index, name):
        colour = self.colour(layer.colour)
        return raw.Layer(name, colour if layer.visible else -colour, index, status=0x40)

    def name(self, name, used, new):
        """A name in capitals, without anything that the program doesn't take."""
        name = name.lstrip("*")  # which is only for what the program made itself
        plain = ODD_LETTERS.sub("_", name.upper())[: LIMITS.layer_name] or "_"
        found, number = plain, 1
        while found in used:
            number += 1
            found = f"{plain[: LIMITS.layer_name - 1 - len(str(number))]}-{number}"
        used.add(found)
        if found != name.upper():
            new.note("name-changed: A name has other letters, as only capitals, numbers, $, - and _ are allowed")
        return found

    def name_symbols(self, symbols, used, new):
        free = (name for name in map("*D{}".format, itertools.count()) if name not in used)
        for symbol in symbols:
            if symbol.word == "dimension":
                self.names[symbol.id] = next(free)
                self.pictures[symbol.id] = [shape for item in symbol.children for shape in item.shapes]
                continue
            self.names[symbol.id] = self.name(symbol.name or f"PART{symbol.id}", used, new)

    def look(self, new):
        """What to show when it's opened: everything."""
        values = {"VIEWDIR": (0.0, 0.0, 1.0)}
        turn = None
        if any(isinstance(shape, Mesh) for item in new.everything() for shape in item.shapes):
            views = [view.turn for view in self.original.views.values() if view.open and view.turn]
            place = views[0] if views else None
            values["VIEWDIR"] = (place.x[2], place.y[2], place.z[2]) if place else (-1.0, -1.0, 1.0)
            turn = from_direction(values["VIEWDIR"])
        points = []
        for found in new.walk():
            for point in _corners(found.shape):
                point = found.place.point(point) if found.place else point
                points.append(_deep(turn.point(_deep(point)) if turn else point))
        if not points:
            return values | {"VIEWCTR": (6.0, 4.5)}
        low, high = (tuple(pick(axis) for axis in zip(*points, strict=True)) for pick in (min, max))
        wide, high_up = (b - a for a, b in zip(low[:2], high[:2], strict=True))
        size = max(high_up, wide / SCREEN) * 1.1 or 9.0
        values |= {"VIEWCTR": tuple((a + b) / 2 for a, b in zip(low[:2], high[:2], strict=True)), "VIEWSIZE": size}
        if not turn:
            values |= {"EXTMIN": low, "EXTMAX": high, "LIMMIN": low[:2], "LIMMAX": high[:2]}
        values["LTSCALE"] = 1.0
        return values

    def groups(self, new):
        """The groups whose objects are all still in one piece."""
        out = b""
        count = 0
        for group in self.original.groups:
            handles = [self.records[member] for member in group.members if member in self.records]
            if len(handles) < len(group.members):
                continue
            count += 1
            name = group.name.encode("cp1252", "replace")
            out += struct.pack("<H", len(name)) + name + struct.pack("<HHI", 2, 0, len(handles))
            out += struct.pack(f"<{len(handles)}Q", *handles)
        if count == len(self.original.groups):
            new.notes = [note for note in new.notes if note.text != "The groups were left out"]
        return raw.GROUPS + bytes(6) + struct.pack("<I", count) + out

    def part(self, symbol):
        entities = [entity for item in symbol.children for entity in self.object(item)]
        return raw.Part(self.names[symbol.id], entities=entities)

    # Everything below makes entities.

    def handle(self):
        self.next += 1
        return self.next - 1

    def object(self, item, handle=None):
        found = []
        for shape in item.shapes:
            layer = self.layers.get(item.layer if shape.layer is None else shape.layer, 0)
            pen = getattr(shape, "pen", None)
            fill = getattr(shape, "fill", None)
            colour = shape.colour if isinstance(shape, Reference) else (fill or pen or Pen()).colour
            looks = {"layer": layer} if layer else {}
            style = self.line_type(pen.dashes if pen else (), layer)
            if style is not None:
                looks["line type"] = style
            if not colour.by or colour.by == "symbol":
                looks["colour"] = 0 if colour.by else self.colour(colour)
            made = getattr(self, type(shape).__name__.lower())(shape, looks)
            found += made
        if len(found) == 1:
            if handle:
                found[0].values["handle"] = handle
            self.records[item.id] = found[0]["handle"]
        return found

    def colour(self, colour):
        return colour.number or tables.WHITE

    def line_type(self, dashes, layer):
        """The number of a line type with these dashes, or None if it's the layer's own."""
        wanted = tuple(length / self.scale * (-1 if place % 2 else 1) for place, length in enumerate(dashes))
        if not any(wanted):
            wanted = ()
        found = next((kind for kind in self.line_types if _same_dashes(kind.dashes, wanted)), None)
        if not found:
            names = {kind.name for kind in self.line_types}
            free = (f"DASHES{number}" for number in itertools.count(1))
            usual = (name for name, dashes in tables.LINE_TYPES.items() if _same_dashes(dashes, wanted))
            name = next(name for name in itertools.chain(usual, free) if name not in names)
            index = max(kind.index for kind in self.line_types) + 1
            found = raw.LineType(name, "_ " * 8, wanted, index)
            self.line_types.append(found)
        return None if found.index == self.layer_style(layer) else found.index

    def layer_style(self, layer):
        return 0

    def entity(self, kind, looks, **values):
        flags = {"layer": raw.LAYER, "line type": raw.LINE_TYPE, "colour": raw.COLOUR, "paper": raw.PAPER}
        values = {name.replace("_", " "): value for name, value in values.items()}
        values = {"flags": sum(flags[name] for name in looks), "handle": self.handle(), **looks, **values}
        return Record(kind, values)

    def line(self, shape, looks):
        if len(shape.places) == 2 and not shape.closed and not shape.pen.width:
            start, end = map(_deep, shape.places)
            return [self.entity(raw.LINE, looks, start=start, end=end)]
        points = shape.places
        if shape.closed and len(points) > 2 and _deep(points[0]) == _deep(points[-1]):
            points = points[:-1]
        return [self.polyline(points, [0] * len(points), shape.closed, shape.pen.width, looks)]

    def polyline(self, points, bulges, closed, width, looks):
        points = [_deep(point) for point in points]
        deep = len({point[2] for point in points}) > 1
        line = self.entity(raw.POLYLINE, looks, follows=1, at=(0, 0, 0 if deep else points[0][2]))
        line.values["address"] = raw.SOMEWHERE
        line.values["polyline flags"] = raw.CLOSED * bool(closed) | 8 * deep
        line.values["start width"] = line.values["end width"] = width
        for point, bulge in zip(points, bulges, strict=True):
            corner = self.entity(raw.VERTEX, looks, at=point)
            if width:
                corner.values |= {"start width": width, "end width": width}
            if bulge:
                corner.values["bulge"] = bulge
            if deep:
                corner.values["vertex flags"] = 32
            line.items.append(corner)
        return line

    def arc(self, shape, looks):
        start, end = sorted((shape.start, shape.end))
        whole = end - start >= math.tau * (1 - 1e-12)
        if shape.pen.width:
            return self.outline(Outline([shape], shape.pen, whole), looks)
        centre = _deep(shape.centre)
        if whole:
            return [self.entity(raw.CIRCLE, looks, centre=centre, radius=shape.radius)]
        start, end = (math.degrees(angle) % 360 for angle in (start, end))
        return [self.entity(raw.ARC, looks, centre=centre, radius=shape.radius, start=start, end=end)]

    def outline(self, shape, looks):
        """A polyline, where each side can be part of a circle. That's a bulge, up to half of one."""
        points, bulges = [], []
        for part in shape.parts:
            if isinstance(part, Line):
                corners = [*part.points, part.points[0]] if part.closed else part.points
                steps = [0] * (len(corners) - 1)
            else:
                turn = part.end - part.start
                count = max(1, math.ceil(abs(turn) / math.pi - 1e-9))
                (x, y), more = part.centre[:2], part.centre[2:]
                angles = [part.start + turn * step / count for step in range(count + 1)]
                corners = [(x + part.radius * math.cos(a), y + part.radius * math.sin(a), *more) for a in angles]
                steps = [math.tan(turn / count / 4)] * count
            if points and math.dist(_deep(points[-1]), _deep(corners[0])) > 1e-9 * (1 + math.hypot(*corners[0])):
                bulges.append(0)
            elif points:
                points.pop()
            points += corners
            bulges += steps
        if shape.closed and math.dist(_deep(points[0]), _deep(points[-1])) <= 1e-9 * (1 + math.hypot(*points[0])):
            points.pop()
        bulges += [0] * (len(points) - len(bulges))
        return [self.polyline(points, bulges, shape.closed, shape.pen.width, looks)]

    def area(self, shape, looks):
        """Filled faces that each have four corners, as that's all there is."""
        looks = {name: value for name, value in looks.items() if name != "line type"}
        edges = [[_deep(point) for point in edge] for edge in curves.boundaries(shape, self.fine(shape))]
        heights = {point[2] for edge in edges for point in edge}
        if len(heights) > 1:
            return [self.polyline(edge, [0] * len(edge), True, 0, looks) for edge in edges]
        (height,) = heights
        found = []
        for a, b, c, d in faces([[point[:2] for point in edge] for edge in edges]):
            corners = tuple(length for x, y in (a, b, d, c) for length in (x, y, height))
            found.append(self.entity(raw.FACE, looks, corners=corners))
        return found

    def fine(self, shape):
        xs = [abs(value) for edge in shape.boundaries for point in _corners(edge) for value in point[:2]]
        return max(xs, default=1) / 10000 or 1e-6

    def mesh(self, shape, looks):
        """A mesh of faces. The number of a corner is below 0 if there's no line to the next."""
        looks = {name: value for name, value in looks.items() if name != "line type"}
        found = []
        cut = []
        for face, sides in zip(shape.faces, shape.sides(), strict=True):
            # Without lines or a colour that it can have, nothing of it would show.
            cut += _in_fours(face, [side or shape.pen is None for side in sides], shape.places)
        if len(shape.places) > MOST_CORNERS or len(cut) > MOST_CORNERS:
            for face, sides in cut:
                face, sides = [*face, face[-1]][:4], [*sides, True][:4]
                corners = tuple(length for place in face for length in _deep(shape.places[place]))
                hidden = sum(1 << place for place, side in enumerate(sides) if not side)
                found.append(self.entity(raw.FACE_3D, looks, corners=corners, hidden=hidden))
            return found
        solid = self.entity(raw.POLYLINE, looks, follows=1, at=(0, 0, 0), mesh=(len(shape.places), len(cut), 0, 0))
        solid.values["address"] = raw.SOMEWHERE
        solid.values["polyline flags"] = raw.POLYFACE
        for point in shape.places:
            corner = self.entity(raw.VERTEX, looks, at=_deep(point))
            corner.values["vertex flags"] = raw.IS_MESH | raw.IS_POLYFACE
            solid.items.append(corner)
        for face, sides in cut:
            corner = self.entity(raw.VERTEX, looks, at=(0, 0, 0))
            corner.values["vertex flags"] = raw.IS_POLYFACE
            for number, (place, side) in enumerate(zip(face, sides, strict=True), 1):
                corner.values[f"corner {number}"] = (place + 1) * (1 if side else -1)
            solid.items.append(corner)
        return [solid]

    def text(self, shape, looks):
        looks = {name: value for name, value in looks.items() if name != "line type"}
        if not shape.text.strip() or not shape.height:
            return []
        font = shape.font.upper() if shape.font.upper() in FONTS else "TXT"
        text = shape.text.replace("%%", "%%%%%%")
        for code, letter in tables.SIGNS.items():
            text = text.replace(letter, "%%" + code)
        across = {"centre": 1, "right": 2}.get(shape.align, 0)
        # Something the wrong way round is upside down as well, or not turned as far.
        width = shape.width / tables.LETTER / shape.height or 1
        if shape.length:
            width = shape.length / (tables.length_of(shape.text, font) or 1) / shape.height
        held = _deep(shape.position)
        back = across / 2 * tables.length_of(shape.text, font) * width * shape.height
        cos, sin = math.cos(shape.angle), math.sin(shape.angle)
        start = held[0] - back * cos, held[1] - back * sin, held[2]
        return [
            self.entity(
                raw.TEXT,
                looks,
                at=start,
                address=raw.SOMEWHERE,
                address_2=raw.SOMEWHERE,
                height=shape.height,
                angle=math.degrees(shape.angle) % 360,
                width=width,
                slant=math.degrees(shape.slant),
                turned=4 if shape.mirrored else 0,
                across=across,
                up=0,
                aligned_at=held if across else (0, 0, 0),
                text=text,
                style=self.style(font),
            )
        ]

    def style(self, font):
        found = next((style for style in self.styles if tables.font_name(style.font) == font), None)
        if not found:
            names = {style.name.upper() for style in self.styles}
            free = itertools.chain([font], (f"{font}{number}" for number in itertools.count(2)))
            name = next(name for name in free if name not in names)
            found = raw.Style(name, f"{font}.FSH")
            self.styles.append(found)
        return found.name

    def marker(self, shape, looks):
        looks = {name: value for name, value in looks.items() if name != "line type"}
        return [self.entity(raw.POINT, looks, at=_deep(point)) for point in shape.places]

    def reference(self, shape, looks):
        looks = {name: value for name, value in looks.items() if name != "line type"}
        place, name = shape.place, self.names.get(shape.target)
        if name is None:
            return []
        x, y = place.scale
        z = math.hypot(*place.z) * (-1 if place.z[2] < 0 else 1)
        y = -y if place.mirrored else y
        mask = 0x3E
        values = {"mask": mask, "part": name, "x scale": x, "y scale": y, "z scale": z, "z scale 2": z}
        copy = self.entity(raw.INSERT, looks, at=place.origin)
        copy.values |= values | {"angle": math.degrees(place.angle) % 360}
        return [copy]

    def measured(self, shape, looks):
        """A dimension, whose picture is in a part of its own. The program only draws it again if somebody changes it."""
        made, place = shape.dimension, shape.place
        measure = dimensions.measure_of(made)
        size = self.original.unit == "ft" and 12 or 1  # as the points are as they were
        points = {code: _deep(place.point([value * size for value in at])) for code, at in measure.points.items()}
        nowhere = (0.0, 0.0, 0.0)
        for text in self.pictures.get(shape.target, ()):
            if isinstance(text, Text):
                self.sizes[float(f"{text.height * max(place.scale):.4g}")] += 1
        angle = math.degrees(measure.angle + place.angle) % 360 if measure.type in STRAIGHT else 0.0
        values = {
            "typed": int(bool(made.text)),
            "address": (raw.SOMEWHERE, raw.SOMEWHERE),
            "line at": points.get(10, nowhere),
            "text at": points.get(11, points.get(10, nowhere)),
            "moved": nowhere,
            "first": points.get(13, nowhere),
            "second": points.get(14, nowhere),
            "third": points.get(15, nowhere),
            "arc at": points.get(16, nowhere),
            **dict.fromkeys(("leader", "angle", "level", "slant", "text angle"), 0.0),
            "address 2": (0, 0),
            "type": measure.type | 64 * bool(measure.across),
            "part": self.names[shape.target],
            "style": "*UNNAMED",
        }
        values["angle"] = angle
        if made.text:
            values["text"] = made.text.replace("\n", " ")[: LIMITS.text]
        entity = self.entity(raw.DIMENSION, {name: value for name, value in looks.items() if name != "line type"})
        entity.values |= values
        return [entity]


class _Changer(_Writer):
    """Puts the changes into a copy of the file that it came from."""

    def __init__(self, original, before):
        super().__init__(original)
        self.before = before
        self.source = original.source
        self.next = self.source.settings.get("HANDSEED", 1)
        handles = [entity["handle"] for part in (self.source, *self.source.parts) for entity in part.entities]
        handles += [item["handle"] for entity in self.source.entities for item in entity.items]
        self.next = max(self.next, *(handle + 1 for handle in handles), 1)
        self.line_types = list(self.source.line_types) or self.line_types
        self.styles = list(self.source.styles) or self.styles
        self.scale = self.source.settings.get("LTSCALE", 1) or 1
        self.palette = LIMITS.palette

    def layer_style(self, layer):
        return next((one.line_type for one in self.source.layers if one.index == layer), 0)

    def run(self):
        original, before, source = self.original, self.before, self.source
        odd = any(item.view not in (None, MODEL, LAYOUT) for item in original.objects)
        papers = [(drawing.sheets, drawing.in_front, drawing.views) for drawing in (original, before)]
        if odd or papers[0] != papers[1]:
            return _Writer(original).run()  # as the layout has to be made again
        for name, what in (("unit", "unit"), ("paper", "colour of the paper")):
            if getattr(original, name) != getattr(before, name):
                raise FormatError(f"The {what} of a FelixCAD file can't be changed yet")
        were = {item.id: item for item in (*before.objects, *before.symbols)}
        everything = original.objects + original.symbols
        same = {item.id for item in everything if were.get(item.id) == item}
        old = {item.id: item.source["handle"] for item in original.objects if item.id in were and item.source}
        self.names = {symbol.id: were[symbol.id].name for symbol in original.symbols if symbol.id in same}
        notes, entities, parts = [], [], []
        for paper in (False, True):
            # The layout has its own numbers, that mustn't be moved to where the windows are.
            items = [item for item in original.objects if (item.view == LAYOUT) == paper]
            if paper and not items:
                continue
            flat = [item if item.id in same else replace(item, view=None) for item in items]
            limits = self.limits()
            plain = dimensions.with_symbols(replace(original, objects=flat), LETTERS, same)
            new = simplify(replace(plain, views={}, sheets=[], in_front=0), limits, same=same)
            if not paper:
                layers = self.change_layers(new)
                self.name_symbols([one for one in new.symbols if one.id not in same], self.used(), new)
                parts = [one.source if one.id in same else self.part(one) for one in _inner_first(new.symbols)]
            for item in new.objects:
                if item.id in same:
                    entities.append(item.source)
                    self.records[item.id] = item.source["handle"]
                    continue
                made = self.object(item, old.get(item.id))
                for entity in made if paper else []:
                    entity.values["paper"] = 1
                    entity.values["flags"] |= raw.PAPER
                entities += made
            notes = [*notes, *(note for note in new.notes if note not in notes)]
        new.notes = notes
        tail = source.marks["entities"]
        if original.groups != before.groups or not all(
            member in self.records for g in original.groups for member in g.members
        ):
            if raw.GROUPS not in tail:
                raise FormatError("This file has no room for groups")
            tail = self.groups(new) + tail[tail.index(raw.PROGRAMS) :]
        else:
            new.notes = [note for note in new.notes if note.text != "The groups were left out"]
        changed = dict(source.tables)
        changed["settings"] = self.settings()
        if layers != source.layers:
            changed["layers"] = _table(layers) + source.marks["layers"]
        for name, now, then in (
            ("line types", self.line_types, source.line_types),
            ("styles", self.styles, source.styles),
        ):
            rest = source.marks.get(name, b"")
            if len(now) > len(then) and name in changed:
                table = changed[name]
                more = b"".join(
                    one.pack(source.version) if name == "styles" else one.pack() for one in now[len(then) :]
                )
                changed[name] = struct.pack("<I", len(now)) + table[4 : len(table) - len(rest)] + more + rest
        made = replace(source, tables=changed, parts=parts, entities=entities, marks={**source.marks, "entities": tail})
        return made.to_bytes(), new.notes

    def used(self):
        return {part.name.upper() for part in self.source.parts}

    def settings(self):
        """The old ones, apart from the next free handle."""
        table = self.source.tables["settings"]
        place = 0
        for name, layout in settings.SETTINGS:
            if name == "HANDSEED":
                return table[:place] + struct.pack("<Q", self.next) + table[place + 8 :]
            place = table.index(b"\0", place) + 1 if layout == "z" else place + struct.calcsize("<" + layout)
        return table

    def change_layers(self, new):
        """The layers with what's different about them. New ones go at the end."""
        old = {layer.index + 1: layer for layer in self.source.layers}
        found = []
        names = {layer.name.upper() for number, layer in self.original.layers.items() if number in old}
        for number, layer in self.original.layers.items():
            was = old.get(number)
            if number not in new.layers:
                continue
            self.layers[number] = number - 1
            if was is None:
                found.append(self.layer(new.layers[number], number - 1, self.name(layer.name, names, new)))
                continue
            before = self.before.layers[number]
            if layer != before:
                colour = self.colour(new.layers[number].colour)
                shown = was.colour >= 0 if layer.visible == before.visible else layer.visible
                name = (
                    was.name if layer.name == before.name else self.name(layer.name, names - {layer.name.upper()}, new)
                )
                status = was.status & ~1 if layer.visible else was.status
                was = replace(was, name=name, colour=colour if shown else -colour, status=status)
            found.append(was)
        # An entity can still be on a layer that nobody sees in the drawing.
        if len({layer.index for layer in found}) < len(found) or not any(layer.index == 0 for layer in found):
            raise FormatError("The first layer of a FelixCAD file has to stay")
        return found


def _table(items):
    return struct.pack("<I", len(items)) + b"".join(item.pack() for item in items)


def _deep(point):
    return (*map(float, point), 0.0)[:3]


def _same_dashes(one, other):
    return len(one) == len(other) and all(
        math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-12) for a, b in zip(one, other, strict=True)
    )


def _inner_first(symbols):
    """The symbols in an order where each one is after any that are in it."""
    known = {symbol.id: symbol for symbol in symbols}
    found, begun = [], set()
    left = [(symbol, False) for symbol in reversed(symbols)]
    while left:
        symbol, done = left.pop()
        if done:
            found.append(symbol)
            continue
        if symbol.id in begun:
            continue
        begun.add(symbol.id)
        left.append((symbol, True))
        items = list(symbol.children)
        while items:
            item = items.pop()
            items += item.children
            for shape in (*item.shapes, *(item.drawn or [])):
                if isinstance(shape, Reference) and shape.target in known and shape.target not in begun:
                    left.append((known[shape.target], False))
    return found


def _corners(shape):
    """Points that show how far a shape goes, roughly."""
    if isinstance(shape, list):
        return shape
    if isinstance(shape, Arc):
        (x, y), r = shape.centre[:2], shape.radius
        return [(x - r, y - r), (x + r, y + r)]
    if isinstance(shape, Text):
        length = shape.length or shape.width * len(shape.text)
        x, y = shape.position[:2]
        back = {"centre": 0.5, "right": 1}.get(shape.align, 0) * length
        cos, sin = math.cos(shape.angle), math.sin(shape.angle)
        return [
            (x + a * cos - b * sin, y + a * sin + b * cos)
            for a, b in ((-back, 0), (length - back, 0), (-back, shape.height), (length - back, shape.height))
        ]
    if isinstance(shape, Reference):
        return [shape.place.origin]
    if isinstance(shape, Area):
        return [point for edge in shape.boundaries for point in _corners(edge)]
    if isinstance(shape, Outline):
        return [point for part in shape.parts for point in _corners(part)]
    return shape.places


def _in_fours(face, sides, points):
    """A face with a lot of corners, as several with four at most. The lines between them are left out."""
    if len(face) <= 4:
        return [(face, sides)]
    found = []
    for start in range(1, len(face) - 1, 2):
        end = min(start + 2, len(face) - 1)
        corners = [0, *range(start, end + 1)]
        shown = [start == 1 and sides[0], *(sides[place] for place in range(start, end))]
        shown.append(end == len(face) - 1 and sides[-1])
        found.append(([face[place] for place in corners], shown))
    return found


def faces(boundaries):
    """The same area as pieces with four corners, which can have two in the same place."""
    boundaries = [_without_repeats(edge) for edge in boundaries]
    boundaries = [edge for edge in boundaries if len(edge) > 2]
    if len(boundaries) == 1 and len(boundaries[0]) <= 4 and _bulges_out(boundaries[0]):
        a, b, c, *d = boundaries[0]
        return [(a, b, c, d[0] if d else c)]
    sides = []
    for edge in boundaries:
        for a, b in zip(edge, [*edge[1:], edge[0]], strict=True):
            if a[1] != b[1]:
                sides.append((a, b) if a[1] < b[1] else (b, a))
    levels = sorted({point[1] for edge in boundaries for point in edge})
    if len(levels) > MOST_LEVELS:
        raise FormatError("An area has too many corners for FelixCAD")
    sides.sort(key=lambda side: side[0][1])
    found, begun, open_sides = [], 0, []
    for low, high in itertools.pairwise(levels):
        while begun < len(sides) and sides[begun][0][1] <= low:
            open_sides.append(sides[begun])
            begun += 1
        open_sides = [side for side in open_sides if side[1][1] >= high]
        across = sorted((_at(side, (low + high) / 2), _at(side, low), _at(side, high)) for side in open_sides)
        for (_, a, d), (_, b, c) in zip(across[::2], across[1::2], strict=False):
            if a != b or c != d:
                found.append(((a, low), (b, low), (c, high), (d, high)))
        if len(found) > MOST_FACES:
            raise FormatError("An area is too tangled for FelixCAD")
    return _joined(found)


def _at(side, level):
    (x, y), (x2, y2) = side
    if level in (y, y2):
        return x if level == y else x2
    return x + (x2 - x) * (level - y) / (y2 - y)


def _joined(pieces):
    """Pieces that go straight on into the next one up are one piece."""
    below, found = {}, []
    for a, b, c, d in pieces:
        under = below.pop((a, b), None)
        if under is not None:
            p, q, _, _ = found[under]
            if _straight(p, a, d) and _straight(q, b, c):
                found[under] = p, q, c, d
                below[d, c] = under
                continue
        below[d, c] = len(found)
        found.append((a, b, c, d))
    return found


def _straight(a, b, c):
    size = math.dist(a, b) * math.dist(b, c)
    return abs((b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0])) <= 1e-9 * size


def _bulges_out(corners):
    """Whether a shape has no dents, and doesn't cross itself."""
    turns = [
        (b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0])
        for a, b, c in zip([corners[-1], *corners], corners, [*corners[1:], corners[0]], strict=False)
    ]
    return all(turn >= 0 for turn in turns) or all(turn <= 0 for turn in turns)


def _without_repeats(points):
    return [p for p, q in zip(points, [points[-1], *points], strict=False) if tuple(p) != tuple(q)]
