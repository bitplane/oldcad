"""Writes any drawing as an SVG picture, at its real size in millimetres."""

import base64
import itertools
import math
import re
from dataclasses import dataclass, field, replace

from oldcad.model import shapes as kinds
from oldcad.model.drawing import UNITS, Seen
from oldcad.model.solids import SOLIDS, mesh
from oldcad.shared import curves, dimensions, geometry, looking, parts, pixels, ruling, textures
from oldcad.shared.extent import millimetre, points_of
from oldcad.shared.facing import has_depth, way_to_face
from oldcad.shared.hiding import Piece, back_to_front, lit
from oldcad.shared.simplify import DOT, Limits, simplify

BORDER = 0.03  # to leave round a drawing without a sheet
EMPTY = 0, 0, 100, 100  # what to show of nothing, in millimetres
FINENESS = 5000  # how many times smaller than the drawing something is before nobody sees it
FURTHEST = 1e15  # millimetres
MOST_MARKS = geometry.MOST_CORNERS
CAPITAL = 0.716  # how tall a capital is in most fonts, in sizes of the font
# How wide the letters from a space to a ~ are, in thousandths of the font's size, for one like Helvetica.
WIDTHS = [
    *(278, 278, 355, 556, 556, 889, 667, 191, 333, 333, 389, 584, 278, 333, 278, 278),
    *(556, 556, 556, 556, 556, 556, 556, 556, 556, 556, 278, 278, 584, 584, 584, 556),
    *(1015, 667, 667, 722, 722, 667, 611, 778, 722, 278, 500, 667, 556, 833, 722, 778),
    *(667, 778, 722, 667, 611, 722, 667, 944, 667, 667, 611, 278, 278, 278, 469, 556),
    *(333, 556, 556, 500, 556, 556, 278, 556, 556, 222, 222, 500, 222, 833, 556, 556),
    *(556, 556, 333, 500, 278, 556, 500, 722, 500, 500, 500, 334, 260, 334, 584),
]
# What XML can't have at all, however it's written.
_FORBIDDEN = re.compile("[^\t\n\r\x20-\x7e\xa0-\ud7ff\ue000-\ufffd\U00010000-\U0010ffff]")


def write(original, show=None):
    """The bytes of a file, and notes on what it doesn't show."""
    return _Writer(*looking.at(original, show)).run()


def _keeps(shape):
    if isinstance(shape, kinds.Bezier):
        return shape.degree in (2, 3)
    if isinstance(shape, kinds.Outline):
        return all(isinstance(part, (kinds.Line, kinds.Arc, kinds.Ellipse)) or _keeps(part) for part in shape.parts)
    return isinstance(shape, (kinds.Arc, kinds.Ellipse))


LIMITS = Limits(
    program="SVG",
    about=("title", "comment"),
    unit="mm",
    shapes=(kinds.Line, kinds.Arc, kinds.Ellipse, kinds.Area, kinds.Text, kinds.Reference, kinds.Picture),
    styles=None,
    weights=tuple(range(1, 21)),
    layers=100000,
    text=100000,
    letters="utf-8",
    length_of=lambda text: _long(text) / 0.6,
    points=10**9,
    slants=True,
    mirrored_text=True,
    underlines=True,
    bold=True,
    wide_lines=True,
    holes=True,
    keeps=_keeps,
    keeps_fill=lambda fill: True,
    textures=lambda shape: True,
)


def _long(text):
    """How long a text is in a font like Helvetica, in sizes of the font."""
    return sum(
        WIDTHS[ord(letter) - 32] / 1000 if " " <= letter <= "~" else 1 if letter > "\u2e80" else 0.6 for letter in text
    )


def _escape(text):
    text = _FORBIDDEN.sub(" ", text)
    for letter, code in (("&", "&amp;"), ("<", "&lt;"), (">", "&gt;"), ('"', "&quot;")):
        text = text.replace(letter, code)
    return re.sub("[\t\n\r]", " ", text)


def _number(value):
    text = f"{value:.9g}"
    return "0" if text == "-0" else text


def _tag(name, inside=None, **attributes):
    """An element, without the attributes that are None. A - in a name is a _ here, and a : is __."""
    found = [name]
    for key, value in attributes.items():
        if value is not None:
            value = _number(value) if isinstance(value, (int, float)) else _escape(value)
            found.append(f'{key.strip("_").replace("__", ":").replace("_", "-")}="{value}"')
    return f"<{' '.join(found)}/>" if inside is None else f"<{' '.join(found)}>{inside}</{name}>"


