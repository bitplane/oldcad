"""Turns a general drawing into a MicroCAD diagram.

One that came from there keeps its settings, and whatever hasn't changed keeps its record. Everything in a
diagram is at a whole number of dots, so a new one is at a size where that's fine enough and it still fits.
"""

import itertools
import math
from collections import Counter
from dataclasses import dataclass, replace

from oldcad.errors import FormatError
from oldcad.formats.microcad import document as raw
from oldcad.formats.microcad import letters, own, tables
from oldcad.formats.microcad.convert import PROGRAM, SLICES, UNDER, UNITS, convert, facing
from oldcad.formats.microcad.document import Document, Record, View
from oldcad.model.drawing import UNITS as LENGTHS
from oldcad.model.shapes import Arc, Area, Dimension, Ellipse, Line, Marker, Outline, Pen, Place, Text
from oldcad.model.solids import Mesh
from oldcad.shared import curves, geometry, native, ruling
from oldcad.shared.extent import millimetre, points_of
from oldcad.shared.facing import three_quarter, way_to_face
from oldcad.shared.lettering import KNOWN
from oldcad.shared.simplify import Limits, at_real_size, nearest_style, simplify

MOST_RECORDS = (raw.MOST_BYTES - 3) // raw.RECORD.size
MOST_LETTERS = raw.MOST_LETTERS - 2  # with a 0 after each text. The program stops for good if there are more
LETTERS = 200  # in one text
WIDTH, HEIGHT = 560, 450  # dots of the screen that there are between the icons and the edges
MOST_ZOOM = 3
ROOM = 1.05  # around a drawing
FEWEST = 200  # dots across that a drawing can be before the numbers are too coarse
LEAST = 20  # the same, if every place is at a whole number of them
USUAL = 1500  # dots across, for a drawing that isn't at its real size
FURTHEST = 32000  # that a number can be from 0
DEEPEST = 2000  # dots from the screen. The program goes wrong past 2048
FAR = 15  # how far away a new drawing with depth is seen from, which is as far as there is
MOST_RULED = 40  # lines in an area that can't be filled
SOLID = 0.95  # how much of an area has to be covered for it to be solid
SHADES = 17, 18, 20, 21, 22  # patterns of dots that are only lighter or darker
CLOSE = 1e-3
SIZED = "line", "rectangle", "box"  # the kinds of object that can have sizes on them

