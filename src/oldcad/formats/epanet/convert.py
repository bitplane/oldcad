"""Turns a network of water pipes into a general drawing."""

import math
from dataclasses import replace

from oldcad.formats.epanet import network, tables
from oldcad.formats.epanet.document import DAMAGED
from oldcad.formats.epanet.network import PUMP, RESERVOIR, TANK, VALVE
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Area, Colour, Fill, Line, Pen, Picture, Place, Text
from oldcad.shared import pixels
from oldcad.shared.beside import linked

PROGRAM = "EPANET 2"
LABEL = "label"
BACKDROP = "backdrop"
LEAST = 1e-9  # of a dot, if the map has no size
FLAT = 1e-9  # the slope of a level link
MOST_SIZE = 100  # dots that a sign can be


def convert(document):
    return _Converter(document).run()


def dot_of(size):
    """How long a dot of the screen is on the map, when all of that is in the usual window."""
    left, bottom, right, top = size
    wide, high = tables.WINDOW
    found = max(abs(right - left) / wide, abs(top - bottom) / high)
    return found if math.isfinite(found) and found > LEAST else 1


def middle_of(points):
    """The middle of the middle part of a link, and which way that goes."""
    first = (len(points) - 2) // 2
    (ax, ay), (bx, by) = points[first : first + 2]
    return ((ax + bx) / 2, (ay + by) / 2), math.atan2(by - ay, bx - ax)


def sensible(text):
    """A number if it's one."""
    try:
        value = float(text)
    except ValueError:
        return text.strip()
    return value if math.isfinite(value) else text.strip()