@dataclass
class _Box:
    left: float = math.inf
    low: float = math.inf
    right: float = -math.inf
    high: float = -math.inf

    @classmethod
    def around(cls, points):
        xs, ys = [point[0] for point in points], [point[1] for point in points]
        return cls(min(xs), min(ys), max(xs), max(ys)) if xs else cls()

    def add(self, other):
        self.left, self.low = min(self.left, other.left), min(self.low, other.low)
        self.right, self.high = max(self.right, other.right), max(self.high, other.high)

    def touches(self, other):
        return (
            self.left <= other.right and other.left <= self.right and self.low <= other.high and other.low <= self.high
        )

    @property
    def corners(self):
        if self.left > self.right:
            return []
        return [(self.left, self.low), (self.right, self.low), (self.left, self.high), (self.right, self.high)]


@dataclass
class _Mark:
    """Something to draw: its text in the file, where it is, and where it hides what's behind it."""

    text: str
    box: _Box
    solid: _Box


@dataclass
class _Group:
    layer: int | None
    marks: list = field(default_factory=list)
    box: _Box = field(default_factory=_Box)
    solid: _Box = field(default_factory=_Box)

    def add(self, mark):
        self.marks.append(mark.text)
        self.box.add(mark.box)
        self.solid.add(mark.solid)