LIMITS = Limits(
    program=PROGRAM,
    unit="",
    says_unit=False,
    shapes=(Line, Arc, Ellipse, Area, Text, Marker, Mesh),
    styles=None,
    first_layer=0,
    layers=65536,  # which only matter for their colours
    layer_name=0,
    hides_layers=False,
    text=LETTERS,
    letters="cp437",
    turned_text=False,
    wide_lines=True,
    heights=True,
    ends=True,
    holes=True,
    areas_on_top=True,
    keeps=lambda thing: (
        isinstance(thing.style, own.Ours) and thing.style.fits(thing)
        if isinstance(thing, Dimension)
        else isinstance(thing, Outline) and _slice_of(thing) is not None
    ),
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    source = original.source if isinstance(original.source, Document) and not original.source.problem else None
    before = convert(original.source) if isinstance(original.source, Document) else None
    original = native.given_back(original, Document)
    if before == original:
        return original.source.to_bytes(), []
    looks = [
        (drawing.program, drawing.unit, drawing.paper, drawing.palette, drawing.views, drawing.colour_order)
        for drawing in (before, original)
        if drawing
    ]
    if source and looks[0] != looks[1]:
        source = None
    same = _unchanged(before, original) if source else {}
    sized, objects = set(), original.objects
    if source and source.view.units:
        # The program works out the sizes of what has changed.
        objects = [_unsized(item, sized) if item.id not in same else item for item in objects]
    unit = "in" if original.unit in ("in", "ft") else "mm" if original.unit in LENGTHS else ""
    limits = LIMITS if source else replace(LIMITS, unit=unit)
    # The groups are done here, and so is the order of the colours if it's the program's own.
    order = [] if original.program == PROGRAM else original.colour_order
    plain = replace(original, objects=objects, groups=[], colour_order=order)
    real, screen, notes = at_real_size(plain), None, []
    if own.has_any(real) and (not source or source.view.units):
        # What the program writes beside a line depends on how big everything else is.
        trial = _Writer(original, simplify(real, limits, same=same), source, same, sized)
        screen, notes = trial.screen, trial.notes
        if screen.step == UNITS.get(screen.view.units, ("", 1))[1]:
            real = own.remade(real, same, screen, limits.unit or original.unit)
    new = simplify(real, limits, same=same)
    new.notes += notes
    return _Writer(original, new, source, same, sized, screen).run().to_bytes(), new.notes


def _unchanged(before, original):
    """The records of the objects that are as they were in the file, by the numbers of the objects."""
    were = {item.id: item for item in before.objects}
    same = {item.id: were[item.id].source for item in original.objects if were.get(item.id) == item}
    now = _numbered(original)
    for group in before.groups:
        whole = all(number in same and now.get(number) == same[number].group for number in group.members)
        if not whole:
            # They turn about the middle of the whole group, so none of them can stay as it was.
            same = {key: record for key, record in same.items() if key not in group.members or not record.turned}
    return same


def _numbered(drawing):
    """The number of the group that each object is in."""
    found = {}
    names = {group.name for group in drawing.groups}
    spare = (number for number in range(1, 256) if f"GROUP{number}" not in names)
    for group in drawing.groups:
        plain = group.name.removeprefix("GROUP")
        ours = group.name.startswith("GROUP") and plain.isascii() and plain.isdigit() and 0 < int(plain) < 256
        number = int(plain) if ours else next(spare, 0)
        for member in group.members:
            found.setdefault(member, number)
    return found


def _unsized(item, sized):
    sizes = [child for child in item.children if child.word == "dimension"]
    if item.word not in SIZED or item.place or not sizes:
        return item
    sized.add(item.id)
    return replace(item, children=[child for child in item.children if child.word != "dimension"])


def _slice_of(shape):
    """The number of a part of a circle that's drawn as an area, or None."""
    if not isinstance(shape, Outline) or len(shape.parts) != 2 or not isinstance(arc := shape.parts[0], Arc):
        return None
    number, back = _slice(arc.start, arc.end), shape.parts[1]
    if not number or not isinstance(back, Line) or len(back.points) != (2 if number <= 4 else 3):
        return None
    centred = len(back.points) == 2 or math.dist(back.points[1][:2], arc.centre[:2]) < CLOSE * arc.radius
    return number if centred else None


def _slice(start, end):
    """The number of the part of a circle between two angles, or None if there isn't one."""
    start, end = sorted((start, end))
    if end - start >= math.tau - CLOSE:
        return 0
    for number, (first, last) in enumerate(SLICES):
        near = abs(math.remainder(start - first * math.pi / 2, math.tau)) < CLOSE
        if near and abs(end - start - (last - first) * math.pi / 2) < CLOSE:
            return number
    return None


def _angles(place):
    """The tilt, roll and spin of a turn, in degrees."""
    x, y, z = place.x, place.y, place.z
    turns = math.atan2(-y[2], y[1]), math.asin(max(-1, min(1, -y[0]))), math.atan2(z[0], x[0])
    return [round(math.degrees(turn)) % 360 for turn in turns]


def _only_turns(place):
    axes = place.x, place.y, place.z
    lengths = [
        sum(a * b for a, b in zip(*pair, strict=True)) for pair in itertools.combinations_with_replacement(axes, 2)
    ]
    return all(math.isclose(a, b, abs_tol=CLOSE) for a, b in zip(lengths, (1, 0, 0, 1, 0, 1), strict=True))


def _corners(shape):
    """The points that show how far a shape goes, all with heights."""
    points = points_of(shape)
    more = getattr(shape, "centre", ())[2:]
    return [(*point[:2], *(point[2:] or more or (0,))) for point in points if all(map(math.isfinite, point))]


@dataclass
class _Screen:
    """Where things go in the diagram."""

    view: View
    step: float  # how long a dot is
    move: tuple = (0, 0, 0)  # what's added to every place first
    furthest: float = 0  # that something was from where it should be

    @property
    def dot(self):
        """How long one is on the screen, when it's zoomed out."""
        return self.step * 2.0**self.view.zoom

    def put(self, point):
        exact = [(value + move) / self.step for value, move in zip((*point, 0)[:3], self.move, strict=True)]
        x, y, z = map(round, exact)
        self.furthest = max(self.furthest, math.dist(exact, (x, y, z)))
        (across, high), (left, up, _) = tables.MIDDLE, self.view.shift
        found = x + across + left, high + up - y, -z
        if max(map(abs, found)) > FURTHEST:
            raise FormatError(f"Something is too far away for {PROGRAM}")
        return found


class _Writer:
    def __init__(self, original, new, source, same, sized, screen=None):
        self.original, self.new, self.source, self.same, self.sized = original, new, source, same, sized
        self.numbers = _numbered(original)
        self.letters = source.letters if source else b""
        before = len(new.notes)
        if screen:
            self.screen = screen
        elif source:
            self.screen = _Screen(source.view, UNITS.get(source.view.units, ("", 1))[1])
        else:
            self.screen = self.fit()
        self.notes = new.notes[before:]  # what it says about the screen
        if not self.screen.view.units and own.has_any(new):
            self.screen = replace(self.screen, view=replace(self.screen.view, units=raw.WHOLE))
        self.millimetre = millimetre(new)

    def run(self):
        made = []
        for item in self.new.objects:
            group = self.numbers.get(item.id, 0)
            if item.id in self.same:
                record = self.same[item.id]
                made.append((None, record if record.group == group else replace(record, group=group)))
                continue
            for shape in item.shapes:
                for place, (rgb, record) in enumerate(self.shape(shape, item.layer)):
                    record.group = group
                    plain = record.kind in (raw.LINE, raw.RECTANGLE, raw.BOX) and item.id not in self.sized
                    measured = isinstance(shape, Dimension) and not place
                    if self.screen.view.units and plain and not measured:
                        record.slice = raw.NO_SIZES
                    made.append((rgb, record))
        if set(self.numbers) - {item.id for item in self.new.objects}:
            self.new.note("group-changed: Some of a group isn't in it any more")
        records = self.coloured(made)
        if self.source:
            records = self.with_the_rest(records)
        if len(records) > MOST_RECORDS:
            raise FormatError(f"{PROGRAM} can only have {MOST_RECORDS} objects, and this needs {len(records)}")
        records = self.lettered(records)
        if self.screen.furthest > CLOSE:
            self.new.note("place-changed: Things moved to the nearest dot", self.screen.furthest * self.screen.step)
        view = self.screen.view
        if view.current >= len(records) * raw.RECORD.size:
            view = replace(view, current=0)
        return Document(view, records, self.letters)

    def with_the_rest(self, records):
        """The records with those that aren't objects, in the places that they had."""
        places = {id(record): place for place, record in enumerate(self.source.records)}
        rest = [(place, record) for place, record in enumerate(self.source.records) if record.kind not in raw.SHAPES]
        found = []
        for record in records:
            while rest and rest[0][0] < places.get(id(record), 0):
                found.append(rest.pop(0)[1])
            found.append(record)
        return found + [record for _, record in rest]

    # The whole screen.

    def fit(self):
        """How big a new drawing is, where it goes and which way it's turned."""
        points = [point for item in self.new.objects for shape in item.shapes for point in _corners(shape)]
        points = points or [(0, 0, 0)]
        deep = any(point[2] for point in points)
        turn, looks = self.facing() if deep else (Place(), {})
        turn, eye = replace(turn, eye=None), turn.eye
        low, high = ([way(values) for values in zip(*points, strict=True)] for way in (min, max))
        middle = tuple((a + b) / 2 for a, b in zip(low, high, strict=True))
        seen = [turn.point([a - b for a, b in zip(point, middle, strict=True)]) for point in points]
        around = [2 * max(abs(point[axis]) for point in seen) * ROOM for axis in (0, 1)]
        around = [max(size, b - a) for size, a, b in zip(around, low, high, strict=False)]
        depth = max(abs(value) for value in (*(point[2] for point in seen), high[2] - middle[2]))

        def fits(step, zoom=MOST_ZOOM):
            room = step * 2**zoom
            return around[0] <= WIDTH * room and around[1] <= HEIGHT * room and depth <= DEEPEST * step

        real = [(raw.SIXTEENTHS, 1 / 16), (raw.FEET, 1)] if self.new.unit == "in" else [(raw.TENTHS, 0.1), (raw.OFF, 1)]
        size = max(*around, depth)
        # The bigger dots will do if everything is at a whole number of them.
        even = (way for way in reversed(real) if _whole(points, way[1]) and (not size or size >= LEAST * way[1]))
        fine = (way for way in real if size >= FEWEST * way[1])
        found = next((way for way in itertools.chain(even, fine) if fits(way[1])), None)
        if found is None:
            found = raw.OFF, _round_size(size / USUAL)
            self.new.note(
                "scale-changed: It isn't at its real size, so that it fits on the screen and isn't too coarse"
            )
        units, step = found
        if eye:
            looks["distance"] = min(FAR, max(0, round(math.log2(max(1, eye[2] / step / tables.EYE)))))
        move = (0, 0, 0)
        zoom = next((zoom for zoom in range(MOST_ZOOM + 1) if fits(step, zoom)), MOST_ZOOM)
        where = [turn.point(point) for point in points]
        sides = [max(abs(point[axis]) for point in where) for axis in (0, 1)]
        here = next(
            (
                there
                for there in range(zoom, min(zoom + 1, MOST_ZOOM) + 1)
                if all(2 * side <= size * step * 2**there for side, size in zip(sides, (WIDTH, HEIGHT), strict=True))
            ),
            None,
        )
        if here is None or max(abs(point[2]) for point in points) > DEEPEST * step:
            move = tuple(-round(value / step) * step for value in middle)
            self.new.note("place-changed: It was moved to the middle of the screen")
        else:
            zoom = here
        return _Screen(View(units=units, zoom=zoom, mixes=0, **looks), step, move)

    def facing(self):
        """How to turn a drawing with depth to look at it, and the settings that do that."""
        views = self.original.views
        turn = next((view.turn for view in views.values() if view.turn and view.open), None)
        turn = turn or way_to_face(self.original, list(self.original.walk())) or three_quarter()
        for projection in (raw.ORTHOGRAPHIC, raw.ISOMETRIC):
            other = facing(View(projection=projection), 1)
            if (other.x, other.y, other.z) == (turn.x, turn.y, turn.z):
                return other, {"projection": projection}
        if not _only_turns(turn):
            self.new.note("place-changed: It's seen from another side")
            turn = three_quarter()
        tilt, roll, spin = _angles(turn)
        return replace(turn, origin=(0, 0, 0)), {"tilt": tilt, "roll": roll, "spin": spin, "distance": FAR}

    def coloured(self, made):
        """The records with the number of the nearest colour that there is."""
        count = Counter(rgb for rgb, _ in made if rgb)
        extra = []
        if self.source:
            known = list(self.original.palette)
        else:
            most = {rgb for rgb, _ in count.most_common(raw.COLOURS)}
            known = [rgb for rgb in count if rgb in most]
            registers, extra = _registers(self.original.paper, known)
            self.screen.view = replace(self.screen.view, registers=registers)
        numbers = {}
        for rgb in count:
            numbers[rgb] = min(range(len(known)), key=lambda place: math.dist(known[place], rgb))
            if known[numbers[rgb]] != rgb:
                self.new.note(f"colour-changed: {PROGRAM} only has four colours, so some became the nearest one")
        for rgb, record in made:
            if rgb:
                record.colour = numbers[rgb]
        return extra + [record for _, record in made]

    def lettered(self, records):
        """The records with places for the letters of their texts, which are as they are in a new one until now."""
        whole = self.letters + b"".join(self.said(record) for record in records if record.kind == raw.TEXT)
        if len(whole) > MOST_LETTERS:
            old, self.letters = self.letters, b""
        else:
            old = None
        found = []
        for record in records:
            if record.kind != raw.TEXT or isinstance(record.end[2], int) and old is None:
                found.append(record)
                continue
            said = self.said(record)
            if isinstance(record.end[2], int):
                end = old.index(0, record.end[2])
                said = old[record.end[2] : end + 1]
            if len(self.letters) + len(said) > MOST_LETTERS:
                self.new.note(f"text-lost: Some text was left out, as there's only room for {MOST_LETTERS} letters")
                continue
            found.append(replace(record, end=(*record.end[:2], len(self.letters))))
            self.letters += said
        return found

    @staticmethod
    def said(record):
        """The letters of a new text, which has them in place of the number that says where they are."""
        return record.end[2] if isinstance(record.end[2], bytes) else b""

    # Shapes.

    def rgb(self, look, layer):
        return tuple(self.new.rgb(look.colour, layer) or self.clearest())

    def clearest(self):
        paper = self.original.paper
        return max(((0, 0, 0), (255, 255, 255)), key=lambda rgb: math.dist(rgb, paper))

    def shape(self, shape, layer):
        """The records of a shape, each with its colour."""
        if isinstance(shape, Marker):
            if shape.kind != "point":
                self.new.note("marker-lost: A mark for the screen was left out")
                return []
            layers = self.new.layers
            rgb = layers[layer].colour.rgb if layer in layers and self.original.program != PROGRAM else None
            place = self.screen.put(shape.places[0])
            return [(rgb or self.clearest(), Record(raw.POINT, start=place, end=place))]
        if isinstance(shape, Area):
            return self.area(shape, layer)
        if isinstance(shape, Dimension):
            return self.shape(Line(shape.places, shape.pen, ends=("arrow", "arrow")), layer)
        pen = shape.pen
        if isinstance(shape, Mesh):
            if shape.fill:
                self.new.note(f"fill-lost: {PROGRAM} doesn't fill solids")
            look = pen or shape.fill
            if look is None:
                return []
            return [(self.rgb(look, layer), record) for record in self.mesh(shape)]
        if pen.width and not isinstance(shape, Text):
            self.new.note("width-changed: Wide lines are thin")
        rgb = self.rgb(pen, layer)
        if isinstance(shape, Text):
            return [(rgb, record) for record in self.text(shape)]
        if isinstance(shape, Line):
            return [(rgb, record) for record in self.line(shape)]
        return [(rgb, record) for record in self.curve(shape)]

    def style(self, pen):
        """The mode of the nearest line style."""
        if not any(pen.dashes):
            return 0
        dots = tuple(length / self.screen.dot for length in pen.dashes)
        near = nearest_style(dots, tables.DASHES, sized=True)
        scale = sum(dots) / sum(near)
        if len(near) != len(dots) or any(abs(a - b * scale) > 0.1 * scale for a, b in zip(dots, near, strict=True)):
            self.new.note("dash-changed: A line has the nearest style there is")
        return tables.DASHES.index(near) * 2 - 1

    def line(self, shape):
        mode, points = self.style(shape.pen), [self.screen.put(point) for point in shape.places]
        points = [point for point, _ in itertools.groupby(points)]
        closed = shape.closed or len(points) > 3 and points[0] == points[-1]
        if closed and points[0] == points[-1]:
            points.pop()
        if closed and _is_rectangle(points) and not any(shape.ends):
            return [Record(raw.RECTANGLE, start=points[0], end=points[2], mode=mode)]
        if len(points) < 2:
            return [Record(raw.POINT, start=point, end=point) for point in points]
        if closed and len(points) > 2:
            points.append(points[0])
        found = [Record(raw.LINE, start=a, end=b, mode=mode) for a, b in itertools.pairwise(points)]
        ends = found[0], found[-1]
        for place, (name, size) in enumerate(zip(shape.ends, shape.end_sizes, strict=True)):
            if name:
                found += self.arrow(ends[place], place, size, name)
        return found

    def arrow(self, record, last, size, name):
        """Puts an arrow on a line, or gives the lines of one if it's at an angle."""
        tip, tail = (record.end, record.start) if last else (record.start, record.end)
        if name != "arrow":
            self.new.note("line-changed: The end of a line is a plain arrow")
        across, down = tail[0] - tip[0], tail[1] - tip[1]
        if tip[2] != tail[2] or not (across or down):
            self.new.note("line-lost: An arrow was left out")
            return []
        if not across or not down:
            # The tip is at the right or the top if the rest is to the left or below.
            record.mode |= raw.RIGHT if across < 0 or down > 0 else raw.LEFT
            return []
        length = size / self.screen.step if size else 8 * 2**self.screen.view.zoom
        way = math.atan2(down, across)
        found = []
        for turn in (-0.4, 0.4):
            end = [round(tip[0] + length * math.cos(way + turn)), round(tip[1] + length * math.sin(way + turn)), tip[2]]
            found.append(Record(raw.LINE, start=tip, end=tuple(end)))
        return found

    def round_part(self, shape):
        """The middle, radii and part of something round that the program has, or None."""
        if isinstance(shape, Arc):
            radii, angle = (shape.radius, shape.radius), 0
        else:
            radii, angle = shape.radii, shape.angle
        quarters = round(angle / (math.pi / 2))
        whole = abs(shape.end - shape.start) >= math.tau - CLOSE
        if abs(angle - quarters * math.pi / 2) > CLOSE and not (whole and math.isclose(*radii)):
            return None
        number = _slice(shape.start + quarters * math.pi / 2, shape.end + quarters * math.pi / 2)
        return None if number is None else (shape.centre, radii[:: -1 if quarters % 2 else 1], number)

    def oval(self, centre, radii, number, mode=0):
        """The record of something round, which is as wide as it's high if it was before."""
        (x, y), more = centre[:2], centre[2:]
        left, top, deep = self.screen.put((x - radii[0], y + radii[1], *more))
        wide, high = (round(2 * radius / self.screen.step) for radius in radii)
        if not wide or not high:
            return None
        return Record(
            raw.ELLIPSE, start=(left, top, deep), end=(left + wide, top + high, deep), slice=number, mode=mode
        )

    def curve(self, shape):
        if isinstance(shape, (Arc, Ellipse)):
            if any(getattr(shape, "ends", ())):
                self.new.note("line-lost: An arrow was left out")
            if (part := self.round_part(shape)) and (record := self.oval(*part)):
                if any(shape.pen.dashes):
                    self.new.note("dash-lost: Circles and ellipses don't have dashes")
                return [record]
        self.new.note("curve-changed: A curve became short lines", self.screen.dot / 2)
        return self.line(Line(curves.flatten(shape, self.screen.dot / 2), shape.pen))

    def mesh(self, shape):
        mode = self.style(shape.pen) if shape.pen else 0
        points = [self.screen.put(point) for point in shape.places]
        ends = [sorted(set(values)) for values in zip(*points, strict=True)]
        edges = [[self.screen.put(point) for point in edge] for edge in shape.edges]
        apart = [sum(p != q for p, q in zip(*edge, strict=True)) for edge in edges]
        if [len(values) for values in ends] == [2, 2, 2] and len(set(points)) == 8 and apart == [1] * 12:
            low, high = zip(*ends, strict=True)
            return [Record(raw.BOX, start=low, end=high, mode=mode)]
        if len(points) > 4:
            self.new.note("solid-changed: A solid became the lines of its edges")
        return [Record(raw.LINE, start=a, end=b, mode=mode) for a, b in edges if a != b]

    def text(self, shape):
        said = shape.text.rstrip()
        code = said.encode("cp437", "replace").replace(b"\0", b" ")
        if not said:
            return []
        dot = self.screen.dot
        tall = {name: KNOWN[name].height * dot for name in (letters.SMALL, letters.LARGE)}
        name = min(tall, key=lambda name: abs(math.log(tall[name] / shape.height)) if shape.height > 0 else 0)
        if not said.isascii():
            name = letters.LARGE
        if not math.isclose(tall[name], shape.height, rel_tol=0.1):
            self.new.note("text-changed: A text has the nearest size there is")
        back = {"left": 0, "centre": 0.5, "right": 1}[shape.align] * KNOWN[name].starts(said)[1] * dot
        (x, y), more = shape.position[:2], shape.position[2:]
        start = self.screen.put((x - back, y + UNDER * dot, *more))
        # The number that says where the letters are comes later, in their place.
        end = 0, 0, code + b"\0"
        return [Record(raw.TEXT, start=start, end=end, mode=raw.LARGE if name == letters.LARGE else 0)]

    # Areas.

    def pattern(self, fill):
        """The mode of the nearest pattern."""
        if fill.cover >= SOLID and not fill.dots or fill.dots and all(row == 255 for row in fill.dots):
            return raw.SOLID
        known = tables.patterns(self.source) if self.source else tables.PATTERNS
        found = [
            (rows.translate(way), number << 3 | mode)
            for number, rows in enumerate(known)
            if number
            for way, mode in ((None, 0), (tables.OPPOSITE, raw.SOLID))
        ]
        if fill.dots:
            exact = next((mode for rows, mode in found if tuple(rows) == tuple(fill.dots)), None)
            if exact is not None:
                return exact
        self.new.note("fill-changed: An area has the nearest pattern there is")
        cover = 0.5 if fill.shade else fill.cover
        shades = [pair for pair in found if pair[1] >> 3 in SHADES]
        return min(shades, key=lambda pair: abs(sum(row.bit_count() for row in pair[0]) / 64 - cover))[1]

    def area(self, shape, layer):
        fill, pen = shape.fill, shape.pen
        rgb = self.rgb(fill, layer)
        edge = shape.boundaries[0] if len(shape.boundaries) == 1 else None
        hatched = ruling.is_ruled(fill)
        if fill.back:
            self.new.note("fill-lost: What's behind a pattern was left out")
        record, lined = None, False
        if edge is not None and not hatched:
            record = self.filled(edge)
        if record is None:
            return self.ruled(shape, layer, rgb)
        record.mode = self.pattern(fill)
        view = self.screen.view
        if view.projection == raw.ISOMETRIC or view.tilt or view.roll or view.spin:
            self.new.note("fill-lost: Areas aren't filled while the diagram is turned")
        if pen and record.kind == raw.RECTANGLE and self.rgb(pen, layer) == rgb and not any(pen.dashes):
            record.mode |= raw.OUTLINED
            lined = True
        solid = record.mode == raw.SOLID and pen and self.rgb(pen, layer) == rgb
        found = [(rgb, record)]
        return found if lined or solid or not pen else found + self.edges(shape, layer)

    def filled(self, edge):
        """The record of a rectangle or something round that the program can fill, or None."""
        if number := _slice_of(edge):
            arc = edge.parts[0]
            return self.oval(arc.centre, (arc.radius, arc.radius), number)
        if isinstance(edge, (Arc, Ellipse)):
            part = self.round_part(edge)
            return self.oval(*part) if part and part[2] == 0 and math.isclose(*part[1]) else None
        points = edge if isinstance(edge, list) else edge.points if isinstance(edge, Line) else []
        points = [point for point, _ in itertools.groupby(map(self.screen.put, points))]
        if len(points) > 4 and points[0] == points[-1]:
            points.pop()
        return Record(raw.RECTANGLE, start=points[0], end=points[2]) if _is_rectangle(points) else None

    def edges(self, shape, layer):
        """The lines round an area."""
        found = []
        for edge in shape.boundaries:
            line = Line(edge, shape.pen, not shape.open) if isinstance(edge, list) else replace(edge, pen=shape.pen)
            for part in line.parts if isinstance(line, Outline) else [line]:
                found += self.shape(replace(part, pen=shape.pen), layer)
        return found

    def ruled(self, shape, layer, rgb):
        """Lines all over an area of a shape that the program can't fill."""
        fill, dot = shape.fill, self.screen.dot
        shape = replace(shape, pen=shape.pen or Pen(colour=fill.colour))
        found = self.edges(shape, layer)
        edges = [edge for edge in curves.boundaries(shape, dot / 2) if len(edge) > 2]
        heights = {point[2] if len(point) > 2 else 0 for edge in edges for point in edge}
        if len(heights) != 1:
            self.new.note("fill-changed: A filled area is only its edge")
            return found
        (height,) = heights
        ways = [(angle, spacing * self.millimetre) for angle, spacing in ruling.pairs(fill)]
        if not ways:
            ways = [(0, dot / max(0.1, 0.5 if fill.shade else fill.cover))]
        for angle, spacing in ways:
            across = [y * math.cos(angle) - x * math.sin(angle) for edge in edges for x, y in (p[:2] for p in edge)]
            spacing = max(spacing, dot, (max(across) - min(across)) / MOST_RULED)
            flat = [[point[:2] for point in edge] for edge in edges]
            for line in geometry.hatch_lines(flat, spacing, angle, geometry.MOST_CORNERS):
                a, b = (self.screen.put((*point, height)) for point in line)
                if a != b:
                    found.append((rgb, Record(raw.LINE, start=a, end=b)))
        self.new.note("fill-changed: A filled area became lines")
        return found


def _is_rectangle(points):
    """Whether four corners go round a rectangle whose sides are along the axes."""
    if len(points) != 4:
        return False
    sides = [[b - a for a, b in zip(*pair, strict=True)] for pair in itertools.pairwise([*points, points[0]])]
    level = [[axis for axis, length in enumerate(side) if length] for side in sides]
    return all(len(axes) == 1 for axes in level) and level[0] == level[2] != level[1] == level[3]


def _whole(points, step):
    """Whether places are all at a whole number of steps."""
    return all(abs(value - round(value / step) * step) < CLOSE * step for point in points for value in point)


def _round_size(size):
    """The next number up that's 1, 2 or 5 and noughts."""
    ten = 10.0 ** math.floor(math.log10(size))
    return next(ten * times for times in (1, 2, 5, 10) if ten * times >= size)


def _registers(paper, known):
    """What goes in the screen's registers for the paper and up to four colours, and records for those it hasn't got.

    Where colours cross, the last of them covers the others.
    """
    usual = {tables.usual(number): number for number in reversed(range(64))}
    wanted = [paper, *known]
    taken = {usual[rgb] for rgb in wanted if rgb in usual}
    spare = (number for number in range(63, -1, -1) if number not in taken)
    numbers, extra = {}, []
    for rgb in wanted:
        if rgb not in numbers:
            numbers[rgb] = usual[rgb] if rgb in usual else next(spare)
            if rgb not in usual:
                extra.append(raw.new_colour(numbers[rgb], [round(level * 63 / 255) for level in rgb]))
    found = [numbers[paper]]
    lines = [numbers[rgb] for rgb in known] or [usual[255, 255, 255] if paper != (255, 255, 255) else 0]
    for place in range(1, 15):
        found.append(lines[min(place.bit_length(), len(lines)) - 1])
    # The last is for the pointer.
    return bytes([*found, 63 - found[0]]), extra
