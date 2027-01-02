"""Turns an OCAD map into a general drawing.

The places are at their real size, in metres, so a map at 1:10000 is that many times smaller on its layers. Each of
the map's symbols has a layer, as it says how everything on that looks.
"""

import itertools
import math
from dataclasses import replace

from oldcad.formats.ocad import document as raw
from oldcad.formats.ocad import lines, patterns, words
from oldcad.model import drawing
from oldcad.model.shapes import (
    Arc,
    Area,
    Bezier,
    Colour,
    Fill,
    Line,
    Lines,
    Outline,
    Pen,
    Place,
    Reference,
    Repeat,
    Rule,
    Text,
)
from oldcad.shared import arial, curves, geometry, ruling

NO_SYMBOL = Colour(rgb=(128, 128, 128))  # for what has none, which the program shows in grey and doesn't print
STRAY_TEXT = 419  # the size of a text without a symbol, in hundredths of a millimetre
ROUND = 0.5522847498  # how far the handles of a quarter of a circle are, in radii
ALIGNS = {raw.MIDDLE: "centre", raw.RIGHT: "right"}
NUMBER_SIZE = 2 / 3  # of the numbers in a grid, in heights of a cell, and where they are
NUMBER_LEFT, NUMBER_DOWN = 0.13, 0.863  # in sizes of those
GRID_WIDTH = 2 / 3  # of the lines of a grid, in widths of its frame
STEP = 1  # hundredths of a millimetre that a curve can be off, where it has to be cut


def convert(document):
    return Maker(document).run()


def rgb_of(colour):
    """What the program shows for a colour."""
    *inks, black = colour.inks
    return tuple(round(255 * max(0, 1 - ink - black)) for ink in inks)


def layer_name(symbol):
    number, part = divmod(symbol.number, 10)
    return f"{number}.{part} {symbol.name}".strip()


def unit_of(document):
    """The unit to give a map, how big a hundredth of a millimetre is in that, and its scale."""
    scale = document.scale
    return ("m", scale / 100000, scale) if scale else ("mm", 0.01, None)


