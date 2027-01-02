"""Turns a general drawing into an EPANET 2 file.

Whatever came from one stays what it was, also if it was moved. Any other line becomes a pipe, with a junction at each
end, and a text becomes a label. There's nothing else that can be put on a map.
"""

import itertools
import math
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.epanet import network, tables, text
from oldcad.formats.epanet.convert import BACKDROP, LABEL, convert, dot_of
from oldcad.formats.epanet.document import INP, MAP, NET, Document, to_net
from oldcad.formats.epanet.network import JUNCTION, LINK, LINKS, NODE, PIPE, Label, Link, Network, Node, values_for
from oldcad.model.drawing import Note
from oldcad.model.shapes import Line, Marker, Text
from oldcad.shared.extent import points_of
from oldcad.shared.simplify import Limits, at_real_size, simplify

VERSIONS = {NET: "a project", INP: "a network as text", MAP: "only the places, as text"}
MOST_PIPES = 200000
MARGIN = 0.05  # round a new drawing, in lengths of it
NEAR = 1e-6  # lengths of a drawing between places that are the same
SAME = 1e-3  # of a dot that something can be out, if it was moved
LETTERS = 255  # in a label
USUAL = Label("", 0, 0)
IMPERIAL = "in", "ft", "yd", "mi"
WIDE = {True: "300", False: "12"}  # how wide a new pipe is, in millimetres or inches

LIMITS = Limits(
    program="EPANET",
    about=("title", "comment"),
    unit="m",
    shapes=(Line, Marker, Text),
    palette=(tables.BLACK, tables.WHITE),
    paper=tables.WHITE,
    layers=1,
    layer_name=0,
    hides_layers=False,
    text=LETTERS,
    letters="cp1252",
    aligns=("left",),
    length_of=lambda words: tables.width(words) / tables.LETTER,
    turned_text=(0,),
    bold=True,
    slants=(0, tables.SLANT),
    several=True,
    furthest=text.FURTHEST,
)


def write(original, version=None):
    """The bytes of a file, and notes on what it couldn't hold."""
    source = original.source if isinstance(original.source, Document) else None
    version = version or (source.kind if source else NET)
    if version not in VERSIONS:
        raise FormatError(f"There's no kind of EPANET file called {version}")
    before = convert(source) if source else None
    same = before and before == original
    if same and version == source.kind and not source.problem:
        return source.data, []
    if before and before.unit != original.unit:
        source = before = None
    writer = _Writer(original, source, before)
    found = source.network if same else writer.run()
    return _in_kind(found, version, writer.note), [*writer.notes]


def _in_kind(found, version, note):
    """The bytes of one of the three kinds of file."""
    if version == MAP:
        if any(link.kind != LINK for link in found.links) or any(node.kind != NODE for node in found.nodes):
            note("place-lost: A .map only has the places of things, and not the pipes between them")
        return text.to_map(found)
    nodes, links = found.nodes, found.links
    if any(node.kind == NODE for node in nodes):
        nodes = [replace(node, kind=JUNCTION, values=values_for(JUNCTION)) for node in nodes]
        note("object-changed: A node from a .map is a junction now")
    if any(link.kind == LINK for link in links):
        links = [link for link in links if link.kind != LINK]
        note("object-lost: Bends of something without ends were left out")
    found = replace(found, nodes=nodes, links=links)
    if version == NET:
        return to_net(found)
    looks = [(label.font, label.size, label.bold, label.italic, label.meter) for label in found.labels]
    usual = USUAL.font, USUAL.size, USUAL.bold, USUAL.italic, USUAL.meter
    if any(look != usual for look in looks):
        note(
            "text-info: An .inp doesn't say how big its texts are, so they have the usual size",
            sum(x != usual for x in looks),
        )
    if any('"' in label.text for label in found.labels):
        note("text-changed: An .inp can't have double quotes in a text, so they're single ones")
    return text.to_inp(found)


class _Places:
    """The nodes by where they are, as lines that meet share one."""

    def __init__(self, near):
        self.near = near or 1
        self.nodes = {}

    def _cell(self, point):
        return tuple(math.floor(value / self.near) for value in point)

    def add(self, name, point):
        self.nodes.setdefault(self._cell(point), (name, point))

    def at(self, point):
        x, y = self._cell(point)
        for cell in itertools.product((x, x - 1, x + 1), (y, y - 1, y + 1)):
            name, place = self.nodes.get(cell, (None, None))
            if name is not None and math.dist(place, point) <= self.near:
                return name
        return None