class _Writer:
    def __init__(self, original, aim=None):
        self.aim = aim
        self.original = original
        self.defs = {}  # elements by what they're made from, which can be used many times
        self.symbols = {}  # the marks of each, by its number and the colour of the layer that it's on
        self.names = {}
        self.pictures = {}  # links to what's in them, by that
        seen = list(original.walk())
        tilted = any(view.open and view.turn and not view.turn.flat for view in original.views.values())
        tilted = tilted or bool(aim and aim.turn and not aim.turn.flat)
        self.solid = tilted or any(map(has_depth, seen))
        self.seen = seen if self.solid else []
        self.facing = aim and aim.turn or (way_to_face(original, seen) if self.solid else None)
        if self.solid:
            self.new = replace(original, notes=list(original.notes))
            self.scale = UNITS.get(original.unit, 1)
            self.millimetre = 1 if original.views else millimetre(original) * self.scale
        else:
            self.new = simplify(original, LIMITS, facing=self.facing)
            self.millimetre = millimetre(original) * UNITS.get(original.unit, 1)
            if original.front and original.views:
                self.millimetre = 1

    def run(self):
        new = self.new
        if self.solid:
            points = [self.place(found).point(point) for found in self.seen for point in points_of(found.shape)]
            self.fine = self.fineness(points)
            marks = list(self.deep_marks())
        else:
            self.known = {symbol.id: symbol for symbol in new.symbols}
            # Every point is near enough to say how fine the curves have to be.
            points = [point for item in new.everything() for shape in item.shapes for point in points_of(shape)]
            self.fine = self.fineness(points)
            marks = [mark for item in new.objects for mark in self.marks(item, None)]
        groups = _grouped(marks)
        box = _Box()
        for group in groups:
            box.add(group.box)
        old = self.original
        # A sheet with things at a scale that aren't in a view would be another size than they are.
        scaled = any(thing.scale for thing in (*old.layers.values(), *old.everything()))
        if self.aim and self.aim.box:
            on_paper = looking.on_paper if self.solid and old.views else looking.at_size
            left, low, right, up = on_paper(old, self.aim.view)
            top, wide, high = -up, right - left, up - low
        elif old.front and (self.aim.sheet if self.aim else not self.solid and (old.views or not scaled)):
            wide, high = old.millimetres
            left, top = 0, -high
        else:
            left, top, wide, high = _framed(box, self.millimetre)
        body = []
        if tuple(new.paper) != (255, 255, 255):
            body.append(_tag("rect", x=left, y=top, width=wide, height=high, fill=_colour(new.paper)))
        times = {}
        for group in groups:
            body.append(self.group(group, times))
        defs = "".join(f"\n{one}" for one in self.defs.values())
        about = (("title", self.original.title), ("desc", self.original.comment))
        about = "".join(f"\n{_tag(name, _escape(said))}" for name, said in about if said)
        text = _tag(
            "svg",
            about + (f"\n<defs>{defs}\n</defs>" if defs else "") + "".join(f"\n{one}" for one in body) + "\n",
            xmlns="http://www.w3.org/2000/svg",
            xmlns__xlink="http://www.w3.org/1999/xlink",
            xmlns__inkscape="http://www.inkscape.org/namespaces/inkscape",
            width=f"{_number(wide)}mm",
            height=f"{_number(high)}mm",
            viewBox=" ".join(map(_number, (left, top, wide, high))),
            fill="none",
            stroke_linecap="round",
            stroke_linejoin="round",
        )
        return f'<?xml version="1.0" encoding="UTF-8"?>\n{text}\n'.encode("utf-8", "replace"), new.notes

    def fineness(self, points):
        points = [point for point in points if all(abs(value) < FURTHEST for value in point)]
        box = _Box.around(points)
        return max(box.right - box.left, box.high - box.low, 1e-6) / FINENESS if points else 1e-3

    def group(self, group, times):
        layer = self.new.layers.get(group.layer)
        inside = "".join(f"\n{one}" for one in group.marks) + "\n"
        if layer is None:
            return _tag("g", inside)
        times[layer.number] = again = times.get(layer.number, 0) + 1
        return _tag(
            "g",
            inside,
            id=f"layer{layer.number}" + (f"-{again}" if again > 1 else ""),
            inkscape__groupmode="layer",
            inkscape__label=layer.name or f"Layer {layer.number}",
            style=None if layer.visible else "display:none",
        )

    # What's flat

    def marks(self, item, outer, inside=False, layer_colour=None):
        """What to draw for an object, with its layer. In a symbol, the colour of its layer can be from outside."""
        layer = outer if item.layer is None else item.layer
        if not item.visible:
            return
        for shape in item.shapes:
            on = layer if shape.layer is None else shape.layer
            if inside and on in self.new.layers and not self.new.layers[on].visible:
                continue
            rgb = layer_colour if on is None and inside else self.rgb(kinds.BY_LAYER, on)
            if isinstance(shape, kinds.Reference):
                found = self.use(shape, rgb, inside)
            else:
                found = self.drawn(shape, _Look(self, rgb, inside))
            if found and all(abs(value) < FURTHEST for corner in found.box.corners for value in corner):
                yield on, found
        for child in item.children:
            yield from self.marks(child, layer, inside, layer_colour)

    def rgb(self, colour, layer):
        rgb = self.new.rgb(colour, layer)
        if rgb is None:
            return (0, 0, 0) if sum(self.new.paper) > 382 else (255, 255, 255)
        return tuple(rgb)

    def use(self, shape, layer_rgb, inside):
        """A copy of a symbol."""
        target = self.known.get(shape.target)
        if target is None:
            return None
        key = shape.target, layer_rgb
        if key not in self.symbols:
            self.symbols[key] = None  # as it can't have itself in it
            self.symbols[key] = [
                mark for child in target.children for _, mark in self.marks(child, None, True, layer_rgb)
            ]
            again = sum(number == shape.target for number, _ in self.symbols)
            name = f"symbol{shape.target}" + (f"-{again}" if again > 1 else "")
            content = "".join(f"\n{mark.text}" for mark in self.symbols[key])
            if target.name.strip():
                content = f"\n{_tag('title', _escape(target.name))}{content}"
            self.defs[key] = _tag("symbol", content + "\n", id=name, overflow="visible")
            self.names[key] = name
        marks = self.symbols[key]
        if not marks:
            return None
        place = shape.place
        box, solid = _Box(), _Box()
        for mark in marks:
            box.add(_Box.around([place.point(corner) for corner in mark.box.corners]))
            solid.add(_Box.around([place.point(corner) for corner in mark.solid.corners]))
        (a, b), (c, d), (x, y) = place.x[:2], place.y[:2], place.origin[:2]
        moved = f"matrix({' '.join(map(_number, (a, -b, -c, d, x, -y)))})"
        colour = None if shape.colour.by == "symbol" and inside else _colour(self.rgb(shape.colour, None))
        if shape.colour.by == "layer" or shape.colour.by and not inside:
            colour = _colour(layer_rgb)
        text = _tag("use", xlink__href=f"#{self.names[key]}", transform=moved, color=colour)
        return _Mark(text, box, solid)

    def drawn(self, shape, look):
        if isinstance(shape, kinds.Text):
            return self.text(shape, look)
        if isinstance(shape, kinds.Area):
            return self.area(shape, look)
        if isinstance(shape, kinds.Picture):
            return self.picture(shape)
        path = _path(shape)
        if not path:
            return None
        points = [point for line in curves.strokes(shape, self.fine) for point in line]
        whole = isinstance(shape, kinds.Arc) and abs(shape.end - shape.start) >= math.tau - 1e-9
        looks = self.stroke(shape.pen, look)
        if whole:
            text = _tag("circle", cx=shape.centre[0], cy=-shape.centre[1], r=abs(shape.radius), **looks)
        else:
            text = _tag("path", d=path, **looks)
        return _Mark(text, _Box.around(points), _Box.around(points) if shape.pen.width else _Box())

    def picture(self, shape):
        """A picture that's in the file too, or a frame if there are no pixels to put there."""
        box = _Box.around(shape.corners)
        if shape.data not in self.pictures:
            found = pixels.as_one_of(shape.data, ("png", "jpeg", "gif"))
            self.pictures[shape.data] = found and f"data:image/{found[1]};base64,{base64.b64encode(found[0]).decode()}"
        if not (link := self.pictures[shape.data]):
            self.new.note("picture-lost: There's only a frame for a picture that isn't here or can't be read")
            return self.drawn(shape.frame, _Look(self, self.rgb(kinds.Colour(), None), False))
        # Its first row is at the top, and it's 1 by 1 until it's put in its place.
        low, _, right, left = shape.corners
        across, down = ([b - a for a, b in zip(left[:2], end[:2], strict=True)] for end in (right, low))
        matrix = across[0], -across[1], down[0], -down[1], left[0], -left[1]
        text = _tag(
            "image",
            width=1,
            height=1,
            preserveAspectRatio="none",
            transform=f"matrix({' '.join(map(_number, matrix))})",
            # Old pictures don't have enough pixels to be made smooth.
            image_rendering="pixelated",
            xlink__href=link,
        )
        return _Mark(text, box, box)

    def stroke(self, pen, look):
        """The attributes for a line."""
        width = pen.width * (self.millimetre if pen.on_paper else 1) or max(pen.weight, 0.25) * DOT * self.millimetre
        dashes = tuple(length * (self.millimetre if pen.on_paper else 1) for length in pen.dashes)
        dashes = dashes or tuple(count * DOT * self.millimetre for count in pen.dots)
        found = {"stroke": look.colour(pen.colour), "stroke_width": width}
        if sum(dashes) > 0:
            # A line with a round end is as long again as it's wide, and that would close the gaps.
            found["stroke_dasharray"] = " ".join(_number(max(dash, width / 2)) for dash in dashes)
            found["stroke_linecap"] = "butt"
        elif pen.width and not pen.round:
            found["stroke_linecap"] = "butt"
            found["stroke_linejoin"] = "miter"
        return found

    def area(self, shape, look):
        fill = shape.fill
        path = " ".join(filter(None, (_path(edge, True) for edge in shape.boundaries)))
        edges = [edge for edge in curves.boundaries(shape, self.fine) if edge]
        if not path or not edges:
            return None
        found, colour = [], look.colour(fill.colour)
        if fill.back:
            found.append(_tag("path", d=path, fill=look.colour(fill.back), fill_rule="evenodd"))
        lines = []
        for rule in fill.rules:
            drawn = ruling.lines(edges, rule, self.millimetre, MOST_MARKS)
            if rule.pen and drawn:
                found.append(_tag("path", d=" ".join(map(_corners, drawn)), **self.stroke(rule.pen, look)))
            else:
                lines += drawn
        if lines:
            # Real lines, as many programs that open an SVG don't have its patterns.
            hatch = " ".join(_corners(line) for line in lines)
            found.append(_tag("path", d=hatch, stroke=colour, stroke_width=DOT * self.millimetre))
        elif fill.dots and not ruling.is_ruled(fill):
            found.append(_tag("path", d=path, fill=self.dotted(fill.dots, colour), fill_rule="evenodd"))
        elif not ruling.is_ruled(fill):
            cover = _opacity(fill)
            colour = self.tiled(fill, look.rgb(fill.colour), edges) or colour
            found.append(_tag("path", d=path, fill=colour, fill_rule="evenodd", fill_opacity=cover))
        if shape.pen:
            found.append(_tag("path", d=path, **self.stroke(shape.pen, look)))
        box = _Box.around([point for edge in edges for point in edge])
        if not found:
            return None
        text = found[0] if len(found) == 1 else _tag("g", "".join(found))
        return _Mark(text, box, box)

    def tiled(self, fill, rgb, edges):
        """The name of a pattern with a texture whose dots are as big as others are, or None if it can't be there."""
        if not (name := self.tile(fill, rgb)):
            return None
        wide, high = pixels.size_of(fill.texture.data)
        size = DOT * self.millimetre
        xs, ys = zip(*(point[:2] for edge in edges for point in edge), strict=True)
        return self.pattern(name, (wide * size, 0, 0, high * size, min(xs), -max(ys)))

    def pattern(self, tile, matrix):
        """The name of a pattern that puts a picture, which is 1 by 1, somewhere over and over."""
        key = tile, tuple(map(_number, matrix))
        if key not in self.defs:
            self.names[key] = name = f"texture{len(self.names) + 1}"
            self.defs[key] = _tag(
                "pattern",
                xlink__href=f"#{tile}",
                id=name,
                patternTransform=f"matrix({' '.join(key[1])})",
            )
        return f"url(#{self.names[key]})"

    def tile(self, fill, rgb):
        """The name of a pattern with the picture of a fill in a colour, 1 by 1, or None if it can't be there."""
        if not fill.texture:
            return None
        key = "tile", fill.texture.data, rgb
        if key not in self.defs:
            found = pixels.as_one_of(pixels.in_colour(fill.texture.data, rgb), ("png", "jpeg", "gif"))
            if not found:
                self.new.note(textures.NOT_HERE)
                return None
            self.names[key] = name = f"tile{len(self.names) + 1}"
            image = _tag(
                "image",
                width=1,
                height=1,
                preserveAspectRatio="none",
                image_rendering="pixelated",
                xlink__href=f"data:image/{found[1]};base64,{base64.b64encode(found[0]).decode()}",
            )
            self.defs[key] = _tag("pattern", image, id=name, width=1, height=1, patternUnits="userSpaceOnUse")
        return self.names[key]

    def dotted(self, dots, colour):
        """The name of a pattern of 8 by 8 or 16 by 16 dots."""
        # A pattern can't tell which symbol it's in, so it can't have the colour of that.
        colour = _colour(self.rgb(kinds.Colour(), None)) if colour == "currentColor" else colour
        key = dots, colour
        if key not in self.defs:
            size, squares = DOT * self.millimetre, []
            self.names[key] = name = f"dots{len(self.names) + 1}"
            side = 8 if len(dots) == 8 else 16
            for place, row in enumerate(dots):
                y, left = divmod(8 * place, side)
                squares += [f"M{left + x} {y}h1v1h-1z" for x in range(8) if row >> (7 - x) & 1]
            self.defs[key] = _tag(
                "pattern",
                _tag("path", d="".join(squares) or "M0 0", fill=colour),
                id=name,
                width=side,
                height=side,
                patternUnits="userSpaceOnUse",
                patternTransform=f"scale({_number(size)})",
            )
        return f"url(#{self.names[key]})"

    def text(self, shape, look):
        said = _FORBIDDEN.sub(" ", shape.text).replace("\n", " ")
        real = self.millimetre if shape.on_paper else 1
        size = shape.height * real / CAPITAL
        natural = _long(said) * size
        if not said.strip() or not natural or not size > 0:
            return None
        spaced = shape.proportional and shape.length and shape.letter_spacing > 0
        if spaced:
            natural = shape.length * real
        wide = (shape.length * real / natural) or 1
        cos, sin, lean = math.cos(shape.angle), math.sin(shape.angle), math.tan(shape.slant)
        flip = -1 if shape.mirrored else 1
        up = lean * cos - flip * sin, lean * sin + flip * cos
        x, y = shape.position[:2]
        matrix = wide * cos, -wide * sin, -up[0], up[1], x, -y
        away = {"left": 0, "centre": -0.5, "right": -1}[shape.align] * natural * wide
        ends = [
            (x + along * cos + high * up[0], y + along * sin + high * up[1])
            for along in (away, away + natural * wide)
            for high in (0, size * CAPITAL)
        ]
        font = re.sub(r"[^\w .-]", "", shape.font).strip()
        text = _tag(
            "text",
            _escape(said),
            transform=f"matrix({' '.join(map(_number, matrix))})",
            font_family=f"'{font}', Arial, Helvetica, sans-serif" if font else "Arial, Helvetica, sans-serif",
            font_size=size,
            font_weight="bold" if shape.bold else None,
            text_anchor={"left": None, "centre": "middle", "right": "end"}[shape.align],
            # The letters of whichever font there is are squeezed to be as long as they were.
            textLength=natural,
            lengthAdjust="spacing" if spaced else "spacingAndGlyphs",
            text_decoration="underline" if shape.underlined else None,
            fill=look.colour(shape.pen.colour),
            xml__space="preserve",
        )
        return _Mark(text, _Box.around(ends), _Box())

    # What has some depth

    def turn(self, found):
        view = self.original.views.get(found.view)
        return view and view.turn or self.facing

    def place(self, found):
        """Where the shapes of something go, in millimetres and turned to face you."""
        view = self.original.views.get(found.view)
        turn = self.turn(found) or kinds.Place()
        scale, origin, corner = self.scale, (0, 0), (0, 0)
        if view:
            sheet = UNITS[self.original.front.unit] if self.original.front else 1
            layer = self.original.layers.get(found.layer)
            scale = UNITS.get(view.unit or self.original.unit, 1)
            scale /= found.scale or layer and layer.scale or view.scale or 1
            origin, corner = view.origin, tuple(length * sheet for length in view.corner)
        where = (*(o * scale + c for o, c in zip(origin, corner, strict=True)), 0)
        outer = kinds.Place(where, (scale, 0, 0), (0, scale, 0), (0, 0, scale))
        return (found.place or kinds.Place()).inside(turn.inside(outer))

    def deep_marks(self):
        """Everything, from the back to the front. Text is last, so that it can be read."""
        pieces, last = [], []
        for found in self.seen:
            place = self.place(found)
            big = max(place.scale) or 1
            real = self.millimetre / big
            for shape in _simpler(found.shape, real, self.fine / big):
                layer = found.layer if shape.layer is None else shape.layer
                look = _Look(self, self.rgb(kinds.BY_LAYER, layer), False, found, layer)
                if isinstance(shape, kinds.Reference):
                    self.new.note("symbol-lost: A symbol that isn't in the file was left out")
                    continue
                if isinstance(shape, kinds.Text):
                    size = real if shape.on_paper else 1
                    sizes = {name: getattr(shape, name) * size for name in ("height", "width", "length")}
                    sizes["length"] = sizes["length"] or _long(shape.text) / 0.6 * sizes["width"]
                    moved = curves.moved(replace(shape, on_paper=False, **sizes), place, self.fine)
                    last += self.lines_of_text(moved, look, layer)
                    continue
                if self.turn(found):
                    pieces += self.pieces(shape, place, look, layer)
                    continue
                # It's flat, and goes over or under the solids by its order in the file.
                yield from self.faces(pieces)
                pieces = []
                if not isinstance(shape, SOLIDS) and (mark := self.drawn(_flat(shape, place, self.fine), look)):
                    yield layer, mark
        yield from self.faces(pieces)
        yield from last

    def lines_of_text(self, shape, look, layer):
        rows = shape.text.splitlines()
        longest = max(map(_long, rows), default=0)
        for number, row in enumerate(rows):
            down = number * shape.line_spacing * shape.height * (-1 if shape.mirrored else 1)
            x, y = shape.position[:2]
            position = x + down * math.sin(shape.angle), y - down * math.cos(shape.angle)
            length = shape.length * _long(row) / longest if longest else 0
            if mark := self.text(replace(shape, position=position, text=row, length=length), look):
                yield layer, mark

    def pieces(self, shape, place, look, layer):
        """The faces and lines of something, where they go."""
        big = max(place.scale) or 1
        pen, fill = getattr(shape, "pen", None), getattr(shape, "fill", None)
        ink = None
        if isinstance(shape, kinds.Picture):
            moved = curves.moved(shape, place, self.fine)
            points = [(*point, 0)[:3] for point in moved.corners]
            return [Piece(points, [False] * 4, (moved, None, layer))]
        if pen:
            pen = (
                pen
                if pen.on_paper
                else replace(pen, width=pen.width * big, dashes=tuple(dash * big for dash in pen.dashes))
            )
            ink = self.stroke(pen, look)
        rgb = fill and look.rgb(fill.colour)
        paint = (textures.tinted(fill, rgb), fill.shine, None if fill.back else _opacity(fill), None) if fill else None
        if isinstance(shape, SOLIDS):
            shape = mesh(shape, self.fine / big)
            corners = [place.point(point) for point in shape.places]
            if not fill:
                lines = [[(*place.point(point), 0)[:3] for point in edge] for edge in shape.edges] if pen else []
                return [Piece(line, [True, False], (None, ink, layer)) for line in lines]
            corners = [(*point, 0)[:3] for point in corners]
            faces = [
                ([corners[number] for number in face], sides if pen else [False] * len(face))
                for face, sides in zip(shape.faces, shape.sides(), strict=True)
            ]
            tile = self.tile(fill, rgb) if shape.on_texture else None
            if not tile:
                return [Piece(points, sides, (paint, ink, layer)) for points, sides in faces if len(points) > 2]
            return self.textured(shape, faces, place.point, (paint, ink, layer), tile)
        if isinstance(shape, kinds.Area):
            points = geometry.join_holes(curves.boundaries(shape, self.fine / big))
            points = [(*place.point(point), 0)[:3] for point in points]
            sides = [bool(pen) and len(shape.boundaries) == 1] * len(points)
            return [Piece(points, sides, (paint, ink, layer))] if len(points) > 2 else []
        found = []
        for line in curves.strokes(shape, self.fine / big) if isinstance(shape, curves.STROKES) else []:
            line = [(*place.point(point), 0)[:3] for point in line]
            found += [Piece([a, b], [True, False], (None, ink, layer)) for a, b in itertools.pairwise(line)]
        return found

    def textured(self, shape, faces, put, look, tile):
        """The faces of something with a texture, in parts that it goes evenly across."""
        paint, ink, layer = look
        pieces = []
        for number, (points, sides) in enumerate(faces):
            spots = number < len(shape.on_texture) and shape.on_texture[number]
            real = [shape.places[corner] for corner in shape.faces[number]]
            for some, own, skin in textures.skins(shape.fill.texture, real, spots, put) if spots else ():
                corners = [points[corner] for corner in some]
                ends = [a and sides[corner] for a, corner in zip(own, some, strict=True)]
                matrix = skin and _matrix(skin, corners)
                pattern = self.pattern(tile, matrix) if matrix else None
                pieces.append(Piece(corners, ends, ((*paint[:3], pattern), ink, layer)))
            if not spots and len(points) > 2:
                pieces.append(Piece(points, sides, look))
        return pieces

    def faces(self, pieces):
        """The marks for some pieces, with the nearest last. Faces that look away from the light are darker."""
        pieces = [piece for piece in pieces if all(abs(value) < FURTHEST for point in piece.points for value in point)]
        if not any(piece.look[0] for piece in pieces):
            yield from self.wires(pieces)
            return
        size = max((abs(value) for piece in pieces for point in piece.points for value in point), default=0) or 1
        small = [Piece([tuple(v / size for v in p) for p in piece.points], piece.sides, piece.look) for piece in pieces]
        for piece in back_to_front(small):
            paint, ink, layer = piece.look
            points = [(x * size, y * size) for x, y, _ in piece.points]
            box, text = _Box.around(points), ""
            if isinstance(paint, kinds.Picture):
                text = self.part_of(paint, points)
            elif paint:
                rgb, shine, cover, pattern = paint
                colour = pattern or _colour(lit(rgb, shine, piece.normal))
                # A thin line of its own colour hides the crack between it and the next face.
                thin = {} if cover else {"stroke": colour, "stroke_width": DOT * self.millimetre / 4}
                path = _corners(points) + "Z"
                text = _tag("path", d=path, fill=colour, **thin)
                if pattern and (light := _light(shine, piece.normal)):
                    text += _tag("path", d=path, **light)
                text = _tag("g", text, opacity=cover) if cover else text
            if ink:
                around = [*points, points[0]] if paint else points
                sides = zip(around, around[1:], piece.sides, strict=False)
                if lines := " ".join(_corners([a, b]) for a, b, side in sides if side):
                    text += _tag("path", d=lines, **ink)
            if text:
                yield layer, _Mark(text, box, box if paint else _Box())

    def part_of(self, picture, points):
        """A picture, without what's outside of some corners."""
        key = "part", tuple(points)
        self.names[key] = name = f"part{len(self.names) + 1}"
        self.defs[key] = _tag("clipPath", _tag("path", d=_corners(points) + "Z"), id=name)
        return _tag("g", self.picture(picture).text, clip_path=f"url(#{name})")

    def wires(self, pieces):
        """Lines with nothing to hide them, joined up again."""
        for _, group in itertools.groupby(pieces, key=lambda piece: (piece.look[2], id(piece.look[1]))):
            same, lines = list(group), []
            for piece in same:
                a, b = (point[:2] for point in piece.points)
                if lines and lines[-1][-1] == a:
                    lines[-1].append(b)
                else:
                    lines.append([a, b])
            ink, layer = same[0].look[1:]
            if ink:
                box = _Box.around([point for line in lines for point in line])
                yield layer, _Mark(_tag("path", d=" ".join(map(_corners, lines)), **ink), box, _Box())


