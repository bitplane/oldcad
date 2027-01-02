"""Turns what's in a CYCAS file into the general model.

Everything is at its real size in metres. Pens and letters are in millimetres on paper, for the scale of the drawing.
What a wall or a solid is, with its heights, goes in the shapes of its object, and its plan in what's drawn.
"""

import math
from dataclasses import replace

from oldcad.formats.cycas import labels, letters, solids
from oldcad.formats.cycas.document import GUIDE, outlines
from oldcad.formats.cycas.signs import Sign
from oldcad.model.buildings import Room
from oldcad.model.drawing import Attribute, Drawing, Group, Layer, Object
from oldcad.model.shapes import Arc, Area, Bezier, Colour, Ellipse, Fill, Line, Lines, Pen, Rule
from oldcad.shared import hatching, looking, ruling

PROGRAM = "CYCAS"
SCALE = 100
BLACK = (0, 0, 0)
PAPER, GUIDES = (0.58, 0.64, 0.689394), (1, 0.09, 1)  # if the file doesn't say
ALIGNS = ("left", "right", "centre", "left")  # the last of them fills its width
JUSTIFIED = 3
RULED, CROSSED, DOTTED, PAINTED = range(4)  # kinds of pattern
MOST_DOTS = 20000
SAME = 1e-9


def convert(document):
    """The drawing in a file."""
    return Converter(document).run()


def rgb(colour):
    return tuple(min(255, max(0, round(part * 255))) for part in colour)


