"""Our drawings against the pictures that MacDraft made of the same files."""

import math
from pathlib import Path

import pytest

import oldcad
from oldcad.formats.macdraft import document as raw
from oldcad.model.drawing import UNITS
from oldcad.model.shapes import Text
from oldcad.shared import curves
from tests.macdraft import pict

FINE = Path(__file__).parents[1] / "data" / "macdraft-1" / "fine"
LEFT = 35  # dots, for where the page starts in the pictures
CLOSE = 1.6  # dots
NEAR = 6  # dots, as a line with an arrowhead stops somewhere in that
ROUND = {raw.RECTANGLE: "rectangle", raw.ROUNDED: "rounded", raw.OVAL: "oval", raw.ARC: "arc", raw.WIDE_ARC: "arc"}
ROUND |= {raw.CIRCLE: "oval", raw.WIDE_CIRCLE: "oval"}


FILES = sorted(FINE.glob("*.pict"))


class Ours:
    """What's in a drawing, in the dots of the pictures."""

    def __init__(self, path):
        self.drawing = oldcad.read(path.with_suffix(".mdft"))
        self.dot = self.drawing.layers[1].scale * UNITS["in"] / UNITS[self.drawing.unit] / 72
        self.items = [item for item in self.drawing.everything() if item.shapes]

    def at(self, point):
        return self.drawing.sheet.size[1] * 72 - point[1] / self.dot, point[0] / self.dot + LEFT

    def points(self, shape):
        return [self.at(point) for line in curves.strokes(shape, self.dot / 50) for point in line]


def record(item):
    return item.source[0] if isinstance(item.source, list) else item.source


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_texts_and_labels(path):
    ours, theirs = Ours(path), pict.read(path)
    texts = [shape for item in ours.items for shape in item.picture if isinstance(shape, Text)]
    # The export cuts a long line into several, one after the other.
    rows = []
    for text, (down, across) in theirs.texts:
        if rows and rows[-1][1] == down and len(rows[-1][0]) % 25 == 0:
            rows[-1][0] += text
        else:
            rows.append([text, down, across])
    assert [line for shape in texts for line in shape.text.split("\n")] == [text for text, _, _ in rows]
    turned = [shape for shape in texts if shape.angle or shape.mirrored]
    for shape, (top, left, bottom, right) in zip(turned, theirs.bitmaps, strict=True):
        down, across = ours.at(shape.position)
        assert top - 1 <= down <= bottom + 1 and left - 1 <= across <= right + 1
    for shape in texts:
        down, across = ours.at(shape.position)
        step = shape.line_spacing * shape.height / (25.4 / 72 if shape.on_paper else ours.dot)
        for row in range(shape.text.count("\n") + 1):
            _, y, x = rows.pop(0)
            if shape not in turned:
                assert abs(y - down - row * step) <= 1
                assert shape.align != "left" or abs(x - across) <= 1


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_boxes_and_round_things(path):
    ours, theirs = Ours(path), pict.read(path)
    level = [item for item in ours.items if record(item).kind in ROUND and record(item).ink]
    if any(record(item).turn[0] for item in ours.drawing.everything()):
        return  # it exports these as lines
    frames = [frame for frame in theirs.frames if path.stem != "ink-none"]  # which draws one with no dots in it
    assert [ROUND[record(item).kind] for item in level] == [kind for kind, *_ in frames]
    for item, (kind, box, angles, pen) in zip(level, frames, strict=True):
        points = [point for shape in item.shapes if shape.pen for point in ours.points(shape)]
        ys, xs = zip(*points, strict=True)
        side = {0: 0, 1: pen / 2, 2: pen}[record(item).side]  # how much of the line is outside the box
        whole = [edge + way * side for edge, way in zip(box, (1, 1, -1, -1), strict=True)]
        if kind != "arc":
            assert (min(ys), min(xs), max(ys), max(xs)) == pytest.approx(whole, abs=CLOSE)
            continue
        [arc] = [shape for shape in item.shapes if shape.pen]
        middle = (whole[0] + whole[2]) / 2, (whole[1] + whole[3]) / 2
        assert ours.at(arc.centre) == pytest.approx(middle, abs=CLOSE)
        assert arc.radius / ours.dot == pytest.approx((whole[2] - whole[0]) / 2, abs=CLOSE)
        # These always go clockwise.
        assert (90 - math.degrees(max(arc.start, arc.end))) % 360 == pytest.approx(angles[0] % 360, abs=1)
        assert math.degrees(abs(arc.start - arc.end)) == pytest.approx(angles[1], abs=1)


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_lines(path):
    ours, theirs = Ours(path), pict.read(path)
    if any(record(item).kind == raw.SMOOTHED for item in ours.items) or path.stem == "turn-oval":
        return  # it also exports what these are inside
    points = [
        point
        for item in ours.items
        for shape in item.picture
        if not isinstance(shape, Text)
        for point in ours.points(shape)
    ]
    for start, stop, pen in theirs.lines:
        for end in (start, stop):
            # The place in a picture is the corner of the pen.
            assert min(math.dist([value + pen / 2 for value in end], point) for point in points) <= NEAR