class Maker:
    def __init__(self, document):
        self.document = document
        self.unit, self.size, self.scale = unit_of(document)
        self.new = drawing.Drawing("OCAD 6", unit=self.unit, source=document, problem=document.problem)
        self.colours = {}
        for row in reversed(document.colours):  # the first with a number is the one that counts
            self.colours[row.number] = Colour(row.number, rgb_of(row))
        self.new.colour_order = [row.number for row in reversed(document.colours)]
        self.symbols = {}  # by their numbers: the symbol, and the number of its layer
        self.copies = {}  # the objects for point symbols
        self.along = {}  # and for what goes along lines
        self.strays = {}  # the layers for what has no symbol, by name
        self.next = 1

    def run(self):
        for number, symbol in enumerate(self.document.symbols, 1):
            if symbol.number in self.symbols:
                number = None  # nothing can use it, as the one before has the same number
            else:
                self.symbols[symbol.number] = symbol, number
            shown = not symbol.hidden
            colour = self.main_colour(symbol)
            self.new.layers[number or len(self.new.layers) + 1] = drawing.Layer(
                len(self.new.layers) + 1, colour, layer_name(symbol), shown, shown, self.scale
            )
            if symbol.kind == raw.POINT and number:
                shapes = [shape for part in symbol.parts for shape in self.part(part)]
                name = symbol.name or layer_name(symbol)
                copy = drawing.Object(self.number(), "point symbol", number, name=name, shapes=shapes, source=symbol)
                self.copies[symbol.number] = copy
                self.new.symbols.append(copy)
        used = {item.symbol for item in self.document.items}
        for symbol, number in self.symbols.values():
            if symbol.number in used and symbol.kind == raw.LINE and _repeats(symbol):
                shapes = [shape for part in symbol.parts[0] for shape in self.part(part)]
                copy = drawing.Object(self.number(), "line symbol", number, name=layer_name(symbol), shapes=shapes)
                self.along[symbol.number] = copy
                self.new.symbols.append(copy)
        for item in self.document.items:
            self.new.objects.append(self.object(item))
        if self.document.settings[836:837] == b"\1":
            self.new.note("picture-lost: The picture under the map is in another file, and isn't here")
        return self.new

    def number(self):
        self.next += 1
        return self.next - 1

    def colour(self, number):
        return self.colours.get(number, Colour(number, (0, 0, 0)))

    def main_colour(self, symbol):
        if symbol.words_on_line or symbol.kind == raw.TEXT:
            return self.colour(symbol.font.colour)
        if symbol.kind == raw.RECTANGLE:
            return self.colour(symbol.frame[0])
        if symbol.kind == raw.LINE:
            line = symbol.line
            if line["double"] and line["filled"] & 1:
                return self.colour(line["fill"])
            parts = [part for group in symbol.parts for part in group]
            if line["width"] <= 0 and parts and not line["double"]:
                return self.colour(parts[0].colour)
            return self.colour(line["colour"] if line["width"] > 0 or not line["double"] else line["left"])
        if symbol.kind == raw.AREA:
            area = symbol.area
            if area["filled"]:
                return self.colour(area["fill"])
            if area["hatched"]:
                return self.colour(area["hatch_colour"])
        return self.colour(symbol.parts[0].colour if symbol.parts else 0)

    def point(self, place):
        return place[0] * self.size, place[1] * self.size

    def pen(self, colour, width, **more):
        return Pen(width=width / 100, on_paper=True, colour=self.colour(colour), **more)

    def object(self, item):
        symbol, layer = self.symbols.get(item.symbol, (None, None))
        kind = symbol and symbol.kind
        make = {
            (raw.POINT, raw.POINT): self.copy,
            (raw.LINE, raw.LINE): self.line,
            (raw.AREA, raw.AREA): self.area,
            (raw.TEXT, raw.TEXT): self.text,
            (raw.RECTANGLE, raw.TEXT): self.text,
            (raw.RECTANGLE, raw.RECTANGLE): self.rectangle,
        }.get((item.kind, kind), self.stray)
        if make == self.line and symbol.words_on_line:
            make = self.line_text
        if make in (self.rectangle, self.text) and item.kind == raw.RECTANGLE and len(item.points) < 4:
            make = self.stray
        if make == self.stray:
            layer = self.stray_layer(item)
        word, shapes, drawn = make(item, symbol)
        new = drawing.Object(self.number(), word, layer, shapes=shapes, drawn=drawn, source=item)
        new.worked_out = drawn is not None
        return new

    # Each of these gives the program's word for an object, what it is, and what to draw if that's something else.

    def main_part(self, symbol):
        return self.colour(symbol.parts[0].colour)

    def copy(self, item, symbol):
        copy = self.copies[symbol.number]
        place = Place.at(self.point(item.points[0]), (1, 1), math.radians(item.angle / 10))
        return "point", [Reference(copy.name, place, copy.id)], None

    def stray_layer(self, item):
        name = item.layer_name or ("No symbol" if item.symbol == raw.NO_SYMBOL else f"{item.symbol / 10:.1f}")
        if name not in self.strays:
            number = len(self.new.layers) + 1
            self.strays[name] = number
            self.new.layers[number] = drawing.Layer(number, NO_SYMBOL, name, scale=self.scale)
        return self.strays[name]

    def stray(self, item, symbol):
        """Something without a symbol, or with one that there isn't."""
        pen = Pen(colour=NO_SYMBOL)
        word = {raw.POINT: "point", raw.LINE: "line", raw.AREA: "area", raw.TEXT: "text"}.get(item.kind, "rectangle")
        points = item.points
        if item.kind == raw.POINT or len(points) == 1:
            (x, y), arm = points[0][:2], 50
            cross = [[(x - arm, y), (x + arm, y)], [(x, y - arm), (x, y + arm)]]
            return word, [Lines([[self.point(end) for end in line] for line in cross], pen)], None
        if item.text:
            # It's as big on the screen whatever the zoom is, so this size is only a guess.
            size = self.size * STRAY_TEXT
            high, wide = arial.CAPITAL * size, arial.LETTER * size
            return "text", [Text(self.point(points[0]), item.text, "Arial", high, wide, pen=pen)], None
        if item.kind in (raw.TEXT, raw.RECTANGLE):
            points = points[-4:]
        runs = [points] if item.kind == raw.LINE else _rings(points)
        return word, [self.path(run, pen, item.kind != raw.LINE) for run in runs], None

    def path(self, points, pen, closed=False):
        """A line as one shape, whose curves are still curves."""
        pieces, _ = lines.pieces_of([*points, points[0]] if closed else points)
        closed = closed or len(pieces) > 1 and pieces[0][0] == pieces[-1][-1]
        return self.joined(pieces, pen, closed) if pieces else Line([self.point(points[0][:2])], pen)

    def joined(self, pieces, pen, closed=False):
        ends = [self.point(pieces[0][0]), *(self.point(piece[-1]) for piece in pieces)]
        if all(len(piece) == 2 for piece in pieces):
            closed = closed and len(pieces) > 1 and ends[0] == ends[-1]
            return Line(ends[:-1] if closed else ends, pen, closed)
        parts = []
        for curved, group in itertools.groupby(pieces, lambda piece: len(piece) == 4):
            group = list(group)
            points = [self.point(group[0][0])]
            points += [self.point(point) for piece in group for point in piece[1:]]
            parts.append(Bezier(points) if curved else Line(points))
        if len(parts) == 1 and not closed:
            return replace(parts[0], pen=pen)
        return Outline(parts, pen, closed)

    def part(self, part, copy=None):
        """What a part of a symbol looks like, at its own place or as a copy on a line or an area."""
        size = copy.size if copy else 1
        cos, sin = (math.cos(copy.angle) * size, math.sin(copy.angle) * size) if copy else (1, 0)
        x, y = copy.place if copy else (0, 0)
        stretch = copy.stretch if copy else 1
        points = []
        for a, b, marks in part.points:
            b *= stretch
            points.append((x + a * cos - b * sin, y + a * sin + b * cos, marks))
        if not points:
            return
        if part.kind == raw.DOT:
            radius = part.diameter / 2 * size * self.size
            if radius > 0:
                yield Area([Arc(self.point(points[0]), radius)], Fill(self.colour(part.colour)))
        elif part.kind == raw.CIRCLE:
            width = part.width * size
            radius = (part.diameter * size - width) / 2 * self.size
            if radius > 0:
                yield Arc(self.point(points[0]), radius, pen=self.pen(part.colour, width))
        elif part.kind == raw.FILLING:
            if len(points) > 2:
                yield Area(self.edges(points), Fill(self.colour(part.colour)))
        elif part.kind == raw.STROKE and len(points) > 1:
            yield self.path(points, self.pen(part.colour, part.width * size, round=part.round))

    def edges(self, points):
        """The boundaries of an area. Those without a curve are only points."""
        found = []
        for ring in _rings(points):
            shape = self.path(ring, Pen(), True)
            found.append(shape.points if isinstance(shape, Line) else replace(shape, pen=Pen()))
        return [edge for edge in found if isinstance(edge, Outline) or len(edge) > 2]

    def line(self, item, symbol):
        line, points = symbol.line, item.points
        found = lines.finished(symbol, points)
        if line["width"] > 0:
            pen = self.pen(line["colour"], line["width"], round=line["ends"] == raw.ROUND)
            if line["gap"] > 0 and line["main"] > 0 and _is_even(line, symbol):
                pen = replace(pen, dashes=(line["main"] / 100, line["gap"] / 100))
        elif line["double"]:
            edges = [line["left_width"], line["right_width"]]
            wide = line["double_width"] + sum(max(edge, 0) for edge in edges)
            filled = line["filled"] & 1
            pen = self.pen(line["fill"] if filled else line["left"], wide, filled=bool(filled))
        else:
            pen = Pen(colour=self.main_colour(symbol))
        if symbol.number in self.along:
            pen = replace(pen, repeat=self.repeat(symbol))
            if line["gap"] > 0 and line["width"] > 0:
                pen = replace(pen, dashes=(line["main"] / 100, line["gap"] / 100))
        shape = self.path(points, pen)
        if found is None:
            self.new.note("line-changed: A line with too many dashes became a whole one")
            return "line", [shape], None
        plain = not any(line[name] for name in ("double", "gap", "from_start", "to_end"))
        if plain and len(found) == 1 and isinstance(found[0], lines.Stroke) and found[0].round == pen.round:
            return "line", [shape], None
        if not pen.dashes or pen.repeat:
            # No other program has this style, but it's in the map's symbols.
            shape.pen = replace(pen, name=layer_name(symbol))
        drawn = []
        for one in found:
            if isinstance(one, lines.Stroke):
                whole = one.pieces[0][0] == one.pieces[-1][-1] and len(one.pieces) > 1
                drawn.append(self.joined(one.pieces, self.pen(one.colour, one.width, round=one.round), whole))
            elif isinstance(one, lines.Face):
                drawn.append(Area([[self.point(place) for place in one.boundary]], Fill(self.colour(one.colour))))
            else:
                drawn += [shape for part in one.parts for shape in self.part(part, one)]
        return "line", [shape], drawn

    def repeat(self, symbol):
        """What goes along a line. The program moves the copies a little, so that they fit."""
        line = symbol.line
        start, step = line["end"] + line["gap"] / 2, line["main"] + line["gap"]
        return Repeat(self.along[symbol.number].id, step * self.size, start * self.size, alone=not line["width"] > 0)

    def area(self, item, symbol):
        area, edges = symbol.area, self.edges(item.points)
        if not edges:
            return "area", [self.path(item.points, Pen(colour=self.main_colour(symbol)))], None
        turn = math.radians(item.angle / 10)
        shapes, drawn, rules, exact = [], [], [], True
        if area["filled"]:
            shapes.append(Area(edges, Fill(self.colour(area["fill"]))))
            drawn.append(shapes[0])
        flat = None
        for name in ("angle", "crossing")[: area["hatched"]]:
            spacing = area["hatch_width"] + area["clear"]
            if spacing <= 0:
                continue
            pen = self.pen(area["hatch_colour"], max(area["hatch_width"], 0))
            angle = math.radians(area[name] / 10) + turn
            rules.append(Rule(angle, spacing * self.size, pen))
            flat = flat or [_flat(ring) for ring in _rings(item.points)]
            strokes = patterns.hatch(flat, spacing, angle)
            if strokes is None:
                self.new.note("fill-lost: An area has too many lines in it, so they were left out")
                continue
            exact = False
            drawn.append(Lines([[self.point(end) for end in stroke] for stroke in strokes], pen))
        if rules:
            lined = ruling.hatched(edges, *rules)
            back = shapes.pop().fill.colour if shapes else None
            shapes.append(replace(lined, fill=replace(lined.fill, back=back)))
        if area["pattern"] and symbol.parts and min(area["wide"], area["high"]) > 0:
            exact = False
            shapes.append(Area(edges, Fill(self.main_part(symbol), symbol.name or layer_name(symbol))))
            flat = flat or [_flat(ring) for ring in _rings(item.points)]
            copies = patterns.copies(area, symbol.parts, flat, turn)
            if copies is None:
                self.new.note("fill-lost: An area has too many small symbols in it, so they were left out")
            for copy, inside in copies or ():
                for part in symbol.parts:
                    if inside:
                        drawn += self.part(part, copy)
                    else:
                        drawn += self.cut(part, copy, flat)
        if not shapes:
            shapes = [Area(edges, Fill(self.main_colour(symbol), cover=0))]
        return "area", shapes, None if exact and area["filled"] else drawn

    def cut(self, part, copy, edges):
        """What's in an area of a small symbol that's on its edge."""
        for shape in self.part(part, copy):
            if isinstance(shape, Area):
                outline = [_back(point, self.size) for point in _points_of(shape.boundaries[0], STEP * self.size)]
                found = patterns.common(edges, outline)
                if found:
                    yield Area([[self.point(place) for place in ring] for ring in found], shape.fill)
            else:
                line = [_back(point, self.size) for point in _points_of(shape, STEP * self.size)]
                for stroke in patterns.inside(line, edges):
                    yield Line([self.point(place) for place in stroke], replace(shape.pen, round=False))

    def text(self, item, symbol):
        points, text = item.points, item.text
        if item.kind == raw.RECTANGLE:
            (ax, ay, _), (bx, by, _), _, (x, y, _) = points[:4]
            wide, angle = math.dist((ax, ay), (bx, by)), math.atan2(by - ay, bx - ax)
            down = -words.Look(symbol.font).above
        else:
            (x, y, _), wide, angle, down = points[0], None, math.radians(item.angle / 10), 0
        if not text.strip():
            return "text", [], None
        cos, sin = math.cos(angle), math.sin(angle)

        def at(across, up):
            return self.point((x + across * cos - (up + down) * sin, y + across * sin + (up + down) * cos))

        rows, ends = words.rows(symbol, text, wide)
        found = []
        if symbol.second:
            font, (right, up) = symbol.second

            def there(across, height):
                return at(across + right, height + up)

            found += self.texts(font, rows, there, angle, symbol, text, wide)
        found += self.texts(symbol.font, rows, at, angle, symbol, text, wide)
        if symbol.underline:
            colour, width, below = symbol.underline
            for start, end, height in ends:
                height -= below + width / 2
                found.append(Line([at(start, height), at(end, height)], self.pen(colour, width)))
        return "text", found, None

    def texts(self, font, rows, at, angle, symbol, text, wide):
        """A text for all of it if that looks the same, or else one for each row or word.

        The letters of a second font go where those of the first are.
        """
        look, own = words.Look(symbol.font), words.Look(font)
        line, after, first, others = symbol.paragraphs
        plain = "\t" not in text and not after and first == others and font.words == 100
        plain = (
            plain and not symbol.underline and len(rows) == text.count("\n") + 1 and not any(row.more for row in rows)
        )
        if plain:
            align = ALIGNS.get(font.align, "left")
            across = {"left": 0, "centre": 0.5, "right": 1}[align]
            row = rows[0]
            size = look.length(row.text)
            place = at(row.x + size * across, row.y)
            longest = max(look.length(row.text) for row in rows)
            spacing = line / 100 * look.size / own.capital
            return [self.lettered(own, place, text, angle, longest, align=align, line_spacing=spacing or 1)]
        found = []
        for row in rows:
            apart = row.more or font.words != 100
            for piece in words.words(look, row) if apart and " " in row.text else [row]:
                found.append(self.lettered(own, at(piece.x, piece.y), piece.text, angle, look.length(piece.text)))
        return found

    def lettered(self, look, place, text, angle, length, **more):
        font = look.font
        return Text(
            place,
            text,
            font.name,
            look.capital * self.size,
            arial.LETTER * look.size * self.size,
            angle,
            slant=arial.SLANT if font.italic else 0,
            letter_spacing=look.more / (arial.LETTER * look.size) if look.size else 0,
            bold=font.bold,
            pen=Pen(colour=self.colour(font.colour)),
            length=length * self.size,
            **more,
        )

    def line_text(self, item, symbol):
        path = lines.Path(item.points)
        text = item.text.replace("\n", " ")
        if not path.pieces or not text.strip():
            pen = Pen(colour=self.colour(symbol.font.colour))
            return "line text", [self.path(item.points, pen)], []
        found = []
        for font, (right, up) in [symbol.second, (symbol.font, (0, 0))] if symbol.second else [(symbol.font, (0, 0))]:
            look = words.Look(font)
            for letter, place, wide in words.along(words.Look(symbol.font), text, path.length):
                _, angle = path.at(place + wide / 2)
                x, y = _past(path, place)
                found.append(self.lettered(look, self.point((x + right, y + up)), letter, angle, look.width(letter)))
        look = words.Look(symbol.font)
        shape = self.lettered(look, self.point(path.pieces[0][0]), text, path.at(0)[1], look.length(text))
        shape.along = self.path(item.points, Pen())
        shape.align = ALIGNS.get(symbol.font.align, "left")
        return "line text", [shape], found

    def rectangle(self, item, symbol):
        corners = [point[:2] for point in item.points[:4]]
        colour, width, radius = symbol.frame[:3]
        pen = self.pen(colour, max(width, 0))
        (ax, ay), (bx, by), _, (dx, dy) = corners
        wide, high = math.dist((ax, ay), (bx, by)), math.dist((ax, ay), (dx, dy))
        if not wide or not high:
            return "rectangle", [Line([self.point(corner) for corner in corners], pen, True)], None
        right, up = ((bx - ax) / wide, (by - ay) / wide), ((dx - ax) / high, (dy - ay) / high)

        def at(across, above):
            return self.point((ax + right[0] * across + up[0] * above, ay + right[1] * across + up[1] * above))

        radius = min(max(radius, 0), wide / 2, high / 2)
        if radius:
            frame = self.rounded(at, wide, high, radius, pen)
        else:
            frame = Line([self.point(corner) for corner in corners], pen, True)
        grid = self.grid(symbol, at, wide, high, math.atan2(right[1], right[0]))
        if grid is None:
            self.new.note("line-lost: A grid has too many cells, so only its frame is left")
        return "rectangle", [frame, *(grid or [])], None

    def rounded(self, at, wide, high, radius, pen):
        near = radius * (1 - ROUND)
        parts = []
        ends = [(radius, 0), (wide - radius, 0)], [(wide, radius), (wide, high - radius)]
        ends += [(wide - radius, high), (radius, high)], [(0, high - radius), (0, radius)]
        handles = [(wide - near, 0), (wide, near)], [(wide, high - near), (wide - near, high)]
        handles += [(near, high), (0, high - near)], [(0, near), (near, 0)]
        for number, (side, bend) in enumerate(zip(ends, handles, strict=True)):
            if math.dist(*side) > 1e-6:
                parts.append(Line([at(*end) for end in side]))
            points = [side[1], *bend, ends[(number + 1) % 4][0]]
            parts.append(Bezier([at(*point) for point in points]))
        return Outline(parts, pen, True)

    def grid(self, symbol, at, wide, high, angle):
        """The lines between the cells of a rectangle, and the numbers in those."""
        colour, width, _, flags, cell_wide, cell_high = symbol.frame
        if not flags & 1 or cell_wide <= 0 or cell_high <= 0:
            return []
        across, down = max(1, round(wide / cell_wide)), max(1, round(high / cell_high))
        if across * down > lines.MOST:
            return None
        cell_wide, cell_high = wide / across, high / down
        pen = self.pen(colour, max(width, 0) * GRID_WIDTH)
        found = [Line([at(n * cell_wide, 0), at(n * cell_wide, high)], pen) for n in range(1, across)]
        found += [Line([at(0, n * cell_high), at(wide, n * cell_high)], pen) for n in range(1, down)]
        last, label = symbol.unnumbered
        size = cell_high * NUMBER_SIZE
        look = words.Look(raw.Font("Arial", colour, size / words.POINT, 700, False))
        for number in range(across * down):
            row, column = divmod(number, across)
            row = row + 1 if flags & 4 else down - row
            text = str(number + 1) if number < across * down - last else label
            if text:
                place = at(column * cell_wide + NUMBER_LEFT * size, row * cell_high - NUMBER_DOWN * size)
                found.append(self.lettered(look, place, text, angle, look.length(text)))
        return found