class Converter:
    label = labels.Label

    def __init__(self, document):
        self.document = document
        pens, lines = document.of("PPEN"), document.of("PLIN")
        self.pens = {pen["number"]: pen for pen in pens}
        self.lines = {line["number"]: line for line in lines}
        self.scale = next((values["scale"] for values in document.of("PMSC") if values["scale"] > 0), SCALE)
        colours = (document.of("PCOL") or [{"background": PAPER, "guide": GUIDES}])[0]
        self.guide = Colour(rgb=rgb(colours["guide"]))
        self.views = (document.of("PVIW") or [{}])[0]
        self.units = (document.of("PROD") or [{"area": "QM", "volume": "CBM"}])[0]
        paper = rgb(colours["background"])
        self.new = Drawing(PROGRAM, unit="m", paper=paper, problem=document.problem, source=document)
        self.millimetre = self.scale / 1000  # on paper, in the drawing

    def run(self):
        black, groups = Colour(rgb=BLACK), {}
        for layer in self.document.of("LAYR"):
            self.new.layers[layer["number"]] = Layer(layer["number"], black, layer["name"], scale=self.scale)
        makers = {
            "LINE": self.line,
            "LIN3": self.line,
            "CIRC": self.curve,
            "SPLI": self.spline,
            "TEX2": self.text,
            "WALL": self.wall,
            "ROO2": self.room,
            "DIM3": self.dimension,
            "PAT2": self.pattern,
            "PATT": self.pattern,
            "OBJ3": self.solid,
            "OCAM": self.camera,
            "LIGH": self.light,
        }
        for number, element in enumerate(self.document.elements, 1):
            values = element.values
            if values["layer"] not in self.new.layers:
                # A symbol doesn't have any.
                name = f"Layer {values['layer']}"
                self.new.layers[values["layer"]] = Layer(values["layer"], black, name, scale=self.scale)
            item = Object(number, "", values["layer"], source=element)
            makers[element.tag](item, values, self.pen(values["pen"], values["line"]))
            if values["pen"] == GUIDE:
                item.word = f"guide {item.word}"
            self.new.objects.append(item)
            if values["group"]:
                groups.setdefault(values["group"], []).append(number)
        self.new.groups = [Group(str(number), members) for number, members in groups.items()]
        cameras = [element.values for element in self.document.elements if element.tag == "OCAM"]
        for number, values in enumerate(cameras, 1):
            name = f"camera {number}" if len(cameras) > 1 else "camera"
            looking.camera(self.new, name, values["eye"], values["target"], values["angle"])
        return self.new

    def pen(self, number, line=0):
        if number == GUIDE:
            return Pen(colour=self.guide)
        dashes = ()
        if line in self.lines:
            found = self.lines[line]
            dashes = tuple(length for pair in found["dashes"][: found["count"]] for length in pair)
            dashes = dashes if any(dashes[1::2]) else ()
        if number not in self.pens:
            return Pen(dashes=dashes, on_paper=bool(dashes), colour=Colour(number, BLACK))
        pen = self.pens[number]
        colour = Colour(number, rgb(pen["colour"]))
        return Pen(width=pen["width"], dashes=dashes, on_paper=True, colour=colour, name=pen["name"])

    def line(self, item, values, pen):
        item.word = "line"
        item.shapes = [Line(list(values["points"]), pen)]
        if len(values["points"][0]) > 2:
            item.drawn = [Line([point[:2] for point in values["points"]], pen)]

    def curve(self, item, values, pen):
        (across, up), start, sweep = values["radii"], values["start"], values["sweep"]
        whole = abs(abs(sweep) - math.tau) < SAME
        start, end = (0, math.tau) if whole else (start, start + sweep)
        if math.isclose(across, up, rel_tol=SAME):
            item.word = "circle" if whole else "arc"
            turn = 0 if whole else values["turned"]
            item.shapes = [Arc(values["centre"], across, start + turn, end + turn, pen)]
        else:
            item.word = "ellipse"
            item.shapes = [Ellipse(values["centre"], values["radii"], values["turned"], start, end, pen)]

    def spline(self, item, values, pen):
        item.word = "curve"
        item.shapes = [Bezier(list(values["points"]), pen)]

    def text(self, item, values, pen):
        item.word = "text"
        pen = replace(pen, dashes=())
        length = 0
        if values["align"] == JUSTIFIED:
            # The space after the last letter counts.
            words = values["text"], values["font"]
            after = letters.natural(*words) - letters.reach(*words)
            length = max(0, values["length"] / self.millimetre - after * values["height"] * values["width"])
        align = ALIGNS[values["align"]] if values["align"] < len(ALIGNS) else "left"
        where = {"align": align, "length": length, "millimetre": self.millimetre}
        item.shapes = [labels.written(values, values["text"], values["place"], pen, **where)]

    def wall(self, item, values, pen):
        item.word = "wall"
        item.trade = solids.trade(values)
        item.name = values["material"]
        item.shapes = [replace(solids.wall(values), pen=replace(pen, dashes=()))]
        self.new.materials[item.name] = solids.fill_of(values)
        item.drawn = []
        if values["lines"]:
            item.drawn.append(Lines([[(x, y), (u, v)] for x, y, u, v in values["lines"]], pen))
        for opening in values["openings"]:
            item.drawn += Sign(opening, self.pen(0), self.pen(0, 1), self.pen(1, 3)).shapes
            item.worked_out = True

    def solid(self, item, values, pen):
        item.word = "solid"
        item.name = values["material"]
        mesh = replace(solids.solid(values), pen=replace(pen, dashes=()))
        flat = [[mesh.points[corner][:2] for corner in (*face, face[0])] for face in mesh.faces]
        self.new.materials[item.name] = mesh.fill
        item.shapes, item.drawn = [mesh], [Lines([line for line in flat if len(set(line)) > 1], pen)]

    def room(self, item, values, pen):
        item.word, item.name = "room", values["name"]
        found = outlines(values["points"])
        area = sum(_area(outline) for outline in found)
        if found:
            item.trade = Room(values["name"], found[0])
        said = {
            "name": values["name"],
            "number": values["number"],
            "area": f"{abs(area) * values['factor']:.2f} {self.units['area']}",
            "volume": f"{abs(area) * (values['ceiling'] - values['floor']):.2f} {self.units['volume']}",
        }
        for name in ("area", "volume"):
            item.attributes[name] = Attribute(said[name])
        if values["number"]:
            item.attributes["number"] = Attribute(values["number"])
        if self.views.get("rooms", 1):
            item.shapes = [Line(outline, pen, True) for outline in found if len(outline) > 1]
        x, y = values["place"]
        down = values["height"] * values["line_spacing"] * self.millimetre
        across, up = down * math.sin(values["angle"]), down * math.cos(values["angle"])
        shown = [text for name, text in said.items() if values[f"shows_{name}"] and text]
        for row, text in enumerate(shown):
            place = x + across * row, y - up * row
            item.shapes.append(labels.written(values, text, place, replace(pen, dashes=())))

    def dimension(self, item, values, pen):
        item.word = "dimension"
        found = self.label(values, pen, replace(self.pen(values["figure_pen"]), dashes=()), self.millimetre)
        item.shapes, item.drawn, item.worked_out = found.shapes, found.drawn, True

    def pattern(self, item, values, pen):
        item.word = "pattern"
        item.visible = bool(self.views.get("patterns", 1))
        edges = [edge for edge in outlines(values["points"]) if len(edge) > 2]
        kind = values.get("kind", CROSSED if values["second_spacing"] else RULED)
        if not edges:
            return
        if kind == PAINTED:
            item.word = "colour filling"
            item.shapes = [Area(edges, Fill(Colour(rgb=rgb(values["colour"]))))]
            return
        pen = self.pen(values["pen"], values["line"])
        if kind == DOTTED:
            item.shapes = [Area(edges, Fill(pen.colour, "points"))]
            item.drawn, item.worked_out = [Lines(self.dots(edges, values), replace(pen, dashes=()))], True
            return
        sets = [(values["origin"], values["angle"], values["spacing"], pen)]
        if kind == CROSSED:
            other = self.pen(values["second_pen"], values["second_line"])
            sets.append((values["second_origin"], values["second_angle"], values["second_spacing"], other))
        item.drawn, item.worked_out, rules = [], True, []
        for origin, angle, spacing, line in sets:
            if spacing <= 0:
                continue
            rules.append(Rule(angle, spacing, line, origin=origin))
            lines = hatching.strokes(edges, [hatching.Family(angle, origin, (0, spacing))])
            if lines is None:
                self.new.note("fill-lost: The lines of a pattern were left out, as there are too many")
            elif lines:
                item.drawn.append(Lines(lines, line))
        if rules:
            item.shapes.append(ruling.hatched(edges, *rules))

    def dots(self, edges, values):
        """A square grid of points, as lines that go nowhere. Edges on the left and below have points, and the others don't."""
        spacing, (x, y) = values["spacing"], values["origin"]
        if spacing <= 0:
            return []
        cos, sin = math.cos(values["angle"]), math.sin(values["angle"])
        near = SAME * spacing
        back = near * (cos - sin), near * (sin + cos)
        edges = [[(p[0] - back[0], p[1] - back[1]) for p in edge] for edge in edges]
        rows = hatching.strokes(edges, [hatching.Family(values["angle"], values["origin"], (0, spacing))]) or []
        found = []
        for start, end in rows:
            first, last = (((p[0] - x) * cos + (p[1] - y) * sin) / spacing for p in (start, end))
            for step in range(math.ceil(first), math.floor(last) + 1):
                far = (step - first) * spacing
                place = start[0] + far * cos, start[1] + far * sin
                found.append([place, place])
                if len(found) >= MOST_DOTS:
                    self.new.note("fill-lost: Some points of a pattern were left out, as there are too many")
                    return found
        return found

    def camera(self, item, values, pen):
        item.word, item.visible = "camera", False
        item.shapes = [Line([values["eye"], values["target"]], pen)]
        item.attributes["angle"] = Attribute(values["angle"], unit="degrees")
        item.attributes["used"] = Attribute(bool(values["used"]))

    def light(self, item, values, pen):
        item.word, item.visible = "spotlight" if values["spotlight"] else "lamp", False
        item.shapes = [
            Line([values["place"], values["target"]], replace(pen, colour=Colour(rgb=rgb(values["colour"]))))
        ]
        item.attributes["size"] = Attribute(values["size"])
        item.attributes["shadow"] = Attribute(bool(values["shadow"]))
        if values["spotlight"]:
            item.attributes["angle"] = Attribute(values["angle"], unit="degrees")


def _area(points):
    """How big an outline is, which is less than nothing if it goes round clockwise."""
    sides = zip(points, [*points[1:], points[0]], strict=True)
    return sum(a[0] * b[1] - b[0] * a[1] for a, b in sides) / 2
