"""What writers have in common. A format says how it keeps a line, an arc, a text and a dimension, and all of the other
things are made from those here."""

import itertools
import math
from dataclasses import replace

from oldcad.model.shapes import Arc, Area, Dimension, Lines, Pen, Text
from oldcad.shared import curves, dimensions, geometry, parts, ruling, styles
from oldcad.shared.ruling import Hatch
from oldcad.shared.simplify import nearest_style

CLOSE = 0.35  # millimetres on paper between the lines of a filled area
MOST_RULES = 400  # of those in one area


class Writer:
    """Puts the shapes of a simplified drawing in a file.

    A format has its own `line`, `arc` and `text`, and `dimension` if it has those. `new` is the simplified drawing,
    `millimetre` is how long one on paper is, and `rough` how far short lines can be from a curve. Each thing goes on
    a `layer`, which is its number.
    """

    program = ""
    paper_hides = False  # an area with the colour of the paper hides what's behind it
    shows_paper = True  # or what has the colour of the paper is left out, as everything's black
    letters = 3.5  # millimetres on paper, that the text of a dimension is high if it doesn't say
    measures = ()  # the types of dimension that the format has
    new, millimetre, rough = None, 1, 0.01

    def line(self, points, pen, layer):
        raise NotImplementedError

    def arc(self, shape, layer):
        raise NotImplementedError

    def text(self, shape, layer):
        raise NotImplementedError

    def dimension(self, shape, layer):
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
            for points in shape.lines:
                self.stroke(points, shape.pen, layer)
        elif isinstance(shape, Arc):
            self.ends(shape, layer)
            if shape.radius > 0 and shape.start != shape.end and not self.unseen(shape.pen.colour, layer):
                self.arc(shape, layer)
        else:
            self.ends(shape, layer)
            points = [*shape.points, shape.points[0]] if shape.closed and len(shape.points) > 2 else shape.points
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
