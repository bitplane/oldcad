"""Turns what's in a ZPCAD file into a general drawing."""

import math
from dataclasses import replace

from oldcad.formats.zpcad import document as raw
from oldcad.formats.zpcad.letters import FONTS
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Colour, Ellipse, Line, Lines, Marker, Pen, Text
from oldcad.shared import looking
from oldcad.shared.atari import decode
from oldcad.shared.black_and_white import INK, PAPER

PROGRAM = "ZPCAD"
UNIT = "mm"  # that one is on paper, unless the drawing has another scale
PENS = 8
PALETTE = (INK.rgb,) * PENS
COLOURS = tuple(Colour(number, INK.rgb) for number in range(PENS))  # of a plotter, and all black on the screen
# The dashes and gaps of each line type in millimetres on paper, as the program's own formats for plotters have them.
_DOT, _STEP = 0.35, 0.625
STYLES = {
    0: (),
    1: (_DOT, 5 - _DOT),
    2: (4 * _STEP, 4 * _STEP),
    3: (6 * _STEP, 2 * _STEP),
    4: (5 * _STEP, _STEP, _DOT, 2 * _STEP - _DOT),
    5: (5 * _STEP, _STEP, _STEP, _STEP),
    6: (3 * _STEP, _STEP, _STEP, _STEP, _STEP, _STEP),
    7: (_DOT, 1 - _DOT),
}
DETAIL, GROUP = "detail", "group"
FRAME = "detail"  # the kind of mark that has the points of one
NAMES = {
    raw.LINE: "line",
    raw.ARC: "arc",
    raw.TEXT: "text",
    raw.HATCHING: "hatching",
    raw.POINT: "point",
    raw.DETAIL: DETAIL,
}


def convert(document):
    """The drawing, with everything that a plot of it has. The screen only has lines between a detail's points."""
    new = drawing.Drawing(PROGRAM, [], UNIT, PAPER.rgb, palette=PALETTE, source=document, problem=document.problem)
    new.objects = _Converter(new).objects(document.drawing.inside)
    used = {item.layer for item in new.everything()} - {None} | {document.drawing.inside.layer + 1}
    scale = document.scale
    scale = 1 / scale if 1e-9 < scale < 1e9 and scale != 1 else None
    for number in sorted(used):
        new.layers[number] = drawing.Layer(number, COLOURS[0], name_of(number), scale=scale)
    left, bottom, height = document.setting(raw.AREA, 3)
    if height > 0:
        looking.add(new, "", (left, bottom, left + raw.SCREEN * height, bottom + height), last=True)
    return new


def name_of(layer):
    """What the screen calls a layer, if it isn't only a number."""
    return f"S{layer - raw.HATCHINGS}" if raw.HATCHINGS < layer <= raw.LAYERS else ""


class _Converter:
    def __init__(self, new):
        self.new, self.last = new, 0

    def number(self):
        self.last += 1
        return self.last

    def objects(self, detail):
        """What's in a detail, with the oldest first."""
        found, group = [], None
        for record in detail.records:
            if record.linked and not group:
                group = drawing.Object(self.number(), GROUP)
                found.append(group)
            (group.children if group else found).append(self.object(record))
            if not record.linked:
                group = None
        for item in found:
            if item.word == GROUP:
                item.children.reverse()
        return found[::-1]

    def object(self, record):
        layer = None if record.kind == raw.POINT else record.layer + 1
        made = drawing.Object(self.number(), NAMES[record.kind], layer, source=record)
        made.shapes = self.shapes(record, made)
        if record.inside:
            made.children = self.objects(record.inside)
        return made

    def shapes(self, record, made):
        if record.kind == raw.DETAIL:
            return [Marker(FRAME, record.inside.corners)]
        values = record.numbers
        if record.kind == raw.POINT:
            return [Marker("point", [values])]
        number = record.pen if record.pen < PENS else 0
        pen = Pen(colour=COLOURS[number])
        if record.kind == raw.TEXT:
            return self.text(record, values, pen)
        dashes = STYLES.get(record.style, ())
        if dashes:
            # The screen shows a whole line.
            made.drawn, made.worked_out = self.strokes(record, values, pen), True
            pen = replace(pen, dashes=dashes, on_paper=True)
        return self.strokes(record, values, pen)

    def strokes(self, record, values, pen):
        if record.kind == raw.LINE:
            return [Line([values[:2], values[2:]], pen)]
        if record.kind == raw.ARC:
            return [_arc(values, pen)]
        ends = list(zip(values[::2], values[1::2], strict=True))
        return [Lines([list(pair) for pair in zip(ends[::2], ends[1::2], strict=True)], pen)]

    def text(self, record, values, pen):
        x, y, height, width, angle, lean = values
        said = decode(record.text.split(b"\0")[0])
        if not said.strip() or not height or not width:
            return []
        # It's the angle from the line that it stands on, and the letters are as tall whatever that is.
        slope = math.cos(lean) / math.sin(lean) if abs(math.sin(lean)) > 1e-6 else 0
        slant = math.atan(slope if height > 0 else -slope)
        slant = 0 if abs(slant) < 1e-6 else slant  # as 90 degrees was typed with a few digits
        font = FONTS[record.font] if record.font < len(FONTS) else FONTS[0]
        shape = Text((x, y), said, font.name, abs(height), abs(width), angle, slant)
        shape.pen, shape.mirrored = pen, height < 0
        shape.length = font.length(said) * abs(width)
        return [shape]


def _arc(values, pen):
    """It goes anticlockwise, and all the way round if it ends where it starts."""
    x, y, across, up, angle, start, end = values
    across, up = abs(across), abs(up)
    turn = (end - start) % math.tau
    turn = turn if min(turn, math.tau - turn) > 1e-9 else math.tau
    if across == up:
        start = (start + angle) % math.tau if turn < math.tau else 0
        return Arc((x, y), across, start, start + turn, pen)
    start = start if turn < math.tau else 0
    return Ellipse((x, y), (across, up), angle, start, start + turn, pen)
