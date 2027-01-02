"""Turns what's in a WinRail file into a general drawing."""

import itertools
import math
from dataclasses import dataclass, replace

from oldcad.errors import FormatError
from oldcad.formats.winrail import document as raw
from oldcad.formats.winrail import rounds, tables
from oldcad.model import drawing
from oldcad.model.shapes import (
    Arc,
    Area,
    Colour,
    Dimension,
    Fill,
    Line,
    Lines,
    Outline,
    Pen,
    Picture,
    Place,
    Text,
    named,
)

PROGRAM = "WinRail"
KINDS = {
    raw.HOUSE: "structure",
    raw.TRACK: "track",
    raw.FLEX: "easement",
    raw.FLEX_ARC: "flexible track",
    raw.FLEX_LINE: "flexible track",
    raw.TEXT: "text",
    raw.WIRE: "line",
    raw.PICTURE: "picture",
    raw.DIMENSION: "dimension",
    raw.RAMP: "ramp",
}
GROUND = "ground"
FLAT = 1e-6  # millimetres between heights that are the same
NEAR = 1  # millimetre from a track to where its connector is
PIECE = math.radians(5)  # of a curve that goes up
APART = 12  # places along a flexible track, to have a smooth line
MOST_PIECES = 720  # in a curve
MOST_SLEEPERS = 20000  # under one track
CIRCLE = 0, math.tau


@dataclass(frozen=True)
class Style:
    """Of a dimension."""

    flipped: bool = False  # its letters are upside down


def convert(document):
    return _Converter(document).run()


def colour_of(stored):
    return Colour(rgb=tables.rgb(stored))


def arc_of(stroke):
    """The centre of something round, and the angles of its start and end."""
    if stroke.kind == raw.CIRCLE:
        return stroke.start, *CIRCLE
    side = math.copysign(math.pi / 2, stroke.sweep)
    to_centre = stroke.heading + side
    x, y = stroke.start
    centre = x + stroke.radius * math.cos(to_centre), y + stroke.radius * math.sin(to_centre)
    sweep = max(-math.tau, min(math.tau, stroke.sweep))
    return centre, to_centre + math.pi, to_centre + math.pi + sweep


def text_of(number):
    """A height as the program writes it, in whole millimetres if it's that."""
    return f"{number:.1f}".removesuffix(".0")


