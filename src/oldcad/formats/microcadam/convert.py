"""Turns what's in a Micro CADAM file into the objects of a drawing.

Every number is where it goes on the paper, in whichever view it is, so a view at another
scale has bigger things in it.
"""

import itertools
import math
from collections import Counter
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.microcadam import document as raw
from oldcad.formats.microcadam import looks
from oldcad.formats.microcadam.curves import curve
from oldcad.model import drawing
from oldcad.model.shapes import (
    BY_SYMBOL,
    Arc,
    Area,
    Colour,
    Dimension,
    Fill,
    Line,
    Lines,
    Marker,
    Outline,
    Pen,
    Place,
    Reference,
    Text,
    named,
)
from oldcad.shared import ruling
from oldcad.shared.curves import CURVES, flatten, moved
from oldcad.shared.geometry import clip_line

UNITS = {1: "in", 25.4: "mm", 2.54: "cm", 0.0254: "m", 1 / 12: "ft"}  # by how many there are in an inch
WHITE = 0
INCH = 25.4
HIDDEN_PART = 127  # a colour that's only for what a dimension doesn't show
TABLE, DELTA, RIVET, TRIANGLE, DOT, BOX, SECTION = 0, 2, 3, 4, 5, 6, 7  # symbols
RIVET_ARM = 0.019  # inches for each size
SOLID, HATCHED, HATCHED_BACK = 1, 2, 3  # ways to fill a symbol
HATCHING = {HATCHED: math.pi / 4, HATCHED_BACK: 3 * math.pi / 4}
HATCH_SPACING = 0.16 * INCH
DIMENSIONS = {1: "horizontal", 2: "vertical", 3: "aligned", 5: "radius", 6: "diameter", 7: "angle", 8: "length"}
GATHERED = {raw.DIMENSION: "dimension", raw.ISO_DIMENSION: "dimension", raw.ARROW: "arrow"}
SIGNS = {1: "arrow", 2: "balloon", 3: "delta"}
QUIET = {raw.VALUE, raw.MATRIX, raw.ATTRIBUTE, raw.SET, *GATHERED}  # that aren't objects of their own
ENDLESS = 10000  # how far along a line its end is, if it doesn't have one
WINDOW = 4.27, 2.45  # inches from its middle to its edges
WHOLE = math.tau - 1e-3
FURTHEST = 1e7
MOST_LOOPS = 20000  # lines and arcs to join up for one fill
MOST_FILLED = 200000  # for all the fills together

# A delta symbol, for a size of 1: the arc at its top, its corners and its sides.
DELTA_TOP = 0.138083, math.radians(20), math.radians(160)
DELTA_CORNER = 0.140833, -0.09875, 0.039333
DELTA_BOTTOM = -0.138083


def convert(document, tolerant=False):
    """The objects in a document. One that's damaged is left out if it's tolerant."""
    return _Converter(document, tolerant).run()


def line_ends(element):
    """Both ends of a line, which is kept as a direction, how far it is from the origin, and two places on it."""
    a, b, c, start, end = element.reals(0, 5)
    return tuple((a * c + b * along, b * c - a * along) for along in (start, end))


