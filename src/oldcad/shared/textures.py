"""Works out where textures go on the faces of solids, and what colour they are for programs that can't have them."""

from dataclasses import dataclass, replace

from oldcad.model import shapes as kinds
from oldcad.model.shapes import Colour, Texture
from oldcad.model.solids import SOLIDS
from oldcad.shared import pixels
from oldcad.shared.hiding import normal_of
from oldcad.shared.triangles import fan

EVEN = 1e-4  # how far a corner can be from where the others put it, in copies of the texture
WHITE = Colour(rgb=(255, 255, 255))
NOT_HERE = "picture-lost: There's a plain colour in place of a picture, as its file isn't here or can't be read"
LINKED = "picture-info: The pictures on things are in files of their own, which the drawing only has the names of"
LOST = "fill-changed: A picture that fills something became its average colour"


def tinted(fill, rgb):
    """The colour that something has without its texture, given the colour of its fill."""
    average = fill.texture and pixels.average(fill.texture.data)
    return tuple(round(a * b / 255) for a, b in zip(rgb, average, strict=True)) if average else rgb


@dataclass(frozen=True)
class Skin:
    """A texture on something flat that's been turned to look at you."""

    texture: Texture
    rows: tuple  # which a place on the screen and a 1 are multiplied by

    @classmethod
    def level(cls, texture, corner, across, up):
        """One that goes on all over the screen from the top left of the first copy, where each is this big."""
        return cls(texture, ((1 / across, 0, -corner[0] / across), (0, 1 / up, -corner[1] / up), (0, 0, 1)))

    def spot(self, point):
        """Where a place on the screen is on the texture."""
        x, y = point[:2]
        across, up, size = (a * x + b * y + c for a, b, c in self.rows)
        return (across / size, up / size) if size else (0, 0)


def is_linked(shape):
    """Whether a solid has a texture that a program could find by its name."""
    fill = getattr(shape, "fill", None)
    return bool(fill and fill.texture and fill.texture.name and getattr(shape, "on_texture", None))


def file_name(texture):
    """The name of a picture that's beside a drawing, with only the letters that are sure to work in any file."""
    name = texture.name.replace("\\", "/").split("/")[-1]
    return "".join(letter for letter in name if letter.isprintable() and letter not in '"(){}')


def skins(texture, points, spots, put):
    """The parts of a face that a texture goes evenly across, and how it goes on each.

    Each has the numbers of its corners, whether its sides are ones of the face, and its skin. That's None if
    it can't be seen. `put` says where a point is on the screen, and things further away can be smaller there.
    """
    normal = normal_of(points)
    if normal is None:
        return []
    count = len(points)
    parts = [(list(range(count)), [True] * count)]
    if count > 3 and not _is_even(points, spots, normal):
        parts = [([0, 1, 2], [True, True, False]), ([0, 2, 3], [False, True, True])] if count == 4 else None
        parts = parts or fan(points, normal)
    found = []
    for corners, sides in parts:
        three = corners if len(corners) == 3 else widest([points[number] for number in corners])
        rows = _rows([points[number] for number in three], [spots[number] for number in three], put)
        found.append((corners, sides, rows and Skin(texture, rows)))
    return found


def widest(points):
    """The numbers of three corners that are well apart."""
    first = max(range(1, len(points)), key=lambda number: _apart(points[0], points[number]))
    others = [number for number in range(1, len(points)) if number != first]
    return [0, first, max(others, key=lambda number: _area(points[0], points[first], points[number]))]


def _apart(a, b):
    return sum((p - q) ** 2 for p, q in zip(a, b, strict=True))


def _cross(a, b):
    return a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]


def _dot(a, b):
    return sum(p * q for p, q in zip(a, b, strict=True))


def _less(a, b):
    return tuple(p - q for p, q in zip(a, b, strict=True))


def _area(a, b, c):
    way = _cross(_less(b, a), _less(c, a))
    return _dot(way, way)


