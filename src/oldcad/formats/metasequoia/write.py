"""Turns a general drawing into a Metasequoia model.

Whatever came from Metasequoia and is the same keeps its own text, and if it only moved it keeps its settings too.
Everything else becomes faces with a material for each colour, and lines between two corners, which have the colour of
the object that they're in.
"""

import itertools
import math
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.metasequoia.convert import PAPER, PROGRAM, VIEW, convert, fill_of
from oldcad.formats.metasequoia.document import END, MAGIC, VERSION, Document, Solid
from oldcad.model.shapes import Area, Fill, Line, Lines, Place, Text
from oldcad.model.solids import Mesh
from oldcad.shared import curves, lettering, ruling, textures, triangles
from oldcad.shared.extent import points_of
from oldcad.shared.fonts import mcad
from oldcad.shared.hiding import normal_of
from oldcad.shared.simplify import Limits, at_real_size, simplify

ACROSS = 300  # how big a drawing looks best where the program starts
SMALL, LARGE = 10, 3000  # sizes that can stay as they are
STEPS = 1, 2, 5, 10  # times a power of ten, for how much bigger or smaller
LIFT = 1e-4  # how far something flat is above what's before it, in sizes of the drawing
MOST_LIFT = 0.02  # and all of them together
MOST_FACES = 200000
LONGEST_NAME = 60
MOST_OBJECTS = 100  # before the ones with the same colour are put together
USUAL = (0.898, 0.498, 0.698)  # the colour of the lines in a new object
TURN = math.pi / 6  # the way that the program looks at a new model
AWAY = 1500.0
ZOOM = 5.0
EXACT = 1e-6

LIMITS = Limits(
    program=PROGRAM,
    unit="",
    says_unit=False,
    shapes=(Line, Lines, Area, Text, Mesh),
    fills=(Fill(),),
    keeps_fill=lambda fill: not (fill.pattern or fill.shade or fill.back or ruling.is_ruled(fill) or fill.dots),
    textures=textures.is_linked,
    paper=PAPER,
    layers=65536,  # which only matter for their colours
    layer_name=0,
    hides_layers=False,
    letters="latin-1",
    length_of=lambda text: max(0, (len(text) - 1) * mcad.STEP + mcad.WIDTH) / mcad.WIDTH,
    slants=True,
    mirrored_text=True,
    heights=True,
    models=True,
    several=True,
    groups=True,
    holes=True,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source) if source else None
    if before and before == original:
        return source.data, []
    kept = _kept(original, before) if before and not original.front else {}
    rest = [item for item in original.objects if item.id not in kept]
    new = simplify(at_real_size(replace(original, objects=rest)), LIMITS)
    return _Writer(original, new, source if kept else None, kept).run(), new.notes


def _kept(original, before):
    """The text of the objects that are the same, or only moved or have another name, by their numbers."""
    if original.views.get(VIEW) != before.views[VIEW]:
        return {}
    were = {item.id: item for item in before.objects}
    found = {}
    for item in original.objects:
        old = were.get(item.id)
        if old == item:
            found[item.id] = item.source.text if not isinstance(item.source, Solid) else item.source.block.text
        elif old and isinstance(item.source, Solid) and old == replace(item, place=None, name=old.name):
            settings = item.source.block
            fixed = any(settings.number(name) for name in ("mirror", "lathe"))
            if not item.place or not fixed and not item.place.mirrored and not item.place.eye:
                found[item.id] = _moved(item)
    return found


def _moved(item):
    """The text of an object with its corners somewhere else."""
    lines, made, inside = item.source.block.text.split("\n"), [], False
    points = iter(item.source.points)
    ending = "\r" if lines[0].endswith("\r") else ""
    made.append(f'Object "{_plain(item.name)}" {{{ending}')
    for line in lines[1:]:
        words = line.split()
        if inside and words != ["}"]:
            line = _corner((item.place or Place()).point(next(points))) + ending if words else line
        else:
            inside = words[:1] == ["vertex"]
        made.append(line)
    return "\n".join(made)