class _Converter:
    def __init__(self, document):
        self.document, self.network = document, document.network
        self.dot = dot_of(self.network.size)
        node, link, back = document.sizes
        self.size = (node if 0 < node <= MOST_SIZE else 3) * self.dot
        self.paper = tables.PAPERS[back] if 0 <= back < len(tables.PAPERS) else tables.WHITE
        self.ink = Colour(rgb=tables.GREY if self.paper == tables.BLACK else tables.BLACK)
        self.wide = link if 0 < link <= MOST_SIZE else 1
        self.pen = Pen(colour=self.ink)
        self.names = document.names

    def run(self):
        found = self.network
        units = found.map_units
        unit = network.UNIT_OF[units] if 0 <= units < len(network.UNIT_OF) else ""
        self.new = drawing.Drawing(PROGRAM, [], unit, self.paper, source=self.document)
        self.new.problem = self.document.problem
        self.new.title, self.new.comment = found.title, "\n".join(found.remarks)
        places = {node.id: (node.x, node.y) for node in found.nodes if node.placed}
        things = [
            *((link.kind, link.id, link, lambda link=link: self.link(link, places)) for link in found.links),
            *((node.kind, node.id, node, lambda node=node: self.node(node)) for node in found.nodes),
            *((LABEL, "", label, lambda label=label: self.label(label)) for label in found.labels),
        ]
        for number, (kind, name, source, shapes) in enumerate(things, 1):
            item = drawing.Object(number, kind, name=name, source=source)
            self.attributes(item)
            try:
                item.shapes = shapes()
            except OverflowError:
                self.new.problem = self.new.problem or DAMAGED
            self.new.objects.append(item)
        if found.backdrop:
            self.backdrop(len(things) + 1)
        return self.new

    def backdrop(self, number):
        """The picture behind everything, which is as big as the map lets it be."""
        name, (left, low, right, high) = self.network.backdrop, self.network.size
        data = linked(self.document.beside, name) or b""
        size = pixels.size_of(data)
        wide, tall = right - left, high - low
        if not size or not (0 < wide < math.inf and 0 < tall < math.inf):
            self.new.note("picture-lost: The picture behind the map is in another file, and isn't here")
            return
        if size[0] > size[1]:
            tall = wide * size[1] / size[0]
        else:
            wide = tall * size[0] / size[1]
        across, down = self.network.offset
        place = Place.at((left + across, high - down - tall), (wide, tall))
        item = drawing.Object(number, BACKDROP, name=name, shapes=[Picture(place, data, name)], source=name)
        self.new.objects.insert(0, item)

    def attributes(self, item):
        source = item.source
        if item.word == LABEL:
            given = {"anchor": source.anchor, "meter": source.meter_id}
            item.attributes = {name: drawing.Attribute(value) for name, value in given.items() if value}
            return
        metric = self.network.metric
        units = {"long": "m" if metric else "ft", "wide": "mm" if metric else "in"}
        units["flow"] = self.network.options[network.FLOW].strip()
        for place, (name, measure) in network.PROPERTIES[item.word].items():
            value = source.values[place].strip() if place < len(source.values) else ""
            if not value or name == "source type" and value == network.UNUSED:
                continue
            value = value if name in ("description", "tag") or "pattern" in name or "curve" in name else sensible(value)
            kind = "length" if measure in ("long", "wide") else ""
            item.attributes[name] = drawing.Attribute(value, kind, units.get(measure, ""))
        if isinstance(source, network.Link):
            for name, value in (("from", source.start), ("to", source.end)):
                if value:
                    item.attributes[name] = drawing.Attribute(value)

    # Nodes.

    def area(self, *points):
        return Area([list(points)], Fill(self.ink), self.pen)

    def box(self, x, y, corners):
        (left, bottom), (right, top) = corners
        left, right = (x + value * self.size for value in (left, right))
        bottom, top = (y + value * self.size for value in (bottom, top))
        return self.area((left, bottom), (right, bottom), (right, top), (left, top))

    def node(self, node):
        if not node.placed:
            self.new.note("place-lost: Something isn't on the map, so it has no place here")
            return []
        x, y, size = node.x, node.y, self.size
        if node.kind == RESERVOIR:
            (left, bottom), (right, _) = tables.RESERVOIR
            top = y + tables.WALLS * size
            sides = [x + left * size, x + right * size]
            walls = [Line([(side, top), (side, y + bottom * size)], self.pen) for side in sides]
            shapes = [self.box(x, y, tables.RESERVOIR), *walls]
        elif node.kind == TANK:
            shapes = [self.box(x, y, tables.TANK), self.box(x, y, tables.STEM)]
        else:
            shapes = [Area([Arc((x, y), size, 0, math.tau, self.pen)], Fill(self.ink))]
        if self.names[0]:
            shapes.append(self.name(node.id, x, y + size + tables.NODE_NAME * self.dot))
        return shapes

    def name(self, text, x, top):
        """The name of something, from its top left corner."""
        return self.words(text, x, top, tables.NAME * self.dot, "Arial")

    def words(self, text, x, top, size, font, bold=False, italic=False, ink=None):
        return Text(
            (x, top - size * tables.ABOVE),
            text,
            font,
            size * tables.CAPITAL,
            size * tables.LETTER,
            slant=tables.SLANT if italic else 0,
            bold=bold,
            pen=Pen(colour=ink or self.ink),
            length=tables.width(text, bold) * size,
        )

    def label(self, label):
        if not label.text.strip() or not (math.isfinite(label.x) and math.isfinite(label.y)):
            return []
        size = abs(round(label.size * tables.POINT)) * self.dot
        if not size:
            return []
        ink = Colour(rgb=tables.WHITE) if self.paper == tables.BLACK else self.ink
        return [self.words(label.text, label.x, label.y, size, label.font, label.bold, label.italic, ink)]

    # Links.

    def link(self, link, places):
        bends = [point for point in link.bends if all(map(math.isfinite, point))]
        if link.kind == network.LINK:
            self.new.note(
                "object-info: This kind of file doesn't say which nodes a link is between, so it only has its bends"
            )
            return [Line(bends, self.pen)] if len(bends) > 1 else []
        ends = places.get(link.start), places.get(link.end)
        if None in ends:
            self.new.note("place-lost: Something between nodes that aren't on the map has no place here")
            return []
        points = [ends[0], *bends, ends[1]]
        (x, y), angle = middle_of(points)
        shapes = [Line(points, replace(self.pen, weight=self.wide))]
        gap = self.wide
        if link.kind == PUMP:
            shapes += self.pump(x, y, angle)
            gap += tables.AROUND
        elif link.kind == VALVE:
            shapes += self.valve(x, y, angle)
            gap += tables.AROUND
        if self.names[1]:
            shapes.append(self.link_name(link.id, x, y, angle, gap))
        return shapes

    def link_name(self, name, x, y, angle, gap):
        """The name of a link, which is above a level one and on the left of any other."""
        long = tables.width(name) * tables.NAME
        cos, sin = math.cos(angle), math.sin(angle)
        along, up = -gap - long, gap + tables.LINK_NAME
        if abs(sin) < FLAT:
            along = -long / 2
        elif sin < 0 and cos > FLAT:
            up = -gap  # it goes down to the right, so there's room below it
        return self.name(name, x + along * self.dot, y + up * self.dot)

    def turned(self, x, y, angle, points):
        cos, sin = math.cos(angle) * self.dot, math.sin(angle) * self.dot
        return [(x + along * cos - up * sin, y + along * sin + up * cos) for along, up in points]

    def pump(self, x, y, angle):
        high = self.wide + tables.AROUND
        long = high * tables.SPOUT
        high, size = -high if math.cos(angle) < -FLAT else high, high - tables.PUMP  # so that's always on top
        spout = self.turned(x, y, angle, [(0, 0), (long, 0), (long, high), (0, high)])
        edge = Arc((x, y), size * self.dot, 0, math.tau, self.pen)
        return [self.area(*spout), Area([edge], Fill(self.ink))]

    def valve(self, x, y, angle):
        far = self.wide + tables.AROUND
        return [
            self.area(*self.turned(x, y, angle, [(0, 0), (side * far, far), (side * far, -far)])) for side in (-1, 1)
        ]