class _Look:
    """Works out the colours of something."""

    def __init__(self, writer, layer_rgb, inside, found: Seen | None = None, layer=None):
        self.writer, self.layer_rgb, self.inside, self.found, self.layer = writer, layer_rgb, inside, found, layer

    def rgb(self, colour):
        if self.found:
            rgb = self.writer.new.rgb(colour, self.layer, self.found.colour)
            return tuple(rgb) if rgb else self.writer.rgb(kinds.Colour(), None)
        return self.layer_rgb if colour.by else self.writer.rgb(colour, None)

    def colour(self, colour):
        if self.inside and colour.by == "symbol":
            return "currentColor"
        return _colour(self.rgb(colour))


def _opacity(fill):
    """How much a fill hides of what's behind it, or None if that's all of it."""
    cover = 0.5 if fill.shade else fill.cover
    return None if cover >= 1 else max(0, cover)


def _light(shine, normal):
    """What to put over a texture to make it as light as the face that it's on, or None if it's that already."""
    dark, bright = (lit((level,) * 3, shine, normal)[0] for level in (0, 255))
    cover = 1 - (bright - dark) / 255
    if cover < 0.002:
        return None
    return {"fill": _colour((min(255, round(dark / cover)),) * 3), "fill_opacity": round(cover, 3)}


