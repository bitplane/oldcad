"""Walls and solids as faces, with holes where the doors and windows are."""

import math
from dataclasses import replace

from oldcad.formats.cycas.signs import DOOR, KINDS, way_of
from oldcad.model.buildings import Opening, Wall
from oldcad.model.shapes import Colour, Fill, Pen
from oldcad.model.solids import SEAM, Mesh
from oldcad.shared import triangles
from oldcad.shared.walls import swing_to

PLAIN = (200, 200, 200)
# The colours of the program's own materials, as a file only has their names.
MATERIALS = {
    "Default": (255, 255, 255),
    "Black": (0, 1, 0),
    "Blue": (108, 155, 189),
    "Concrete": (164, 164, 164),
    "Ground": (142, 178, 162),
    "Metal_gold": (255, 219, 82),
    "Metal_steel": (220, 248, 255),
    "Plastic_blue": (14, 0, 255),
    "Plastic_red": (255, 0, 19),
    "Test_oak": (179, 115, 51),
    "Wall_red": (220, 113, 88),
    "Wood": (255, 180, 127),
    "Wood_dark": (168, 119, 84),
}
# These aren't any use for something else of that colour, as it has another one already, or can be seen through.
OTHERS = {
    "Glas": (196, 194, 249),
    "Metal_chrome": (255, 255, 255),
    "Plastic_black": (0, 0, 0),
    "Plastic_white": (255, 255, 255),
    "Shadow": (68, 68, 68),
    "Wall_white": (255, 255, 255),
    "White": (255, 255, 255),
}
# What somebody's own material can have in its name.
WORDS = {
    "glas": OTHERS["Glas"],
    "oak": MATERIALS["Test_oak"],
    "wood": MATERIALS["Wood_dark"],
    "brick": MATERIALS["Wall_red"],
    "roof": (150, 70, 50),
    "metal": (170, 175, 180),
    "white": (255, 255, 255),
    "black": (0, 0, 0),
    "red": (200, 30, 30),
    "green": (40, 140, 50),
    "blue": (40, 70, 180),
    "yellow": (240, 210, 60),
    "grey": (128, 128, 128),
    "gray": (128, 128, 128),
    "brown": (130, 80, 40),
}
SAME = 1e-6  # metres
LEAN = 1e-6  # how far from level two sides of a wall can be for the other, in radians


def colour_of(material):
    known = MATERIALS.get(material) or OTHERS.get(material)
    name = material.lower()
    return Colour(rgb=known or next((rgb for word, rgb in WORDS.items() if word in name), PLAIN))


def fill_of(values):
    return Fill(colour_of(values["material"]), material=values["material"])


def solid(values):
    """The faces of anything that isn't a wall. A flat one has its face twice, looking both ways.

    CYCAS has their corners clockwise, seen from outside.
    """
    faces, at = [], 0
    for size in values["sizes"]:
        faces.append(values["corners"][at : at + size][::-1])
        at += size
    return Mesh(values["points"], [face for face in faces if len(face) > 2], Pen(), fill_of(values))


def wall(values):
    """The faces of a wall. Its corners go round it, and the ridge of a gable is over the two shorter sides."""
    lower, upper = values["lower"], values["upper"]
    points, numbers, faces = [], {}, []

    def face(*corners):
        found = []
        for corner in corners:
            key = tuple(round(value / SAME) for value in corner)
            if key not in numbers:
                numbers[key] = len(points)
                points.append(corner)
            found.append(numbers[key])
        found = [number for place, number in enumerate(found) if number != found[place - 1]]
        if len(found) > 2:
            faces.append(found)

    turn = _size(lower) < 0  # it can go round either way
    ends = _ridge(values) if values["gable"] else {}
    for side in range(4):
        after = (side + 1) % 4
        outline = [lower[side], lower[after], upper[after], upper[side]]
        if side in ends:
            outline.insert(3, ends[side])
        holes = []
        for opening in values["openings"]:
            if hole := _hole(opening, outline):
                holes.append(hole)
        facing = triangles.normal(outline[:3])
        if not facing:
            continue
        if holes:
            plane = triangles.Plane(outline, facing)
            flat = [[plane.down(point) for point in edge] for edge in (outline, *holes)]
            for piece in triangles.area(flat) or ():
                # Its triangles go round anticlockwise, seen from where the face looks.
                corners = [plane.up(point) for point in piece]
                face(*(corners[::-1] if turn else corners))
        else:
            face(*(outline[::-1] if turn else outline))
    for opening in values["openings"]:
        for a, b in ((0, 1), (1, 2), (2, 3), (3, 0)):
            if (a, b) in ((1, 2), (3, 0)):
                corners = [opening["lower"][a], opening["lower"][b], opening["upper"][b], opening["upper"][a]]
                face(*corners[::-1])
        face(*opening["lower"])
        face(*opening["upper"][::-1])
    face(*(lower if turn else lower[::-1]))
    if ends:
        (one, first), (other, second) = ends.items()
        for a, b, over, under in ((one + 1, other, second, first), (other + 1, one, first, second)):
            corners = [upper[a % 4], upper[b % 4], over, under]
            face(*(corners[::-1] if turn else corners))
    else:
        face(*(upper[::-1] if turn else upper))
    return Mesh(points, faces, Pen(), fill_of(values), SEAM)


