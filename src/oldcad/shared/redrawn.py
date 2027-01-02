"""Draws a dimension again if somebody changed it, as its picture is from before that.

A reader says what each picture shows with `seen`. `up_to_date` compares that with what the dimension is now, so this is
done before a drawing is written or shown, and everything after that can go by the picture.
"""

import itertools
import math
import re
from dataclasses import dataclass, field, replace

from oldcad.model.shapes import Arc, Dimension, DimensionStyle, Line, Pen, Place, Reference, Text
from oldcad.shared import curves, dimensions, styles

SCALED = "arrow_size", "height", "gap", "offset", "past"  # of a style
SAME = 1e-6  # how much two lengths can differ, compared with the longest, as moving things isn't exact
WORDS = "text", "text end"  # the points that only say where the text is
LIMIT = 0.6  # how high the two small texts after a number are, in heights of that


@dataclass(frozen=True)
class Picture:
    """What's shown of a dimension by its picture."""

    style: DimensionStyle
    kind: str
    text: str
    points: dict
    places: tuple  # how far its points are from each other, and from a point in the picture
    words: tuple  # the same for where its text is


@dataclass(frozen=True)
class Own:
    """What's kept of a dimension from its program."""

    document: type | None = None  # of the drawing that it came from, if that has more to say than its `DimensionStyle`
    style: object = None
    look: DimensionStyle | None = None  # what that was said to look like, as it's no use when someone wants another
    way: bool = False  # it has a point for the way that it measures, which the program only has an angle for
    picture: Picture | None = field(default=None, repr=False)


def seen(shape, style, drawn):
    """What a dimension's picture shows, when they're still the same."""
    return Picture(style, shape.kind, shape.text, dict(shape.points), *_spans(shape, drawn))


def up_to_date(original):
    """The same drawing, with a new picture for each dimension that isn't what its old one shows."""
    pictures, gone = dimensions.Pictures(original), set()

    def change(item, *where):
        where = pictures.inside(item, *where)
        new = {}
        children = [change(child, *where) for child in item.children]
        if any(one is not other for one, other in zip(children, item.children, strict=True)):
            new["children"] = children
        if any(_is_old(shape, item.drawn) for shape in item.shapes):
            gone.update(shape.target for shape in item.drawn or () if isinstance(shape, Reference))
            new["shapes"], new["drawn"] = _redrawn(item, pictures, where)
            new["worked_out"] = True
        return replace(item, **new) if new else item

    objects, symbols = ([change(item) for item in items] for items in (original.objects, original.symbols))
    pairs = zip((*objects, *symbols), (*original.objects, *original.symbols), strict=True)
    if all(one is other for one, other in pairs):
        return original
    new = replace(original, objects=objects, symbols=symbols)
    if gone:
        used = {shape.target for item in new.everything() for shape in item.picture if isinstance(shape, Reference)}
        new.symbols = [item for item in symbols if item.id not in gone - used]
    return new


def _is_old(shape, drawn):
    """Whether a picture isn't what a dimension looks like now."""
    if not isinstance(shape, Dimension) or not isinstance(shape.style, DimensionStyle) or drawn == []:
        return False
    before = _before(shape)
    if before is None:
        return drawn is None  # as a new one only has a picture if it was given that
    if shape.style.numbers != before.style.numbers or not times_as_big(shape.style, before.style):
        return True
    if drawn is None:
        return False  # as it's made from the points and the text, whatever those are
    return (shape.kind, shape.text) != (before.kind, before.text) or not _has_moved_along(shape, before, drawn)


def _before(shape):
    return shape.style.source.picture if isinstance(shape.style.source, Own) else None


def times_as_big(style, other):
    """How many times bigger one style is than another, if it's the same but for that, or else 0."""
    first = next((name for name in SCALED if getattr(other, name)), None)
    times = getattr(style, first) / getattr(other, first) if first else 1
    near = all(math.isclose(getattr(style, name), getattr(other, name) * times, rel_tol=1e-9) for name in SCALED)
    return times if near and style == replace(other, **{name: getattr(style, name) for name in SCALED}) else 0


def _spans(shape, drawn):
    """How far the points of a dimension are from each other and from its picture, and the same for those of its text."""
    points = [point for name, point in shape.points.items() if name not in WORDS]
    words = [point for name, point in shape.points.items() if name in WORDS]
    points += _anchor(drawn)
    places = tuple(math.dist(a[:2], b[:2]) for a, b in itertools.combinations(points, 2))
    return places, tuple(math.dist(a[:2], b[:2]) for a in words for b in points)


def _anchor(drawn):
    """A point of a picture, if it has one that stays the same point when it's turned."""
    for shape in drawn or ():
        if isinstance(shape, Line) and shape.points:
            return [shape.points[0]]
        if isinstance(shape, Arc):
            return [shape.centre]
        if isinstance(shape, Text):
            return [shape.position]
        if isinstance(shape, Reference):
            return [shape.place.origin]
    return []


