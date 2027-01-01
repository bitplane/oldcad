"""Turns what's in an XTrkCad plan into a general drawing.

It has angles in degrees clockwise from the top, and places in inches of the model.
"""

import math
from dataclasses import replace

from oldcad.formats.xtrkcad import document as raw
from oldcad.formats.xtrkcad import tables
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Bezier, Colour, Line, Marker, Pen, Place, Text
from oldcad.shared import curves, extent

PROGRAM = "XTrkCad"
KINDS = {
    raw.STRAIGHT: "track",
    raw.CURVE: "track",
    raw.JOINT: "easement",
    raw.TURNTABLE: "turntable",
    raw.TURNOUT: "turnout",
    raw.STRUCTURE: "structure",
    raw.DRAW: "line",
    raw.TEXT: "text",
    raw.NOTE: "note",
    raw.EDGE: "table edge",
}
GAP = 1  # inch that we leave between the pieces of a library
FINE = 0.002  # inches that short lines can be from a curve
TRACK = Pen(colour=Colour(rgb=tables.BLACK))


def convert(document):
    return _Converter(document).run()


def bearing(centre, place):
    return math.degrees(math.atan2(place[0] - centre[0], place[1] - centre[1]))


def arc(centre, radius, start, sweep, pen):
    """Part of a circle that goes clockwise from a bearing."""
    start = math.radians(90 - start)
    if abs(sweep) >= 360:
        return Arc(centre, abs(radius), 0, math.tau, pen)
    return Arc(centre, abs(radius), start, start - math.radians(sweep), pen)


def pen_of(part):
    return Pen(
        width=max(0, part["width"]) / tables.DOTS,
        round=part["width"] > 0,
        colour=Colour(rgb=tables.rgb(part["colour"])),
    )


def beside(shape, side):
    """A line along another, on its left, or its right if `side` is less than 0."""
    if isinstance(shape, Arc):
        outwards = side if shape.end < shape.start else -side
        return replace(shape, radius=abs(shape.radius + outwards))
    points, found = curves.flatten(shape, FINE), []
    for number, (x, y) in enumerate(points):
        before, after = points[max(0, number - 1)], points[min(len(points) - 1, number + 1)]
        length = math.dist(before, after) or 1
        found.append((x - (after[1] - before[1]) / length * side, y + (after[0] - before[0]) / length * side))
    return Line(found, shape.pen)


