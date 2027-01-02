"""Turns what's in a TurboCAD file into a general drawing."""

import itertools
import math
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.turbocad import dimensions, tables
from oldcad.formats.turbocad import document as raw
from oldcad.model import drawing
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import (
    BY_LAYER,
    BY_SYMBOL,
    Arc,
    Area,
    Bezier,
    BSpline,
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
from oldcad.model.shapes import named as named_points
from oldcad.shared import curves, geometry, hatching, looking, ruling

DRAW = 1  # a bit of a point: there's a line to it from the one before
HANDLE = 0x800  # and another: it's only there to be picked up
SHUT = 1  # a bit of whether a path is closed
CLOCKWISE = 1  # after the numbers of an arc
SMALL = 1e-9
FINENESS = 2000  # how many times smaller than a curve the errors of its lines are, for a pattern in it
BLACK = Colour(0, (0, 0, 0))
MAIN = 1  # the view that everything is in, if there are any
FRAMES = 2  # the one for the edges of windows, and for what's only on the paper
IN_MODEL = 0x40000000  # in the flags of something that windows can show

USUAL_VIEW = "View_0"


def convert(document, tolerant=False):
    try:
        converter = _Converter(document, tolerant)
        new = converter.drawing()
    except (AttributeError, IndexError, TypeError) as error:
        # The file says what type each value is, and these only happen with a wrong one.
        raise FormatError("A value is of the wrong type") from error
    new.problem = document.problem or converter.problem
    new.source = document
    return new


def words(data):
    return data.decode("cp1252", "replace") if isinstance(data, bytes) else ""


def colour(value):
    """The colour for a number, which has red in its lowest byte."""
    if value == tables.BY_BLOCK:
        return BY_SYMBOL
    if value < 0:
        return BY_LAYER
    return Colour(value & 0xFFFFFF, (value & 255, value >> 8 & 255, value >> 16 & 255))


def named(properties, key, default=None):
    return next((part[2] for part in properties if part[0] == key), default)


def _meets(points):
    """Whether a line ends where it starts. The last point can be a rounding away from it."""
    size = max(abs(value) for point in points for value in point)
    return math.dist(points[0], points[-1]) <= SMALL * size


def measured(kind, points):
    """The points of a dimension, and what each of them is."""
    places = [flat(place) for _, place in points]
    if kind == "linear" and len(places) == 6:
        return places, ("way", "first", "second", "line", "", "")
    if kind == "angle" and len(places) == 8:
        ends, arc, text = places[1:5], places[5], places[7]
        # The arc has two points that say where it is. If a line goes between them, it's more than half a turn, and
        # nothing here has a measurement for that between two lines.
        if all(_side(arc, *line) * _side(text, *line) >= 0 for line in (ends[::2], ends[1::2])):
            return [*ends, text], ("first", "second", "first end", "second end", "line")
        return [*ends, text], ("",) * 5
    places = [place for place, (bits, _) in zip(places, points, strict=True) if not (bits or 0) & HANDLE]
    if kind in ("radius", "diameter") and len(places) > 1:
        return places, ("centre", "edge", *[""] * (len(places) - 2))
    return places, ()


def _side(point, start, end):
    """More than 0 if a point is on the left of a line, and less if it's on the right."""
    return (end[0] - start[0]) * (point[1] - start[1]) - (end[1] - start[1]) * (point[0] - start[0])


def flat(point):
    """A point with a height only if it's not on the paper."""
    if not all(math.isfinite(value) and abs(value) < 1e30 for value in point):
        raise FormatError("A point isn't a number")
    return tuple(point[:2]) if len(point) == 2 or abs(point[2]) < SMALL else tuple(point)


class _Converter:
    def __init__(self, document, tolerant):
        self.document, self.tolerant = document, tolerant
        self.problem = ""
        self.numbers = itertools.count(1)
        self.names = {}  # from their numbers, for later versions
        for kind in (raw.LAYERS, raw.STYLES, raw.PATTERNS, raw.BLOCKS):
            self.names[kind] = dict(self.numbered(kind))
        settings = document.settings
        self.unit = tables.UNITS.get(settings.get(b"$LUNAME", b"in").strip().lower(), "")
        self.scale = self.first(settings.get(b"$LUFACTORS")) or 1  # how big things are on paper
        version = raw.VERSIONS.get(document.layout)
        self.new = drawing.Drawing(f"TurboCAD {version or ''}".strip(), [], self.unit)
        if version is None:
            self.new.note("file-info: The version isn't one that oldcad knows, so some things can be wrong")
        elif version not in ("3", "4"):
            self.new.note(f"file-info: oldcad knows version 4 of TurboCAD best, and this is from version {version}")
        if not self.unit:
            self.new.note("unit-info: The unit isn't one that oldcad knows")
        self.layers = {}
        self.layer_styles = {}
        self.styles = {
            self.plain(raw.STYLES, entry[0]): tuple(value for _, value in entry[2])
            for entry in document.entries(raw.STYLES)
        }
        self.patterns = {
            self.plain(raw.PATTERNS, entry[0]): (entry[1][2], entry[2]) for entry in document.entries(raw.PATTERNS)
        }
        self.blocks = {}
        self.windows = []
        self.depth = False

    def first(self, text):
        """The first of some numbers in a setting."""
        try:
            value = float((text or b"").split(b",")[0])
        except ValueError:
            return 0
        return value if math.isfinite(value) and value > 0 else 0

    def numbered(self, kind):
        for entry in self.document.entries(kind):
            for part in entry:
                if isinstance(part, tuple) and part[:2] == (raw.NAME, raw.NUMBERED):
                    yield part[2]

    def plain(self, kind, part):
        """The name in a table's entry."""
        return part[2][1] if part[1] == raw.NUMBERED else part[2]

    def name(self, item, key, kind, default):
        """A name that an object has, which later versions have as a number."""
        value = item.get(key, default)
        if isinstance(value, int):
            if value == 0x10000 + tables.OLD_BY_LAYER:
                return tables.STYLE_BY_LAYER
            return self.names[kind].get(value, default)
        return value

    # The drawing

    def drawing(self):
        document, new = self.document, self.new
        for entry in document.entries(raw.LAYERS):
            self.table_layer(entry)
        blocks = document.entries(raw.BLOCKS)
        for entry in blocks:
            name = self.plain(raw.BLOCKS, entry[0])
            self.blocks.setdefault(name, drawing.Object(next(self.numbers), "block", name=words(name)))
        self.bases = {}
        for entry in blocks:
            name = self.plain(raw.BLOCKS, entry[0])
            block = self.blocks[name]
            if block.source is None and entry[1]:
                [root] = entry[1][:1]
                block.source = root
                points = root.points
                self.bases[name] = flat(points[0][1]) if points else (0, 0)
        for block in self.blocks.values():
            if block.source is not None:
                block.children = self.objects(block.source.children, True)
                new.symbols.append(block)
        roots = document.entries(raw.MODEL)
        if roots:
            sheets = [item for root in document.entries(raw.DRAWING) for item in root.children]
            if sheets:
                new.note("place-lost: What's only on the paper is left out", count=len(sheets))
        for root in roots or document.entries(raw.DRAWING):
            new.objects += self.objects(root.children)
        self.show()
        for entry in document.entries(raw.VIEWS):
            name, box = self.plain(raw.VIEWS, entry[0]), entry[1][2]
            # The first is only a page, which the program makes for every drawing.
            if words(name) != USUAL_VIEW and isinstance(box, tuple) and len(box) == 4:
                looking.add(
                    new, words(name), (box[0], box[2], box[1], box[3]), view=MAIN if MAIN in new.views else None
                )
        return new

    def show(self):
        """Give the drawing its scale, or a sheet with windows if it has any of those."""
        new, scale = self.new, 1 / self.scale
        if not self.windows:
            for layer in new.layers.values():
                layer.scale = scale
            if self.depth:
                # The program shows everything from above.
                new.views[MAIN] = drawing.View("plan", unit=self.unit, scale=scale, ratio=scale, turn=Place())
                for item in new.objects:
                    item.view = MAIN
            return
        settings = self.document.settings
        size = tuple(self.first(settings.get(name)) / 10 for name in (b"$PAPERW", b"$PAPERH"))
        new.sheets = [drawing.Sheet("paper", size if all(size) else (279.4, 215.9), "mm")]
        turn = Place() if self.depth else None
        new.views[MAIN] = drawing.View("drawing", unit=self.unit, scale=scale, ratio=scale, turn=turn)
        new.views[FRAMES] = drawing.View("", unit=self.unit, scale=scale, ratio=scale, turn=turn)
        frames = {id(item) for item, _ in self.windows}
        for item in new.objects:
            on_paper = not item.source.get(raw.FLAGS, IN_MODEL) & IN_MODEL
            item.view = FRAMES if on_paper or id(item) in frames else MAIN  # as a window doesn't show the others
        shown = {}
        for entry in self.document.entries(raw.VIEWS):
            shown[self.plain(raw.VIEWS, entry[0])] = entry[1][2]
        for item, name in self.windows:
            box = shown.get(name)
            if not isinstance(box, tuple) or len(box) < 4 or not (box[0] < box[1] and box[2] < box[3]):
                new.note("building-info: A window has nothing in it, as the file doesn't say what it shows")
                continue
            xs, ys = zip(*(point[:2] for point in item.shapes[0].places), strict=True)
            wide, high = max(xs) - min(xs), max(ys) - min(ys)
            bigger = min(wide / (box[1] - box[0]), high / (box[3] - box[2]))
            if not bigger > 0:
                continue
            paper = UNITS.get(self.unit, 1) * self.scale
            new.views[max(new.views) + 1] = drawing.View(
                words(name),
                (wide / bigger, high / bigger),
                self.unit,
                scale / bigger,
                origin=(-box[0], -box[2]),
                corner=(min(xs) * paper, min(ys) * paper),
                ratio=scale / bigger,
                turn=turn,
                same_as=MAIN,
            )

    def table_layer(self, entry):
        """What the table says about a layer. What it doesn't say is the same as for the one before."""
        self.properties = {**getattr(self, "properties", {}), **{part[0]: part[2] for part in entry}}
        get = self.properties.get
        shown = bool(get(raw.VISIBLE, 1)) and not get(raw.FROZEN, 0)
        style = get(raw.LAYER_STYLE, tables.CONTINUOUS)
        style = self.names[raw.STYLES].get(style) if isinstance(style, int) else style
        ink = colour(get(raw.LAYER_COLOUR, 0))
        self.layer(self.plain(raw.LAYERS, entry[-1]), BLACK if ink.by else ink, shown, style)

    def layer(self, name, ink=BLACK, shown=True, style=tables.CONTINUOUS):
        """The number of a layer, which is made if there isn't one with that name."""
        if name not in self.layers:
            number = self.layers[name] = len(self.layers) + 1
            self.new.layers[number] = drawing.Layer(number, ink, words(name), shown, shown)
            self.layer_styles[name] = style
        return self.layers[name]

    def layer_name(self, item, inside=False):
        """None is for something in a block or a group that goes on the same layer as that."""
        name = self.name(item, raw.LAYER, raw.LAYERS, None if inside else tables.FIRST_LAYER)
        return tables.FIRST_LAYER if name is None and not inside else name

    # Objects

    def objects(self, items, inside=False):
        found = (self.object(item, inside) for item in items)
        return [item for item in found if item]

    def object(self, item, inside=False):
        """What an object is, or None if it's not something to draw."""
        kind = item.kind
        if kind in (raw.TOOL_DATA, raw.EXTENDED):
            return None
        name = self.layer_name(item, inside)
        new = drawing.Object(next(self.numbers), "", None if name is None else self.layer(name), source=item)
        note = words(item.get(raw.TEXT, b""))
        try:
            children = item.children
            if kind in (raw.GROUP, raw.BLOCK) or (kind == raw.PATH and self.is_group(item, children)):
                new.word, new.name = "group", note
                new.children = self.objects(children, True)
                return new
            makers = {
                raw.PATH: self.path_object,
                raw.CIRCLE: self.circle_object,
                raw.LETTERS: self.text_object,
                raw.INSERT: self.insert_object,
                raw.WINDOW: self.window_object,
            }
            if kind not in makers:
                self.new.note("object-lost: Some objects are left out, as they're of kinds that oldcad doesn't know")
                return None
            makers[kind](item, new)
            if kind != raw.LETTERS and new.word not in tables.DIMENSIONS.values() and note:
                new.attributes["note"] = drawing.Attribute(note)
        except (FormatError, OverflowError) as error:
            if not self.tolerant:
                raise FormatError(str(error)) from None
            self.problem = self.problem or str(error)
        return new

    def is_group(self, item, children):
        plain = any(child.kind not in (raw.TOOL_DATA, raw.EXTENDED) for child in children)
        return plain and not item.get(raw.TOOL) and len(item.points) < 2

    def path_object(self, item, new):
        tool = item.get(raw.TOOL)
        tool = tool if isinstance(tool, bytes) else None
        finished = [child for child in item.children if child.kind not in (raw.TOOL_DATA, raw.EXTENDED)]
        data = next((child.own(raw.DATA) for child in item.children if child.kind == raw.TOOL_DATA), None)
        values = raw.tool_values(data) if isinstance(data, bytes) else {}
        if tool in tables.DIMENSIONS:
            new.word = tables.DIMENSIONS[tool]
            points, roles = measured(new.word, item.points)
            text = words(item.get(raw.TEXT, b""))
            pen = self.pen(item) or Pen()
            new.shapes = [Dimension(new.word, named_points(roles, points), text=text, pen=pen, style=values)]
            new.drawn = self.finished(finished)
            if not finished and roles:
                font = item.get(raw.FONT, b"Times New Roman")
                font = words(font) if isinstance(font, bytes) else "Arial"
                new.drawn, new.worked_out = dimensions.picture(new.shapes[0], values, pen, font), True
            return
        if tool == tables.CURVE:
            new.word = "curve"
            new.shapes = self.curve(item, values)
            if new.shapes:
                new.drawn = self.finished(finished) if finished else None
                new.exact = True
                self.invisible(item, new)
                return
        elif tool == tables.SPOT:
            kind = values.get(tables.SPOT_KIND, 0)
            name = tables.SPOTS[kind] if 0 <= kind < len(tables.SPOTS) else tables.SPOTS[0]
            new.word = "point"
            new.shapes = [Marker(name, [flat(place) for _, place in item.points[:1]])]
            new.drawn = self.finished(finished)
            return
        elif tool == tables.DOUBLE and finished:
            new.word = "double line"
            new.shapes = self.finished(finished) or self.double(item, values.get(tables.DISTANCE, 0))
            return
        points = item.points
        new.word = "line" if len(points) == 2 else "polygon" if item.get(raw.CLOSED, 0) & SHUT else "polyline"
        if self.layer_name(item) == tables.GUIDES and len(points) == 2:
            new.word = "guide line"
            new.shapes = [Marker("guide line", [flat(place) for _, place in points])]
            new.drawn, new.worked_out = self.guide([flat(place) for _, place in points], self.pen(item)), True
            return
        if not points and finished:
            # Something that a tool of a later version made.
            new.word, new.shapes = "other", self.finished(finished)
            return
        edges = self.runs(item)
        if finished and not item.get(raw.TOOL):
            new.shapes = self.finished(finished)
        self.fill(item, new, edges, finished)
        self.invisible(item, new)

    def invisible(self, item, new):
        if not self.pen(item) and not any(isinstance(shape, Area) for shape in new.shapes):
            new.visible = False

    def finished(self, items):
        """The shapes for what a tool has drawn."""
        found = []
        for item in items:
            made = drawing.Object(0, "")
            if item.kind == raw.CIRCLE:
                self.circle_object(item, made)
            elif item.kind == raw.LETTERS:
                self.text_object(item, made)
            elif item.kind == raw.PATH:
                inside = [child for child in item.children if child.kind not in (raw.TOOL_DATA, raw.EXTENDED)]
                found += self.finished(inside)
                self.fill(item, made, self.runs(item), [])
                self.invisible(item, made)
            if made.visible:
                found += made.picture
        return found

    def double(self, item, apart):
        """Both sides of a double line, as the program doesn't always keep them."""
        found, closed = [], item.get(raw.CLOSED, 0) & SHUT
        for run in self.runs(item) if math.isfinite(apart) else []:
            run = [point[:2] for point, _ in itertools.groupby([*run, run[0]] if closed else run)]
            if len(run) < 2:
                continue
            for distance in (apart / 2, -apart / 2):
                if closed and len(run) > 3:
                    found.append(geometry.offset([run[-2], *run, run[1]], distance)[1:-1])
                else:
                    found.append(geometry.offset(run, distance))
        return [Lines(found, self.pen(item) or Pen())] if found else []

    def guide(self, points, pen):
        """A line without ends, across the paper."""
        settings = self.document.settings
        size = [
            (self.first(settings.get(name)) or 2794) / 10 / UNITS.get(self.unit, 1) / self.scale
            for name in (b"$PAPERW", b"$PAPERH")
        ]
        (ax, ay), (bx, by) = points[0][:2], points[1][:2]
        length = math.dist((ax, ay), (bx, by))
        self.new.note("line-changed: Guide lines have no ends, and are only drawn across the paper")
        if not length or not pen:
            return []
        far = 2 * (sum(size) + abs(ax) + abs(ay)) / length
        ends = [(ax + (bx - ax) * side, ay + (by - ay) * side) for side in (-far, far)]
        return [Line(line, pen) for line in geometry.clip_line(ends, (0, 0, *size))]

    def runs(self, item):
        """The lines of a path, each of them a list of points."""
        found = []
        for kind, place in item.points:
            if kind is not None and kind & HANDLE:
                continue
            place = flat(place)
            self.depth |= len(place) == 3
            if not found or (kind is not None and not kind & DRAW):
                found.append([place])
            else:
                found[-1].append(place)
        return [run for run in found if len(run) > 1] or found[:1]

    def fill(self, item, new, edges, finished):
        """Add a line or an area to an object, given its edges: lists of points, or curves."""
        closed = bool(item.get(raw.CLOSED, 0) & SHUT)
        pen = self.pen(item)
        area = self.area(item, edges, pen, closed) if edges else None
        if area is None:
            new.shapes += self.lines(edges, pen or Pen(), closed)
            return
        shapes, families = area
        new.shapes += shapes
        if families is None:
            return
        outline = self.lines(edges, pen, closed) if pen else []
        if finished:
            new.drawn = self.finished(finished) + outline
            return
        corners = [self.flattened(edge) for edge in edges]
        lines = hatching.strokes(corners, families, bool(item.get(raw.FILL_BITS, 0) & tables.WINDINGS))
        if lines is None:
            self.new.note("fill-lost: A pattern is too fine to draw")
            lines = []
        new.drawn = [Lines(lines, Pen(colour=self.fill_colour(item))), *outline] if lines else outline
        new.worked_out = True

    def flattened(self, edge):
        if isinstance(edge, list):
            return [point[:2] for point in edge]
        rough = curves.flatten(edge, math.inf)
        size = max((math.dist(rough[0], point) for point in rough), default=0) or 1
        return [point[:2] for point in curves.flatten(edge, size / FINENESS)]

    def lines(self, edges, pen, closed):
        if any(not isinstance(edge, list) for edge in edges):
            return [replace(edge, pen=pen) for edge in edges]
        if len(edges) > 1:
            return [Lines(edges, pen)]
        found = []
        for edge in edges:
            joined = closed and len(edge) > 2
            points = edge[:-1] if joined and len(edge) > 3 and _meets(edge) else edge
            found.append(Line(points * 2 if len(points) == 1 else points, pen, joined))
        return found

    def area(self, item, edges, pen, closed):
        """The shapes for the fill of something, and the sets of lines in it if it has a pattern. Or None."""
        name = self.name(item, raw.FILL, raw.PATTERNS, tables.NO_FILL)
        if name == tables.NO_FILL or not name:
            return None
        if name != tables.SOLID and name not in self.patterns:
            self.new.note("fill-lost: Some areas aren't filled, as their patterns aren't in the file")
            return None
        ink, bits = self.fill_colour(item), item.get(raw.FILL_BITS, 0)
        more = {
            "rule": "windings" if bits & tables.WINDINGS else "overlaps",
            "open": not closed and all(isinstance(edge, list) for edge in edges),
        }
        loops = [
            edge[:-1] if closed and isinstance(edge, list) and len(edge) > 3 and _meets(edge) else edge
            for edge in edges
        ]
        kind, value = self.patterns.get(name, (tables.WINDOWS, None))
        if name == tables.SOLID:
            return [Area(loops, Fill(ink), pen, **more)], None
        if kind == tables.WINDOWS and value[1] < len(tables.WINDOWS_ANGLES) and value[1] >= 0:
            lines = tuple(
                (math.radians(angle), tables.WINDOWS_STEP / (1 if angle in (0, 90) else math.sqrt(2)))
                for angle in tables.WINDOWS_ANGLES[value[1]]
            )
            return [Area(loops, Fill(ink, rules=ruling.ruled(lines)), pen, **more)], None
        if kind != tables.FAMILIES or not isinstance(value, list):
            self.new.note("fill-lost: Some areas aren't filled, as they have a picture for a pattern")
            return None
        families = self.families(item, value)
        rules = tuple(hatching.rule_of(family) for family in families if family.step[1])
        shapes = (
            [Area(loops, Fill(ink, rules=rules), pen, **more)]
            if rules
            else self.lines(edges, pen, closed)
            if pen
            else []
        )
        return shapes, families

    def families(self, item, lines):
        """The sets of lines in the pattern of an object, where they are in the drawing."""
        turn, size, bits = item.get(raw.FILL_ANGLE, 0), item.get(raw.FILL_SCALE, 1), item.get(raw.FILL_BITS, 0)
        x = y = 0
        if bits & tables.FROM_BOX:
            box = item.own(raw.BOX)
            left, bottom = (box[0], box[2]) if box else (0, 0)
            x, y = left + item.get(raw.FILL_X, 0), bottom + item.get(raw.FILL_Y, 0)
        found = []
        for more in (0, math.pi / 2) if bits & tables.CROSSED else (0,):
            cos, sin = math.cos(turn + more), math.sin(turn + more)
            # The turn is about 0,0, so it moves the corner that they start from too.
            left, bottom = x * cos - y * sin, x * sin + y * cos
            for line in lines:
                numbers = [value for _, value in line]
                angle, across, up, along, apart = numbers[:5]
                dashes = tuple(value * size for value in numbers[6:-1])
                across, up = across * size, up * size
                start = left + across * cos - up * sin, bottom + across * sin + up * cos
                values = (angle, *start, along, apart, size, *dashes)
                if not all(map(math.isfinite, values)):
                    raise FormatError("A pattern has something that isn't a number")
                found.append(hatching.Family(angle + turn + more, start, (along * size, apart * size), dashes))
        return found

    def fill_colour(self, item):
        value = item.get(raw.FILL_COLOUR, 0)
        return self.colour(item) if value == tables.LIKE_PEN else colour(value)

    def colour(self, item):
        return colour(item.get(raw.COLOUR, tables.BY_LAYER))

    def pen(self, item):
        """The pen for an object, or None if it hasn't got one."""
        style = self.name(item, raw.STYLE, raw.STYLES, tables.STYLE_BY_LAYER)
        if style == tables.STYLE_BY_LAYER:
            style = self.layer_styles.get(self.layer_name(item), tables.CONTINUOUS)
        if style == tables.INVISIBLE:
            return None
        width, size = item.get(raw.WIDTH, 0), item.get(raw.DASHES, 1)
        if not (math.isfinite(width) and math.isfinite(size)):
            raise FormatError("The width of a line isn't a number")
        dashes = tuple(length * abs(size) for length in tables.dashes(self.styles.get(style, ())))
        on_paper = item.get(raw.SPACE, 0) == tables.ON_PAPER
        if on_paper:
            width, dashes = width * tables.INCH, tuple(length * tables.INCH for length in dashes)
        weight = 1
        return Pen(weight, width=abs(width), dashes=dashes, on_paper=on_paper, colour=self.colour(item))

    # Round things

    def circle_object(self, item, new):
        edge = self.conic(item)
        new.word = "circle" if isinstance(edge, Arc) else "ellipse"
        if isinstance(edge, (Arc, Ellipse)) and abs(edge.end - edge.start) < math.tau - SMALL:
            new.word = "arc" if isinstance(edge, Arc) else "elliptical arc"
        self.fill(item, new, [edge], [])
        self.invisible(item, new)

    def conic(self, item):
        points = [flat(place) for _, place in item.points[:4]]
        if len(points) < 4:
            raise FormatError("A circle has too few points")
        self.depth |= any(len(point) == 3 for point in points)
        centre, *ends = points
        heights = [(*point, 0)[2] for point in points]
        if max(heights) - min(heights) > SMALL * (1 + max(map(abs, heights))):
            return self.tilted(points)
        u, end, v = ((point[0] - centre[0], point[1] - centre[1]) for point in ends)
        cross = u[0] * v[1] - u[1] * v[0]
        size = math.hypot(*u) * math.hypot(*v)
        if abs(cross) <= SMALL * size:
            return Line([ends[0], centre], Pen())
        # How far round the end is, on the way from the first point to the last.
        across, up = (end[0] * v[1] - end[1] * v[0]) / cross, (u[0] * end[1] - u[1] * end[0]) / cross
        turn = math.atan2(up, across) % math.tau
        turn = math.tau if turn < 1e-7 or turn > math.tau - 1e-7 else turn
        way = math.copysign(1, cross)
        if math.isclose(math.hypot(*u), math.hypot(*v), rel_tol=1e-7) and abs(u[0] * v[0] + u[1] * v[1]) < 1e-7 * size:
            start = 0 if turn == math.tau else math.atan2(u[1], u[0])
            return Arc(centre, math.hypot(*u), start, start + way * turn, Pen())
        place = Place((*centre, 0)[:3], (*u, 0), (*v, 0))
        circle = curves.moved(Arc((0, 0), 1, 0, turn, Pen()), place, 0)
        return replace(circle, centre=centre)

    def tilted(self, points):
        """A circle that isn't level, as lines."""
        centre, start, end, quarter = ((*point, 0)[:3] for point in points)
        u, v, w = (tuple(a - b for a, b in zip(point, centre, strict=True)) for point in (start, quarter, end))
        turn = math.atan2(sum(a * b for a, b in zip(v, w, strict=True)), sum(a * b for a, b in zip(u, w, strict=True)))
        turn = turn % math.tau if turn % math.tau > 1e-7 else math.tau
        place = Place(centre, u, v)
        size = max(math.hypot(*u), math.hypot(*v), SMALL)
        return curves.moved(Arc((0, 0), 1, 0, turn, Pen()), place, size / FINENESS)

    # Curves

    def curve(self, item, values):
        """The curve that some points control."""
        points = [flat(place) for _, place in item.points]
        closed, pen = item.get(raw.CLOSED, 0) & SHUT, self.pen(item) or Pen()
        if len({len(point) for point in points}) > 1:
            points = [(*point, 0)[:3] for point in points]
        self.depth |= any(len(point) == 3 for point in points)
        kind = values.get(tables.CURVE_KIND, tables.B_SPLINE)
        if len(points) < 3:
            return []
        if kind == tables.BEZIER and len(points) % 3 == 1:
            edge = Bezier(points, pen)
        elif kind != tables.B_SPLINE:
            return []
        elif closed:
            loop = points[:-1] if _meets(points) else points
            edge = BSpline([loop[-1], *loop, *loop[:2]], pen)
        else:
            before, after = (
                tuple(2 * p - q for p, q in zip(a, b, strict=True))
                for a, b in ((points[0], points[1]), (points[-1], points[-2]))
            )
            edge = BSpline([before, *points, after], pen)
        made = drawing.Object(0, "")
        self.fill(item, made, [Outline([edge], pen, True)] if closed else [edge], [])
        return made.shapes

    # Texts, blocks and windows

    def text_object(self, item, new):
        new.word = "text"
        text = item.get(raw.LONG_TEXT) or item.get(raw.TEXT, b"")
        text = words(text).replace("\r\n", "\n").replace("\r", "\n")
        points = [flat(place) for _, place in item.points]
        bits, ink = item.get(raw.TEXT_BITS, 0), self.colour(item)
        new.visible = not bits & tables.HIDDEN
        if len(points) < 5:
            raise FormatError("A text has too few points")
        self.depth |= any(len(point) == 3 for point in points)
        top_left, low_left, _, top_right = points[1:5]
        up = top_left[0] - low_left[0], top_left[1] - low_left[1]
        along = top_right[0] - top_left[0], top_right[1] - top_left[1]
        if up[1] * along[0] - up[0] * along[1] < 0:
            # Its letters are never back to front.
            low_left = points[3]
            along = -along[0], -along[1]
        rows = text.count("\n") + 1
        # The box is around all of its lines.
        height, wide = math.hypot(*up) / rows, math.hypot(*along)
        box = item.own(raw.BOX)
        if box and abs(along[1]) <= SMALL * wide and 0 < box[1] - box[0] < 1e30:
            # The points are only right until the font is changed.
            wide = box[1] - box[0]
        if not text.strip() or not height:
            return
        name = words(item.get(raw.FONT, b"Times New Roman")) or "Times New Roman"
        font = tables.font(name)
        name += " Italic" * bool(bits & tables.ITALIC)
        align = tables.ALIGNS[item.get(raw.ALIGN, 0) & 3 if item.get(raw.ALIGN, 0) & 3 < 3 else 0]
        shift = tables.ALIGNS.index(align) / 2 * wide
        size = height / font.cell
        angle = math.atan2(along[1], along[0])
        x, y = shift, font.below * size + (rows - 1) * height
        cos, sin = math.cos(angle), math.sin(angle)
        place = low_left[0] + x * cos - y * sin, low_left[1] + x * sin + y * cos, *low_left[2:]
        pen = Pen(colour=ink)
        made = Text(
            place,
            text.upper() if bits & tables.CAPITALS else text,
            name,
            size * font.capital,
            size * font.letter,
            angle,
            align=align,
            line_spacing=font.cell / font.capital,
            underlined=bool(bits & tables.UNDERLINED),
            bold=bool(bits & tables.BOLD),
            pen=pen,
            length=wide,
        )
        new.shapes = [made]
        if bits & tables.STRUCK:
            for down in (row * height - tables.STRIKE * size for row in range(rows)):
                ends = [(across * cos + down * sin, across * sin - down * cos) for across in (-shift, wide - shift)]
                new.shapes.append(Line([(place[0] + a, place[1] + b) for a, b in ends], pen))
        if bits & tables.BOXED:
            new.shapes.append(Line(points[1:5], pen, True))
        if item.get(raw.MODE) == tables.OUTLINES:
            letters = [child for child in item.children if child.kind == raw.PATH]
            if letters:
                new.drawn = self.finished(letters)

    def insert_object(self, item, new):
        new.word = "block"
        name = item.own(raw.DATA)
        name = name[0] if isinstance(name, tuple) else name
        points = [(*flat(place), 0)[:3] for _, place in item.points]
        if len(points) < 3:
            raise FormatError("A block has too few points")
        x, y = (tuple(a - b for a, b in zip(point, points[0], strict=True)) for point in points[1:3])
        z = tuple(a - b for a, b in zip(points[3], points[0], strict=True)) if len(points) > 3 else (0, 0, 1)
        base = (*self.bases.get(name, (0, 0)), 0)[:3]
        origin = tuple(
            o - base[0] * a - base[1] * b - base[2] * c for o, a, b, c in zip(points[0], x, y, z, strict=True)
        )
        origin = tuple(0 if index == 2 and abs(value) < SMALL else value for index, value in enumerate(origin))
        place = Place(origin, x, y, z)
        self.depth |= not place.flat
        block = self.blocks.get(name)
        target = block.id if block and block.source is not None else None
        new.shapes = [Reference(words(name), place, target, self.colour(item))]

    def window_object(self, item, new):
        new.word = "view window"
        points = [flat(place)[:2] for _, place in item.points]
        if len(points) < 4:
            raise FormatError("A window has too few points")
        new.shapes = self.lines([points], self.pen(item) or Pen(), True)
        new.visible = self.pen(item) is not None
        name = item.own(raw.DATA)
        self.windows.append((new, name[0] if isinstance(name, tuple) else name))
