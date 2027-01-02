"""What writers have in common.

`Writer.run` does it all in order: it sees what's still as it was in the file, cuts the rest down to what the format has,
and puts each object in a new file. A format says how it keeps a line, an arc, a text and a dimension, and all of the
other things are made from those here.
"""

import itertools
import math
from dataclasses import replace

from oldcad.model.shapes import Arc, Area, Dimension, Lines, Marker, Pen, Reference, Text
from oldcad.shared import curves, dimensions, geometry, native, parts, ruling, styles
from oldcad.shared.ruling import Hatch
from oldcad.shared.simplify import at_real_size, nearest_style, simplify

CLOSE = 0.35  # millimetres on paper between the lines of a filled area
MOST_RULES = 400  # of those in one area


class Writer:
    """Puts a drawing in a file.

    A format has its `limits`, the class of its `document` and how to `convert` one, and gives the bytes of a new `file`.
    That has whatever `put` was given, as its own `line`, `arc` and `text`, and `dimension` if it has those. It can have
    `path` for a whole line, if that can have corners, or `area` if it can be filled. Each goes on a `layer`, which is
    its number.

    `original` is the drawing, and `new` the simplified one. `source` is the file that it's from and `before` what was in
    that, or None if that's no use. `same` has what's in the file for each object that hasn't changed, by its number.
    `millimetre` is how long one on paper is, and `rough` how far short lines can be from a curve.
    """

    program = ""
    paper_hides = False  # an area with the colour of the paper hides what's behind it
    shows_paper = True  # or what has the colour of the paper is left out, as everything's black
    letters = 3.5  # millimetres on paper, that the text of a dimension is high if it doesn't say
    measures = ()  # the types of dimension that the format has
    limits = document = None
    tolerance = None  # how far off a curve can be when it's simplified, if that isn't the usual
    everywhere = False  # what's in symbols and groups can stay as it was too, and not only whole objects
    new, millimetre, rough = None, 1, 0.01

    def __init__(self, original):
        self.original = native.given_back(original, self.document)
        self.source = self.before = None
        self.same, self.notes, self.found = {}, [], []
        self.deep = 0  # how many others the object that's being put in the file is in

    def run(self):
        """The bytes of a file, and notes on what it couldn't hold. One that nobody changed is just as it was."""
        source = self.original.source
        if isinstance(source, self.document) and self.is_known(source):
            self.source, self.before = source, self.convert(source)
            if self.before == replace(self.original, format=self.before.format) and self.stays():
                return self.as_it_was(), []
        self.begin()
        self.same = self.unchanged() if self.source else {}
        self.new = self.simplified()
        for note in self.notes:
            self.new.note(note)
        return self.file(), self.new.notes

    # What a format can have its own of.

    def convert(self, source):
        """The drawing that's in a file, as a reader gives it."""
        raise NotImplementedError

    def file(self):
        """The bytes of a new file, with what's in `new`."""
        raise NotImplementedError

    def is_known(self, source):
        """Whether a file is of a version that can be written."""
        return True

    def stays(self):
        """Whether a file that nobody changed is the one that's wanted."""
        return True

    def as_it_was(self):
        return self.source.to_bytes()

    def begin(self):
        """Anything to choose first. It can forget the `source` if nothing of that is any use."""

    def unchanged(self):
        """What's in the file for each object that's still the same, by its number."""
        before, now = (
            drawing.everything() if self.everywhere else drawing.objects for drawing in (self.before, self.original)
        )
        were = {item.id: item for item in before}
        return {item.id: item.source for item in now if were.get(item.id) == item}

    def prepared(self):
        """The drawing before it's simplified, with what the format has of its own, such as its dimensions."""
        return at_real_size(self.original)

    def simplified(self):
        """The drawing with only what the format has. One with too much in it can be cut down further."""
        return simplify(self.prepared(), self.limits, self.tolerance, same=self.same)

    def can_keep(self, item):
        """Whether something that didn't change can be put in the file as it was, or has to be made again."""
        return True

    def keep(self, item, layer):
        """Puts something in the file that's still as it was."""
        self.found.append(self.same[item.id])

    def whole(self, item, made):
        """What an object is in the file, from what was made for everything in it. A format with groups can make one."""
        return made

    def line(self, points, pen, layer):
        raise NotImplementedError

    def arc(self, shape, layer):
        raise NotImplementedError

    def text(self, shape, layer):
        raise NotImplementedError

    def dimension(self, shape, layer):
        raise NotImplementedError

    def reference(self, shape, layer):
        raise NotImplementedError

    def marker(self, shape, layer):
        raise NotImplementedError

    def hatching(self, lines, pen, layer):
        """Lines that are one thing, for a format that can say so."""
        for points in lines:
            self.line(points, pen, layer)

    def fits(self, item):
        """Whether the format can have a dimension that says all about itself. It can change its shapes too."""
        return item

    # Before it's simplified.

    def with_dimensions(self, original, same, millimetre_of, placed=False):
        """A drawing whose dimensions say all about themselves, if the format has them."""

        def make(item):
            millimetre = millimetre_of(item)
            new = styles.settled(item, self.letters * millimetre, millimetre)
            if not new or dimensions.measure_of(new.shapes[0]).type not in self.measures:
                return None
            return self.fits(new)

        return dimensions.remade(original, same, make, placed=placed)

    # Shapes.

    def put(self, item, layer=None):
        """Puts an object in the file, with everything in it."""
        layer = layer if item.layer is None else item.layer
        if item.id in self.same and self.can_keep(item):
            self.keep(item, layer)
            return
        outside, self.found = self.found, []
        self.deep += 1
        self.parts(item, layer)
        for child in item.children:
            self.put(child, layer)
        self.deep -= 1
        made, self.found = self.found, outside
        self.found += self.whole(item, made)

    def parts(self, item, layer):
        """Puts the shapes of an object in the file."""
        for shape in item.shapes:
            self.shape(shape, layer if shape.layer is None else shape.layer)

    def made(self, items):
        """What goes in the file for some objects, apart from what was there already."""
        outside, self.found = self.found, []
        for item in items:
            self.put(item)
        made, self.found = self.found, outside
        return made

    def shape(self, shape, layer):
        if isinstance(shape, Area):
            self.area(shape, layer)
        elif isinstance(shape, Text):
            if shape.text.strip() and shape.height and shape.height > 0 and not self.unseen(shape.pen.colour, layer):
                self.text(shape, layer)
        elif isinstance(shape, Dimension):
            self.dimension(shape, layer)
        elif isinstance(shape, Hatch):
            self.rule(shape.boundaries, [(shape.angle, shape.spacing)], shape.pen, layer)
        elif isinstance(shape, Lines):
            self.lines(shape, layer)
        elif isinstance(shape, Arc):
            self.round(shape, layer)
        elif isinstance(shape, Reference):
            self.reference(shape, layer)
        elif isinstance(shape, Marker):
            self.marker(shape, layer)
        else:
            self.path(shape, layer)

    def lines(self, shape, layer):
        """Any number of lines that are one shape."""
        if not self.unseen(shape.pen.colour, layer):
            for points in shape.lines:
                self.line(points, shape.pen, layer)

    def round(self, shape, layer):
        """An arc, with what's on its ends."""
        self.ends(shape, layer)
        if shape.radius > 0 and shape.start != shape.end and not self.unseen(shape.pen.colour, layer):
            self.arc(shape, layer)

    def path(self, shape, layer):
        """A line with any number of corners, with what's on its ends."""
        self.ends(shape, layer)
        points = shape.points
        if shape.closed and len(points) > 2 and points[0] != points[-1]:
            points = [*points, points[0]]
        self.stroke(points, shape.pen, layer)

    def stroke(self, points, pen, layer):
        if not self.unseen(pen.colour, layer):
            self.line(points, pen, layer)

    def ends(self, shape, layer):
        """Arrows, as what they're made of."""
        if any(getattr(shape, "ends", ())):
            for part in parts.line_ends(shape, self.millimetre):
                self.shape(replace(part, pen=replace(part.pen, width=0, weight=1) if part.pen else None), layer)

    def is_paper(self, colour, layer):
        rgb = self.new.rgb(colour, layer)
        return rgb is not None and tuple(rgb) == tuple(self.new.paper)

    def unseen(self, colour, layer):
        """Whether something has the colour of the paper, if everything is black in the format."""
        if self.shows_paper or not self.is_paper(colour, layer):
            return False
        self.new.note("object-info: What has the colour of the paper was left out, as it would be black")
        return True

    def style(self, dots, known, solid=None):
        """What goes with the nearest of some types of line, from the dashes of each one in dots."""
        return known[nearest_style(dots, list(known))] if any(dots) else solid

    # Areas.

    def area(self, shape, layer):
        """An area, as a hatching with close lines, and the lines round it."""
        fill = shape.fill
        if ruling.is_ruled(fill):
            if ruling.marks(fill) and not ruling.pairs(fill):
                self.new.note("fill-changed: A pattern became lines")
            if edges := self.edges(shape.boundaries):
                ruled = {}
                for rule in fill.rules:
                    pen = ruling.pen_of(rule, fill)
                    ruled.setdefault(repr(pen), (pen, []))[1].extend(ruling.lines(edges, rule, self.millimetre))
                for pen, lines in ruled.values():
                    if not self.unseen(pen.colour, layer):
                        self.hatching(lines, pen, layer)
        else:
            self.solid(shape, layer)
        if not shape.pen:
            return
        for boundary in shape.boundaries:
            if isinstance(boundary, Arc):
                self.shape(replace(boundary, pen=shape.pen), layer)
                continue
            points = [point[:2] for point in curves.flatten(boundary, self.rough)]
            self.stroke(points if shape.open else [*points, points[0]], shape.pen, layer)

    def solid(self, shape, layer):
        """An area that's filled, as lines that are so close that there's nothing between them."""
        fill = shape.fill
        if self.is_paper(fill.colour, layer):
            self.new.note("fill-info: An area that's the colour of the paper doesn't hide what's behind it")
            return
        edges = self.edges(shape.boundaries)
        if not edges:
            return
        self.new.note("fill-changed: A filled area has lines that are close together")
        across, up = (max(values) - min(values) for values in zip(*itertools.chain(*edges), strict=True))
        cover = fill.cover * (0.5 if fill.shade else 1)
        if fill.dots:
            cover = sum(byte.bit_count() for byte in fill.dots) / (8 * len(fill.dots))
        spacing = max(CLOSE * self.millimetre / max(0.05, cover), min(across, up) / MOST_RULES)
        self.rule(shape.boundaries, [(0 if across >= up else math.pi / 2, spacing)], Pen(colour=fill.colour), layer)

    def edges(self, boundaries):
        edges = [[point[:2] for point in edge] for edge in curves.boundaries(Area(boundaries, None), self.rough)]
        return [edge for edge in edges if len(edge) > 2]

    def rule(self, boundaries, ways, pen, layer):
        """Lines all over an area, for angles and how far they're apart."""
        edges = self.edges(boundaries)
        if edges and not self.unseen(pen.colour, layer):
            lines = [geometry.hatch_lines(edges, spacing, angle, geometry.MOST_CORNERS) for angle, spacing in ways]
            self.hatching(itertools.chain(*lines), pen, layer)
