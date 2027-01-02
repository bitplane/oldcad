"""Turns a BeckerCAD drawing or symbol into a general drawing, with everything at its real size."""

import math
import ntpath
from dataclasses import dataclass, replace

from oldcad.formats.beckercad import document as raw
from oldcad.formats.beckercad import figures, letters, tables
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Dimension, Ellipse, Line, Lines, Pen, Place, Text, named
from oldcad.shared import curves
from oldcad.shared.black_and_white import INK, PALETTE, PAPER

PROGRAM = "BeckerCAD"
SHEET = 1  # the number of the one view
NAMES = {
    raw.LINE: "line",
    raw.STROKE: "freehand",
    raw.HATCH: "crosshatch",
    raw.LETTER: "text",
    raw.DIMENSION: "dimension",
}
JOINED = raw.STROKE, raw.HATCH, raw.LETTER  # what has many records for one thing
NEAR = 3  # steps that a letter can be from its place, as the program rounds each
CLOSER, FURTHER = 0.7, 1.1  # letters that it can be closer to the one before it, or further, if they're one group
# What each of the points of a dimension is.
ENDS = "first", "second"
ROLES = {
    figures.DIAMETER: ("diameter", ("far", "edge")),
    figures.RADIUS: ("radius", ("centre", "edge")),
    figures.ANGLE: ("angle", ("start", "end", "corner")),
    figures.LEADER: ("radius", ("centre", "edge", "")),
    figures.LENGTH: ("aligned", ("first", "second", "")),
}


@dataclass(frozen=True)
class Ours:
    """What else the record of a dimension has."""

    mode: int
    reach: float  # the radius of the arc of an angle
    setting: figures.Setting


@dataclass(frozen=True)
class Scale:
    """The unit of a drawing, and how long a step on the paper is in it."""

    unit: str = "mm"
    size: float = 1 / tables.MILLIMETRES
    times: float = 1  # how many of the program's own are in one of ours
    scale: float = 1  # how many times smaller things are on the paper

    @classmethod
    def of(cls, document):
        if document.is_symbol:
            return cls()
        step, per_metre = document.number(raw.STEP), document.number(raw.PER_METRE)
        if not (0 < step < math.inf and 0 < per_metre < math.inf):
            step, per_metre = tables.STEP, 0
        known = tables.UNITS.get(document.word(raw.UNIT).strip())
        if not known or not per_metre:
            return cls("mm", step * 1000, 1, step / tables.STEP)
        _, unit, times = known
        return cls(unit, step * per_metre * times, 1 / times, step / tables.STEP)


def setting_of(document, scale):
    """How the numbers and ends of all the dimensions are."""
    if document.is_symbol:
        return figures.Setting()
    unit, per_metre = document.word(raw.UNIT), document.number(raw.PER_METRE)
    # The program goes by this number, and only knows its own.
    fractions = scale.unit in tables.FRACTIONS and per_metre == tables.UNITS[unit.strip()][0]
    marked = fractions and unit.strip() in figures.SIGNS
    sign = unit if marked or document.number(raw.NO_UNIT, 1) == 0 else ""
    a_millimetre = scale.size * tables.MILLIMETRES * scale.times
    return figures.Setting(
        a_millimetre,
        document.number(raw.PRECISION, 1),
        sign,
        int(document.number(raw.ENDS)),
        fractions,
    )


def sheet_of(document):
    """How wide and high the paper is, in millimetres, or None if it's not one that the program has."""
    page = int(document.number(raw.PAGE, -1))
    if document.is_symbol or not 0 <= page < len(tables.SHEETS):
        return None
    size = tables.SHEETS[page]
    return size[::-1] if document.number(raw.PORTRAIT) else size


def convert(document):
    return _Converter(document).run()