def _has_moved_along(shape, before, drawn):
    """Whether a dimension is where it was in its picture, even if that was moved, turned or made bigger with it."""
    places, words = _spans(shape, drawn)
    return _are_alike((*places, *words), (*before.places, *before.words))


def _are_alike(spans, others):
    if len(spans) != len(others):
        return False
    most, other = max(spans, default=0), max(others, default=0)
    if not most or not other:
        return most == other
    return all(abs(a / most - b / other) < SAME for a, b in zip(spans, others, strict=True))


# A new picture.


def _redrawn(item, pictures, where):
    """The shapes of an object and what to draw for them, which is new for its dimensions."""
    shapes, found = [], []
    drawn = pictures.drawn(item, *where) if item.drawn else []
    alone = all(isinstance(shape, Dimension) for shape in item.shapes)
    split = dimensions.shared(item.shapes, drawn) if alone else [[]] * len(item.shapes)
    for shape, old in zip(item.shapes, split, strict=True):
        if isinstance(shape, Dimension) and isinstance(shape.style, DimensionStyle):
            shape, old = _New(shape, old, item.drawn, pictures, where).run()
            found += old
        else:
            found += old or [shape]
        shapes.append(shape)
    for place, shape in enumerate(shapes):
        if isinstance(shape, Dimension) and isinstance(shape.style, DimensionStyle):
            own = shape.style.source if isinstance(shape.style.source, Own) else Own()
            own = replace(own, picture=seen(shape, shape.style, found))
            shapes[place] = replace(shape, style=replace(shape.style, source=own))
    return shapes, found


