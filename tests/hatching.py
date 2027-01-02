"""Makes areas with lines on them, and says what lines an area has."""

from oldcad.model.shapes import Area, Pen, Rule
from oldcad.shared import ruling


def hatched(boundaries, spacing, angle=0, pen=None):
    return ruling.hatched(boundaries, Rule(angle, spacing, pen or Pen()))


def hatches(shapes):
    """The sets of parallel lines in some shapes, each with its edges, spacing, angle and pen."""
    areas = [shape for shape in shapes if isinstance(shape, Area) and shape.fill.rules]
    return [part for area in areas for part in ruling.as_hatches(area) if isinstance(part, ruling.Hatch)]