class _Converter:
    def __init__(self, document, tolerant):
        self.document = document
        self.tolerant = tolerant
        per_inch = document.per_inch
        self.inch = per_inch if math.isfinite(per_inch) and 1e-6 < per_inch < 1e6 else 1
        self.unit = next((name for size, name in UNITS.items() if math.isclose(size, self.inch, rel_tol=1e-4)), "")
        self.symbols = {}
        self.known = {}  # the shapes in a symbol, where they are when it isn't moved
        self.solid = {}  # whether there are filled areas in a symbol
        self.inner = {}  # whether there are colours and letters in a symbol
        self.filled = 0
        self.spacing = HATCH_SPACING
        self.endless = set()  # lines that never end
        self.odd = Counter()

    def run(self):
        document = self.document
        settings = document.one(raw.SETTINGS)
        choices = settings.words(0, len(looks.CHOICES)) if settings and len(settings.data) >= 32 else looks.CHOICES
        palette = looks.palette(choices)
        found = drawing.Drawing(
            "Micro CADAM",
            [],
            self.unit,
            paper=palette[looks.PAPER],
            palette=palette,
            problem=document.problem,
            source=document,
        )
        self.found = found
        views, details = [], []
        for element in document.elements.values():
            if element.kind in raw.OWNERS:
                (views if element.kind == raw.VIEW else details).append(element)
        placed = set()
        self.library = self.safely(self.library_symbols) or {}
        names = {number: name for number, name in self.library.values()}
        for detail in details:
            name = f"DETAIL {detail.number}" if detail.kind == raw.DETAIL else names.get(detail.number, "SYMBOL")
            symbol = drawing.Object(detail.number, "detail", name=name, source=detail)
            self.symbols[detail.number] = symbol
            found.symbols.append(symbol)
        inside = {}
        for owner in (*details, *views):
            members = [part for ring in self.safely(document.rings, owner) or [] for part in ring]
            members = [part for part in members if part.number not in placed and part.number != owner.number]
            placed |= {part.number for part in members}
            inside[owner.number] = members
        self.spacing = HATCH_SPACING * self.window([part for view in views for part in inside[view.number]])
        for detail in self.inner_first(details, inside):
            self.symbols[detail.number].children = self.objects(inside[detail.number], None, True)
        names = self.view_names()
        for view in views:
            found.views[view.number] = drawing.View(names.get(view.number, ""))
            found.objects += self.objects(inside[view.number], view.number, False)
        found.objects.sort(key=self.fills)
        self.grids()
        self.shorten()
        found.groups = self.groups()
        for kind, count in sorted(self.odd.items()):
            found.note(f"object-lost: Something of a kind that nobody knows ({kind}) was left out", count=count)
        return found

    def window(self, elements):
        """How many times bigger the window has to be than it is at first, to have all of the drawing in it.

        Hatching is always as far apart on the screen, so this is how far apart it is in the drawing.
        """
        most = 1
        for element in elements:
            if not element.shown:
                continue
            points = []
            if element.kind == raw.LINE:
                points = self.safely(line_ends, element) or []
            elif element.kind == raw.CIRCLE and len(element.data) >= 12:
                x, y, radius = element.reals(0, 3)
                points = [(abs(x) + radius, abs(y) + radius)]
            sizes = [
                abs(value) / self.inch / size for point in points for value, size in zip(point, WINDOW, strict=True)
            ]
            most = max([most, *(size for size in sizes if size * self.inch * WINDOW[1] < ENDLESS)])
        return most

    def safely(self, work, *values):
        """What a function gives, or nothing if the file is too damaged for it."""
        try:
            return work(*values)
        except (FormatError, ArithmeticError, ValueError, LookupError) as error:
            problem = str(error) if isinstance(error, FormatError) else "The Micro CADAM drawing is damaged"
            if not self.tolerant:
                raise FormatError(problem) from error
            self.found.problem = self.found.problem or problem
            return None

    def view_names(self):
        views = self.document.one(raw.VIEWS)
        data = views.data if views else b""
        return {
            int.from_bytes(data[at + 2 : at + 4], "little"): data[at : at + 2].decode("cp437").strip("\0 ")
            for at in range(0, len(data) - 3, 4)
        }

    def library_symbols(self):
        """The symbols that came from the program's own tables, whose files may be the only place that has them."""
        listing = self.document.one(raw.SYMBOLS)
        words = listing.words() if listing else ()
        rows = zip(*(words[start::4] for start in range(4)), strict=False)
        return {place: (number, f"SYMBOL {table}-{index}") for place, (number, table, index, _) in enumerate(rows, 1)}

    def inner_first(self, details, inside):
        """The details in an order where each comes after the ones that are in it."""
        by_number = {detail.number: detail for detail in details}
        found, seen = [], set()
        for detail in details:
            stack = [(detail, False)]
            while stack:
                one, done = stack.pop()
                if done:
                    found.append(one)
                elif one.number not in seen:
                    seen.add(one.number)
                    stack.append((one, True))
                    for part in inside[one.number]:
                        if part.kind in (raw.DITTO, raw.SYMBOL) and len(part.data) >= 24:
                            number = part.words(11, 1)[0]
                            number = number if part.kind == raw.DITTO else self.library.get(number, (0, ""))[0]
                            target = by_number.get(number)
                            stack += [(target, False)] if target else []
        return found

    def objects(self, elements, view, in_symbol):
        """Objects for what's in a view or a detail, in the order that the program draws them.

        All the filled ones are after the rest, whichever was made first. What's in a dimension
        belongs to that.
        """
        taken, gathered = {}, {}
        known = {element.number: element for element in elements}
        for element in elements:
            if element.kind in GATHERED:
                parts = [known[number] for number in self.safely(element.listed) or [] if number in known]
                parts = [part for part in parts if part.kind not in QUIET and part.number not in taken]
                gathered[element.number] = parts
                taken |= dict.fromkeys((part.number for part in parts), element)
        found, done = [], set()
        for element in elements:
            element = taken.get(element.number, element)
            if element.number in done or element.kind in QUIET and element.kind not in GATHERED:
                continue
            done.add(element.number)
            if element.kind == raw.ORIGIN and element.flags & raw.SYSTEM:
                continue
            parts = gathered.get(element.number)
            item = self.safely(self.gather, element, parts, in_symbol) if parts is not None else None
            if parts is None:
                item = self.safely(self.object, element, in_symbol)
            if item:
                item.view = view
                item.attributes = self.safely(self.attributes, element) or {}
                found.append(item)
        return sorted(found, key=self.fills)

    def fills(self, item):
        """Whether there's an area in it that hides what's behind it."""
        for shape in item.picture:
            if isinstance(shape, Area) and not ruling.pairs(shape.fill):
                return True
            if isinstance(shape, Reference) and shape.target in self.symbols:
                if shape.target not in self.solid:
                    self.solid[shape.target] = False  # in case it's in itself
                    self.solid[shape.target] = any(map(self.fills, self.symbols[shape.target].children))
                if self.solid[shape.target]:
                    return True
        return False

    def attributes(self, element):
        found, seen = {}, set()
        while element.attribute_note and element.attribute_note[1] not in seen:
            seen.add(element.attribute_note[1])
            element = self.document.elements.get(element.attribute_note[1])
            if not element or element.kind != raw.ATTRIBUTE:
                break
            found[str(element.words(0, 1)[0])] = drawing.Attribute(looks.readable(element.data[4:]).rstrip())
        return found

    def groups(self):
        found = []
        for element in self.document.kind(raw.SET):
            words = self.safely(element.words)
            if not words or not words[0]:
                continue
            name = self.document.elements.get(words[1])
            letters = looks.readable(name.data).strip() if name and name.kind == raw.VALUE else ""
            found.append(drawing.Group(letters, [number for number in words[2 : words[0] + 1] if number]))
        return found

    def shorten(self):
        """Draw the lines that never end as far as everything else goes, or as far as a window does."""
        if not self.endless:
            return
        wide, high = (length * self.inch for length in WINDOW)
        points = [(-wide, -high), (wide, high)]
        for item in self.found.objects:
            if item.id not in self.endless and item.visible:
                points += [point for shape in item.shapes for point in _box(shape)]
        xs, ys = zip(*points, strict=True)
        box = min(xs), min(ys), max(xs), max(ys)
        for item in self.found.objects:
            if item.id not in self.endless:
                continue
            found = [line for line in clip_line(item.shapes[0].places, box) if len(line) > 1]
            pen = replace(item.shapes[0].pen, dashes=(), on_paper=False)
            item.drawn = [
                shape
                for line in found
                for shape in self.strokes(line[0], line[-1], item.source.style, pen) or [Line(line, pen)]
            ]
            item.worked_out = True

    def grids(self):
        for element in self.document.kind(raw.GRID):
            item = drawing.Object(element.number, "grid", shapes=[Marker("grid", [(0, 0)])], source=element)
            self.found.objects.append(item)

    # Everything below makes one object.

    def pen(self, element, in_symbol):
        style = element.style
        dashes = tuple(length * INCH for length in looks.DASHES.get(style, ()))
        colour = element.colour if element.colour != HIDDEN_PART else WHITE
        colour = BY_SYMBOL if in_symbol and colour == WHITE else Colour(colour)
        return Pen(looks.WEIGHTS.get(style, 1), dashes=dashes, on_paper=bool(dashes), colour=colour)

    def object(self, element, in_symbol):
        names = {
            raw.POINT: "point",
            raw.LINE: "line",
            raw.CIRCLE: "circle",
            raw.CURVE: "curve",
            raw.MULTILINE: "multiline",
            raw.TEXT: "note",
            raw.ORIGIN: "origin",
            raw.DITTO: "ditto",
            raw.SYMBOL: "symbol",
        }
        name = names.get(element.kind)
        if not name:
            self.odd[element.kind] += 1
            return None
        pen = self.pen(element, in_symbol)
        shapes, drawn = getattr(self, name)(element, pen)
        for shape in (*shapes, *(drawn or [])):
            if not _near(shape):
                raise FormatError(f"Micro CADAM's element {element.number} is too far away")
        return drawing.Object(
            element.number,
            name,
            shapes=shapes,
            drawn=drawn,
            worked_out=drawn is not None,
            visible=element.shown,
            source=element,
        )

    def gather(self, element, parts, in_symbol):
        """A dimension or a sign, which has several elements."""
        items = [item for part in parts if (item := self.object(part, in_symbol))]
        shown = [item for item in items if item.visible]
        shown = [item for item in shown if not self.unwanted(item.source)]
        drawn = [shape for item in shown for shape in item.picture]
        if element.kind == raw.ARROW:
            name = SIGNS.get(element.sort, "arrow")
            shapes = [shape for item in shown for shape in item.shapes]
        else:
            name, shapes = "dimension", [self.dimension(element, items)]
        return drawing.Object(
            element.number,
            name,
            shapes=shapes,
            drawn=drawn,
            worked_out=True,
            visible=bool(shown),
            source=(element, *parts),
        )

    def unwanted(self, element):
        """Whether it's a line of a dimension that was taken out, which is in the window but isn't on the screen."""
        if element.kind != raw.LINE or element.flags & raw.ON_SCREEN:
            return False
        wide, high = (length * self.inch for length in WINDOW)
        return bool(clip_line(list(line_ends(element)), (-wide, -high, wide, high)))

    def dimension(self, element, items):
        kind = DIMENSIONS.get(element.sort, "")
        texts = [shape for item in items for shape in item.shapes if isinstance(shape, Text)]
        arcs = [shape for item in items for shape in item.shapes if isinstance(shape, Arc)]
        lines = {item.source.sort: item.source for item in items if item.word == "line"}
        # The lines that go out to it start at the points that it measures.
        points = [line_ends(lines[sort])[0] for sort in (2, 3) if sort in lines]
        if len(points) < 2:
            points = [line_ends(lines[sort])[end] for sort, end in ((1, 0), (6, 1)) if sort in lines]
        roles, radius = (), 0
        if arcs:
            centre, radius = arcs[0].centre, arcs[0].radius
            if kind == "angle":
                # A line can start at the corner, and then only its other end says which way it goes.
                ends = [line_ends(lines[sort]) for sort in (2, 3) if sort in lines]
                if len(ends) == 2:
                    points = [far if math.dist(near, centre) < 1e-6 * radius else near for near, far in ends]
                # The text can be beside the arc, so that doesn't say which side it measures.
                longest = max(arcs, key=lambda arc: abs(arc.end - arc.start))
                middle = (longest.start + longest.end) / 2
                points.append((centre[0] + radius * math.cos(middle), centre[1] + radius * math.sin(middle)))
                roles = "corner", "first", "second", "line", ""
            points.insert(0, centre)
        elif kind == "radius" and points:
            # The line goes on from the circle to the text.
            radius = self.value(element) or 0
            roles = "centre", "towards", ""
        elif kind == "diameter" and len(points) == 2:
            # It starts on the circle, and goes on in the same way.
            radius = (self.value(element) or 0) / 2
            if radius and (length := math.dist(*points)):
                points.append(tuple(a + (b - a) * radius / length for a, b in zip(*points, strict=True)))
                roles = "edge", "", "centre", ""
        elif len(points) == 2:
            roles = "first", "second", "line"
            if 1 in lines:
                # It isn't level or upright if it was turned after it was made.
                points += line_ends(lines[1])
                roles = "first", "second", "line", "line end", ""
        if texts:
            points.append(texts[0].position)
        roles = roles[: len(points)]
        text = " ".join(" ".join(text.text for text in texts).split())
        pen = replace(items[0].shapes[0].pen) if items and hasattr(items[0].shapes[0], "pen") else Pen()
        return Dimension(kind, named(roles, points), radius, text, pen, style=element.sort)

    def value(self, element):
        numbers = element.listed()
        value = self.document.elements.get(numbers[0]) if numbers else None
        return abs(value.reals(0, 1)[0]) if value and value.kind == raw.VALUE and len(value.data) >= 4 else None

    def point(self, element, _):
        return [Marker("point", [element.reals(0, 2)])], None

    def origin(self, element, _):
        x, y, cos, sin, _ = element.reals(0, 5)
        size = self.inch / 2
        return [Marker("origin", [(x, y), (x + cos * size, y + sin * size), (x - sin * size, y + cos * size)])], None

    def line(self, element, pen):
        start, end = line_ends(element)
        away = math.atan2(start[1] - end[1], start[0] - end[0]) if start != end else math.pi
        plain = replace(pen, dashes=(), on_paper=False)
        marks, ends = [], []
        for mark, tip, angle in ((element.start, start, away), (element.end, end, away + math.pi)):
            _, longer, strokes = looks.ENDS.get(mark, ("", 0, ()))
            marks += self.mark(strokes, tip, angle, plain)
            longer *= self.inch
            ends.append((tip[0] + longer * math.cos(angle), tip[1] + longer * math.sin(angle)))
        gaps = [
            end if mark == looks.GAP else tip
            for mark, tip, end in zip((element.start, element.end), (start, end), ends, strict=True)
        ]
        if ENDLESS in map(abs, element.reals(3, 2)):
            self.endless.add(element.number)
        shape = Line(gaps, pen, **self.ends(element))
        strokes = self.strokes(*ends, element.style, plain)
        if strokes or marks or ends != gaps:
            return [shape], [*(strokes or [Line(ends, plain)]), *marks]
        return [shape], None

    def ends(self, element):
        marks = element.start, element.end
        return {
            "ends": tuple(looks.ENDS[mark][0] if mark in looks.ENDS else "" for mark in marks),
            "end_sizes": tuple(looks.END_SIZES.get(mark, 0) * self.inch for mark in marks),
        }

    def mark(self, strokes, tip, angle, pen):
        """The strokes at the end of a line that goes this way."""
        found = []
        place = Place.at(tip, (self.inch, self.inch), angle)
        for stroke in strokes:
            if isinstance(stroke, float):
                found.append(Arc(tip, stroke * self.inch, 0, math.tau, pen))
            else:
                found.append(Line([place.point(point) for point in stroke], pen))
        return found

    def strokes(self, start, end, style, pen):
        """What a line looks like if it isn't solid."""
        long = math.dist(start, end)
        if style < looks.DASHED or style > looks.BREAK or not long:
            return None
        way = tuple((b - a) / long for a, b in zip(start, end, strict=True))

        def place(along, across=0):
            along, across = along * self.inch, across * self.inch
            return start[0] + way[0] * along - way[1] * across, start[1] + way[1] * along + way[0] * across

        if style == looks.BREAK:
            return [Line([place(*point) for point in looks.zigzags(long / self.inch)], pen)]
        parts = looks.dashes(long / self.inch, style)
        return [Lines([[place(a), place(b)] for a, b in parts], pen)]

    def circle(self, element, pen):
        x, y, radius, start, end = element.reals(0, 5)
        if radius < 0:
            raise FormatError(f"Micro CADAM's element {element.number} has no size")
        whole = abs(end - start) >= WHOLE
        shape = Arc((x, y), radius, start, start + math.tau if whole else end, pen, **self.ends(element))
        plain = replace(pen, dashes=(), on_paper=False)
        marks = []
        gap = [0, 0]
        for number, (mark, angle, way) in enumerate(((element.start, start, -1), (element.end, end, 1))):
            _, longer, strokes = looks.ENDS.get(mark, ("", 0, ()))
            tip = x + radius * math.cos(angle), y + radius * math.sin(angle)
            marks += self.mark(strokes, tip, angle + way * math.pi / 2, plain)
            if mark == looks.GAP and radius:
                gap[number] = -way * longer * self.inch / radius
        drawn = None
        if element.style in looks.DASHES and radius:
            size = radius / self.inch
            parts = looks.dashes((shape.end - shape.start) * size, element.style)
            drawn = [Arc((x, y), radius, start + a / size, start + b / size, plain) for a, b in parts]
        if any(gap):
            shape = replace(shape, start=shape.start - gap[0], end=shape.end - gap[1])
        if drawn or marks:
            return [shape], [*(drawn or [replace(shape, pen=plain)]), *marks]
        return [shape], None

    def curve(self, element, pen):
        return [curve(element, pen, self.document.elements)], None

    def multiline(self, element, pen):
        points = self.corners(element)
        if len(points) < 2:
            return [], None
        plain = replace(pen, dashes=(), on_paper=False)
        sides = [self.strokes(*side, element.style, plain) for side in itertools.pairwise(points)]
        drawn = [shape for side in sides for shape in side or []]
        return [Line(points, pen)], drawn or None

    def corners(self, element):
        """The points in a multiline or a box. A box ends where it starts, and may leave that out of how many it has."""
        count, *numbers = element.reals()
        more = element.kind == raw.SYMBOL
        if not 0 < count <= len(numbers) // 2:
            raise FormatError(f"Micro CADAM's element {element.number} is damaged")
        points = list(zip(numbers[::2], numbers[1::2], strict=False))[: int(count) + more]
        return points[:-1] if more and len(points) > 1 and points[0] == points[-1] else points

    def note(self, element, pen):
        return looks.Note(element).texts(pen), None

    def symbol(self, element, pen):
        plain = replace(pen, weight=1, dashes=(), on_paper=False)
        sort = element.sort
        if sort == TABLE:
            return self.ditto(element, pen)
        if sort == SECTION:
            return self.line(replace(element, style=0), plain)
        if sort == DOT:
            x, y, radius = element.reals(0, 3)
            shapes = [Arc((x, y), radius, 0, math.tau, plain)]
        elif sort == BOX:
            # The program only makes ones with four sides, but it knows what to do with others.
            shapes = [Line(self.corners(element), plain, True)]
        elif sort in (DELTA, RIVET, TRIANGLE):
            x, y, cos, sin, size = element.reals(0, 5)
            place = Place.at((x, y), (1, 1), math.atan2(sin, cos))
            if sort == RIVET:
                arm = size * RIVET_ARM * self.inch
                corners = [[(-arm, 0), (arm, 0)], [(0, -arm), (0, arm)]]
                shapes = [Lines([[place.point(point) for point in line] for line in corners], plain)]
            elif sort == TRIANGLE:
                corners = (0, 0), (size, 0), (size / 2, size * math.sqrt(3) / 2)
                shapes = [Line([place.point(point) for point in corners], plain, True)]
            else:
                shapes = [moved(shape, place, 1e-6) for shape in _delta(size, plain)]
        else:
            self.odd[f"symbol {sort}"] += 1
            return [], None
        fill = self.fill(element.style, plain.colour)
        edges = shapes if sort != DELTA else [_joined(shapes)]
        return shapes, [*shapes, Area(edges, fill)] if fill and sort != RIVET else None

    def fill(self, style, colour):
        if style == SOLID:
            return Fill(colour)
        return Fill(colour, rules=ruling.ruled([(HATCHING[style], self.spacing)])) if style in HATCHING else None

    def ditto(self, element, pen):
        x, y, cos, sin, scale = element.reals(0, 5)
        flipped, number = element.words(10, 2)
        place = Place.at((x, y), (scale, scale), math.atan2(sin, cos), flipped == 1)
        name = f"DETAIL {number}"
        if element.kind == raw.SYMBOL:
            number, name = self.library.get(number, (0, "SYMBOL"))
        symbol = self.symbols.get(number)
        colour = Colour(element.colour)
        reference = Reference(name, place, symbol and number, pen.colour)
        if not symbol:
            return [reference], None
        shapes, drawn = [reference], None
        colours, letters = self.contents(symbol)
        if element.colour != WHITE and colours or place.mirrored and letters:
            # Its own colour goes over the ones inside, and letters are never back to front.
            drawn = list(itertools.islice(self.placed(symbol, place, pen.colour, element.colour != WHITE), MOST_LOOPS))
        fill = self.fill(element.style, pen.colour if pen.colour.by else colour)
        if fill and self.filled < MOST_FILLED:
            parts = self.parts(symbol)
            self.filled += len(parts)
            edges = _loops([moved(part, place, 1e-6) for part in parts], 1e-4 * self.inch)
            if edges:
                area = Area(edges, fill)
                shapes.append(area)
                drawn = drawn and [*drawn, area]
        return shapes, drawn

    def contents(self, symbol):
        """Whether anything in a symbol has a colour of its own, and whether there are letters."""
        if symbol.id not in self.inner:
            self.inner[symbol.id] = False, False  # in case it's in itself
            colours = letters = False
            for child in symbol.children:
                for shape in child.shapes:
                    look = getattr(shape, "pen", None) or getattr(shape, "fill", None) or shape
                    colours |= not getattr(look, "colour", BY_SYMBOL).by
                    letters |= isinstance(shape, Text)
                    if isinstance(shape, Reference) and shape.target in self.symbols:
                        inside = self.contents(self.symbols[shape.target])
                        colours, letters = colours | inside[0], letters | inside[1]
            self.inner[symbol.id] = colours, letters
        return self.inner[symbol.id]

    def placed(self, symbol, place, colour, over, deep=0):
        """Everything in a symbol where a ditto puts it, in the ditto's colour if that goes over the others."""
        for child in symbol.children if deep < drawing.DEEPEST else []:
            if not child.visible:
                continue
            for shape in child.picture:
                if isinstance(shape, Reference) and shape.target in self.symbols:
                    own = shape.colour if not shape.colour.by and not over else colour
                    inner = self.symbols[shape.target]
                    yield from self.placed(inner, shape.place.inside(place), own, over, deep + 1)
                elif not isinstance(shape, Marker):
                    found = moved(shape, place, 1e-6)
                    if isinstance(shape, Text) and place.mirrored:
                        # It starts at the same place, but goes the way that people read.
                        found = replace(found, mirrored=False, slant=shape.slant)
                    yield _coloured(found, colour, over)

    def parts(self, symbol):
        """The lines and curves in a symbol and in the symbols that are in that."""
        if symbol.id not in self.known:
            found = self.known[symbol.id] = []
            for child in symbol.children:
                for shape in child.shapes if child.visible else []:
                    if isinstance(shape, Reference) and shape.target in self.symbols:
                        inner = self.known.get(shape.target)
                        inner = self.parts(self.symbols[shape.target]) if inner is None else inner
                        found += [moved(part, shape.place, 1e-6) for part in inner]
                    elif isinstance(shape, (Line, *CURVES)):
                        found.append(shape)
                if len(found) > MOST_LOOPS:
                    self.found.note("fill-lost: A detail with too much in it isn't filled")
                    found = []
                    break
            self.known[symbol.id] = found
        return self.known[symbol.id]