class _New:
    """One dimension that gets another picture, from what its old one had."""

    def __init__(self, shape, drawn, whole, pictures, where):
        self.shape, self.drawn, self.style = shape, drawn or [], shape.style
        view = pictures.original.views.get(where[1])
        self.unit = view and view.unit or pictures.original.unit
        if self.style.on_paper:
            real = pictures.real(*where)
            sizes = {name: getattr(self.style, name) * real for name in SCALED}
            self.style = replace(self.style, on_paper=False, **sizes)
        self.before = before = _before(shape)
        self.texts = [part for part in self.drawn if isinstance(part, Text) and not part.along and part.text.strip()]
        self.stays = bool(before and whole) and _are_alike(_spans(shape, whole)[0], before.places)
        self.measure = dimensions.measure_of(shape)
        line = next((part.pen for part in self.drawn if isinstance(part, Line) and part.pen), None)
        self.pen = line or shape.pen or Pen()

    def run(self):
        """The dimension and its picture."""
        said = self.said()
        shape = self.shape
        if "<>" not in shape.text and shape.text and said != shape.text:
            shape = replace(shape, text=said)
        words = self.words(said)
        if not self.measure:
            return shape, self.plain(words)
        middle, angle = self.place(words)
        try:
            drawn = dimensions.styled(self.measure, words, self.style, self.pen, middle, angle)
        except (ArithmeticError, ValueError):
            return shape, self.drawn or dimensions.parts.dimension(shape, words.height)
        if not drawn:
            return shape, self.drawn
        drawn += [*self.limits(drawn[-1]), *self.others()]
        if "text" in shape.points:
            text = next(part for part in drawn if isinstance(part, Text))
            place = dimensions.middle_of(text)
            points = shape.points | {"text": _like(place, shape.points["text"])}
            if "text end" in points:
                end = dimensions.towards(place, text.angle, (text.length or text.height) / 2)
                points["text end"] = _like(end, points["text end"])
            shape = replace(shape, points=points)
        return shape, [self.lifted(part) for part in drawn]

    def lifted(self, part):
        """A part at the height that the dimension has in a model."""
        heights = {point[2] if len(point) == 3 else 0 for point in self.shape.places}
        height = heights.pop() if len(heights) == 1 else 0
        return curves.moved(part, Place.at((0, 0, height)), 1e-6) if height else part

    # What it says.

    def said(self):
        """Its text. If it's from the file, only the number in it's another one."""
        shape, before, numbers = self.shape, self.before, self.style.numbers
        if not self.measure:
            return shape.text or "".join(text.text for text in self.texts[:1])
        number = styles.said(self.measure, numbers, self.unit)
        whole = f"{numbers.before}{number}{numbers.after}"
        if not before:
            sign = dimensions.written(self.measure, 0)
            if not numbers.before and sign[:1] in "RØ":
                whole = sign[0] + whole
            if not numbers.after and sign.endswith("°"):
                whole += "°"
        if before and shape.text == before.text:
            old = "<>" not in shape.text and shape.text or self.old_text()
            if old and self.stays and numbers == before.style.numbers:
                return old
            if old:
                return self.changed(old, number)
        return shape.text.replace("<>", whole) if shape.text else whole

    def old_text(self):
        """What the picture says, without what's on other lines or the two small texts after the number."""
        return dimensions.wording(self.drawn) or (self.texts[0].text if self.texts else "")

    def others(self):
        """The texts of the picture that aren't a part of that, if they're still where they belong."""
        if not self.stays or dimensions.wording(self.drawn):
            return []
        high = self.texts[0].height if self.texts else 0
        return [text for text in self.texts[1:] if text.height >= high or not styles.LIMIT.fullmatch(text.text)]

    def changed(self, old, number):
        """What the file says, with another number if it's the measurement that was there."""
        old_shape = replace(self.shape, kind=self.before.kind, points=self.before.points)
        measure = self.measure if self.stays else dimensions.measure_of(old_shape)
        if not measure:
            return old
        numbers, others = self.style.numbers, self.before.style.numbers
        there = re.search(rf"(?<![\d.,]){re.escape(styles.said(measure, others, self.unit))}(?![.,]?\d)", old)
        if there:
            before, after = old[: there.start()], old[there.end() :]
        elif found := dimensions.reading(old, measure):
            before, after = found.before, found.after
        else:
            return old
        before = before if numbers.before == others.before else numbers.before
        after = after if numbers.after == others.after else numbers.after
        return f"{before}{number}{after}"

    def words(self, said):
        """The text in its right size, with its middle in no place yet."""
        height, font = self.style.height, self.style.font
        if not self.texts:
            length = dimensions.length_of(said) * height
            width = dimensions.LETTER * height
            return Text((0, 0), said, font, height, width, pen=self.shape.pen or Pen(), length=length)
        text = self.texts[0]
        height = height or text.height
        times = height / text.height if text.height else 1
        length = text.length or dimensions.length_of(text.text) * text.width / dimensions.LETTER
        length *= times * dimensions.length_of(said) / (dimensions.length_of(text.text) or 1)
        if self.before and font == self.before.style.font:
            font = text.font
        return replace(text, text=said, font=font, height=height, width=text.width * times, length=length)

    # Where it is.

    def place(self, words):
        """The middle of its text and how that's turned, each if it isn't the usual one."""
        shape, before, style = self.shape, self.before, self.style
        points = shape.points
        if not before:
            return points["text"][:2] if "text" in points else None, None
        if "text" in points and not self.keeps_text():
            return points["text"][:2], None
        if not self.stays or not self.texts:
            return None, None
        old = before.style
        middle, angle = dimensions.middle_of(self.texts[0]), self.texts[0].angle
        angle = angle if style.level == old.level else None
        names = "text", "level", "gap", "height"
        if self.measure.type == dimensions.ORDINATE or all(
            getattr(shape.style, name) == getattr(old, name) for name in names
        ):
            return middle, angle
        if self.measure.type in (dimensions.ANGULAR, dimensions.THREE_POINT):
            along = way = dimensions.way_to(self.measure.arc[0], middle)
            usual = way - math.pi / 2
        else:
            a, b = self.measure.tips
            along, usual = dimensions.beside(middle, a, b)[0], dimensions.way_to(a, b)
        if angle is None:
            angle = 0 if style.level else dimensions.readable(usual)
        return dimensions.middle_for(self.measure, words, style, along, angle), angle

    def keeps_text(self):
        """Whether nobody moved the text by itself."""
        spans = _spans(self.shape, None)
        old = _spans(replace(self.shape, points=self.before.points), None)
        if not self.stays and self.shape.points["text"] == self.before.points.get("text"):
            return True
        return _are_alike(sum(spans, ()), sum(old, ()))

    # What else there is.

    def limits(self, text):
        """How far off it can be, as two small texts after the number."""
        numbers, found = self.style.numbers, []
        if not numbers.more and not numbers.less:
            return found
        height = text.height * LIMIT
        start = dimensions.towards(dimensions.middle_of(text), text.angle, (text.length + height) / 2)
        for value, up in ((numbers.more, 1), (-numbers.less, -1)):
            said = f"{value:+.6g}".replace(".", numbers.point) if value else "0"
            x, y = dimensions.towards(start, text.angle + math.pi / 2, (up * 0.8 - 0.5) * height)
            size = {"height": height, "width": text.width * LIMIT, "length": dimensions.length_of(said) * height}
            found.append(replace(text, text=said, position=(x, y), align="left", **size))
        return found

    def plain(self, words):
        """One that doesn't measure anything, such as a leader: the line through its points, an arrow and the text."""
        points = [point[:2] for name, point in self.shape.points.items() if name not in WORDS]
        place = self.shape.points.get("text")
        if len(points) == 1 and place:
            points.append(place[:2])
        found = [Line(points, self.pen)] if len(points) > 1 else []
        if len(points) > 1 and points[0] != points[1]:
            number = next((number for number, kind in enumerate(self.style.arrows) if kind), 0)
            found += dimensions.head_of(points[0], dimensions.way_to(*points[:2]), self.style, number, self.pen)
        if words.text.strip() and points:
            angle = 0
            if self.stays and self.texts:
                place, angle = dimensions.middle_of(self.texts[0]), self.texts[0].angle
            found.append(dimensions.placed(words, (place or points[-1])[:2], angle))
        return found


def _like(point, old):
    """A point with the height that another has."""
    return (*point[:2], *old[2:])
