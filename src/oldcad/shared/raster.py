"""Draws any drawing as a picture, with Pillow."""

import itertools
import math
from dataclasses import dataclass, replace
from functools import lru_cache
from unicodedata import east_asian_width

from PIL import Image, ImageChops, ImageDraw, ImageFont

from oldcad.model import shapes as kinds
from oldcad.model.drawing import UNITS
from oldcad.model.solids import SOLIDS, mesh
from oldcad.shared import (
    accents,
    curves,
    dimensions,
    geometry,
    guides,
    lettering,
    looking,
    parts,
    pixels,
    redrawn,
    ruling,
    textures,
)
from oldcad.shared.facing import has_depth, way_to_face
from oldcad.shared.hiding import Piece, back_to_front, lit

DEFAULT_DPI = 72
SMALLEST, LARGEST = 640, 2048  # the longest side of a picture, unless it's given a size
PAGE = 270  # millimetres that a drawing without a scale is taken to be across on paper
THINNEST = 20  # times longer that one side can be than the other, if there's no sheet
EMPTY = 0, 0, 100, 100  # what to show of nothing, in millimetres
BORDER = 0.03  # to leave round a drawing without a sheet
SUPERSAMPLE = 4
TINY = 1e-3  # of a pixel, which is only from rounding, or from files with short numbers
BAND_PIXELS = 1 << 23  # supersampled pixels to hold at once
MARGIN = 1 << 14  # how far outside the picture Pillow can be asked to draw
FLATNESS = 0.5  # how far a curve can be from where it should be, in supersampled pixels
MOST_POINTS = 5000000  # in a picture
MOST_DASHES = 200000  # in one object: only a damaged file needs more
MOST_LETTERS = 1000  # in a line of text
INSET = 0.37  # how much of a shape a line that's all inside it can take up
FURTHEST = 1e30  # that anything can be from the middle
STAND_IN_SIZE = 100
BOLDER = 2  # pixels of that to add round bold letters
STAND_IN_WIDTH = 1.7  # how much Pillow's letters are stretched to be as wide as X-CAD's usually are
# Fonts with Chinese, Japanese and Korean letters, which Pillow's own doesn't have. The first that's installed is used.
WIDE_FONTS = (
    "NotoSansCJK-Regular.ttc",
    "NotoSansCJKjp-Regular.otf",
    "ipag.ttf",
    "TakaoGothic.ttf",
    "VL-Gothic-Regular.ttf",
    "DroidSansFallbackFull.ttf",
    "DroidSansFallback.ttf",
    "wqy-microhei.ttc",
    "msgothic.ttc",
    "YuGothM.ttc",
    "ヒラギノ角ゴシック W3.ttc",
    "Hiragino Sans GB.ttc",
)
MOST_TILED = 1 << 22  # pixels of a texture with all its copies on one face
SYMBOL_DOTS = 5  # half the size of the cross for a symbol that isn't in the file


@dataclass
class Frame:
    """What to show, and how."""

    box: tuple  # the left, bottom, right and top of it on paper, in millimetres
    turn: kinds.Place | None = None  # how to turn a solid, if it's the same for all of it
    solid: bool = False  # it has depth, so nearer things hide what's behind them
    strays: int = 0  # shapes that are too far away to show
    paper: float = 1  # millimetres in the box to each one on paper, for a drawing that doesn't say what scale it's at

    @property
    def millimetres(self):
        left, bottom, right, top = self.box
        return right - left, top - bottom


def frame(drawing, aim=None):
    """A good way to show a drawing: its sheet if it has one, or everything in it. Or what an `Aim` says to show."""
    if aim and aim.box:
        whole = frame(drawing, looking.Aim(replace(aim.view, box=None)))
        return replace(whole, box=looking.on_paper(drawing, aim.view), strays=0)
    seen = list(drawing.walk())
    tilted = any(view.open and view.turn and not view.turn.flat for view in drawing.views.values())
    tilted = tilted or bool(aim and aim.turn and not aim.turn.flat)
    solid = tilted or any(map(has_depth, seen))
    turn = aim and aim.turn or (way_to_face(drawing, seen) if solid else None)
    if drawing.front and (aim.sheet if aim else not solid):
        return Frame((0, 0, *drawing.millimetres), turn, solid)
    lens = _Lens(drawing, Frame(EMPTY, turn, solid), (1, 1), 0)
    boxes = []
    for found in seen:
        with_text = [lens.box(shape, found) for shape in _whole(found, lens)]
        boxes += [box for box in with_text if box]
    if not boxes:
        return Frame(EMPTY, turn, solid)
    box, strays = geometry.without_strays(boxes)
    (left, bottom, right, top) = box
    longest = max(right - left, top - bottom) or 1
    # Something that's nearly a line still needs a picture.
    wide, high = (max(length, longest / THINNEST) for length in (right - left, top - bottom))
    x, y = (left + right) / 2, (bottom + top) / 2
    wide, high = wide / 2 + longest * BORDER, high / 2 + longest * BORDER
    known = drawing.views or any(layer.scale for layer in drawing.layers.values()) or any(found.scale for found in seen)
    paper = 1 if known or not longest else longest / PAGE
    return Frame((x - wide, y - high, x + wide, y + high), turn, solid, strays, paper)


def size_at(millimetres, dpi):
    return tuple(max(1, math.ceil(length * density / 25.4)) for length, density in zip(millimetres, dpi, strict=True))


def usual_dpi(millimetres):
    """72, unless the picture would be tiny or huge."""
    longest = max(millimetres) / 25.4
    return min(max(DEFAULT_DPI, SMALLEST / longest), LARGEST / longest)


