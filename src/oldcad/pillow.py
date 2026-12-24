"""Opens drawings with Pillow. Importing this registers every format."""

import math

from PIL import Image, ImageChops, ImageDraw, ImageFile, ImageFont

from oldcad import drawing as model
from oldcad import geometry, xcad
from oldcad.errors import FormatError

DEFAULT_DPI = 72
SMALLEST, LARGEST = 640, 2048  # the longest side of a picture, unless it's given a size
SUPERSAMPLE = 4
BAND_PIXELS = 1 << 23  # supersampled pixels to hold at once
MARGIN = 1 << 14  # how far outside the picture Pillow can be asked to draw
FLATNESS = 0.5  # how far a curve can be from where it should be, in supersampled pixels
MOST_DASHES = 200000  # in one object: only a damaged file needs more
MOST_LETTERS = 1000  # in a line of text
MOST_CORNERS = 2000000  # to look at for one object's hatching
STAND_IN_SIZE = 100
STAND_IN_WIDTH = 1.7  # how much Pillow's letters are stretched to be as wide as X-CAD's usually are


class DrawingImageFile(ImageFile.ImageFile):
    """A drawing from any of the programs. The size in pixels is up to whoever loads it."""

    reader = None  # the module for the program's format

    def _open(self):
        try:
            self.drawing = self.reader.read(self.fp.read(), tolerant=ImageFile.LOAD_TRUNCATED_IMAGES)
        except FormatError as error:
            raise SyntaxError(str(error)) from error
        self._mode = "RGB"
        self._drawn = False
        width, height = self.drawing.millimetres
        dpi = DEFAULT_DPI
        longest = max(width, height) / 25.4
        dpi = min(max(dpi, SMALLEST / longest), LARGEST / longest)
        self._dpi = (dpi, dpi)
        # A dot is a pixel at the size that the drawing opens at, and grows with it.
        self._dot = 25.4 / dpi
        self._size = self._size_at(self._dpi)
        self.info["dpi"] = self._dpi
        if self.drawing.problem:
            self.info["problem"] = self.drawing.problem
        if missing := missing_parts(self.drawing):
            self.info["missing"] = missing

    def _size_at(self, dpi):
        return tuple(
            max(1, math.ceil(length / 25.4 * density - 1e-6))
            for length, density in zip(self.drawing.millimetres, dpi, strict=True)
        )

    def load(self, *, size=None, dpi=None):
        """Draw it, given a size in pixels or a DPI for the size that the paper is."""
        if size is not None and dpi is not None:
            raise ValueError("Specify size or dpi, not both")
        if size is None and dpi is None:
            if self._drawn:
                return Image.Image.load(self)
            dpi = self._dpi
        if size is not None:
            size = tuple(size)
        else:
            dpi = tuple(dpi) if isinstance(dpi, (tuple, list)) else (dpi, dpi)
            if len(dpi) != 2 or any(not math.isfinite(value) or value <= 0 for value in dpi):
                raise ValueError("DPI must be one or two positive numbers")
            size = self._size_at(dpi)
        if len(size) != 2 or any(not isinstance(value, int) or value <= 0 for value in size):
            raise ValueError("Size must be two positive integers")
        Image._decompression_bomb_check(size)
        # A sheet is rarely a whole number of pixels, and isn't stretched to be one.
        lengths = self.drawing.millimetres
        scale = tuple(
            pixels / length if dpi is None else density / 25.4
            for pixels, length, density in zip(size, lengths, dpi or size, strict=True)
        )
        self.im = render(self.drawing, size, scale, self._dot).im
        self._drawn = True
        self._size = size
        if dpi is None:
            self.info.pop("dpi", None)
        else:
            self.info["dpi"] = dpi
        return Image.Image.load(self)


def missing_parts(drawing):
    """What can't be drawn, or only roughly, because the file doesn't have it."""
    missing = set()
    for item in drawing.objects:
        if not _shows(drawing, item):
            continue
        for shape in item.picture:
            if isinstance(shape, model.Text):
                missing.add(f"font {shape.font}")
            elif isinstance(shape, model.Reference):
                missing.add(f"symbol {shape.name}")
            elif isinstance(shape, model.Dimension):
                missing.add("dimensions")
            elif isinstance(shape, model.Area) and shape.fill.pattern:
                missing.add(f"pattern {shape.fill.pattern}")
            elif (
                isinstance(shape, (model.Line, model.Arc, model.Ellipse, model.Spline, model.Hatch)) and shape.pen.name
            ):
                missing.add(f"line style {shape.pen.name}")
    return sorted(missing)