class _Converter:
    def __init__(self, document):
        self.document = document
        settings = document.settings
        self.display = settings[raw.DISPLAY]
        self.full = self.display == raw.FULL
        self.fills = self.full and bool(settings[raw.FILLED])

    def run(self):
        document = self.document
        self.new = drawing.Drawing(PROGRAM, [], "mm", source=document, problem=document.problem)
        for number, element in enumerate(document.elements, 1):
            try:
                self.new.objects.append(self.object(number, element))
            except (FormatError, OverflowError):
                self.new.problem = self.new.problem or raw.DAMAGED
        self.groups()
        self.layers()
        ground = document.ground
        if ground and any(map(any, ground.heights)):
            shapes = rounds.ground(ground)
            number = len(document.elements) + 1
            self.new.objects.insert(0, drawing.Object(number, GROUND, 0, shapes=shapes, drawn=[], source=ground))
        return self.new

    def layers(self):
        used = {item.layer for item in self.new.objects} | {0}
        names = [name.decode("cp1252", "replace") for name in self.document.names]
        named = {number for number, name in enumerate(names) if name not in ("", f"{number:03}")}
        hidden = {number for number in range(raw.LAYERS) if not self.document.shows(number)}
        for number in sorted(used | named):
            name = names[number] if number < len(names) else ""
            shown = number not in hidden
            layer = drawing.Layer(number, Colour(rgb=tables.BLACK), name, shown, shown, scale=tables.ZOOM)
            self.new.layers[number] = layer

    def groups(self):
        members = {}
        for item in self.new.objects:
            for group in item.source.groups:
                members.setdefault(group, []).append(item.id)
        self.new.groups = [drawing.Group(str(number), found) for number, found in members.items()]

    def object(self, number, element):
        item = drawing.Object(number, KINDS.get(element.kind, "unknown"), element.layer, source=element)
        item.name = element.name.text.strip()
        self.attributes(item, element)
        if element.problem:
            self.new.note("file-lost: Something damaged was left out")
            return item
        if element.kind not in KINDS:
            self.new.note("object-lost: Something of a kind that oldcad doesn't know only has its lines")
        self.at = element.at
        self.pen = Pen(width=element.width, colour=colour_of(element.colour))
        if element.kind == raw.TEXT:
            item.shapes = self.text(element)
        elif element.kind == raw.DIMENSION:
            self.dimension(item, element)
        elif element.kind == raw.PICTURE:
            picture = self.picture(element)
            item.shapes, item.drawn = [picture], [picture, replace(picture.frame, pen=self.pen)]
        elif element.kind in raw.TRACKS:
            self.track(item, element, number - 1)
        else:
            self.lines(item, element)
        self.labels(item, element)
        return item

    def attributes(self, item, element):
        def put(name, value, kind="", unit=""):
            if value:
                item.attributes[name] = drawing.Attribute(value, kind, unit)

        put("colour" if element.kind == raw.WIRE else "article", element.article.text.strip())
        put("price", element.price, "price")
        put("in a pack", element.pack if element.pack != 1 else 0)
        put("height", element.height, "length", "mm")
        put("fixed", not element.loose)
        heights = [connector.height for connector in element.connectors]
        put("heights", tuple(heights) if any(heights) else ())

    def point(self, place):
        return self.at[0] + place[0], self.at[1] + place[1]

    # Lines and areas.

    def lines(self, item, element):
        """A structure, a ramp or some lines. The solids that it's built from don't show on the plan."""
        edges = self.strokes(element.strokes, self.pen)
        pads = []
        if element.pad > 0:
            ends = {place: None for stroke in element.strokes for place in (stroke.start, stroke.end)}
            pads = [self.disc(place, element.pad, self.pen.colour) for place in ends]
        patches = [self.patch(patch) for patch in element.patches]
        item.shapes = [*patches, *edges, *pads]
        shown = [*(patches if self.fills and element.filled and edges else ()), *edges, *pads]
        solids = rounds.solids(element.solids, (*self.at, element.height))
        if solids or len(shown) != len(item.shapes):
            item.shapes += solids
            item.drawn = shown

    def strokes(self, strokes, pen):
        """Lines and curves, with the ones that follow on from each other joined."""
        found, row = [], []
        for stroke in strokes:
            if stroke.kind in (raw.LINE, raw.TRACK_LINE):
                if row and math.dist(row[-1], stroke.start) > FLAT:
                    found.append(row)
                    row = []
                row = [*row, stroke.end] if row else [stroke.start, stroke.end]
                continue
            if row:
                found.append(row)
                row = []
            found.append(stroke)
        if row:
            found.append(row)
        return [self.row(one, pen) if isinstance(one, list) else self.arc(one, 0, pen) for one in found]

    def row(self, places, pen):
        closed = len(places) > 3 and math.dist(places[0], places[-1]) <= FLAT
        return Line([self.point(place) for place in (places[:-1] if closed else places)], pen, closed)

    def arc(self, stroke, side, pen):
        """A curve, or one that runs beside it on the left."""
        centre, start, end = arc_of(stroke)
        radius = abs(stroke.radius - (side if stroke.sweep > 0 else -side))
        return Arc(self.point(centre), radius, start, end, pen)

    def disc(self, place, radius, colour):
        return Area([Arc(self.point(place), radius, *CIRCLE, Pen())], Fill(colour))

    def patch(self, patch):
        if patch.radius:
            return self.disc(patch.points[0], patch.radius, colour_of(patch.colour))
        return Area([[self.point(place) for place in patch.points]], Fill(colour_of(patch.colour)))

    # Tracks.

    def track(self, item, element, number):
        """A track as the program shows it, which can be one line, both sides of it, or its bed with sleepers and rails."""
        pen = self.pen
        plain = [stroke for stroke in element.strokes if stroke.kind not in (raw.TRACK_LINE, raw.TRACK_ARC)]
        ways = [stroke for stroke in element.strokes if stroke.kind in (raw.TRACK_LINE, raw.TRACK_ARC)]
        course = _thinned(element) if len(element.course) > 1 else []
        drawn = self.strokes(plain, pen)
        wide = element.wide or tables.WIDE
        wides = [stroke.wide or wide for stroke in ways]
        if self.fills and element.filled and element.bed is not None:
            fill = Fill(colour_of(element.bed))
            drawn += [Area([self.bed(stroke, across)], fill) for stroke, across in zip(ways, wides, strict=True)]
            if course:
                sides = [_beside(course, side * wide / 2) for side in (1, -1)]
                drawn.append(Area([[self.point(place) for place in (*sides[0], *sides[1][::-1])]], fill))
        if self.full and element.sleepers is not None:
            colour = colour_of(element.sleepers)
            for stroke, across in zip(ways, wides, strict=True):
                drawn += self.sleepers(_along(stroke), across, colour)
            drawn += self.sleepers(course, wide, colour)
        sides = [0] if self.display == raw.ONE_LINE else [0.5, -0.5]
        sides += [tables.RAILS, -tables.RAILS] if self.full and element.sleepers is not None else []
        for side in sides:
            drawn += [self.rail(stroke, side * across, pen) for stroke, across in zip(ways, wides, strict=True)]
            if course:
                drawn.append(self.row(_beside(course, side * wide), pen))
        item.shapes = [*drawn, *self.ends(element, number)]

    def rail(self, stroke, side, pen):
        """A line beside the middle of a track, on its left if `side` is more than 0."""
        if stroke.kind == raw.TRACK_ARC:
            return self.arc(stroke, side, pen)
        return self.row(_beside([stroke.start, stroke.end], side), pen)

    def bed(self, stroke, wide):
        one, other = (self.rail(stroke, side * wide / 2, Pen()) for side in (1, -1))
        if isinstance(one, Line):
            return [*one.points, *other.points[::-1]]
        back = Arc(other.centre, other.radius, other.end, other.start, Pen())
        ends = [(_on(one, one.end), _on(other, other.end)), (_on(other, other.start), _on(one, one.start))]
        return Outline([one, Line(list(ends[0]), Pen()), back, Line(list(ends[1]), Pen())], Pen(), True)

    def sleepers(self, places, wide, colour):
        """The sleepers along a row of places."""
        length = sum(itertools.starmap(math.dist, itertools.pairwise(places)))
        if not 0 < length < MOST_SLEEPERS * tables.SLEEPER_STEP:
            return []
        reach, half = wide * tables.SLEEPERS, tables.SLEEPER / 2
        found, gone, after = [], 0, tables.SLEEPER
        for a, b in itertools.pairwise(places):
            step = math.dist(a, b)
            while step and after <= min(gone + step, length - half):
                x, y = ((q - p) / step for p, q in zip(a, b, strict=True))
                middle = a[0] + x * (after - gone), a[1] + y * (after - gone)
                corners = [(-half, -reach), (half, -reach), (half, reach), (-half, reach)]
                points = [
                    self.point((middle[0] + x * along - y * up, middle[1] + y * along + x * up))
                    for along, up in corners
                ]
                found.append(Area([points], Fill(colour)))
                after += tables.SLEEPER_STEP
            gone += step
        return found

    def ends(self, element, number):
        """The line across each end of a track, and the sign where two of them are joined."""
        pen, found = self.pen, []
        for connector in element.connectors:
            across = self.tick(element, connector)
            if across:
                x, y = connector.at
                up = -math.sin(connector.heading) * across, math.cos(connector.heading) * across
                ends = [(x - up[0], y - up[1]), (x + up[0], y + up[1])]
                found.append(Line([self.point(place) for place in ends], pen))
            # Both tracks say that they're joined, and the sign is on top of the second one.
            if 0 <= connector.element < number:
                found += self.joint(connector, element.wide)
        return found

    def tick(self, element, connector):
        """How far the line across an end goes to each side, or 0 if it has none."""
        for stroke in element.strokes:
            for bit, place in ((1, stroke.start), (2, stroke.end)):
                if math.dist(place, connector.at) < NEAR and stroke.kind in (raw.TRACK_LINE, raw.TRACK_ARC):
                    return stroke.across if stroke.ticks & bit else 0
        return tables.TICK if element.course else 0

    def joint(self, connector, wide):
        size, pen = max(tables.LEAST_JOINT, wide / 3), self.pen
        x, y = self.point(connector.at)
        if not connector.cut:
            edge = Arc((x, y), size, *CIRCLE, pen)
            return [Area([edge], Fill(Colour(rgb=tables.WHITE)), pen)]
        if connector.cut == 1:
            ends = [[(x - size, y - size), (x + size, y + size)], [(x - size, y + size), (x + size, y - size)]]
            return [Lines(ends, pen)]
        # One of the rails is cut, and the sign points to one side or the other.
        up = size if connector.cut == 2 else -size
        corners = [(x - size, y - up), (x + size, y - up), (x, y + up)]
        return [Area([corners], Fill(Colour(rgb=tables.WHITE)), pen)]

    # Texts.

    def text(self, element):
        font = element.font
        if not element.text.strip() or not font.height:
            return []
        size = abs(font.height)
        bold = font.weight >= tables.BOLD
        angle = -math.radians(font.angle / 10)
        down = size * tables.ABOVE
        corner = element.at[0] + math.sin(angle) * down, element.at[1] - math.cos(angle) * down
        words = element.text.replace("\r\n", "\n")
        name = font.name + " Italic" * font.italic
        narrow = tables.TIMES if any(word in font.name.lower() for word in tables.SERIFS) else 1
        length = max(tables.width(line, bold) for line in words.split("\n")) * size * narrow
        return [
            Text(
                corner,
                words,
                name,
                size * tables.CAPITAL,
                size * tables.LETTER,
                angle,
                slant=tables.SLANT if font.italic else 0,
                line_spacing=tables.STEP / tables.CAPITAL,
                underlined=font.underlined,
                bold=bold,
                pen=Pen(colour=colour_of(element.text_colour)),
                length=length,
            )
        ]

    def label(self, place, words):
        """A label below a place, which is always as big on the screen."""
        size = tables.LABEL
        place = place[0], place[1] - size * tables.ABOVE * tables.ZOOM
        pen = Pen(colour=Colour(rgb=tables.BLACK))
        look = {"pen": pen, "on_paper": True, "length": size * tables.width(words)}
        return Text(place, words, "Arial", size * tables.CAPITAL, size * tables.LETTER, **look)

    def labels(self, item, element):
        """The article numbers, descriptions and heights, for what shows those."""
        settings = self.document.settings
        found = []
        box = _box(item.picture)
        article = element.article.text
        if settings[raw.SHORT]:
            article = article.partition("-")[2] or article
        for on, label, words in (
            (settings[raw.NUMBERS], element.article, article),
            (settings[raw.NAMES], element.name, element.name.text),
        ):
            if on and label.shown and words.strip() and box:
                x, down = label.place
                found.append(self.label((box[0] + x, box[1] - down), words))
        if settings[raw.HEIGHTS] and element.heights.shown:
            x, down = element.heights.place
            for connector in element.connectors:
                left, up = self.point(connector.at)
                low = up - element.wide / 2 - down
                found.append(self.label((left + x, low), text_of(connector.height)))
        if item.drawn is None:
            item.shapes += found
        else:
            item.drawn += found

    def dimension(self, item, element):
        ends = [(self.point(stroke.start), self.point(stroke.end)) for stroke in element.strokes[:1]]
        if not ends:
            return
        a, b = ends[0]
        item.shapes = [Dimension("aligned", named(("first", "second"), [a, b]), pen=self.pen)]
        item.shapes[0].style = Style(element.flipped)
        item.drawn, item.worked_out = draw_dimension(a, b, element.flipped, self.pen), True

    def picture(self, element):
        """A picture from its top left corner, whose height is less than 0."""
        wide, high = element.size
        x, y = self.point((0, high))
        return Picture(Place((x, y, 0), (wide, 0, 0), (0, -high, 0)), element.picture, element.picture_name)