def draw(drawing, size=None, dpi=None, show=None, guides=False):
    """A picture of a drawing, which fits in a size in pixels if it's given one, and notes on what it lacks.

    `show` is what to show of it, as `oldcad.write` says. With `guides` there are guide lines too.
    """
    drawing, aim = looking.at(redrawn.up_to_date(drawing), show)
    view = frame(drawing, aim)
    lengths = view.millimetres
    fits = size and not dpi
    dpi = dpi or (min(pixels * 25.4 / length for pixels, length in zip(size, lengths, strict=True)) if size else None)
    dpi = dpi or usual_dpi(lengths)
    found = size_at(lengths, (dpi, dpi))
    size = tuple(map(min, found, size)) if fits else found  # as rounding up can make it one more than that
    Image._decompression_bomb_check(size)
    return render(drawing, size, (dpi / 25.4,) * 2, 25.4 / usual_dpi(lengths), view, guides), missing_parts(
        drawing, view
    )


def missing_parts(drawing, view=None):
    """What can't be drawn, or only roughly, because the file doesn't have it."""
    missing = set()
    for found in drawing.walk():
        shape = found.shape
        pen = getattr(shape, "pen", None)
        if isinstance(shape, kinds.Text) and shape.font not in lettering.KNOWN:
            missing.add(f"font {shape.font}".strip())
        elif isinstance(shape, kinds.Reference):
            missing.add(f"symbol {shape.name}")
        elif isinstance(shape, kinds.Picture) and not pixels.opened(shape.data):
            missing.add(f"picture {shape.name}".strip())
        elif isinstance(shape, kinds.Dimension):
            missing.add("dimensions")
        elif isinstance(shape, (kinds.Area, *SOLIDS)) and shape.fill:
            if shape.fill.pattern:
                missing.add(f"pattern {shape.fill.pattern}")
            if shape.fill.texture and not pixels.opened(shape.fill.texture.data):
                missing.add(f"texture {shape.fill.texture.name}".strip())
        elif isinstance(shape, curves.STROKES) and pen.name:
            missing.add(f"line style {pen.name}")
    if view and view.strays:
        missing.add(f"{view.strays} shapes far away from the others")
    return sorted(missing)


