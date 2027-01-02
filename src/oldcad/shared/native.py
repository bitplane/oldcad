"""Keeps what a program says about its dimensions to its own reader and writer.

A reader makes dimensions with whatever style its program has, and `in_common` says how they look in a `DimensionStyle`
before anyone else gets them. That keeps the program's own as its `source`, and a writer uses `given_back` to have it again.
"""

import math
from dataclasses import replace

from oldcad.model.shapes import Dimension, DimensionStyle, Line, Text
from oldcad.shared import dimensions, redrawn, styles
from oldcad.shared.dimensions import ALIGNED, ANGULAR, THREE_POINT, Measure
from oldcad.shared.redrawn import Own

DIGITS = 6  # of a size, as one that's measured from a picture is never quite the same twice
SIZES = "arrow_size", "arrow_width", "height", "gap", "offset", "past"
SAME = 1e-9
ODD = ArithmeticError, IndexError, ValueError  # what sizes that are no use lead to, in a damaged file


def in_common(drawing):
    """A drawing that was just read, with a `DimensionStyle` for every dimension that knows what its picture shows."""
    for item, found in _styles(drawing):
        for number, look in found.items():
            shape = item.shapes[number]
            points = _with_way(shape)
            own = Own(type(drawing.source), shape.style, look, points is not shape.points)
            item.shapes[number] = replace(shape, points=points, style=replace(look, source=own))
    for item in drawing.everything():
        for number, shape in enumerate(item.shapes):
            if isinstance(shape, Dimension):
                own = shape.style.source or Own()
                own = replace(own, picture=redrawn.seen(shape, replace(shape.style, source=None), item.drawn))
                item.shapes[number] = replace(shape, style=replace(shape.style, source=own))
    return drawing


def given_back(original, document):
    """The same drawing, with the program's own style for each dimension that still looks like it did in its file.

    `document` is the class that the format has for a file, or several, and a dimension from any other one stays as it is.
    """

    def change(item):
        new = {}
        shapes = [_own(shape, document) for shape in item.shapes]
        if any(one is not other for one, other in zip(shapes, item.shapes, strict=True)):
            new["shapes"] = shapes
        children = [change(child) for child in item.children]
        if any(one is not other for one, other in zip(children, item.children, strict=True)):
            new["children"] = children
        return replace(item, **new) if new else item

    objects, symbols = ([change(item) for item in items] for items in (original.objects, original.symbols))
    return replace(original, objects=objects, symbols=symbols)


def _own(shape, document):
    if not isinstance(shape, Dimension) or not isinstance(shape.style, DimensionStyle):
        return shape
    own = shape.style.source
    if not isinstance(own, Own) or not own.document or not issubclass(own.document, document):
        return shape
    if not redrawn.times_as_big(shape.style, own.look):
        return shape
    if not own.way:
        return replace(shape, style=own.style)
    points, style = dict(shape.points), own.style
    way = dimensions.way_to(points["first"], points.pop("way"))
    if abs(math.sin(way - style["angle"])) > SAME:
        style = {**style, "angle": way}  # as it was turned
    return replace(shape, points=points, style=style)


def _with_way(shape):
    """The points of a dimension, with one for the way that it goes if only its style says."""
    points, style = shape.points, shape.style
    if not isinstance(style, dict) or "angle" not in style or shape.kind not in ("along", "turned"):
        return points
    if "way" in points or "line end" in points or not {"first", "second", "line"} <= set(points):
        return points
    measure = dimensions.measure_of(shape)
    if not measure:
        return points
    return points | {"way": dimensions.towards(points["first"], style["angle"], measure.value)}


def _styles(drawing):
    """Each object with dimensions that only have their program's own style, and how each of those looks, by its place."""
    pictures = dimensions.Pictures(drawing)

    def each(item, where):
        where = pictures.inside(item, *where)
        places = [
            number
            for number, shape in enumerate(item.shapes)
            if isinstance(shape, Dimension) and not isinstance(shape.style, DimensionStyle)
        ]
        if places:
            yield item, _looks(item, places, pictures, where)
        for child in item.children:
            yield from each(child, where)

    for item in (*drawing.objects, *drawing.symbols):
        yield from each(item, (None, None, None))


def _looks(item, places, pictures, where):
    if not item.drawn:
        return dict.fromkeys(places, DimensionStyle())
    drawn = pictures.drawn(item, *where)
    alone = all(isinstance(shape, Dimension) for shape in item.shapes)
    parts = dimensions.shared(item.shapes, drawn) if alone else [drawn] * len(item.shapes)
    view = pictures.original.views.get(where[1])
    unit = view and view.unit or pictures.original.unit
    return {number: _look(replace(item, shapes=[item.shapes[number]], drawn=parts[number]), unit) for number in places}


def _look(item, unit):
    """How one dimension looks, with its sizes in the unit of the drawing."""
    try:
        look = dimensions.look_of(item, 1)
        style = _whole(item, look, unit) if look else _partly(item)
        sizes = {name: float(f"{getattr(style, name):.{DIGITS}g}") for name in SIZES}
    except ODD:
        return DimensionStyle()
    return replace(style, on_paper=False, **sizes)


def _whole(item, look, unit):
    """The same for one that has all of its parts."""
    style = styles.style_of(look, 1)
    if not style.numbers.unit:
        style = replace(style, numbers=replace(style.numbers, unit=styles.unit_of(look, unit)))
    if limits := styles.limits_of(item, look)[0]:
        more, less = map(styles.value_of, limits)
        style = replace(style, numbers=replace(style.numbers, more=more, less=-less))
    if look.measure.type not in (ANGULAR, THREE_POINT):
        return style
    radius = math.dist(look.measure.arc[0], look.measure.on)
    arms, starts = dimensions.arms(item.drawn, look.measure, look.height / 5), dimensions.corners_of(look.measure)
    return replace(
        style,
        sides=tuple(map(bool, arms)),
        offset=max([0, *(arm[0] - start for arm, start in zip(arms, starts, strict=True) if arm)]),
        past=max([0, *(arm[1] - radius for arm in arms if arm)]),
    )


def _partly(item):
    """The same for one that doesn't measure anything, such as a leader, or that has no text or line."""
    (shape,), texts = item.shapes, [part for part in item.drawn if isinstance(part, Text) and part.text.strip()]
    tips, heads = [], [("", 0)]
    points = [point for point in shape.places if point[:2] != shape.places[0][:2]]
    if measure := dimensions.measure_of(shape):
        tips = measure.tips
    elif points:
        measure = Measure(ALIGNED, {13: shape.places[0], 14: points[0], 10: shape.places[0]})
        tips = shape.places[0][:2], points[0][:2]
    if tips:
        near = texts[0].height / 5 if texts else measure.value / 100
        lines = [part for part in item.drawn if not isinstance(part, Line) or len(part.points) > 1]
        heads = [dimensions.head_at(lines, tip, measure, near) for tip in tips]
    return DimensionStyle(
        arrows=tuple(styles.SIGNS.get(kind, "") for kind, _ in heads * (3 - len(heads))),
        arrow_size=max(size for _, size in heads),
        font=texts[0].font if texts else "",
        height=texts[0].height if texts else 0,
        gap=0,
        offset=0,
        past=0,
        numbers=styles.numbers_of(texts[0].text if texts else ""),
    )