def _shows(drawing, item):
    view = drawing.views.get(item.view)
    return item.visible and view is not None and view.open


def render(drawing, size, scale, dot):
    """Draw everything, given how many pixels to a millimetre there are and how many millimetres to a dot."""
    pixels = tuple(length * SUPERSAMPLE for length in size)
    unit = model.UNITS[drawing.sheet.unit]
    scale = tuple(length * SUPERSAMPLE * unit for length in scale)
    paints = [
        paint
        for item in drawing.objects
        if _shows(drawing, item)
        for paint in _Item(drawing, item, scale, pixels[1], dot / unit * min(scale)).paints()
    ]
    image = Image.new("RGB", size)
    rows = max(1, BAND_PIXELS // (pixels[0] * SUPERSAMPLE))
    for top in range(0, size[1], rows):
        height = min(rows, size[1] - top)
        band = _Band(pixels[0], height * SUPERSAMPLE, top * SUPERSAMPLE, drawing.paper)
        for paint in paints:
            band.paint(*paint)
        image.paste(band.image.reduce(SUPERSAMPLE), (0, top))
    return image


class _Item:
    """Works out where the parts of an object go, in supersampled pixels."""

    def __init__(self, drawing, item, scale, bottom, dot):
        self.drawing = drawing
        self.item = item
        self.view = drawing.views[item.view]
        self.scale = scale
        self.bottom = bottom
        self.dot = dot
        self.zoom = self.view.zoom * min(scale)  # pixels to each of the view's units

    def place(self, point):
        x, y = self.view.place(point)
        return x * self.scale[0], self.bottom - y * self.scale[1]

    def paints(self):
        """Each thing to paint: a kind, some lists of points, a colour, a width or shade, and the view's edges."""
        left, bottom, right, top = self.view.box
        edges = left * self.scale[0], self.bottom - top * self.scale[1], right * self.scale[0]
        edges += (self.bottom - bottom * self.scale[1],)
        for shape in self.item.picture:
            layer = self.item.layer if shape.layer is None else shape.layer
            colour = self.drawing.layers[layer].colour
            for kind, lists, own, detail in self.shape(shape):
                yield kind, [[self.place(point) for point in points] for points in lists], own or colour, detail, edges

    def shape(self, shape):
        flat = FLATNESS / self.zoom
        if isinstance(shape, model.Lines):
            return self.lines(shape.lines, shape.pen)
        if isinstance(shape, model.Line):
            return self.lines([shape.points], shape.pen)
        if isinstance(shape, model.Arc):
            radii = shape.radius, shape.radius
            points = geometry.flatten_ellipse(shape.centre, radii, 0, shape.start, shape.end, flat)
            return self.lines([points], shape.pen)
        if isinstance(shape, model.Ellipse):
            points = geometry.flatten_ellipse(shape.centre, shape.radii, shape.angle, shape.start, shape.end, flat)
            return self.lines([points], shape.pen)
        if isinstance(shape, model.Spline):
            return self.lines([geometry.flatten_spline(shape.points, shape.closed, flat)], shape.pen)
        if isinstance(shape, model.Hatch):
            lines = geometry.hatch_lines(shape.boundaries, shape.spacing, shape.angle, MOST_CORNERS)
            return self.lines(lines, shape.pen)
        if isinstance(shape, model.Area):
            return self.area(shape)
        if isinstance(shape, model.Text):
            return self.text(shape)
        # Markers are only for the screen, and there's not enough in the file to draw the others.
        return []

    def lines(self, lines, pen):
        width = max(1, round(pen.weight * self.dot))
        if pen.dashes and sum(pen.dashes) > 0:
            pattern = [*pen.dashes, *pen.dashes] if len(pen.dashes) % 2 else pen.dashes
            lines = geometry.split_dashes(lines, pattern, MOST_DASHES)
        if pen.width:
            lines = [geometry.widen(line, pen.width) for line in lines]
            if pen.filled:
                return [("area", [edge], pen.colour, "") for edge in lines]
        if pen.dots:
            # A dot is a pixel on X-CAD's own screen, however wide the line is.
            dots = [count * self.dot / self.zoom for count in pen.dots]
            lines = geometry.split_dashes(lines, dots, MOST_DASHES)
        return [("lines", lines, pen.colour, width)]

    def area(self, shape):
        parts = [("area", shape.boundaries, shape.fill.colour, shape.fill.shade)]
        if shape.fill.outlined:
            outlines = [[*points, points[0]] for points in shape.boundaries]
            parts.append(("lines", outlines, None, max(1, round(self.dot))))
        return parts

    def text(self, shape):
        """Pillow's own font, in the place of one that isn't in the file."""
        font = ImageFont.load_default(STAND_IN_SIZE)
        capital = font.getbbox("H", anchor="ls")
        tall = shape.height / -capital[1]  # the view's units in each of the font's pixels
        wide = tall * STAND_IN_WIDTH * shape.width / shape.height if shape.height else 0
        cos, sin, lean = math.cos(shape.angle), math.sin(shape.angle), math.tan(shape.slant)
        flip = -1 if shape.mirrored else 1
        parts = []
        for number, line in enumerate(shape.text.splitlines()):
            line = line[:MOST_LETTERS]
            left, top, right, bottom = font.getbbox(line, anchor="ls")
            if right <= left or bottom <= top or not wide or not tall:
                continue
            length = font.getlength(line)
            across = wide
            if not shape.proportional:
                across = shape.width * (len(line) * (1 + shape.letter_spacing) - shape.letter_spacing) / length
            start = {"left": 0, "centre": length / 2, "right": length}[shape.align]
            picture = Image.new("L", (right - left, bottom - top))
            ImageDraw.Draw(picture).text((-left, -top), line, 255, font, anchor="ls")
            corners = []
            for x, y in ((left, top), (right, top), (left, bottom)):
                up = -y * tall - number * shape.line_spacing * shape.height
                along = (x - start) * across + up * lean
                up *= flip
                corners.append((shape.position[0] + along * cos - up * sin, shape.position[1] + along * sin + up * cos))
            parts.append(("picture", [corners], shape.pen.colour, picture))
        return parts


class _Band:
    """Some rows of the picture, in supersampled pixels."""

    def __init__(self, width, height, top, paper):
        self.image = Image.new("RGB", (width, height), paper)
        self.top = top

    def paint(self, kind, lists, colour, detail, edges):
        """Paint what's in this band and inside the view."""
        if kind == "picture":
            self.picture(lists[0], colour, detail, edges)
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
        draw = ImageDraw.Draw(self.image)
        for points in lists:
            xs, ys = [x for x, _ in points], [y for _, y in points]
            if max(xs) - min(xs) < 1 and max(ys) - min(ys) < 1:
                # Pillow doesn't draw a line that goes nowhere, but X-CAD puts a dot there.
                left, top = round(xs[0] - width / 2), round(ys[0] - width / 2)
                draw.rectangle((left, top, left + width - 1, top + width - 1), colour)
            else:
                draw.line(points, colour, width, joint="curve")

    def area(self, lists, colour, shade):
        if len(lists) == 1 and not shade:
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
            mask.paste(ImageChops.logical_xor(mask.crop(place), part), place)
        if shade:
            # Every other pixel, which come out as an even mix.
            mask = ImageChops.logical_and(mask, _chequers(size, left + top + self.top))
        self.image.paste(colour, (left, top), mask)

    def box(self, points):
        """The whole pixels that hold some points."""
        xs, ys = [x for x, _ in points], [y for _, y in points]
        return math.floor(min(xs)), math.floor(min(ys)), math.floor(max(xs)) + 1, math.floor(max(ys)) + 1

    def picture(self, corners, colour, picture, edges):
        """Paint through a mask, given where its top left, top right and bottom left corners go."""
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
        how = Image.Transform.AFFINE, matrix, Image.Resampling.BILINEAR
        self.image.paste(colour, (left, top), picture.transform((right - left, bottom - top), *how))


def _chequers(size, odd):
    row = (size[0] + 7) // 8
    rows = b"\xaa" * row, b"\x55" * row
    return Image.frombytes("1", size, b"".join(rows[(y + odd) % 2] for y in range(size[1])))


class XCadImageFile(DrawingImageFile):
    format = "XCAD"
    format_description = "X-CAD 2D drawing"
    reader = xcad


# There's deliberately no save handler: the files hold shapes, not pixels.
for plugin in (XCadImageFile,):
    Image.register_open(plugin.format, plugin, plugin.reader.accepts)
    Image.register_extensions(plugin.format, plugin.reader.EXTENSIONS)