def _matrix(skin, corners):
    """Where a 1 by 1 picture with its top left corner at 0 goes for a texture to be right at some corners of a face.

    SVG has no way to make things smaller further away, so a big face that goes away from you is only about right.
    """
    a, b, c = (corners[number][:2] for number in textures.widest(corners))
    p, q, r = ((across, -up) for across, up in map(skin.spot, (a, b, c)))
    size = (q[0] - p[0]) * (r[1] - p[1]) - (r[0] - p[0]) * (q[1] - p[1])
    if abs(size) < 1e-12:
        return None
    found = []
    for axis in (0, 1):
        one, two = b[axis] - a[axis], c[axis] - a[axis]
        across = (one * (r[1] - p[1]) - two * (q[1] - p[1])) / size
        down = (two * (q[0] - p[0]) - one * (r[0] - p[0])) / size
        found.append((across, down, a[axis] - across * p[0] - down * p[1]))
    (a, c, e), (b, d, f) = found
    return a, -b, c, -d, e, -f


def _grouped(marks):
    """The marks in groups of the same layer, as few as there can be if nothing's to cover the wrong thing."""
    groups = []
    for layer, mark in marks:
        place = None
        for number in range(len(groups) - 1, -1, -1):
            group = groups[number]
            if group.layer == layer:
                place = number
                break
            if len(groups) - number > 200:
                break
            if group.solid.touches(mark.box) or group.box.touches(mark.solid):
                break
        if place is None:
            groups.append(_Group(layer))
            place = -1
        groups[place].add(mark)
    return groups