def render(drawing, size, scale, dot, view=None, guides=False):
    """Draw everything, given how many pixels to a millimetre there are and how many millimetres to a dot."""
    view = view or frame(drawing)
    pixels = tuple(length * SUPERSAMPLE for length in size)
    lens = _Lens(drawing, view, tuple(length * SUPERSAMPLE for length in scale), pixels[1], dot)
    lens.guides = guides
    paints = lens.paints()
    image = Image.new("RGB", size)
    rows = max(1, BAND_PIXELS // (pixels[0] * SUPERSAMPLE))
    for top in range(0, size[1], rows):
        height = min(rows, size[1] - top)
        band = _Band(pixels[0], height * SUPERSAMPLE, top * SUPERSAMPLE, drawing.paper, pixels[1])
        for paint in paints:
            band.paint(*paint)
        image.paste(band.image.reduce(SUPERSAMPLE), (0, top))
    return image


def _whole(found, lens):
    """A shape where it's seen, in simpler parts if it has to be."""
    shape = found.shape
    if found.place:
        if isinstance(shape, kinds.Text) and not (found.place.level or shape.on_paper or shape.along):
            # Its lines can be turned in space, and not only on the flat.
            shape = lettering.lines(shape) if shape.font in lettering.KNOWN else shape
        size = max(found.place.scale) or 1
        shape = curves.moved(shape, found.place, lens.flat(found) * min(1, size))
    if isinstance(shape, kinds.Table):
        return parts.table(shape)
    if isinstance(shape, kinds.Text) and shape.along:
        return parts.text_along(shape, lens.flat(found))
    if isinstance(shape, kinds.Text) and (shape.font in lettering.KNOWN or shape.underlined):
        if shape.on_paper:
            size = lens.millimetre(found)
            sizes = {name: getattr(shape, name) * size for name in ("height", "width", "length")}
            shape = replace(shape, **sizes, on_paper=False)
        if shape.font in lettering.KNOWN:
            return [lettering.lines(shape)]
        return [shape, *parts.underlines(shape)]
    if isinstance(shape, kinds.Dimension):
        return dimensions.in_parts(shape, 2.5 * lens.millimetre(found))
    if isinstance(shape, (kinds.Line, kinds.Arc)) and any(shape.ends):
        return [shape, *parts.line_ends(shape, lens.millimetre(found))]
    return [shape]


class _Lens:
    """Works out where the shapes go, in supersampled pixels."""

    def __init__(self, drawing, view, scale, bottom, dot=1):
        self.drawing = drawing
        self.view = view
        self.scale = scale
        self.bottom = bottom
        self.dot = dot * min(scale)
        self.sheet_unit = UNITS[drawing.front.unit] if drawing.front else 1
        self.points = 0
        self.guides = False  # whether to draw those

    def zoom(self, found):
        """How many of the sheet's units there are to each of the shape's own."""
        view = self.drawing.views.get(found.view)
        unit = UNITS.get(view and view.unit or self.drawing.unit, 1)
        layer = self.drawing.layers.get(found.layer)
        scale = found.scale or layer and layer.scale or view and view.scale or 1
        return unit / (scale * self.sheet_unit)

    def pixels(self, found):
        """How many pixels there are to each of the shape's units."""
        return self.zoom(found) * self.sheet_unit * min(self.scale)

    def flat(self, found):
        return FLATNESS / self.pixels(found)

    def millimetre(self, found):
        """How long one on the paper is, in the shape's units."""
        return min(self.scale) * self.view.paper / self.pixels(found)

    def turn(self, found):
        view = self.drawing.views.get(found.view)
        return view and view.turn or self.view.turn

    def place(self, found):
        """A function that says where a point goes."""
        view, zoom = self.drawing.views.get(found.view), self.zoom(found)
        origin, corner = (view.origin, view.corner) if view else ((0, 0), (0, 0))
        scale = tuple(length * self.sheet_unit for length in self.scale)
        left, low = self.view.box[:2]
        left, bottom = left * self.scale[0], self.bottom + low * self.scale[1]
        turn = self.turn(found)

        def go(point):
            if turn:
                point = turn.point(point)
            x, y = (
                ((place + start) * zoom + edge) * size for place, start, edge, size in zip(point, origin, corner, scale)
            )
            return x - left, bottom - y

        return go

    def edges(self, found):
        """The left, top, right and bottom of the view that a shape is in."""
        view = self.drawing.views.get(found.view)
        if view is None or view.size is None:
            return 0, 0, math.inf, math.inf
        zoom = self.zoom(found)
        (left, low), (width, height) = view.corner, view.size
        across, up = (length * self.sheet_unit for length in self.scale)
        x, y = self.view.box[0] * self.scale[0], self.bottom + self.view.box[1] * self.scale[1]
        right, high = left + width * zoom, low + height * zoom
        return left * across - x, y - high * up, right * across - x, y - low * up

    def box(self, shape, found):
        """The left, bottom, right and top of a shape on paper, in millimetres."""
        go = self.place(found)
        points = []
        if isinstance(shape, SOLIDS):
            points = [go(point) for point in mesh(shape, self.flat(found) * 100).points]
        elif isinstance(shape, kinds.Area):
            points = [go(point) for boundary in curves.boundaries(shape, self.flat(found)) for point in boundary]
        elif isinstance(shape, kinds.Picture):
            points = [go(point) for point in shape.corners]
        elif isinstance(shape, kinds.Reference):
            points = [go(shape.place.origin[:2])]
        else:
            for _, lists, _, _ in self.shape(shape, found):
                points += [go(point) for line in lists for point in line]
        points = [point for point in points if all(abs(value) < FURTHEST for value in point)]
        if not points:
            return None
        xs, ys = zip(*points, strict=True)
        return min(xs), -max(ys), max(xs), -min(ys)

    def paints(self):
        """Each thing to paint: a kind, some lists of points, a colour, a width or cover, and the view's edges."""
        done, flat, pieces = (
            [],
            [],
            {},
        )  # which are by the edges of their view, as nothing in one hides what's in another
        for found in self.drawing.walk():
            go, edges = self.place(found), self.edges(found)
            for shape in _whole(found, self):
                layer = found.layer if shape.layer is None else shape.layer
                # Something that isn't turned goes over or under the solids by its order in the file.
                in_order = self.view.solid and not self.turn(found)
                if self.view.solid and not in_order and not isinstance(shape, kinds.Text):
                    pieces.setdefault(edges, []).extend(self.pieces(shape, found, layer))
                    continue
                for kind, lists, colour, detail in self.shape(shape, found):
                    self.points += sum(map(len, lists))
                    lists = [[go(point) for point in points] for points in lists]
                    if any(not abs(value) < FURTHEST for points in lists for point in points for value in point):
                        continue
                    if in_order and pieces:
                        done += self.faces(pieces)
                        pieces = {}
                    paint = kind, lists, colour and self.colour(colour, layer, found), detail, edges
                    (done if in_order else flat).append(paint)
            if self.points > MOST_POINTS:
                self.drawing.note("object-lost: There's too much in the drawing to show all of it")
                break
        return [*done, *self.faces(pieces), *flat]

    def colour(self, colour, layer, found):
        rgb = self.drawing.rgb(colour, layer, found.colour)
        if rgb is None:
            return (0, 0, 0) if sum(self.drawing.paper) > 382 else (255, 255, 255)
        return tuple(rgb)

    def pieces(self, shape, found, layer):
        """The faces and lines of something with depth, in pixels and with heights that match."""
        go, turn = self.place(found), self.turn(found) or kinds.Place()
        deep = self.pixels(found)

        def put(point):
            return *go(point), turn.point((*point, 0) if len(point) == 2 else point)[2] * deep

        flat = self.flat(found)
        if isinstance(shape, kinds.Picture) and (image := self.image(shape, found)):
            look = image, [put(corner) for corner in shape.corners]
            return [Piece([put(corner) for corner in shape.corners], [False] * 4, (look, None, None))]
        pen, fill = getattr(shape, "pen", None), getattr(shape, "fill", None)
        ink = pen and self.colour(pen.colour, layer, found)
        weight = pen and max(SUPERSAMPLE, round(pen.weight * self.dot))
        if isinstance(shape, (*SOLIDS, kinds.Area)):
            if isinstance(shape, kinds.Area):
                points = geometry.join_holes(curves.boundaries(shape, flat))
                lists = [(points, [bool(pen) and len(shape.boundaries) == 1] * len(points))]
            else:
                shape = mesh(shape, flat)
                corners = [put(point) for point in shape.points]
                if fill is None:
                    self.points += 2 * len(shape.points)
                    lines = [[put(point) for point in edge] for edge in shape.edges]
                    return [Piece(line, [True, False], (None, ink, weight)) for line in lines if pen]
                lists = [
                    ([corners[place] for place in face], sides if pen else [False] * len(face))
                    for face, sides in zip(shape.faces, shape.sides(), strict=True)
                ]
                self.points += sum(map(len, shape.faces))
                rgb, cover = self.colour(fill.colour, layer, found), 0.5 if fill.shade else fill.cover
                paint = textures.tinted(fill, rgb), fill.shine, _Coat(cover)
                if not (fill.texture and shape.on_texture and pixels.opened(fill.texture.data)):
                    return [Piece(points, sides, (paint, ink, weight)) for points, sides in lists if len(points) > 2]
                pieces = []
                for number, (points, sides) in enumerate(lists):
                    spots = number < len(shape.on_texture) and shape.on_texture[number]
                    real = [shape.points[place] for place in shape.faces[number]]
                    for some, own, skin in textures.skins(fill.texture, real, spots, put) if spots else ():
                        look = (rgb, fill.shine, _Coat(cover, skin)) if skin else paint
                        ends = [a and sides[place] for a, place in zip(own, some, strict=True)]
                        pieces.append(Piece([points[place] for place in some], ends, (look, ink, weight)))
                    if not spots and len(points) > 2:
                        pieces.append(Piece(points, sides, (paint, ink, weight)))
                return pieces
            rgb = textures.tinted(fill, self.colour(fill.colour, layer, found))
            cover = 1 if fill.back else 0.5 if fill.shade else fill.cover
            look = (rgb, fill.shine, _Coat(cover)), ink, weight, fill.dots
            return [Piece([put(p) for p in points], sides, look) for points, sides in lists]
        pieces = []
        for kind, lines, colour, width in self.shape(shape, found):
            if kind == "lines":
                colour = self.colour(colour, layer, found)
                for line in lines:
                    self.points += len(line)
                    line = [put(point) for point in line]
                    for a, b in itertools.pairwise(line):
                        pieces.append(Piece([a, b], [True, False], (None, colour, width)))
        return pieces

    def faces(self, views):
        return [paint for edges, pieces in views.items() for paint in self.view_faces(pieces, edges)]

    def view_faces(self, pieces, edges):
        """Paint the nearest last. Faces that look away from the light are darker."""
        pieces = [piece for piece in pieces if all(abs(value) < FURTHEST for point in piece.points for value in point)]
        size = max((abs(value) for piece in pieces for point in piece.points for value in point), default=0) or 1
        small = [
            Piece([(x / size, -y / size, z / size) for x, y, z in piece.points], piece.sides, piece.look)
            for piece in pieces
        ]
        paints = []
        clear = None  # the last piece, if it's see-through
        for piece in back_to_front(small):
            paint, ink, weight, *dots = piece.look
            before, clear = clear, None
            points = [(x * size, -y * size) for x, y, _ in piece.points]
            if paint and isinstance(paint[0], Image.Image):
                # Only a part of it, if something goes through it.
                image, (low, _, right, left) = paint
                corners = [corner[:2] for corner in (left, right, low)]
                paints.append(("picture", [corners, points], None, image, edges))
            elif paint and any(dots):
                # A pattern is flat colours, which the light doesn't change.
                paints.append(("dots", [points], paint[0], (dots[0], max(1, round(self.dot))), edges))
            elif paint:
                rgb, shine, coat = paint
                colour = lit(rgb, shine, piece.normal)
                if coat.skin:
                    light = lit((0,) * 3, shine, piece.normal)[0], lit((255,) * 3, shine, piece.normal)[0]
                    paints.append(("skin", [points], rgb, replace(coat, light=light), edges))
                elif coat.cover < 1:
                    if before and before.look[0] is paint and _in_line(before, piece):
                        # Where the parts of a face meet, they'd be there twice.
                        paints[-1][1].append(points)
                    else:
                        paints.append(("glass", [points], colour, coat, edges))
                    clear = None if ink and any(piece.sides) else piece
                else:
                    paints.append(("area", [points], colour, 1, edges))
            if ink:
                around = [*points, points[0]] if paint else points
                lines = [[a, b] for a, b, side in zip(around, around[1:], piece.sides) if side]
                if lines:
                    paints.append(("lines", lines, ink, weight, edges))
        return paints

    def shape(self, shape, found):
        """What to paint for a flat shape, in its own units."""
        flat = self.flat(found)
        if isinstance(shape, curves.STROKES):
            lines = curves.strokes(shape, flat)
            return self.lines(lines, shape.pen, found)
        if isinstance(shape, kinds.Area):
            return self.area(shape, found)
        if isinstance(shape, kinds.Text):
            return self.text(shape, found)
        if isinstance(shape, kinds.Picture):
            if image := self.image(shape, found):
                low, _, right, left = shape.corners
                return [("picture", [[left, right, low]], None, image)]
            return self.lines([[*shape.corners, shape.corners[0]]], kinds.Pen(), found)
        if isinstance(shape, kinds.Reference):
            x, y = shape.place.origin[:2]
            arm = SYMBOL_DOTS * self.dot / self.pixels(found)
            cross = [[(x - arm, y - arm), (x + arm, y + arm)], [(x - arm, y + arm), (x + arm, y - arm)]]
            return self.lines(cross, kinds.Pen(colour=shape.colour), found)
        if isinstance(shape, kinds.Guide) and self.guides:
            left, bottom, right, top = self.view.box
            reach = (abs(left) + abs(right) + abs(bottom) + abs(top)) / self.zoom(found)
            middle = math.hypot(*shape.points[0][:2])
            line = guides.drawn(shape, reach + middle)
            return self.lines(curves.strokes(line, flat), line.pen, found) if line else []
        # Markers are only for the screen.
        return []

    def image(self, shape, found):
        """What to paint for a picture, without more pixels than there's room for, or None if it can't be opened."""
        image, size = pixels.opened(shape.data), self.pixels(found)
        if not image:
            return None
        room = [max(1, length * size) for length in shape.place.scale]
        times = [max(1, int(length / space)) for length, space in zip(image.size, room, strict=True)]
        return image.reduce(tuple(times)) if max(times) > 1 else image

    def lines(self, lines, pen, found):
        # The thinnest is still a whole pixel, as it would fade away otherwise. One that's meant to be faint isn't.
        width = max(SUPERSAMPLE * min(1, pen.weight), round(pen.weight * self.dot))
        if pen.inside and pen.weight > 1:
            frames = [self.inside(line, width / self.pixels(found)) for line in lines]
            if all(frames):
                return [("area", frame, pen.colour, 1) for frame in frames]
        across, dashes = pen.width, pen.dashes
        if pen.on_paper:
            size = self.millimetre(found)
            across, dashes = across * size, tuple(dash * size for dash in dashes)
        if dashes and sum(dashes) > 0:
            pattern = [*dashes, *dashes] if len(dashes) % 2 else dashes
            lines = geometry.split_dashes(lines, pattern, MOST_DASHES)
        if 0 < across * self.pixels(found) <= SUPERSAMPLE:
            across, width = 0, SUPERSAMPLE
        # A dot is a pixel on X-CAD's own screen, however wide the line is.
        dots = [count * self.dot / self.pixels(found) for count in pen.dots]
        if across and pen.filled:
            lines = geometry.split_dashes(lines, dots, MOST_DASHES) if dots else lines
            long = [line for line in lines if not pen.round or len({tuple(point[:2]) for point in line}) > 1]
            edges = [geometry.widen(line, across) for line in long]
            if pen.round:
                ends = {tuple(end[:2]) for line in lines if line for end in (line[0], line[-1])}
                edges += [geometry.disc(end, across / 2, self.flat(found)) for end in sorted(ends)]
            return [("area", [edge], pen.colour, 1) for edge in edges if edge]
        if across:
            lines = [edge for line in lines if (edge := geometry.widen(line, across))]
        if dots:
            lines = geometry.split_dashes(lines, dots, MOST_DASHES)
        return [("lines", lines, pen.colour, width)]

    def area(self, shape, found):
        flat, fill = self.flat(found), shape.fill
        boundaries = curves.boundaries(shape, flat)
        cover = 0.5 if fill.shade else fill.cover
        paints = []
        if fill.back:
            paints.append(("area", boundaries, fill.back, 1))
        rules = fill.rules
        for rule in rules:
            lines = ruling.lines(boundaries, rule, self.millimetre(found))
            if rule.pen:
                paints += self.lines(lines, rule.pen, found)
            else:
                paints.append(("lines", lines, fill.colour, max(SUPERSAMPLE, round(self.dot))))
        if not rules and fill.dots:
            paints.append(("dots", boundaries, fill.colour, (fill.dots, max(1, round(self.dot)))))
        elif not rules:
            skin = self.tiled(fill.texture, boundaries, found)
            paints.append(("skin", boundaries, fill.colour, _Coat(cover, skin)) if skin else
                          ("area", boundaries, fill.colour, cover))  # fmt: skip
        if shape.pen:
            paints += self.lines(curves.strokes(shape, flat), shape.pen, found)
        return paints

    def tiled(self, texture, boundaries, found):
        """A texture with its dots as big as the screen's, or None if there isn't one that can be shown."""
        image = texture and pixels.opened(texture.data)
        points = [point for points in boundaries for point in map(self.place(found), points)] if image else []
        if not points or any(not abs(value) < FURTHEST for point in points for value in point):
            return None
        corner, dot = [math.floor(min(values)) for values in zip(*points, strict=True)], max(1, round(self.dot))
        return textures.Skin.level(texture, corner, image.width * dot, -image.height * dot)

    def inside(self, line, width):
        """Both edges of a line that's all inside a closed one. A small shape gets a thinner one."""
        if len(line) < 4 or math.dist(line[0], line[-1]) > width / 100:
            return None
        points = line[:-1]
        xs, ys = zip(*points, strict=True)
        width = min(width, INSET * min(max(xs) - min(xs), max(ys) - min(ys)))
        turn = sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(points, [*points[1:], points[0]], strict=True))
        try:
            return points, geometry.offset([points[-1], *points, points[0]], math.copysign(width, turn))[1:-1]
        except ZeroDivisionError:
            return None

    def text(self, shape, found):
        """Pillow's own font, in the place of one that isn't in the file."""
        if shape.on_paper:
            size = self.millimetre(found)
            shape = replace(shape, height=shape.height * size, width=shape.width * size, length=shape.length * size)
        font = ImageFont.load_default(STAND_IN_SIZE)
        rows = [accents.plain(line[:MOST_LETTERS], font) for line in shape.text.splitlines()]
        if any(not accents.has(font, letter) for letter in set("".join(row for row, _ in rows))):
            font = _wide_font() or font
            rows = [accents.plain(line[:MOST_LETTERS], font, roughly=True) for line in shape.text.splitlines()]
        capital = font.getbbox("H", anchor="ls")
        tall = shape.height / -capital[1]  # the view's units in each of the font's pixels
        wide = tall * STAND_IN_WIDTH * shape.width / shape.height if shape.height else 0
        cos, sin, lean = math.cos(shape.angle), math.sin(shape.angle), math.tan(shape.slant)
        flip = -1 if shape.mirrored else 1
        more = BOLDER * shape.bold
        paints = []
        if shape.length:
            longest = max((font.getlength(line) for line, _ in rows), default=0)
            wide = shape.length / longest if longest else 0
        for number, (line, marks) in enumerate(rows):
            left, top, right, bottom = font.getbbox(line, anchor="ls")
            if right <= left or bottom <= top or not wide or not tall:
                continue
            length, across, places = font.getlength(line), wide, [(0, line)]
            figure = font.getlength("0")
            step = figure * (1 + shape.letter_spacing)
            if not shape.proportional and shape.width > 0 and 0 < len(line) * step < 4 * MOST_LETTERS * figure:
                # Every letter is in the middle of a place that's as wide as a figure, or as two for a wide one.
                across = shape.width / figure
                most, wide_kinds = _places_in(shape, [row for row, _ in rows])
                gap = most * step - shape.length / across if shape.length else step - figure
                sizes = _places(line, wide_kinds)
                starts = [0, *itertools.accumulate(sizes)]
                length = starts[-1] * step - gap
                places = [
                    (at * step + (figure + (size - 1) * step - font.getlength(letter)) / 2, letter)
                    for at, size, letter in zip(starts, sizes, line)
                ]
                left, right = -capital[2], math.ceil(starts[-1] * step) + capital[2]
            elif (
                shape.length
                and shape.letter_spacing > 0
                # The letters can't have less than a tenth of it, as the picture of them would be too long.
                and 0.9 * wide * length > (len(line) - 1) * shape.width * shape.letter_spacing
            ):
                # The letters are as wide as they'd be anyway, and the rest of the length is between them.
                gap = shape.width * shape.letter_spacing
                across = wide - (len(line) - 1) * gap / length
                ends = [font.getlength(line[:place]) + place * gap / across for place in range(len(line))]
                places = list(zip(ends, line, strict=True))
                length += (len(line) - 1) * gap / across
                right = math.ceil(length) + capital[2]
            start = {"left": 0, "centre": length / 2, "right": length}[shape.align]
            strokes = []
            for place, mark in marks:
                at = places[place][0] if len(places) == len(line) else font.getlength(line[:place])
                box = font.getbbox(line[place], anchor="ls")
                box = box[0] + at, box[1], box[2] + at, box[3]
                strokes += accents.lines(mark, box, -capital[1])
            if strokes:
                room = STAND_IN_SIZE // 10
                xs, ys = zip(*itertools.chain(*strokes), strict=True)
                left, top = min(left, math.floor(min(xs)) - room), min(top, math.floor(min(ys)) - room)
                right, bottom = max(right, math.ceil(max(xs)) + room), max(bottom, math.ceil(max(ys)) + room)
            # A bold letter is the usual one with a line round it, and takes up no more of the row.
            left, top, right, bottom = left - more, top - more, right + more, bottom + more
            picture = Image.new("L", (right - left, bottom - top))
            pencil = ImageDraw.Draw(picture)
            for at, letters in places:
                pencil.text((at - left, -top), letters, 255, font, anchor="ls", stroke_width=more)
            for stroke in strokes:
                pencil.line([(x - left, y - top) for x, y in stroke], 255, STAND_IN_SIZE // 12 + 2 * more, "curve")
            corners = []
            for x, y in ((left, top), (right, top), (left, bottom)):
                up = -y * tall - number * shape.line_spacing * shape.height
                along = (x - start) * across + up * lean
                up *= flip
                corner = shape.position[0] + along * cos - up * sin, shape.position[1] + along * sin + up * cos
                corners.append((*corner, *shape.position[2:]))
            paints.append(("picture", [corners], shape.pen.colour, picture))
        return paints


@dataclass(frozen=True)
class _Coat:
    """How something is covered."""

    cover: float  # how much of what's behind it is hidden
    skin: textures.Skin | None = None
    light: tuple = (0, 255)  # what black and white look like in the light that there is


def _in_line(one, other):
    """Whether two faces are in the same plane."""
    away = (sum(a * b for a, b in zip(one.normal, piece.points[0], strict=True)) for piece in (one, other))
    return math.dist(one.normal, other.normal) < 1e-6 and abs(next(away) - next(away)) < 1e-6


class _Band:
    """Some rows of the picture, in supersampled pixels."""

    def __init__(self, width, height, top, paper, bottom):
        self.image = Image.new("RGB", (width, height), paper)
        self.paper = paper
        self.top = top
        self.bottom = bottom  # of the whole picture

    def paint(self, kind, lists, colour, detail, edges):
        """Paint what's in this band and inside the view."""
        if kind == "picture":
            self.picture(lists, colour, detail, edges)
            return
        near = self.near(edges, detail + 1 if kind == "lines" else 1)
        if near[0] >= near[2] or near[1] >= near[3]:
            return
        # Lines keep their exact slope from one band to the next if they aren't cut at the edges.
        far = self.near(edges, MARGIN)
        clip = geometry.clip_line if kind == "lines" else geometry.clip_area
        clipped = []
        for points in lists:
            if len(points) < 2:
                continue
            if kind == "lines" and detail == SUPERSAMPLE and all(map(_straight, points, points[1:])):
                points = [(_within(x, self.image.width), _within(y, self.bottom)) for x, y in points]
            xs, ys = [x for x, _ in points], [y for _, y in points]
            if max(xs) < near[0] or min(xs) > near[2] or max(ys) < near[1] or min(ys) > near[3]:
                continue
            if min(xs) < far[0] or max(xs) > far[2] or min(ys) < far[1] or max(ys) > far[3]:
                clipped += clip(points, far) if kind == "lines" else [clip(points, far)]
            else:
                clipped.append(points)
        # Pillow rounds towards zero, which isn't the same way for what's above the band.
        clipped = [
            [(math.floor(x), math.floor(y) - self.top) for x, y in points] for points in clipped if len(points) > 1
        ]
        if kind == "lines":
            self.lines(clipped, colour, detail)
        elif clipped and kind == "dots":
            self.area(clipped, colour, 1, *detail)
        elif clipped and kind in ("skin", "glass"):
            self.area(clipped, colour, detail.cover, coat=detail, join=kind == "glass")
        elif clipped:
            self.area(clipped, colour, detail)

    def near(self, edges, margin):
        """The part of a view that's in this band, or within a margin of it."""
        return (
            max(edges[0], -margin),
            max(edges[1], self.top - margin),
            min(edges[2], self.image.width + margin),
            min(edges[3], self.top + self.image.height + margin),
        )

    def lines(self, lists, colour, width):
        if width < SUPERSAMPLE:
            share = width / SUPERSAMPLE
            colour = tuple(round(a * share + b * (1 - share)) for a, b in zip(colour, self.paper, strict=True))
            width = SUPERSAMPLE
        draw = ImageDraw.Draw(self.image)
        for points in lists:
            xs, ys = [x for x, _ in points], [y for _, y in points]
            if max(xs) - min(xs) < 1 and max(ys) - min(ys) < 1:
                # Pillow doesn't draw a line that goes nowhere, but X-CAD puts a dot there.
                left, top = round(xs[0] - width / 2), round(ys[0] - width / 2)
                draw.rectangle((left, top, left + width - 1, top + width - 1), colour)
            elif width == SUPERSAMPLE and all(a[0] == b[0] or a[1] == b[1] for a, b in itertools.pairwise(points)):
                for box in _on_pixels(points):
                    draw.rectangle(box, colour)
            else:
                draw.line(points, colour, width, joint="curve")

    def area(self, lists, colour, cover, dots=(), dot=1, coat=None, join=False):
        if len(lists) == 1 and cover == 1 and not dots and not coat:
            ImageDraw.Draw(self.image).polygon(lists[0], colour)
            return
        lists = [geometry.clip_area(points, (0, 0, *self.image.size)) for points in lists]
        lists = [points for points in lists if points]
        if not lists:
            return
        boxes = [self.box(points) for points in lists]
        left, top = min(box[0] for box in boxes), min(box[1] for box in boxes)
        size = max(box[2] for box in boxes) - left, max(box[3] for box in boxes) - top
        mask = Image.new("1", size)
        for points, box in zip(lists, boxes, strict=True):
            part = Image.new("1", (box[2] - box[0], box[3] - box[1]))
            ImageDraw.Draw(part).polygon([(x - box[0], y - box[1]) for x, y in points], 1)
            place = box[0] - left, box[1] - top, box[2] - left, box[3] - top
            both = ImageChops.logical_or if join else ImageChops.logical_xor
            mask.paste(both(mask.crop(place), part), place)
        if dots:
            mask = ImageChops.logical_and(mask, _dotted(size, left, top + self.top, dots, dot))
        elif cover == 0.5 and not coat:
            # Every other pixel, which come out as an even mix.
            mask = ImageChops.logical_and(mask, _chequers(size, left + top + self.top))
        elif cover < 1:
            mask = mask.convert("L").point(lambda level: round(level * cover))
        if coat and coat.skin:
            seen = _patch(coat, colour, lists, (left, top), self.top, size)
            self.image.paste(
                seen.convert("RGB"), (left, top), ImageChops.multiply(mask.convert("L"), seen.getchannel("A"))
            )
            return
        self.image.paste(colour, (left, top), mask)

    def box(self, points):
        """The whole pixels that hold some points."""
        xs, ys = [x for x, _ in points], [y for _, y in points]
        return math.floor(min(xs)), math.floor(min(ys)), math.floor(max(xs)) + 1, math.floor(max(ys)) + 1

    def picture(self, lists, colour, picture, edges):
        """Paint a picture, or a colour through a mask, given where its top left, top right and bottom left corners go.

        If there's another list, it's the corners of the part to paint.
        """
        corners, *part = lists
        (ax, ay), (bx, by), (cx, cy) = ((x, y - self.top) for x, y in corners)
        xs, ys = (ax, bx, cx, bx + cx - ax), (ay, by, cy, by + cy - ay)
        left, top = max(0, min(xs), edges[0]), max(0, min(ys), edges[1] - self.top)
        right = min(self.image.width, max(xs), edges[2])
        bottom = min(self.image.height, max(ys), edges[3] - self.top)
        across, down = (bx - ax, by - ay), (cx - ax, cy - ay)
        size = across[0] * down[1] - across[1] * down[0]
        if left >= right or top >= bottom or abs(size) < 1:
            return
        left, top, right, bottom = math.floor(left), math.floor(top), math.ceil(right), math.ceil(bottom)
        a, b = down[1] / size * picture.width, -down[0] / size * picture.width
        d, e = -across[1] / size * picture.height, across[0] / size * picture.height
        x, y = left - ax, top - ay
        matrix = a, b, a * x + b * y, d, e, d * x + e * y
        size = right - left, bottom - top
        if colour:
            how = Image.Transform.AFFINE, matrix, Image.Resampling.BILINEAR
            self.image.paste(colour, (left, top), picture.transform(size, *how))
            return
        # The pixels of old pictures have sharp edges when they're big.
        seen = picture.transform(size, Image.Transform.AFFINE, matrix, Image.Resampling.NEAREST)
        mask = seen.getchannel("A")
        for points in part:
            shown = Image.new("L", size)
            ImageDraw.Draw(shown).polygon([(x - left, y - self.top - top) for x, y in points], 255)
            mask = ImageChops.darker(mask, shown)
        self.image.paste(seen.convert("RGB"), (left, top), mask)


def _patch(coat, colour, lists, corner, above, size):
    """The part of a texture that's in a box, with its colour and the light. `above` is how far down the band starts."""
    skin, image = coat.skin, pixels.opened(coat.skin.texture.data)
    (left, top), (wide, high) = corner, size
    points = [(x, y + above) for points in lists for x, y in points]
    across, up = zip(*map(skin.spot, points), strict=True)
    low = math.floor(min(across)), math.floor(min(up))
    copies = tuple(max(1, math.ceil(max(some)) - least) for some, least in zip((across, up), low, strict=True))
    # There's no use for more pixels than there are on the screen.
    seen = (max(across) - min(across)) * image.width * (max(up) - min(up)) * image.height
    times = max(1, int(math.sqrt(seen / (wide * high))))
    while math.prod(copies) * (image.width / times + 1) * (image.height / times + 1) > MOST_TILED and (
        times < max(image.size)
    ):
        times *= 2
    if math.prod(copies) > MOST_TILED:
        whole, copies, low = (
            Image.new("RGBA", (1, 1), (*(pixels.average(skin.texture.data) or colour), 255)),
            (1, 1),
            (0, 0),
        )
        skin = replace(skin, rows=((0, 0, 0.5), (0, 0, 0.5), (0, 0, 1)))
    else:
        whole = _tiled(skin.texture.data, times, copies)
    # From a place on the screen to one in the copies, whose first row is at the top.
    (a, b, c), (d, e, f), (g, h, i) = skin.rows
    start = left, top + above
    c, f, i = (one * start[0] + two * start[1] + three for one, two, three in ((a, b, c), (d, e, f), (g, h, i)))
    rows = (
        [(p - low[0] * q) * whole.width / copies[0] for p, q in zip((a, b, c), (g, h, i), strict=True)],
        [((low[1] + copies[1]) * q - p) * whole.height / copies[1] for p, q in zip((d, e, f), (g, h, i), strict=True)],
    )
    i = i or 1e-12
    numbers = [value / i for value in (*rows[0], *rows[1], g, h)]
    seen = whole.transform(size, Image.Transform.PERSPECTIVE, numbers, Image.Resampling.NEAREST)
    dark, bright = coat.light
    levels = [round(dark + (bright - dark) * level * own / 255 / 255) for own in colour for level in range(256)]
    return seen.point([*levels, *range(256)])


@lru_cache(32)
def _tiled(data, times, copies):
    """Some copies of a picture side by side, with fewer pixels than it has."""
    image = pixels.opened(data)
    image = image.reduce(times) if times > 1 else image
    whole = Image.new("RGBA", (image.width * copies[0], image.height * copies[1]))
    for x, y in itertools.product(range(copies[0]), range(copies[1])):
        whole.paste(image, (x * image.width, y * image.height))
    return whole


@lru_cache(1)
def _wide_font():
    """A font for the letters that Pillow's own doesn't have, or None if there isn't one here."""
    for name in WIDE_FONTS:
        try:
            return ImageFont.truetype(name, STAND_IN_SIZE)
        except OSError:
            continue
    return None


def _places(line, wide_kinds):
    """How many places each letter takes up, in a font where they're all as wide or twice as wide as a figure."""
    return [2 if not wide_kinds or east_asian_width(letter) in wide_kinds else 1 for letter in line]


def _places_in(text, lines):
    """The most places in any line of a text, and the kinds of letters that take up two, or "" if all of them do."""
    most, most_wide = (max(sum(_places(line, kinds)) for line in lines) for kinds in ("WF", "WFA"))
    # A sign such as ° is only wide in some fonts, and the length of the text can tell.
    known = (text.length / text.width + text.letter_spacing) / (1 + text.letter_spacing) if text.length else 0
    whole = 2 * max(map(len, lines))
    if most_wide < whole and whole - 0.99 < known < whole + 0.01:  # as it can end with a gap or without it
        return whole, ""
    return (most_wide, "WFA") if most < most_wide and known > (most + most_wide) / 2 else (most, "WF")


def _chequers(size, odd):
    row = (size[0] + 7) // 8
    rows = b"\xaa" * row, b"\x55" * row
    return Image.frombytes("1", size, b"".join(rows[(y + odd) % 2] for y in range(size[1])))


def _dotted(size, left, top, dots, dot):
    """A pattern all over a mask. It's in step with the whole picture, so that areas side by side match."""
    side = 8 if len(dots) == 8 else 16
    step = side * dot
    tile = Image.frombytes("1", (side, side), bytes(dots)).resize((step, step), Image.Resampling.NEAREST)
    mask = Image.new("1", size)
    for x in range(-left % step - step, size[0], step):
        for y in range(-top % step - step, size[1], step):
            mask.paste(tile, (x, y))
    return mask


def _straight(a, b):
    """Whether a line goes across or up, apart from some rounding."""
    return abs(a[0] - b[0]) < TINY or abs(a[1] - b[1]) < TINY


def _within(value, most):
    """A place in the first or last pixel, if it's right on the edge of the picture, as a frame around a sheet is."""
    if abs(value) < TINY:
        return 0
    return most - 1 if abs(value - most) < TINY else value


def _on_pixels(points):
    """The boxes of a thin line that only goes across and up, moved so that each fills whole pixels."""
    closed = points[0] == points[-1]
    ends = [points[-2] if closed else None, *points[:-1]], [*points[1:], points[1] if closed else None]
    found = []
    for before, (x, y), after in zip(ends[0], points, ends[1], strict=True):
        upright = [other[0] == x and other[1] != y for other in (before, after) if other]
        level = [other[1] == y and other[0] != x for other in (before, after) if other]
        found.append(
            (
                x // SUPERSAMPLE * SUPERSAMPLE if any(upright) else x,
                y // SUPERSAMPLE * SUPERSAMPLE if any(level) else y,
                any(upright) and any(level),
            )
        )
    for a, b in itertools.pairwise(found):
        if a[:2] == b[:2]:
            continue
        across = a[1] == b[1]
        low, high = sorted((a, b), key=lambda point: point[0] if across else point[1])
        more = SUPERSAMPLE - 1 if high[2] else 0
        if across:
            yield low[0], low[1], high[0] + more, low[1] + SUPERSAMPLE - 1
        else:
            yield low[0], low[1], low[0] + SUPERSAMPLE - 1, high[1] + more