class _Writer:
    def __init__(self, original, new, source, kept):
        self.original, self.new, self.source, self.kept = original, new, source, kept
        self.size, self.move, self.upright, self.deep = 1, (0, 0, 0), True, False
        self.lift = self.level = 0
        self.faces = 0
        self.rows, self.looks = [], {}  # the lines of the materials, and their numbers by how they look
        self.titles = set()  # the names of the materials
        self.names = {item.name for item in original.objects if item.id in kept}

    def run(self):
        source = self.source
        if source:
            self.deep = True
            self.rows = [material.row for material in source.materials]
            for number, material in enumerate(source.materials):
                look = _look(fill_of(material))
                self.looks.setdefault(look, number)
                self.looks.setdefault((*look, material.name), number)
                self.titles.add(material.name)
            before = [block.text.rstrip("\r") for block in source.blocks if block.name not in _MADE]
        else:
            self.fit()
            before = [self.scene()]
        made = self.objects()
        for fill in self.new.materials.values():
            self.material(fill, None)
        parts = [MAGIC.decode(), VERSION, "", *before]
        if self.rows:
            parts.append("\n".join([f"Material {len(self.rows)} {{", *(f"\t{row}" for row in self.rows), "}"]))
        text = "\n".join([*parts, *made, END, ""]).replace("\r", "").replace("\n", "\r\n")
        return text.encode(source.encoding if source else "cp932", "replace")

    # Where things go.

    def fit(self):
        """Make a drawing that's much too big or too small for the program's view fit in it, with up going up."""
        points = [point for item in self.new.everything() for shape in item.shapes for point in points_of(shape)]
        if not points:
            self.new.note("object-info: There's nothing in it that can be seen")
            return
        self.deep = any(len(point) == 3 and point[2] for point in points)
        self.upright = self.original.up == "y" or not self.deep
        sides = list(zip(*map(self.put, points), strict=True))
        across = max(max(side) - min(side) for side in sides)
        if across and not SMALL <= across <= LARGE:
            bigger = across < SMALL
            times = _round_number(ACROSS / across if bigger else across / ACROSS, up=not bigger)
            self.size = times if bigger else 1 / times
            self.new.note(
                f"scale-changed: It's {times:.10g} times {'bigger' if bigger else 'smaller'}, to fit in the program's view"
            )
        self.across = across * self.size
        self.middle = [(max(side) + min(side)) / 2 * self.size for side in sides]
        if not self.deep:
            count = sum(isinstance(shape, Area) for item in self.new.everything() for shape in item.shapes)
            self.lift = min(LIFT, MOST_LIFT / (count or 1)) * self.across

    def put(self, point):
        x, y, z = (*point, 0)[:3]
        if not self.upright:
            y, z = z, -y
        return x * self.size, y * self.size, z * self.size + self.level * self.lift

    def scene(self):
        """Where the program looks from, which is straight at something flat."""
        turn = TURN if self.deep else 0
        centre = getattr(self, "middle", (0, 0, 0))
        zoom = ZOOM * ACROSS / (getattr(self, "across", 0) or ACROSS)
        return "\n".join(
            [
                "Scene {",
                f"\tpos 0.0000 0.0000 {AWAY:.4f}",
                f"\tlookat {_three(centre)}",
                f"\thead {-turn:.4f}",
                f"\tpich {turn:.4f}",
                "\tortho 1",
                f"\tzoom2 {zoom:.4f}",
                "\tamb 0.250 0.250 0.250",
                "}",
            ]
        )

    # Objects.

    def objects(self):
        """The text of every object in the order that they were in."""
        left = {item.id: item for item in self.new.objects}
        found, groups = [], {}
        many = len(left) > MOST_OBJECTS
        for item in self.original.objects:
            if item.id in self.kept:
                found.append(self.kept[item.id].rstrip("\r"))
            elif item.id in left:
                for colour, parts in self.parts(left.pop(item.id), None).items():
                    if many:
                        groups.setdefault(colour, []).extend(parts)
                    else:
                        found.append(self.object(item.name, colour, parts))
        for item in left.values():
            for colour, parts in self.parts(item, None).items():
                groups.setdefault(colour, []).extend(parts)
        if many:
            self.new.note("group-changed: Things with the same colour are in one object, as there are so many")
        return found + [self.object("", colour, parts) for colour, parts in groups.items()]

    def parts(self, item, layer):
        """Lists of a face's corners and the number of its material, by the colour of the lines beside them."""
        layer = layer if item.layer is None else item.layer
        found = {}
        for shape in item.shapes:
            on = layer if shape.layer is None else shape.layer
            if isinstance(shape, Text):
                shape = lettering.drawn(shape, mcad.FONT, self.new.note)
            if isinstance(shape, Mesh) and shape.fill:
                if shape.pen:
                    self.new.note("solid-changed: A solid lost the lines along its edges, and only has its faces")
                self.add(found, None, self.solid(shape, on))
            elif isinstance(shape, Mesh):
                self.lines(found, shape.edges, shape.pen, on)
            elif isinstance(shape, Area):
                self.add(found, None, self.area(shape, on))
                if shape.pen:
                    edges = [edge if shape.open else [*edge, edge[0]] for edge in curves.strokes(shape, 0) if edge]
                    self.level += 0.5
                    self.lines(found, edges, shape.pen, on)
                    self.level -= 0.5
            elif isinstance(shape, Lines):
                self.lines(found, shape.lines, shape.pen, on)
            elif shape:
                self.lines(found, [[*shape.places, shape.places[0]] if shape.closed else shape.places], shape.pen, on)
        for child in item.children:
            for colour, parts in self.parts(child, layer).items():
                self.add(found, colour, parts)
        # What has no lines in it can go with any that there are.
        if None in found and len(found) > 1:
            solid = found.pop(None)
            first = next(iter(found))
            found[first] = solid + found[first]
        return found

    def add(self, found, colour, parts):
        if parts:
            self.faces += len(parts)
            if self.faces > MOST_FACES:
                raise FormatError(f"{PROGRAM} was only tried with {MOST_FACES} faces, and this needs more")
            found.setdefault(colour, []).extend(parts)

    def lines(self, found, lines, pen, layer):
        if not pen:
            return
        parts = []
        for line in lines:
            points = [self.put(point) for point in line]
            parts += [((a, b), None, []) for a, b in itertools.pairwise(points) if a != b]
        self.add(found, tuple(self.new.rgb(pen.colour, layer) or (0, 0, 0)), parts)

    def material(self, fill, layer):
        """The number of a material for a fill, which is a new one if there isn't any."""
        rgb = tuple(max(0, min(255, round(level))) for level in self.new.rgb(fill.colour, layer) or (0, 0, 0))
        name = textures.file_name(fill.texture) if fill.texture else ""
        look = rgb, round(max(0, min(1, fill.cover)), 3), name
        title = _plain(fill.material)
        same = look if not name or look in self.looks else (*look[:2], fill.texture.name)
        for known in ((*same, title), same):
            # One with a name of its own isn't another that only looks like it.
            if known in self.looks and (known != same or not title or title in self.titles):
                return self.looks[known]
        if look not in self.looks or title:
            self.looks.setdefault(look, len(self.rows))
            self.looks[(*look, title)] = len(self.rows)
            title = title if title and title not in self.titles else f"mat{len(self.rows) + 1}"
            self.titles.add(title)
            colour = " ".join(f"{level / 255:.3f}" for level in rgb)
            self.rows.append(
                f'"{title}" col({colour} {look[1]:.3f})'
                " dif(1.000) amb(0.250) emi(0.250) spc(0.000) power(5.00)" + (f' tex("{name}")' if name else "")
            )
            if name:
                self.new.note(textures.LINKED)
            return len(self.rows) - 1
        return self.looks[look]

    def solid(self, shape, layer):
        look = self.material(shape.fill, layer)
        points = [self.put(point) for point in shape.places]
        found = []
        for number, face in enumerate(shape.faces):
            corners = [points[place] for place in face]
            facing = normal_of(corners) if len(corners) > 2 else None
            if not facing:
                continue
            spots = shape.on_texture[number] if number < len(shape.on_texture) else []
            spot = textures.spot_finder(corners, spots) if spots else None
            plane = triangles.Plane(corners, facing)
            if len(corners) == 3 or len(corners) == 4 and triangles.is_convex([plane.down(c) for c in corners]):
                found.append((corners[::-1], look, spots[::-1]))
            else:
                threes = [list(three)[::-1] for three in triangles.face(corners, facing)]
                found += [(three, look, list(map(spot, three)) if spot else []) for three in threes]
        return found

    def area(self, shape, layer):
        """Triangles for something flat. They look both ways if the drawing is a solid one, and up if it isn't."""
        edges = [[self.put(point) for point in edge] for edge in curves.boundaries(shape, 0) if len(edge) > 2]
        if not edges or not shape.fill:
            return []
        self.level += 1
        edges = [[self.put(point) for point in edge] for edge in curves.boundaries(shape, 0) if len(edge) > 2]
        plane = triangles.Plane(max(edges, key=len), normal_of(max(edges, key=len)) or (0, 0, 1))
        cut = triangles.area([[plane.down(point) for point in edge] for edge in edges])
        if cut is None:
            self.new.note("fill-lost: An area that's too complicated was left out")
            return []
        look = self.material(shape.fill, layer)
        faces = [[plane.up(point) for point in three] for three in cut]
        found = [(face[::-1], look, []) for face in faces]
        return found + [(face, look, []) for face in faces] if self.deep else found

    def object(self, name, colour, parts):
        name = _plain(name)
        if not name or name in self.names:
            stem = name or "obj"
            name = next(f"{stem}{number}" for number in itertools.count(1) if f"{stem}{number}" not in self.names)
        self.names.add(name)
        rgb = USUAL if colour is None else [level / 255 for level in colour]
        points, faces = {}, []
        for corners, look, spots in parts:
            places = [points.setdefault(_corner(corner), len(points)) for corner in corners]
            kept = [a != b for a, b in zip(places, [places[-1], *places], strict=False)]
            places, spots = list(itertools.compress(places, kept)), list(itertools.compress(spots, kept))
            if len(places) > 2 or look is None and len(places) == 2:
                material = "" if look is None else f" M({look})"
                where = " ".join(f"{value + 0.0:.5f}" for across, up in spots for value in (across, 1 - up))
                where = f" UV({where})" if where else ""
                faces.append(f"\t\t{len(places)} V({' '.join(map(str, places))}){material}{where}")
        rows = ["visible 15", "locking 0", "shading 1", "facet 59.5", "color {:.3f} {:.3f} {:.3f}".format(*rgb)]
        return "\n".join(
            [
                f'Object "{name}" {{',
                *(f"\t{row}" for row in (*rows, "color_type 0", f"vertex {len(points)} {{")),
                *points,
                "\t}",
                f"\tface {len(faces)} {{",
                *faces,
                "\t}",
                "}",
            ]
        )


_MADE = "Material", "Object", "Blob"


def _look(fill):
    return tuple(fill.colour.rgb), round(fill.cover, 3), fill.texture.name if fill.texture else ""


def _three(point):
    return " ".join(f"{round(value, 4) + 0.0:.4f}" for value in point)


def _corner(point):
    """The line of a corner."""
    return f"\t\t{_three(point)}"


def _round_number(value, up):
    """The nearest of the steps that isn't less than a number, or isn't more."""
    power = 10.0 ** math.floor(math.log10(value))
    if up:
        return next((step for step in STEPS if step * power >= value * (1 - EXACT)), STEPS[-1]) * power
    return max(step for step in STEPS if step == 1 or step * power <= value * (1 + EXACT)) * power


def _plain(name):
    """A name without what would end it, and as long as the program keeps."""
    return "".join(letter for letter in name if letter.isprintable() and letter != '"')[:LONGEST_NAME]