def _framed(box, dot):
    """The left, top, width and height of what to show, with room round the edge."""
    if box.left > box.right:
        return EMPTY
    wide, high = box.right - box.left, box.high - box.low
    more = max(wide, high) * BORDER or dot
    return box.left - more, -box.high - more, wide + 2 * more, high + 2 * more


def _simpler(shape, real, fine):
    if isinstance(shape, kinds.Table):
        return parts.table(shape)
    if isinstance(shape, kinds.Text) and shape.along:
        return parts.text_along(shape, fine)
    if isinstance(shape, kinds.Dimension):
        return dimensions.in_parts(shape, 2.5 * real)
    if isinstance(shape, kinds.Marker):
        return []
    if isinstance(shape, (kinds.Line, kinds.Arc)) and any(shape.ends):
        return [replace(shape, ends=("", ""), end_sizes=(0, 0)), *parts.line_ends(shape, real)]
    return [shape]


def _flat(shape, place, fine):
    moved = curves.moved(shape, place, fine)
    return moved if isinstance(moved, kinds.Area) or _keeps(moved) else _lines(moved, fine)


def _lines(shape, fine):
    return kinds.Lines(curves.strokes(shape, fine), shape.pen)


def _colour(rgb):
    return "#" + "".join(f"{max(0, min(255, round(level))):02x}" for level in rgb[:3])