def _size(corners):
    sides = zip(corners, [*corners[1:], corners[0]], strict=True)
    return sum(a[0] * b[1] - b[0] * a[1] for a, b in sides)


def _ridge(values):
    """The end of the ridge that's over each of two sides of a gable wall."""
    found = {}
    for end in values["ridge"]:
        away = []
        for side in range(4):
            a, b = values["upper"][side], values["upper"][(side + 1) % 4]
            away.append(math.dist(end[:2], [(p + q) / 2 for p, q in zip(a[:2], b[:2], strict=True)]))
        found[away.index(min(away))] = end
    return found if len(found) == 2 and abs(sum(found) % 2) == 0 else {}


def _hole(opening, outline):
    """The corners of an opening that are in a side of a wall, if any are."""
    (ax, ay, _), (bx, by, _) = outline[:2]
    length = math.hypot(bx - ax, by - ay)
    if not length:
        return None

    def on(point):
        return abs((point[0] - ax) * (by - ay) - (point[1] - ay) * (bx - ax)) <= SAME * 10 * length

    for a, b in ((0, 1), (2, 3)):
        if on(opening["lower"][a]) and on(opening["lower"][b]):
            return [opening["lower"][a], opening["lower"][b], opening["upper"][b], opening["upper"][a]]
    return None


def trade(values):
    """A wall as the line along its middle, its thickness and its openings, or None if its two sides aren't level."""
    corners = [point[:2] for point in values["lower"]]
    if values["gable"]:
        return None
    if math.dist(corners[0], corners[1]) < math.dist(corners[1], corners[2]):
        corners = corners[1:] + corners[:1]
    a, b, c, d = corners
    ways = [(b[0] - a[0], b[1] - a[1]), (c[0] - d[0], c[1] - d[1])]
    sizes = [math.hypot(*way) for way in ways]
    if not all(sizes) or abs(ways[0][0] * ways[1][1] - ways[0][1] * ways[1][0]) > LEAN * math.prod(sizes):
        return None
    along = tuple(value / sizes[0] for value in ways[0])
    start, end = (tuple((p + q) / 2 for p, q in zip(*pair, strict=True)) for pair in ((a, d), (b, c)))
    thickness = abs((d[0] - a[0]) * along[1] - (d[1] - a[1]) * along[0])
    base, top = values["lower"][0][2], values["upper"][0][2]
    if thickness < SAME or top - base < SAME:
        return None
    # The ends can be cut off at an angle, so what's half way isn't quite on the middle line's own way.
    openings, line = [], Wall(start, end, thickness, top - base)
    for opening in values["openings"]:
        places = [(point[0] - start[0]) * along[0] + (point[1] - start[1]) * along[1] for point in opening["lower"][:2]]
        low, high = opening["lower"][0][2], opening["upper"][0][2]
        hole = Opening(KINDS.get(opening["kind"], ""), min(places), abs(places[1] - places[0]), high - low, low - base)
        if opening["kind"] == DOOR and opening["sign"]:
            hole.opens = "hinged"
        if way := way_of(opening):
            *points, both = way
            swing = swing_to(line, *points)
            hole.swing = replace(swing, hinges=(False, True)) if both else swing
        openings.append(hole)
    if base:
        start, end = (*start, base), (*end, base)
    return Wall(start, end, thickness, top - base, openings)
