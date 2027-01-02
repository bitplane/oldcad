"""Dimensions, with the lines and figures that CYCAS draws for them. Sizes on paper are in millimetres."""

import math

from oldcad.formats.cycas import letters
from oldcad.model.shapes import Arc, Area, Dimension, Fill, Lines, Text, named

CHAIN, RADIUS, DIAMETER, HEIGHTS, ANGLE = range(5)
ARCHITECT, METRES, CENTIMETRES, MILLIMETRES, INCHES, FEET = range(6)  # and then feet and inches
SLASH, BULLET, ARROW = range(3)
# Sizes of marks, for the height of the figures.
TICK = math.sqrt(2) / 5  # of a line across an end, each way
DOT = 2 / 15  # the radius of a round end
LONG, HALF = math.cos(math.radians(15)), math.sin(math.radians(15))  # of an arrow on something round
SHORTER = 0.5  # the arrows of a chain than those
SMALL, RAISED = 0.7, 0.5  # the millimetres of an architect's figure, and how high up they are
DEGREE = "°"
INCH = 0.0254
UNITS = {METRES: 1, CENTIMETRES: 0.01, MILLIMETRES: 0.001, INCHES: INCH, FEET: 0.3048}


def figure(length, style):
    """What a length in metres says, and the figure that's small and raised after it."""
    if style == ARCHITECT:
        # It has centimetres below one metre.
        whole, rest = divmod(round(length * 10000), 100)
        whole = f"{whole // 100}.{whole % 100:02d}" if whole >= 100 else str(whole)
        return whole, f"{rest:02d}".rstrip("0")
    if style in UNITS:
        text = f"{length / UNITS[style]:.4f}".rstrip("0")
        return text + "0" * text.endswith("."), ""
    parts = 2 ** (style - FEET)
    feet, rest = divmod(round(length / INCH * parts), 12 * parts)
    inches, rest = divmod(rest, parts)
    if not rest:
        return f"{feet}'-{inches}\"", ""
    shared = math.gcd(rest, parts)
    return f"{feet}'-{inches} {rest // shared}/{parts // shared}\"", ""


