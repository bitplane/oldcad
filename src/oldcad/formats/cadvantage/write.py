"""Turns a general drawing into a CAD Vantage file.

Whatever came from one and hasn't changed keeps its bytes. All that the program has is lines, arcs, circles, points and
text, so an area is many lines side by side.
"""

import itertools
import math
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.cadvantage import document as raw
from oldcad.formats.cadvantage import tables
from oldcad.formats.cadvantage.convert import KINDS, PROGRAM, along, convert, scale_of
from oldcad.formats.cadvantage.document import Document, Element, Font, Header
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Line, Lines, Marker, Text
from oldcad.shared import typefaces
from oldcad.shared.extent import around, millimetre
from oldcad.shared.simplify import DOT, Limits, at_real_size, simplify

FURTHEST = 1e9
LETTERS = 127  # in a text. A much longer one ends the program
MOST_ELEMENTS = 50000  # which is what the program was tried with
WIDEST = 20  # dots across a line
WIDER = 1.2  # times longer than it should be that a text can get before its letters have to be smaller
MARK = 2  # millimetres on paper, for a point that has no size
MARGIN = 0.05  # of a drawing, to show round it
CLOSE = 1e-9
# Fonts that come with Windows 3.1, with the character set and the family of each.
FONTS = {
    "Arial": (0, 0x22),
    "Times New Roman": (0, 0x12),
    "Courier New": (0, 0x31),
    "Symbol": (2, 0x12),
    "Wingdings": (2, 0x02),
    "Roman": (255, 0x12),
    "Script": (255, 0x42),
    "Modern": (255, 0x32),
}
ALIGNS = {"left": raw.LEFT, "centre": raw.CENTRE, "right": raw.RIGHT}