def _pair(point):
    return f"{_number(point[0])} {_number(-point[1])}"


def _corners(points):
    return "M" + "L".join(map(_pair, points))


def _path(shape, closed=False):
    """The data of a path for a line, a curve or the edge of an area."""
    if isinstance(shape, list):
        return _corners(shape) + "Z" if len(shape) > 1 else ""
    if isinstance(shape, kinds.Lines):
        return " ".join(_corners(points) for points in shape.lines if len(points) > 1)
    pieces = shape.parts if isinstance(shape, kinds.Outline) else [shape]
    start = last = None
    found = ""
    for part in pieces:
        first, steps = _steps(part)
        if first is None:
            continue
        if start is None:
            start, found = first, f"M{_pair(first)}"
        elif first != last:
            found += f"L{_pair(first)}"
        last = curves.flatten(part, math.inf)[-1]
        found += steps
    closed = closed or getattr(shape, "closed", False)
    return found + ("Z" if closed and found else "")


def _steps(part):
    """Where a part of a path starts, and what comes after that."""
    if isinstance(part, (kinds.Arc, kinds.Ellipse)):
        return _round(part)
    if isinstance(part, kinds.Bezier) and part.degree in (2, 3):
        letter, step, points = "Q" if part.degree == 2 else "C", part.degree, part.points
        if not points:
            return None, ""
        runs = [points[at + 1 : at + 1 + step] for at in range(0, len(points) - step, step)]
        return points[0], "".join(letter + " ".join(map(_pair, run)) for run in runs)
    points = curves.flatten(part, 1e-3) if not isinstance(part, kinds.Line) else part.points
    if not points:
        return None, ""
    return points[0], "".join(f"L{_pair(point)}" for point in points[1:])


def _round(shape):
    """Part of a circle or an ellipse. A whole one is in two halves."""
    radii = (shape.radius, shape.radius) if isinstance(shape, kinds.Arc) else shape.radii
    angle = getattr(shape, "angle", 0)
    cos, sin = math.cos(angle), math.sin(angle)
    turn = max(-math.tau, min(math.tau, shape.end - shape.start))
    x, y = shape.centre[:2]

    def at(way):
        across, up = radii[0] * math.cos(way), radii[1] * math.sin(way)
        return x + across * cos - up * sin, y + across * sin + up * cos

    count = 2 if abs(turn) > math.pi else 1
    sweep = 0 if turn * radii[0] * radii[1] > 0 else 1
    size = f"A{_number(abs(radii[0]))} {_number(abs(radii[1]))} {_number(-math.degrees(angle))} 0 {sweep} "
    steps = "".join(size + _pair(at(shape.start + turn * step / count)) for step in range(1, count + 1))
    return at(shape.start), steps