class Label:
    """One dimension. `millimetre` is how long a millimetre on paper is in the drawing."""

    tick = TICK
    altered = "*"  # before a length that somebody typed

    def __init__(self, values, pen, figure_pen, millimetre):
        self.values, self.pen, self.figure_pen = values, pen, figure_pen
        self.millimetre, self.height = millimetre, values["height"]
        self.points = [point["line"] for point in values["points"]]
        self.shapes, self.drawn, self.lines = [], [], []
        least = {CHAIN: 2, HEIGHTS: 2}.get(values["kind"], 3)
        if len(self.points) >= least:
            {
                CHAIN: self.chain,
                RADIUS: self.across,
                DIAMETER: self.across,
                HEIGHTS: self.heights,
                ANGLE: self.angle,
            }.get(values["kind"], lambda: None)()
        if self.lines:
            self.drawn.insert(0, Lines(self.lines, pen))

    def said(self, length, altered=0):
        whole, small = figure(altered or length, self.values["style"])
        return (self.altered if altered else "") + whole, small

    def write(self, place, words, angle, moved=(0, 0), align="centre"):
        """Figures above a place on a line. What's after them doesn't count for where their middle is."""
        text, small = words
        if not text:
            return
        values, size = self.values, self.height * self.millimetre
        up = values["gap"] * size
        cos, sin = math.cos(angle), math.sin(angle)
        place = place[0] - up * sin + moved[0], place[1] + up * cos + moved[1]
        self.drawn.append(written(values, text, place, self.figure_pen, angle, align=align, millimetre=self.millimetre))
        if small:
            along = letters.natural(text, values["font"]) * values["width"] + values["space"] * len(text)
            if align == "centre":
                along = (along + values["space"]) / 2
            smaller, higher = (1, 0) if small == DEGREE else (SMALL, RAISED)
            start = place[0] + (along * cos - higher * sin) * size, place[1] + (along * sin + higher * cos) * size
            values = values | {"height": self.height * smaller}
            self.drawn.append(written(values, small, start, self.figure_pen, angle))

    def arrow(self, tip, angle, size=1):
        """A filled arrow whose point is at a place, where the rest of it is that way."""
        size *= self.height * self.millimetre
        cos, sin = math.cos(angle), math.sin(angle)
        sides = [
            (tip[0] + (LONG * cos - half * sin) * size, tip[1] + (LONG * sin + half * cos) * size)
            for half in (HALF, -HALF)
        ]
        self.drawn.append(Area([[tip, *sides]], Fill(self.pen.colour), self.pen))

    def chain(self):
        values, size = self.values, self.millimetre
        cos, sin = math.cos(values["angle"]), math.sin(values["angle"])
        high = values["upright"] * values["height"]
        pairs = list(zip(values["points"], values["points"][1:], strict=False))

        def beside(place, along, up):
            return place[0] + (along * cos - up * sin) * size, place[1] + (along * sin + up * cos) * size

        self.lines.append([self.points[0], self.points[-1]])
        for number, place in enumerate(self.points):
            self.lines.append([beside(place, 0, high), beside(place, 0, -high)])
            if values["mark"] == SLASH:
                far = self.tick * self.height
                self.lines.append([beside(place, far, far), beside(place, -far, -far)])
            elif values["mark"] == BULLET:
                self.drawn.append(Arc(place, DOT * self.height * size, pen=self.pen))
            elif values["mark"] is not None:
                for turn in [0] * (number < len(pairs)) + [math.pi] * (number > 0):
                    self.arrow(place, values["angle"] + turn, SHORTER)
        for first, second in pairs:
            middle = [(a + b) / 2 for a, b in zip(first["line"], second["line"], strict=True)]
            text = self.said(second["length"], second["altered"])
            self.write(middle, text, values["angle"], second["moved"])
            if second["second"]:
                down = (2 * values["gap"] + 1) * self.height
                self.write(beside(middle, 0, -down), self.said(second["second"]), values["angle"])
            self.shapes.append(
                Dimension(
                    "linear",
                    named(
                        ("first", "second", "line", "line end"),
                        [first["measured"], second["measured"], first["line"], second["line"]],
                    ),
                    text="".join(text) if second["altered"] else "",
                    pen=self.pen,
                    style=values,
                )
            )

    def across(self):
        """A radius or a diameter. The line of a radius can end anywhere."""
        centre, start, end = self.points[:3]
        radius = self.values["kind"] == RADIUS
        length = math.dist(centre, start) if radius else math.dist(start, end)
        self.lines.append([start, end])
        angle = math.atan2(end[1] - start[1], end[0] - start[0])
        self.arrow(start, angle)
        if not radius and length:
            self.arrow(end, angle + math.pi)
            # These come from the two sides of the circle, and go a little past the line.
            over = self.values["upright"] * self.height * self.millimetre
            for way, tip in ((-1, start), (1, end)):
                side = tuple(c + way * (b - a) / 2 for c, a, b in zip(centre, start, end, strict=True))
                away = math.dist(side, tip)
                if away:
                    self.lines.append(
                        [side, tuple(p + (q - p) * (1 + over / away) for p, q in zip(side, tip, strict=True))]
                    )
        turned = abs(angle) > math.pi / 2 + 1e-9
        text, small = self.said(length)
        place, text = [(a + b) / 2 for a, b in zip(start, end, strict=True)], f"{'R' if radius else 'D'} {text}"
        if radius:
            # It's at the outer end of the line, so its middle is half its length from there.
            values = self.values
            full = letters.natural(text, values["font"]) * values["width"] + values["space"] * (len(text) - 1)
            back = full / 2 * self.height * self.millimetre
            place = end[0] - back * math.cos(angle), end[1] - back * math.sin(angle)
        self.write(place, (text, small), angle + (math.pi if turned else 0))
        name = "radius" if radius else "diameter"
        roles = ("centre", "edge", "") if radius else ("centre", "edge", "far")
        size = length if radius else length / 2
        self.shapes.append(Dimension(name, named(roles, [centre, start, end]), size, pen=self.pen, style=self.values))

    def angle(self):
        centre, start, end = self.points[:3]
        radius = math.dist(centre, start)
        if not radius:
            return
        first, last = (math.atan2(y - centre[1], x - centre[0]) for x, y in (start, end))
        turn = (last - first) % math.tau
        self.drawn.append(Arc(centre, radius, first, first + turn, self.pen))
        middle = first + turn / 2
        angle = middle - math.pi / 2 + (math.pi if math.sin(middle) < -1e-9 else 0)
        place = centre[0] + radius * math.cos(middle), centre[1] + radius * math.sin(middle)
        over = self.values["upright"] * self.height * self.millimetre
        for at, way in ((first, 1), (first + turn, -1)):
            cos, sin = math.cos(at), math.sin(at)
            self.lines.append(
                [(centre[0] + far * cos, centre[1] + far * sin) for far in (radius + over, radius - over)]
            )
            self.arrow((centre[0] + radius * cos, centre[1] + radius * sin), at + way * math.pi / 2)
        self.write(place, (f"{math.degrees(turn):.2f}", DEGREE), angle)
        points, roles = [centre, start, end], ("corner", "start", "end")
        self.shapes.append(Dimension("angle", named(roles, points), pen=self.pen, style=self.values))

    def heights(self):
        """How much higher places are than the first one, each with a triangle that stands on it."""
        half = self.height / 2 * self.millimetre
        up = half * math.sqrt(3)
        for x, y in self.points[1:]:
            rise = y - self.points[0][1]
            if not rise:
                continue
            self.lines.append([(x + half, y + up), (x, y), (x - half, y + up), (x + 9 * half, y + up)])
            text, small = self.said(abs(rise))
            self.write((x - half, y + up), (f"{'-' if rise < 0 else '+'} {text}", small), 0, align="left")
            points = [self.points[0], (x, y)]
            self.shapes.append(Dimension("height", named(("", ""), points), pen=self.pen, style=self.values))


def length_of(text, values):
    """How long some figures are on paper."""
    gaps = values["space"] * max(0, len(text) - 1)
    return (letters.natural(text, values["font"]) * values["width"] + gaps) * values["height"]


def overhang(text, align, width, space, font):
    """How far before its place a text ends, or its middle is, in heights. Letters have some space after them."""
    after = (letters.natural(text, font) - letters.reach(text, font)) * width
    return {"right": after + space, "centre": after / 2}.get(align, 0)


def written(values, text, place, pen, angle=None, align="left", length=0, millimetre=0):
    """A text in the size and font that something has. `millimetre` is how long one on paper is in the drawing."""
    angle = values["angle"] if angle is None else angle
    back = overhang(text, align, values["width"], values["space"], values["font"]) * values["height"] * millimetre
    if back:
        place = place[0] - back * math.cos(angle), place[1] - back * math.sin(angle)
    height, width = values["height"], values["height"] * values["width"] * letters.WIDTH / letters.HEIGHT
    return Text(
        place,
        text,
        values["font"],
        height,
        width,
        angle,
        align=align,
        letter_spacing=values["space"] * height / width if width else 0,
        pen=pen,
        on_paper=True,
        length=length,
    )