def _is_even(line, symbol):
    """Whether a line has dashes and gaps of one length, and nothing else."""
    odd = ("double", "second_gap", "end_gap", "from_start", "to_end")
    return not any(line[name] for name in odd) and line["end"] == line["main"] and not any(symbol.parts)


def _repeats(symbol):
    """Whether a line has one symbol that goes along it as far apart everywhere, and nothing else that's odd."""
    line, (main, *others) = symbol.line, symbol.parts
    odd = ("double", "second_gap", "end_gap", "from_start", "to_end", "shrinks")
    plain = not any(line[name] for name in odd) and not any(others) and line["symbols"] <= 1
    even = line["end"] == line["main"] or line["gap"] <= 0 or line["width"] <= 0
    return bool(main) and plain and even and line["main"] > 0 and line["gap"] >= 0 and not symbol.words_on_line


def _rings(points):
    """The edge of an area and those of its holes."""
    rings = [[]]
    for point in points:
        if point[2] & raw.HOLE and rings[-1]:
            rings.append([])
        rings[-1].append(point)
    return rings


def _flat(ring):
    """A closed edge as short lines."""
    found = []
    for piece in lines.pieces_of([*ring, ring[0]])[0]:
        found += [piece[0]] if len(piece) == 2 else geometry.flatten_bezier(piece, STEP)[:-1]
    return found


def _points_of(shape, step):
    return [point[:2] for point in curves.flatten(shape, step)]


def _back(point, size):
    return point[0] / size, point[1] / size


def _past(path, place):
    """The point at a place on a path, or straight on from its ends."""
    (x, y), way = path.at(min(max(place, 0), path.length), place >= path.length)
    more = min(place, 0) + max(place - path.length, 0)
    return x + math.cos(way) * more, y + math.sin(way) * more