def _near(shape):
    """Whether all of its numbers are ones that can be drawn."""
    numbers = []
    if isinstance(shape, (Area, Lines)):
        return True  # it's made of others
    for name in ("points", "centre", "position", "start", "corner", "end", "radius", "radii", "height", "width"):
        value = getattr(shape, name, 0)
        for one in value if isinstance(value, (list, tuple)) else [value]:
            numbers += one if isinstance(one, tuple) else [one]
    if isinstance(shape, Reference):
        numbers += [*shape.place.origin, *shape.place.x]
    return all(abs(number) < FURTHEST for number in numbers)


def _box(shape):
    """Some points that show roughly how far a shape goes."""
    if isinstance(shape, Arc):
        (x, y), size = shape.centre, shape.radius
        return [(x - size, y - size), (x + size, y + size)]
    if isinstance(shape, Text):
        return [shape.position]
    if isinstance(shape, Reference):
        return [shape.place.origin[:2]]
    return getattr(shape, "places", [])


def _delta(size, pen):
    """A triangle with round corners and a round top."""
    top, start, end = DELTA_TOP
    x, y, corner = DELTA_CORNER
    turn = math.radians(20)
    parts = [
        Arc((0, 0), top * size, start, end, pen),
        Arc((-x * size, y * size), corner * size, math.pi - turn, 1.5 * math.pi, pen),
        Arc((x * size, y * size), corner * size, 1.5 * math.pi, math.tau + turn, pen),
    ]
    ends = [
        [(part.centre[0] + part.radius * math.cos(a), part.centre[1] + part.radius * math.sin(a)) for a in angles]
        for part in parts
        for angles in [(part.start, part.end)]
    ]
    left = Line([ends[0][1], ends[1][0]], pen)
    bottom = Line([ends[1][1], ends[2][0]], pen)
    right = Line([ends[2][1], ends[0][0]], pen)
    return [parts[0], left, parts[1], bottom, parts[2], right]