class _Converter:
    def __init__(self, document):
        self.document = document

    def run(self):
        document = self.document
        self.new = drawing.Drawing(PROGRAM, [], "in", source=document, problem=document.problem)
        numbers = [record.values.get("id", 0) for record in document.records]
        free, used = max([0, *numbers]) + 1, set()
        for number, record in zip(numbers, document.records, strict=True):
            if number in used or number < 1:
                number, free = free, free + 1
            used.add(number)
            self.new.objects.append(self.object(number, record))
        if document.library:
            self.spread()
            self.new.note("place-info: The pieces of the library are one above the other, as they have no places")
            return self.new
        layers = {item.layer for item in self.new.objects} | {
            number for number in range(raw.LAYERS) if not document.shows(number)
        }
        if 0 <= document.current < raw.LAYERS:
            layers.add(document.current)
        for number in sorted(layers | {0}):
            shown = document.shows(number)
            self.new.layers[number] = drawing.Layer(number, Colour(rgb=tables.BLACK), "", shown, shown)
        return self.new

    def spread(self):
        """Put the pieces of a library where they can all be seen, with the first one at the top."""
        top = 0
        for item in self.new.objects:
            points = [point for shape in item.drawn or item.shapes for point in extent.edges(shape)]
            if points:
                left, high = min(x for x, *_ in points), max(y for _, y, *_ in points)
                place = Place((-left, top - high, 0))
                top -= high - min(y for _, y, *_ in points) + GAP
                item.shapes = [curves.moved(shape, place, FINE) for shape in item.shapes]
                item.drawn = item.drawn and [curves.moved(shape, place, FINE) for shape in item.drawn]

    def object(self, number, record):
        item = drawing.Object(number, KINDS.get(record.kind, "unknown"), record.values.get("layer", 0), source=record)
        if record.text:
            item.attributes["text"] = drawing.Attribute(record.text)
        if not record.known:
            if record.kind != raw.NOTE:
                self.new.note("object-lost: Something of a kind that oldcad doesn't know was left out")
            return item
        item.name = record.values.get("name", "")
        if record.kind in raw.TRACKS:
            self.about(item, record)
        item.shapes = getattr(self, record.kind.lower(), self.strokes)(record)
        if record.kind in raw.TRACKS:
            self.rails(item, record)
        return item

    def about(self, item, record):
        item.attributes["scale"] = drawing.Attribute(record["scale"])
        joined = tuple(part["other"] for part in record.of(raw.JOINED))
        if joined:
            item.attributes["joined to"] = drawing.Attribute(joined)
        ways = tuple(part["name"] for part in record.of(raw.PATH))
        if ways:
            item.attributes["ways"] = drawing.Attribute(ways)
        if not record["visible"]:
            item.attributes["hidden"] = drawing.Attribute(True)
            self.new.note("line-changed: A track that may be in a tunnel looks like the others")

    def rails(self, item, record):
        """A track as it's on the screen, with both of its rails and a line across each end."""
        gauge = tables.GAUGES.get(record["scale"])
        if not gauge:
            self.new.note("line-changed: A track is only one line, as nobody knows how wide its scale is")
            return
        plain = [part.kind in (raw.LINE, raw.ARC) for part in record.parts if part.kind in raw.STROKES]
        plain = plain or [record.kind == raw.TURNTABLE, False]
        found = []
        for shape, whole in zip(item.shapes, plain, strict=False):
            found += [shape] if whole else [beside(shape, side * gauge / 2) for side in (1, -1)]
        if record.kind != raw.TURNTABLE:  # as the tracks that come to it have those lines
            for part in record.of(raw.END, raw.JOINED):
                place = Place.at((part["x"], part["y"]), angle=-math.radians(part["angle"]))
                found.append(Line([place.point((-gauge, 0)), place.point((gauge, 0))], TRACK))
        item.drawn, item.worked_out = found, True

    def straight(self, record):
        return [Line(record.ends, TRACK)]

    def curve(self, record):
        centre = record["x"], record["y"]
        start, end = (bearing(centre, place) for place in record.ends)
        return [arc(centre, record["radius"], start, (end - start) % 360 or 360, TRACK)]

    def joint(self, record):
        """A curve that gets tighter as it goes, which is a cubic one, so a Bézier curve is exactly that."""
        first, last = record["first"], record["last"]
        if record["s_curve"]:
            first, last = -last, first
        size = (-1 if record["negate"] else 1) / (6 * record["radius"] * record["length"])
        between = (first, first, first), (first, first, last), (first, last, last), (last, last, last)
        place = self.place(record)
        return [Bezier([place.point((size * math.prod(three), sum(three) / 3)) for three in between], TRACK)]

    def turntable(self, record):
        x, y, radius = record["x"], record["y"], abs(record["radius"])
        return [Arc((x, y), radius, 0, math.tau, TRACK), Line([(x - radius, y), (x + radius, y)], TRACK)]

    def place(self, record):
        return Place.at((record["x"], record["y"]), angle=-math.radians(record["angle"]))

    def strokes(self, record):
        """What a turnout, a structure or a drawn line is made of, which is turned and moved to its place."""
        place, found = self.place(record), []
        for part in record.parts:
            if part.kind in (raw.LINE, raw.TRACK_LINE):
                ends = (part["x"], part["y"]), (part["x2"], part["y2"])
                found.append(Line([place.point(end) for end in ends], pen_of(part)))
            elif part.kind in (raw.ARC, raw.TRACK_ARC):
                centre = place.point((part["x"], part["y"]))
                found.append(arc(centre, part["radius"], part["start"] + record["angle"], part["sweep"], pen_of(part)))
        return found

    def tableedge(self, record):
        return [Line([(record["x"], record["y"]), (record["x2"], record["y2"])], TRACK)]

    def text(self, record):
        size = record["size"] / tables.POINTS
        words = record["text"]
        if size <= 0 or not words.strip():
            return []
        place = record["x"], record["y"] + size * tables.LIFT
        length = size * tables.width(words)
        return [Text(place, words, tables.FONT, size * tables.CAPITAL, size * tables.LETTER, pen=TRACK, length=length)]

    def note(self, record):
        return [Marker("note", [(record["x"], record["y"])])]