def _is_even(points, spots, normal):
    """Whether three corners say where all of the others are on a texture."""
    a, b, c = widest(points)
    along, up = _less(points[b], points[a]), _less(points[c], points[a])
    size = _dot(_cross(along, up), normal)
    if not size:
        return False
    for point, spot in zip(points, spots, strict=True):
        away = _less(point, points[a])
        share, other = _dot(_cross(away, up), normal) / size, _dot(_cross(along, away), normal) / size
        for at, start, one, two in zip(spot, spots[a], spots[b], spots[c], strict=True):
            if abs(start + (one - start) * share + (two - start) * other - at) > EVEN:
                return False
    return True


def _rows(points, spots, put):
    """What turns a place on the screen into one on the texture, from three corners of a face."""
    seen = [(*put(point)[:2], 1) for point in points]
    # Where the middle goes says which corners are further away.
    middle = (*put(tuple(sum(values) / 3 for values in zip(*points, strict=True)))[:2], 1)
    a, b, c = seen
    whole = _dot(a, _cross(b, c))
    size = max(abs(value) for other in (b, c) for value in _less(other, a))
    if abs(whole) <= 1e-9 * size * size:
        return None
    sides = [tuple(value / whole for value in _cross(*pair)) for pair in ((b, c), (c, a), (a, b))]
    shares = [_dot(side, middle) for side in sides]
    if min(shares) <= 1e-9:
        return None
    corners = [(*spot, 1) for spot in spots]
    return tuple(
        tuple(
            sum(corner[row] * side[axis] / (3 * share) for corner, side, share in zip(corners, sides, shares))
            for axis in range(3)
        )
        for row in range(3)
    )


def without(drawing, same=(), keeps=None):
    """A drawing with plain colours in place of its textures, and how many shapes that changed.

    The objects with the numbers in `same` are left alone, and so are the shapes that `keeps` says yes to.
    """
    count = 0

    def shape(one, layer, by):
        nonlocal count
        fill = getattr(one, "fill", None)
        if not fill or not fill.texture or keeps and keeps(one):
            return one
        count += bool(fill.texture.data)
        rgb = drawing.rgb(fill.colour, layer if one.layer is None else one.layer, by)
        colour = tinted(fill, rgb) if rgb else None
        colour = fill.colour if colour == rgb or colour is None else Colour(rgb=colour)
        # Without a picture, its name says that it isn't just plain.
        name = "" if fill.texture.data else fill.pattern or fill.texture.name
        spots = {"on_texture": []} if isinstance(one, SOLIDS) and hasattr(one, "on_texture") else {}
        return replace(one, fill=replace(fill, colour=colour, texture=None, pattern=name), **spots)

    def item(one, layer):
        if one.id in same:
            return one
        layer = layer if one.layer is None else one.layer
        children = [item(child, layer) for child in one.children]
        shapes = [shape(each, layer, kinds.BY_LAYER) for each in one.shapes]
        drawn = None if one.drawn is None else [shape(each, layer, kinds.BY_LAYER) for each in one.drawn]
        old = [*one.children, *one.shapes, *(one.drawn or [])]
        if all(a is b for a, b in zip([*children, *shapes, *(drawn or [])], old, strict=True)):
            return one
        return replace(one, children=children, shapes=shapes, drawn=drawn)

    objects = [item(one, None) for one in drawing.objects]
    symbols = [item(one, None) for one in drawing.symbols]
    if all(a is b for a, b in zip([*objects, *symbols], [*drawing.objects, *drawing.symbols], strict=True)):
        return drawing, 0
    return replace(drawing, objects=objects, symbols=symbols), count


def spot_finder(points, spots):
    """A function that says where a corner of a face is on its texture, wherever it is in some pieces of the face."""
    known = dict(zip(points, spots, strict=True))

    def find(point):
        # A face that crosses itself gets corners of its own.
        return known.get(point) or known[min(known, key=lambda other: _apart(other, point))]

    return find