def _joined(shapes):
    return Outline(shapes, shapes[0].pen, True)


def _coloured(shape, colour, over):
    looks = ((name, getattr(shape, name, None)) for name in ("pen", "fill"))
    changes = {name: replace(look, colour=colour) for name, look in looks if look and (over or look.colour.by)}
    return replace(shape, **changes)


def _ends(shape):
    if isinstance(shape, Line):
        return shape.places[0], shape.places[-1]
    (x, y), radius = shape.centre[:2], shape.radius
    return tuple((x + radius * math.cos(angle), y + radius * math.sin(angle)) for angle in (shape.start, shape.end))


def _loops(shapes, close):
    """The closed edges that some lines and arcs make, if their ends are this close."""
    found, loose = [], {}
    for number, shape in enumerate(shapes):
        if not isinstance(shape, (Line, Arc)):
            shape = Line(flatten(shape, close), shape.pen)
        if isinstance(shape, Arc) and abs(shape.end - shape.start) >= WHOLE:
            found.append(shape)
        elif isinstance(shape, Line) and (shape.closed or math.dist(shape.places[0], shape.places[-1]) <= close):
            found.append(shape.places if shape.closed else shape.places[:-1])
        else:
            loose[number] = shape, _ends(shape)
    near = {}
    for number, (_, ends) in loose.items():
        for end in ends:
            near.setdefault(_square(end, close), []).append(number)

    def after(point):
        x, y = _square(point, close)
        for across, up in itertools.product((0, -1, 1), repeat=2):
            for number in near.get((x + across, y + up), ()):
                if number in loose and min(math.dist(point, end) for end in loose[number][1]) <= close:
                    return number
        return None

    while loose:
        number = next(iter(loose))
        shape, (start, at) = loose.pop(number)
        chain = [shape]
        while math.dist(start, at) > close and (number := after(at)) is not None:
            shape, ends = loose.pop(number)
            if math.dist(ends[0], at) > math.dist(ends[1], at):
                shape, ends = _back(shape), ends[::-1]
            chain.append(shape)
            at = ends[1]
        if len(chain) > 1 and math.dist(start, at) <= close:
            straight = all(isinstance(part, Line) for part in chain)
            found.append([point for part in chain for point in part.points[:-1]] if straight else _joined(chain))
    return found


def _square(point, close):
    return tuple(math.floor(value / (4 * close)) for value in point)


def _back(shape):
    """The same shape from its other end."""
    if isinstance(shape, Line):
        return replace(shape, points=shape.places[::-1])
    return replace(shape, start=shape.end, end=shape.start)