def draw_dimension(a, b, flipped, pen):
    """A line with a short one across each end, and its length on its left. The letters can be upside down there.

    The program puts that line a bit to the right of the places that it measures.
    """
    length = math.dist(a, b)
    angle = math.atan2(b[1] - a[1], b[0] - a[0])
    left = -math.sin(angle), math.cos(angle)

    def beside(place, away):
        return tuple(value + away * tables.ZOOM * part for value, part in zip(place, left, strict=True))

    ends = [beside(end, -tables.ASIDE) for end in (a, b)]
    lines = [ends, *([beside(end, -tables.END), beside(end, tables.END)] for end in ends)]
    words, size = f"{length:.1f} mm", tables.LABEL
    middle = tuple((p + q) / 2 for p, q in zip(a, b, strict=True))
    away = tables.ABOVE_LINE + (size * tables.CAPITAL if flipped else 0)
    look = {"align": "centre", "pen": pen, "on_paper": True, "length": size * tables.width(words)}
    angle += math.pi if flipped else 0
    text = Text(beside(middle, away), words, "Arial", size * tables.CAPITAL, size * tables.LETTER, angle, **look)
    return [Lines(lines, pen), text]


def _on(arc, angle):
    return arc.centre[0] + arc.radius * math.cos(angle), arc.centre[1] + arc.radius * math.sin(angle)