LIMITS = Limits(
    program=PROGRAM,
    unit="",
    says_unit=False,
    shapes=(Line, Lines, Marker, Text),
    styles=tables.DASHES,
    in_dots=True,
    weights=tuple(range(1, WIDEST + 1)),
    paper=tables.WHITE,
    layers=65536,  # which only matter for their colours
    first_layer=0,
    layer_name=0,
    hides_layers=False,
    text=LETTERS,
    letters="cp1252",
    length_of=lambda text: typefaces.ARIAL.width(text) / typefaces.ARIAL.letter,
    slants=(0, typefaces.SLANT),
    underlines=True,
    bold=True,
    wide_pens=True,
    wide_lines=True,
    furthest=FURTHEST,
    keeps=lambda thing: isinstance(thing, Arc),
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    if before and before == original:
        return source.to_bytes(), []
    kept = _kept(before, original) if before and original.unit == before.unit else {}
    plain = at_real_size(original)
    new = simplify(plain, LIMITS, same=set(kept))
    if source and (source.lost or source.rest):
        new.note("file-lost: What couldn't be read in the file was left out")
    return _Writer(new, source, kept, _plot_scale(plain, new)).run(), new.notes


def _plot_scale(plain, new):
    """How many drawing units there are to an inch of paper."""
    if plain.sheet and plain.views:
        size = tables.INCH / drawing.UNITS[plain.sheet.unit]
    else:
        size = millimetre(plain) * tables.INCH
    if not CLOSE < size < 1 / CLOSE:
        new.note("scale-changed: The plot scale is one to one, as the drawing's is out of reach")
        return 1.0
    return size


def _kept(before, original):
    """The elements of the objects that are as they were, or texts that only have another place, colour or wording."""
    were = {item.id: item for item in before.objects}
    scales = [[layer.scale for layer in one.layers.values()] for one in (before, original)]
    found = {}
    for item in original.objects:
        old = were.get(item.id)
        if old is None or old.source.kind == raw.TEXT and scales[0] != scales[1]:
            continue
        if old == item:
            found[item.id] = item.source
        elif old.source.kind == raw.TEXT and (element := _changed_text(old, item, original)):
            found[item.id] = element
    return found


def _changed_text(old, item, original):
    if len(old.shapes) != 1 or len(item.shapes) != 1 or not isinstance(item.shapes[0], Text):
        return None
    (was,), (now,) = old.shapes, item.shapes
    same = replace(now, position=was.position, text=was.text, length=was.length, pen=was.pen)
    if replace(item, shapes=old.shapes, drawn=old.drawn) != old or same != was:
        return None
    words = _encoded(now.text)
    if not now.text.strip() or len(words) > LETTERS or "\n" in now.text:
        return None
    if words.decode("cp1252") != now.text or not all(abs(value) <= FURTHEST for value in now.position):
        return None
    element, colour = old.source, original.rgb(now.pen.colour, item.layer)
    shift = [here - there for here, there in zip(now.position, was.position, strict=False)]
    changes = {"x": element.x + shift[0], "y": element.y + shift[1]}
    if now.pen != was.pen:
        changes["colour"] = tables.stored(colour or tables.BLACK)
    if now.text != was.text:
        changes |= {"text": words + b"\0", "values": (*element.values[:-1], len(words) + 1)}
    return replace(element, **changes)


def _encoded(text):
    return text.replace("\0", " ").encode("cp1252", "replace")


class _Writer:
    def __init__(self, new, source, kept, scale):
        self.new, self.source, self.kept = new, source, kept
        self.scale = scale
        if source and scale_of(source.header) and math.isclose(scale, source.header.scale, rel_tol=CLOSE):
            self.scale = source.header.scale
        self.millimetre = self.scale / tables.INCH  # of the paper, in the drawing
        self.fonts = list(source.fonts) if source else []

    def run(self):
        elements = []
        for item in self.new.objects:
            if item.id in self.kept:
                elements.append(self.kept[item.id])
                continue
            for shape in item.shapes:
                elements += self.elements(shape, item)
        if len(elements) > MOST_ELEMENTS:
            raise FormatError(f"CAD Vantage can only have {MOST_ELEMENTS} objects, and this needs {len(elements)}")
        header = (
            replace(self.source.header, scale=self.scale) if self.source else Header(scale=self.scale, view=self.view())
        )
        return Document(header, elements, self.fonts).to_bytes()

    def view(self):
        """All of the drawing, in a window that's as wide as the program's."""
        _, low, wide, high = Header().view
        unit = drawing.UNITS.get(self.new.unit, 1)
        left, bottom, right, top = (value / unit for value in around(self.new))
        size = max((right - left) / wide, (top - bottom) / (high - low)) * (1 + 2 * MARGIN)
        if not 0 < size < FURTHEST:
            return Header().view
        x, y = (left + right) / 2, (bottom + top) / 2
        return x - wide * size / 2, y - high * size / 2, x + wide * size / 2, y + high * size / 2

    def elements(self, shape, item):
        layer = item.layer if shape.layer is None else shape.layer
        if isinstance(shape, Marker):
            if shape.kind != "point":
                self.new.note("marker-lost: A mark for the screen was left out")
                return []
            colour = tables.stored(self.new.layers[layer].colour.rgb or tables.BLACK) if layer in self.new.layers else 0
            size = MARK * self.millimetre
            return [Element(raw.POINT, *map(float, place[:2]), (raw.PLUS, size), colour) for place in shape.points]
        colour = tables.stored(self.new.rgb(shape.pen.colour, layer) or tables.BLACK)
        if isinstance(shape, Text):
            return self.text(shape, colour)
        style, width = self.look(shape.pen)
        if item.word == KINDS[raw.POINT] and not style and not width and (mark := _mark(shape)):
            return [Element(raw.POINT, *mark[1], (mark[0], mark[2]), colour)]
        if isinstance(shape, Arc):
            return [self.arc(shape, style, width, colour)]
        lines = shape.lines if isinstance(shape, Lines) else [shape.points]
        if isinstance(shape, Line) and shape.closed and len(shape.points) > 2:
            lines = [[*shape.points, shape.points[0]]]
        return [found for points in lines for found in self.line(points, style, width, colour)]

    def look(self, pen):
        """The line type and the width."""
        style = tables.DASHES.index(pen.dots) if pen.dots in tables.DASHES else 0
        width = pen.width * (self.millimetre if pen.on_paper else 1)
        if not width and pen.weight > 1:
            width = pen.weight * DOT * self.millimetre
        if style and width:
            self.new.note("width-changed: A wide line with dashes is thin, as only solid ones can be wide")
            return style, 0.0
        if pen.width and not pen.round and not pen.on_paper:
            self.new.note("width-changed: Wide lines have round ends")
        return style, float(width)

    def line(self, points, style, width, colour):
        points = [tuple(map(float, point[:2])) for point in points]
        found = [
            Element(raw.LINE, *start, (style, width, *end), colour)
            for start, end in itertools.pairwise(points)
            if start != end
        ]
        return found or [self.dot(points[0], width, colour)]

    def dot(self, place, width, colour):
        """A small filled circle. The program refuses a line or circle without a size."""
        width = width or DOT * self.millimetre
        return Element(raw.CIRCLE, *place, (0, width / 2, width / 4), colour)

    def arc(self, shape, style, width, colour):
        centre, radius = tuple(map(float, shape.centre[:2])), abs(float(shape.radius))
        if not radius:
            return self.dot(centre, width, colour)
        if abs(shape.end - shape.start) >= math.tau - CLOSE:
            return Element(raw.CIRCLE, *centre, (style, width, radius), colour)
        start, end = sorted((shape.start, shape.end))
        if start == end:
            return self.dot(along(centre, start, radius), width, colour)
        return Element(raw.ARC, *centre, (style, width, start % math.tau, end % math.tau, radius), colour)

    # Text.

    def text(self, shape, colour):
        words = _encoded(shape.text)
        if not shape.text.strip() or not shape.height:
            return []
        font = self.font(shape)
        face, bold = typefaces.face_of(font.face, font.looks[-1]), font.weight >= tables.BOLD
        size = shape.height / face.capital
        usual = face.width(shape.text, bold) * size
        if shape.length and usual > shape.length * WIDER:
            # The letters can't be squeezed, so a narrower text has to be smaller to fit.
            self.new.note("text-changed: A text is smaller, as the letters are wider")
            size *= shape.length / usual
        align, angle, turned = ALIGNS[shape.align] | raw.BASELINE, shape.angle % math.tau, 0.0
        place = tuple(map(float, shape.position[:2]))
        if font.face.lower() in tables.IN_LINES:
            # The letters of these are turned from their line, unless the two angles cancel out, and lifted off a baseline.
            align, turned = ALIGNS[shape.align] | raw.TOP, -angle % math.tau
            place = along(place, angle, 0, face.rise * size)
        values = font.number, size / self.scale, angle, turned, align, len(words) + 1
        return [Element(raw.TEXT, *place, values, colour, words + b"\0")]

    def font(self, shape):
        """The entry for a font, which is a new one if there isn't one like it."""
        name = shape.font.removesuffix(" Italic")
        italic = bool(shape.slant) or name != shape.font
        weight = tables.BOLD_WEIGHT if shape.bold else tables.PLAIN_WEIGHT
        known = {font.face.lower(): font for font in reversed(self.fonts)}
        known = {name: font for name, font in known.items() if name not in tables.IN_DOTS}
        new = next((one for one in FONTS if one.lower() == name.lower()), None)
        if new is None and name.lower() not in known:
            self.new.note("text-changed: A text has another font")
            new = "Arial" if shape.proportional else "Courier New"
        name = new or known[name.lower()].face
        for font in self.fonts:
            if font.look == (name.lower(), weight, italic, shape.underlined, False):
                return font
        number = max((font.number for font in self.fonts), default=-1) + 1
        if name.lower() in known:
            looks = known[name.lower()].looks
        else:
            letters, family = FONTS[name]
            looks = letters, 0, 0, 0, family
        made = Font(number, name.encode("cp1252"), weight, int(italic), int(shape.underlined), 0, looks)
        self.fonts.append(replace(made, name=made.name.ljust(32, b"\0")))
        return self.fonts[-1]


def _mark(shape):
    """The kind of point that a shape is, its place and its size, or None if it isn't one."""
    if isinstance(shape, Arc):
        whole = abs(shape.end - shape.start) >= math.tau - CLOSE
        return (raw.ROUND, tuple(map(float, shape.centre[:2])), 2.0 * shape.radius) if whole else None
    lines = shape.lines if isinstance(shape, Lines) else [shape.points]
    points = [point[:2] for line in lines for point in line]
    if len(points) != 4 or isinstance(shape, Line) and not shape.closed:
        return None
    xs, ys = zip(*points, strict=True)
    wide, high = max(xs) - min(xs), max(ys) - min(ys)
    place, close = ((max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2), max(map(abs, (*xs, *ys, wide))) * CLOSE
    if abs(wide - high) > close:
        return None

    def at(point, *others):
        return any(math.dist(point, other) <= 2 * close for other in others)

    left, right, low, top = place[0] - wide / 2, place[0] + wide / 2, place[1] - high / 2, place[1] + high / 2
    corners = [(left, low), (right, low), (right, top), (left, top)]
    if isinstance(shape, Line):
        return (raw.BOX, place, wide) if all(at(corner, *points) for corner in corners) else None
    if [len(line) for line in lines] != [2, 2]:
        return None
    for kind, ends in (
        (raw.PLUS, ((left, place[1]), (right, place[1]), (place[0], low), (place[0], top))),
        (raw.CROSS, (corners[0], corners[2], corners[1], corners[3])),
    ):
        pairs = ends[:2], ends[2:]
        if all(any(all(at(end, *pair) for end in line) for line in lines) for pair in pairs):
            return kind, place, wide
    return None
