"""Turns a general drawing into panels for Sailcut CAD, whose rig window shows them in blue from any side.

Panels that came from the program keep their points, and a rig stays one. Everything else becomes lines, as the program
has nothing but cloth. Each of them is a panel with no width.
"""

from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.sailcut.convert import BLUE, PROGRAM, convert
from oldcad.formats.sailcut.document import CUTS, RIG, SAIL, SIDES, Document, Panel, Sail
from oldcad.model.shapes import Line, Lines, Text
from oldcad.model.solids import Mesh
from oldcad.shared import geometry, lettering
from oldcad.shared.fonts import mcad
from oldcad.shared.simplify import Limits, at_real_size
from oldcad.shared.writer import Writer

MOST_PANELS = 20000
EXTENSIONS = {SAIL: "sail3d", RIG: "sailrig"}
LIMITS = Limits(
    program=PROGRAM,
    unit="mm",
    shapes=(Line, Lines, Mesh, Text),
    palette=(BLUE.rgb,),
    paper=(255, 255, 255),
    layers=1,
    layer_name=0,
    hides_layers=False,
    letters="latin-1",
    length_of=lambda text: max(0, (len(text) - 1) * mcad.STEP + mcad.WIDTH) / mcad.WIDTH,
    slants=True,
    mirrored_text=True,
    heights=True,
    several=True,
    groups=True,
)


def write(original, version=None):
    """The bytes of a `.sail3d`, or of a `.sailrig` if it was one or the version is that, and notes on what was lost."""
    return _Writer(original, version).run()


class _Writer(Writer):
    limits, document = LIMITS, Document

    def __init__(self, original, version):
        super().__init__(original)
        self.version = version

    def convert(self, source):
        return convert(source)

    def stays(self):
        return self.version in (None, EXTENSIONS.get(self.source.kind))

    def as_it_was(self):
        return self.source.data

    def begin(self):
        self.sails, self.rest = [], self.original.objects
        if self.source and self.source.sails:
            self.sails, self.rest = _kept(self.original, self.before)

    def unchanged(self):
        return {}  # as only the panels of a sail stay, and not what else is in it

    def prepared(self):
        return at_real_size(replace(self.original, objects=self.rest))

    def file(self):
        sails, panels = self.sails, self.made(self.new.objects)
        if sum(len(sail.panels) for sail in sails) + len(panels) > MOST_PANELS:
            raise FormatError(f"Sailcut CAD was only tried with {MOST_PANELS} panels, and this needs more")
        if (self.version or self.source and EXTENSIONS.get(self.source.kind)) == EXTENSIONS[RIG]:
            if panels:
                sails.append(Sail(PROGRAM, panels, "drawing.sail3d"))
            return Document(RIG, sails).to_bytes()
        name = _plain(next((sail.name for sail in sails), ""))
        found = [replace(panel, sides=_moved(panel, sail.origin)) for sail in sails for panel in sail.panels]
        if not found and not panels:
            self.new.note("object-info: There's nothing in it that can be seen")
        return Document(SAIL, [Sail(name or PROGRAM, found + panels)]).to_bytes()

    def line(self, points, pen, layer):
        """A panel with no width along a line, whose top goes there and whose bottom comes back."""
        points = [(*point, 0)[:3] for point in points]
        if len(points) > 1:
            sides = [points[0]] * 2, points, [points[-1]] * 2, points
            self.found.append(Panel(dict(zip(SIDES, sides, strict=True))))

    def path(self, shape, layer):
        if isinstance(shape, Mesh):
            self.new.note("solid-changed: A solid became the lines along its edges")
            for points in geometry.join_lines(shape.edges):
                self.line(points, shape.pen, layer)
        else:
            super().path(shape, layer)

    def text(self, shape, layer):
        if letters := lettering.drawn(shape, mcad.FONT, self.new.note):
            self.lines(letters, layer)


def _kept(original, before):
    """The sails that are still the program's own, and the objects that are left."""
    were = {item.id: item for item in before.everything()}
    sails, rest = [], []
    for item in original.objects:
        sail = item.source
        if not isinstance(sail, Sail) or item.shapes or not _only_moved(item) or not item.visible:
            rest.append(item)
            continue
        panels, others = [], []
        for child in item.children:
            was = were.get(child.id)
            same = was and isinstance(child.source, Panel) and SIDES[0] in child.source.sides
            if same and child.visible and (child.shapes, child.children) == (was.shapes, []) and _only_moved(child):
                start, end = (_offset(found) for found in (was, child))
                panels.append(replace(child.source, sides=_moved(child.source, _difference(end, start))))
            else:
                others.append(child)
        sails.append(replace(sail, name=_plain(item.name), panels=panels, origin=_offset(item)))
        if others:
            rest.append(replace(item, children=others))
    return sails, rest


def _offset(item):
    return tuple(item.place.origin) if item.place else (0, 0, 0)


def _only_moved(item):
    return not item.place or replace(item.place, origin=(0, 0, 0)) == type(item.place)()


def _difference(end, start):
    return tuple(a - b for a, b in zip(end, start, strict=True))


def _moved(panel, move):
    """The points of a panel somewhere else. They only have six figures, so ones that stay are left alone."""
    if not any(move):
        return panel.sides
    return {
        name: [tuple(a + b for a, b in zip(point, move, strict=True)) for point in points]
        for name, points in panel.sides.items()
        if name in (*SIDES, *CUTS)
    }


def _plain(name):
    """A name without what XML can't have in it."""
    return "".join(letter for letter in name if letter.isprintable())