class _Writer:
    def __init__(self, original, source, before):
        self.original, self.source = original, source
        self.before = {item.id: item for item in before.objects} if before else {}
        self.paper = before.paper if before else tables.WHITE
        self.notes = []
        self.new = None

    def note(self, words, count=1):
        new = Note(words, count)
        for note in self.notes:
            if note.text == new.text:
                note.count += count
                return
        self.notes.append(new)

    def run(self):
        original = self.original = self.without_backdrop()
        self.dot = dot_of(self.source.network.size) if self.source else 1
        nodes, links, labels, redrawn = {}, {}, {}, {}
        for item in original.objects:
            old = self.before.get(item.id)
            if old is None or item.word != old.word or not item.visible or item.children or item.place:
                continue
            kept = self.kept(item, old)
            if kept is not None:
                store = links if item.word in (*LINKS, LINK) else labels if item.word == LABEL else nodes
                store[item.id] = kept
            elif item.word in LINKS and item.shapes and isinstance(item.shapes[0], Line):
                redrawn[item.id] = item
        mine = {*nodes, *links, *labels, *redrawn}
        unit = original.unit if self.source or not original.unit else "ft" if original.unit in IMPERIAL else "m"
        limits = replace(LIMITS, unit=unit, paper=self.paper)
        self.new = simplify(at_real_size(original), limits, same=mine)
        self.notes = [*self.new.notes, *self.notes]
        found = self.found = self.start(unit)
        found.title, found.remarks = self.new.title, self.new.comment.splitlines()
        found.nodes, found.labels = list(nodes.values()), list(labels.values())
        names = {node.id for node in found.nodes}
        found.links = [link for link in links.values() if link.kind == LINK or {link.start, link.end} <= names]
        if len(found.links) < len(links):
            self.note("object-changed: A pipe went with the node at its end", len(links) - len(found.links))
        self.more = [item for item in self.new.objects if item.id not in mine]
        self.texts = []
        lines = self.lines()
        self.places = _Places(self.size_of(lines) * NEAR)
        for node in found.nodes:
            if node.placed:
                self.places.add(node.id, (node.x, node.y))
        self.ids = {NODE: names, LINK: {link.id for link in found.links} | {item.name for item in redrawn.values()}}
        self.numbers = {NODE: itertools.count(1), LINK: itertools.count(1)}
        for item in redrawn.values():
            self.redraw(item)
        self.pipes(lines)
        self.fit()
        for shape in self.texts:
            self.label(shape)
        return found

    def without_backdrop(self):
        """The drawing without the picture behind the map, as the network still has that if it was there."""
        old = next((item for item in self.before.values() if item.word == BACKDROP), None)
        if not old:
            return self.original
        new = next((item for item in self.original.objects if item.id == old.id and item.word == BACKDROP), None)
        if not new:
            self.source = replace(self.source, network=replace(self.source.network, backdrop=""))
        elif new != old:
            self.note("picture-changed: The picture behind the map is as it was")
        return replace(self.original, objects=[item for item in self.original.objects if item is not new])

    def start(self, unit):
        """The network with nothing on its map."""
        if self.source:
            return replace(self.source.network)
        found = Network()
        found.map_units = {"ft": 0, "m": 1}.get(unit, 3)
        if unit == "m":
            found.options[network.FLOW] = "LPS"
        return found

    # What was in the file already.

    def kept(self, item, old):
        """The node, link or label that an object was, moved and changed as that has been. Or None if it's been redrawn."""
        source = old.source
        by = self.moved(item.shapes, old.shapes)
        if by is None or any(by) and not isinstance(source, (Node, Label)):
            return None
        if any(by):
            source = replace(source, x=source.x + by[0], y=source.y + by[1])
        return self.changed(source, item, old)

    def moved(self, shapes, were):
        """How far some shapes are from where they were, or None if they aren't the same."""
        if shapes == were:
            return 0, 0
        if list(map(type, shapes)) != list(map(type, were)):
            return None
        new, old = ([point[:2] for shape in some for point in points_of(shape)] for some in (shapes, were))
        if len(new) != len(old) or not new:
            return None
        words = [[getattr(shape, "text", "") for shape in some] for some in (shapes, were)]
        by = tuple(a - b for a, b in zip(new[0], old[0], strict=True))
        far = max(math.dist(a, (b[0] + by[0], b[1] + by[1])) for a, b in zip(new, old, strict=True))
        if words[0] != words[1] or not far <= SAME * self.dot:
            return None
        return by if math.hypot(*by) > SAME * self.dot else (0, 0)

    def changed(self, source, item, old):
        """A node or a link with what was written about it."""
        if item.name != old.name:
            self.note("name-changed: Something has its old name, as others know it by that")
        if item.attributes == old.attributes:
            return source
        if isinstance(source, Label):
            self.note("text-lost: What was written about a text was left out")
            return source
        values, odd = list(source.values), set(item.attributes) - set(old.attributes)
        for place, (name, _) in network.PROPERTIES[source.kind].items():
            odd.discard(name)
            new, was = (thing.attributes.get(name) for thing in (item, old))
            if new != was and place < len(values):
                values[place] = _written(new.value) if new else ""
        if odd:
            self.note("object-lost: Things written about an object were left out")
        source = replace(source, values=values)
        if isinstance(source, Node) and source.demands and values[3:5] != old.source.values[3:5]:
            about = (*source.demands[0].split("\r"), "", "")[2]
            source.demands = ["\r".join((values[3], values[4] or " ", about)), *source.demands[1:]]
        return source

    def redraw(self, item):
        """A link with other bends or ends."""
        points = [point[:2] for point in item.shapes[0].places]
        if len(points) < 2:
            return
        old = self.before[item.id]
        link = self.changed(old.source, item, old)
        start, end = self.node(points[0]), self.node(points[-1])
        self.found.links.append(replace(link, start=start, end=end, bends=points[1:-1]))

    # What wasn't.

    def shows(self, shape, layer):
        layer = layer if layer in self.new.layers else min(self.new.layers)
        return self.new.rgb(shape.pen.colour, layer) != self.paper

    def lines(self):
        """The lines to make pipes of, as lists of points."""
        found = []
        for item in self.more:
            for shape in item.shapes:
                layer = item.layer if shape.layer is None else shape.layer
                if isinstance(shape, Marker):
                    found += [[point[:2]] for point in shape.places[:1]]
                elif not self.shows(shape, layer):
                    self.note("colour-lost: Something with the colour of the paper was left out")
                elif isinstance(shape, Text):
                    self.texts.append(shape)
                else:
                    points = [point[:2] for point in shape.places]
                    found.append(points + points[:1] if shape.closed and len(points) > 2 else points)
        found = [points for points in found if points]
        if sum(map(len, found)) > MOST_PIPES:
            raise FormatError("There are too many lines in this to make pipes of")
        return found

    def size_of(self, lines):
        points = list(itertools.chain(*lines)) + [(node.x, node.y) for node in self.found.nodes if node.placed]
        if not points:
            return 0
        xs, ys = zip(*points, strict=True)
        return max(max(xs) - min(xs), max(ys) - min(ys))

    def name(self, kind):
        """The next number that nothing of that kind is called by."""
        found = next(name for name in map(str, self.numbers[kind]) if name not in self.ids[kind])
        self.ids[kind].add(found)
        return found

    def node(self, point):
        """The name of the node at a place, which is a new junction if there isn't one."""
        found = self.places.at(point)
        if found is None:
            found = self.name(NODE)
            kind = NODE if self.source and self.source.kind == MAP else JUNCTION
            demands = ["0\r \r "] if kind == JUNCTION else []
            self.found.nodes.append(Node(kind, found, *point, values_for(kind), demands))
            self.places.add(found, point)
        return found

    def pipes(self, lines):
        before = len(self.found.nodes)
        for points in lines:
            self.node(points[0])
            self.node(points[-1])
        for points in lines:
            for piece in self.pieces(points):
                self.pipe(piece)
        if len(self.found.nodes) > before:
            self.note("line-changed: Each end of a line has a junction now, as pipes only go between those")

    def pieces(self, points):
        """A line in parts, each between two different nodes."""
        names = [self.places.at(point) for point in points]
        stops = [place for place, name in enumerate(names) if name is not None]
        for first, last in itertools.pairwise(stops):
            if names[first] != names[last]:
                yield points[first : last + 1]
            elif last - first > 1:
                # The program can't have one that comes back to where it started.
                middle = (first + last) // 2
                self.node(points[middle])
                yield points[first : middle + 1]
                yield points[middle : last + 1]

    def pipe(self, points):
        length = sum(itertools.starmap(math.dist, itertools.pairwise(points)))
        wide = WIDE[self.found.metric]
        values = values_for(PIPE, {2: f"{max(length, 0.01):.2f}", 3: wide})
        ends = self.node(points[0]), self.node(points[-1])
        self.found.links.append(Link(PIPE, self.name(LINK), *ends, points[1:-1], values))

    def fit(self):
        """Make the map big enough for what's on it. The size of its letters goes by that."""
        found = self.found
        points = [(node.x, node.y) for node in found.nodes if node.placed]
        points += [bend for link in found.links for bend in link.bends]
        points += [(label.x, label.y) for label in found.labels]
        for shape in self.texts:
            (x, y), long = shape.position[:2], shape.length or tables.width(shape.text) * shape.height / tables.CAPITAL
            points += [(x, y), (x + long, y + shape.height)]
        if not points:
            return
        xs, ys = zip(*points, strict=True)
        box = min(xs), min(ys), max(xs), max(ys)
        if self.source:
            left, bottom, right, top = found.size
            inside = box[0] >= left and box[1] >= bottom and box[2] <= right and box[3] <= top
            if inside or not self.more and box[0] >= box[2]:
                return
            box = min(left, box[0]), min(bottom, box[1]), max(right, box[2]), max(top, box[3])
        edge = max(box[2] - box[0], box[3] - box[1]) * MARGIN or 1
        found.size = box[0] - edge, box[1] - edge, box[2] + edge, box[3] + edge

    def label(self, shape):
        if not shape.text.strip():
            return
        italic = " Italic" in shape.font or bool(shape.slant)
        font = shape.font.replace(" Italic", "").strip() or USUAL.font
        dots = shape.height / tables.CAPITAL / dot_of(self.found.size)
        size = max(1, round(dots / tables.POINT))
        x, y = shape.position[:2]
        up = round(size * tables.POINT) * dot_of(self.found.size) * tables.ABOVE
        self.found.labels.append(Label(shape.text, x, y + up, "", font, size, shape.bold, italic))


def _written(value):
    return f"{value:.12g}" if isinstance(value, (int, float)) else str(value)