def _along(stroke):
    """Places along the middle of a track."""
    if stroke.kind != raw.TRACK_ARC:
        return [stroke.start, stroke.end]
    (x, y), start, end = arc_of(stroke)
    pieces = min(MOST_PIECES, max(1, math.ceil(abs(end - start) / PIECE)))
    angles = (start + (end - start) * piece / pieces for piece in range(pieces + 1))
    return [(x + stroke.radius * math.cos(angle), y + stroke.radius * math.sin(angle)) for angle in angles]


def _thinned(element):
    """Some of the places along a flexible track, as they're in whole millimetres and only one apart."""
    course = element.course
    if len(element.connectors) == 2:
        course = [element.connectors[0].at, *course[APART // 2 : -APART // 2], element.connectors[1].at]
    return [*course[:-1:APART], course[-1]]


def _beside(places, side):
    """A row of places moved to the left, or to the right for less than 0."""
    found = []
    for number, (x, y) in enumerate(places):
        before, after = places[max(0, number - 1)], places[min(len(places) - 1, number + 1)]
        length = math.dist(before, after) or 1
        found.append((x - (after[1] - before[1]) / length * side, y + (after[0] - before[0]) / length * side))
    return found


def _box(shapes):
    """The left and the bottom of some flat shapes."""
    points = []
    for shape in shapes:
        if isinstance(shape, Area):
            inside = [Line(edge, Pen()) if isinstance(edge, list) else edge for edge in shape.boundaries]
            left = _box(inside)
            points += [left] if left else []
        elif isinstance(shape, Outline):
            left = _box(shape.parts)
            points += [left] if left else []
        elif isinstance(shape, Arc):
            turn = shape.end - shape.start
            angles = [shape.start + turn * part / 64 for part in range(65)]
            points += [_on(shape, angle) for angle in angles]
        elif isinstance(shape, Lines):
            points += itertools.chain(*shape.lines)
        elif isinstance(shape, Line):
            points += shape.places
    return (min(point[0] for point in points), min(point[1] for point in points)) if points else None