class _Converter:
    def __init__(self, document):
        self.document, self.scale = document, Scale.of(document)
        self.sheet = sheet_of(document)
        self.up = self.sheet[1] * tables.MILLIMETRES if self.sheet else 0
        self.setting = setting_of(document, self.scale)
        self.fonts = [letters.name_of(ntpath.basename(document.word(line))) for line in (raw.FONT, raw.FONT2)]
        self.view = None

    def run(self):
        document, scale = self.document, self.scale
        new = drawing.Drawing(PROGRAM, [], scale.unit, PAPER.rgb, palette=PALETTE, source=document)
        new.problem = document.problem
        if self.sheet:
            new.sheets = [drawing.Sheet("", self.sheet, "mm")]
            if not math.isclose(scale.scale, 1):
                new.views[SHEET] = drawing.View(scale=scale.scale, ratio=scale.scale)
                self.view = SHEET
        groups, layers = {}, set()
        for number, rows in enumerate(self.together(), 1):
            first = rows[0]
            layer = 0 if document.is_symbol else first[raw.LAYER]
            shapes, drawn = self.shapes(rows)
            word = NAMES.get(first[raw.KIND]) or ("circle" if isinstance(shapes[0], Arc) else "ellipse")
            item = drawing.Object(number, word, layer, self.view, shapes, drawn, source=rows)
            item.worked_out = drawn is not None
            new.objects.append(item)
            layers.add(layer)
            if not document.is_symbol and first[raw.GROUP]:
                groups.setdefault(first[raw.GROUP], []).append(number)
        new.groups = [drawing.Group("", members) for _, members in sorted(groups.items()) if len(members) > 1]
        if not document.is_symbol:
            layers |= {int(document.number(line, 1)) for line in (raw.LAYER_NOW, raw.LAYERS)}
        new.layers = {number: drawing.Layer(number, INK, scale=self.scale.scale) for number in sorted(layers)}
        return new

    def together(self):
        """The records of each thing. Each letter of a text and each line of a hatch has its own."""
        found, rows = [], self.document.objects
        if self.document.is_symbol:
            rows = [[round(value / raw.FINER) for value in row] for row in rows]
        for row in rows:
            kind = row[raw.KIND]
            if kind not in NAMES and kind != raw.ROUND or kind == raw.DIMENSION and row[raw.FIRST] not in figures.MODES:
                continue  # as the program draws nothing for those
            row = tuple(row)
            if found and kind in JOINED and self.goes_on(found[-1], row):
                found[-1].append(row)
            else:
                found.append([row])
        return [tuple(rows) for rows in found]

    def goes_on(self, rows, row):
        """Whether a record is more of what the ones before it are."""
        last = rows[-1]
        group = slice(raw.PEN, raw.LAYER + 1)
        if last[raw.KIND] != row[raw.KIND] or last[group] != row[group]:
            return False
        if row[raw.KIND] == raw.HATCH:
            return True
        if row[raw.KIND] == raw.STROKE:
            return last[raw.X2 : raw.Y2 + 1] == row[raw.X : raw.Y + 1]
        if any(last[place] != row[place] for place in (raw.TALL, raw.LOOK, raw.TURN)):
            return False
        extra, off = self.extra(last, row)
        if len(rows) > 1:
            return abs(off) <= NEAR and abs(extra - self.extra(*rows[:2])[0]) <= NEAR
        letter = letters.STEP * self.grid(row)
        return abs(off) <= NEAR and (
            abs(extra) <= NEAR or row[raw.GROUP] and -CLOSER * letter <= extra <= FURTHER * letter
        )

    def grid(self, row):
        """How many steps on the paper one of those across a letter is."""
        return row[raw.TALL] / letters.HEIGHT * row[raw.WIDE] / 2

    def extra(self, row, after):
        """How much further a letter is from the one before than usual, and how far it is from the same line."""
        font = self.font(row)
        far = font.step(font.letter(row[raw.CODE]), font.letter(after[raw.CODE])) * self.grid(row)
        angle = math.radians(row[raw.TURN] - 180)
        x, y = after[raw.X] - row[raw.X], row[raw.Y] - after[raw.Y]
        along = x * math.cos(angle) + y * math.sin(angle)
        along = -along if row[raw.LOOK] & tables.MIRRORED else along
        return along - far, y * math.cos(angle) - x * math.sin(angle)

    def font(self, row):
        return letters.Font(self.fonts[row[raw.FONT_OF] == 1], bool(row[raw.LOOK] & tables.PROPORTIONAL))

    def at(self, x, y):
        return x * self.scale.size, (self.up - y) * self.scale.size

    def on_paper(self, x, y):
        """A place in millimetres on the paper."""
        return x / tables.MILLIMETRES, (self.up - y) / tables.MILLIMETRES

    def pen(self, row):
        """What a line is drawn with. Its number has the width and the dashes."""
        style, width = divmod(max(row[raw.PEN], 0), tables.STYLES)
        width = tables.WIDTHS[min(width, len(tables.WIDTHS) - 1)]
        dots = tables.DASHES[style] if style < len(tables.DASHES) else ()
        return Pen(width=width, on_paper=bool(width), dots=dots, colour=INK)

    def shapes(self, rows):
        """What some records are, and what's drawn for them if it isn't the same."""
        row = rows[0]
        kind = row[raw.KIND]
        if kind == raw.LETTER:
            text = self.text(rows)
            # Its bold letters only have a slightly wider pen.
            return [text], [replace(text, bold=False)] if text.bold else None
        if kind == raw.DIMENSION:
            return self.dimension(row)
        pen = self.pen(row)
        if kind == raw.ROUND:
            return [self.round(row, pen)], None
        lines = [[self.at(*row[raw.X : raw.Y + 1]), self.at(*row[raw.X2 : raw.Y2 + 1])] for row in rows]
        if kind == raw.HATCH and len(lines) > 1:
            return [Lines(lines, pen)], None
        return [Line([lines[0][0], *(end for _, end in lines)], pen)], None

    def round(self, row, pen):
        """A circle, an ellipse or a part of one, which goes from the smaller angle to the bigger one."""
        centre = self.at(*row[raw.X : raw.Y + 1])
        across, up = (abs(radius) * self.scale.size for radius in row[raw.X2 : raw.Y2 + 1])
        first, last = sorted(row[raw.FIRST : raw.SECOND + 1])
        start, end = math.radians(-last), math.radians(-first)
        if last - first == 360:
            start, end = 0, math.tau
        if across == up:
            return Arc(centre, across, start, end, pen)
        return Ellipse(centre, (across, up), 0, start, end, pen)

    def text(self, rows):
        row, font = rows[0], self.font(rows[0])
        said = "".join(font.letter(row[raw.CODE]) for row in rows)
        look, angle = row[raw.LOOK], math.radians(row[raw.TURN] - 180)
        size = row[raw.TALL] * self.scale.size / letters.HEIGHT  # of a step of the grid that the letters are on
        wide = size * row[raw.WIDE] / 2
        extra = self.extra(*rows[:2])[0] if len(rows) > 1 else 0
        extra = extra * self.scale.size if abs(extra) > NEAR else 0
        mirrored = bool(look & tables.MIRRORED)
        slant = letters.SLANT if look & tables.ITALIC else 0
        right = font.left(said[0]) * wide + letters.UNDER * math.tan(slant) * size
        right, down = -right if mirrored else right, letters.BASE * size
        x, y = self.at(*row[raw.X : raw.Y + 1])
        cos, sin = math.cos(angle), math.sin(angle)
        width = tables.WIDTHS[tables.BOLDER if look & tables.BOLD else tables.USUAL]
        return Text(
            (x + right * cos + down * sin, y + right * sin - down * cos),
            said,
            font.name,
            size * letters.HEIGHT,
            wide * letters.WIDTH,
            angle + math.pi * mirrored,
            slant,
            proportional=font.proportional,
            mirrored=mirrored,
            underlined=bool(look & tables.UNDERLINED),
            bold=bool(look & tables.BOLD),
            letter_spacing=extra / (wide * letters.WIDTH) if extra else 0,
            length=font.length(said) * wide + extra * (len(said) - 1),
            pen=Pen(width=width, on_paper=True, colour=INK),
        )

    def dimension(self, row):
        mode = row[raw.FIRST]
        places = [row[raw.X : raw.Y + 1], row[raw.X2 : raw.Y2 + 1]]
        if mode in figures.THREE:
            places.append(row[raw.SECOND : raw.PEN + 1])
        reach = row[raw.REACH]
        figure = figures.Figure(
            mode, [self.on_paper(*place) for place in places], reach / tables.MILLIMETRES, self.setting, INK
        )
        kind, roles = ROLES.get(mode, ("aligned", ENDS))
        points = [self.at(*place) for place in places]
        if mode in (figures.BELOW, figures.ABOVE):
            first, _ = figures.line_of(mode, *(self.on_paper(*place) for place in places))
            points.append(tuple(value * tables.MILLIMETRES * self.scale.size for value in first))
            roles = *ENDS, "line"
        ours = Ours(mode, reach * self.scale.size, self.setting)
        height = figures.TALL * tables.MILLIMETRES * self.scale.size
        shape = Dimension(kind, named(roles, points), height, figure.text, Pen(colour=INK), ours)
        size = tables.MILLIMETRES * self.scale.size
        return [shape], [curves.moved(part, Place.at((0, 0), (size, size)), 0.01 * size) for part in figure.found]
