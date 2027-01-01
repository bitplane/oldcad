"""The solids that structures and ramps are built from, and the ground, as flat faces."""

import math

from oldcad.formats.winrail import document as raw
from oldcad.formats.winrail import tables
from oldcad.model.shapes import Colour, Fill, Pen
from oldcad.model.solids import SMOOTH, Mesh

# What OpenGL calls the ways to make faces from a row of corners.
LINES, LOOP, STRIP, TRIANGLES, TRIANGLE_STRIP, FAN, QUADS, QUAD_STRIP, POLYGON = range(1, 10)
BOX_FACES = (0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)
FILLED, WIRES, NOTHING = range(3)  # how a side of a face can be
MOST_SIDES = 256  # of something round
MOST_FACES = 200000  # of everything in one structure
MOST_COLOURS = 1000  # of the ground


def solids(found, origin):
    """A mesh for each colour of each solid."""
    shapes, room = [], MOST_FACES
    for solid in found:
        if solid.back == solid.front == NOTHING:
            continue
        points, faces = _round(solid) if solid.kind in raw.ROUND else _flat(solid)
        room -= len(faces)
        if not faces or room < 0:
            continue
        points = [tuple(a + b for a, b in zip(point, origin, strict=True)) for point in points]
        smooth = SMOOTH if solid.kind in raw.ROUND else 0
        filled = FILLED in (solid.back, solid.front)
        colours = _colours(solid)
        by_colour = {}
        for face in faces:
            by_colour.setdefault(colours[face[0]] if len(colours) > 1 else colours[0], []).append(list(face))
        for colour, some in by_colour.items():
            look = Colour(rgb=tables.rgb(colour))
            shapes.append(Mesh(points, some, Pen(colour=look), Fill(look) if filled else None, smooth))
    return shapes


def _colours(solid):
    """The colour of each corner, as one without its own has the one before's."""
    found, last = [], next((colour for colour in solid.colours if colour is not None), 0xC0C0C0)
    for colour in solid.colours:
        last = last if colour is None else colour
        found.append(last)
    return found


def _flat(solid):
    count = len(solid.corners)
    places = range(count)
    if solid.kind == raw.BOX:
        return solid.corners, list(BOX_FACES) if count == 8 else []
    mode = solid.mode
    if mode in (LINES, LOOP, STRIP):
        # A line is a face with two corners.
        step = 2 if mode == LINES else 1
        faces = [(a, a + 1) for a in range(0, count - 1, step)]
        faces += [(count - 1, 0)] if mode == LOOP and count > 2 else []
    elif mode == TRIANGLES:
        faces = [tuple(places[a : a + 3]) for a in range(0, count - 2, 3)]
    elif mode == TRIANGLE_STRIP:
        faces = [(a, a + 1, a + 2) if a % 2 == 0 else (a + 1, a, a + 2) for a in range(count - 2)]
    elif mode == FAN:
        faces = [(0, a, a + 1) for a in range(1, count - 1)]
    elif mode == QUADS:
        faces = [tuple(places[a : a + 4]) for a in range(0, count - 3, 4)]
    elif mode == QUAD_STRIP:
        faces = [(a, a + 1, a + 3, a + 2) for a in range(0, count - 3, 2)]
    else:
        faces = [tuple(places)] if mode == POLYGON and count > 2 else []
    return solid.corners, faces


def _round(solid):
    """Rings of points from one end to the other, with faces between them."""
    kind, sizes = solid.kind, solid.sizes
    start, sweep = 0, 360
    if kind in (raw.SPHERE, raw.EGG):
        radius, sides, stacks, *others = sizes
        deep, high = others or (radius, radius)
        stacks = _sides(stacks, 2)
        turns = [math.pi * (stack / stacks - 0.5) for stack in range(stacks + 1)]
        rings = [(radius * math.cos(turn), deep * math.cos(turn), high * math.sin(turn)) for turn in turns]
    elif kind in (raw.CYLINDER, raw.OVAL_CYLINDER):
        low, top, high, sides, stacks, *others = sizes
        flat = others[0] / low if others and low else 1
        stacks = _sides(stacks, 1)
        parts = [stack / stacks for stack in range(stacks + 1)]
        rings = [(low + (top - low) * part, (low + (top - low) * part) * flat, high * part) for part in parts]
    else:
        inner, outer, sides, *others = sizes
        if kind in (raw.PART_DISK, raw.PART_OVAL):
            start, sweep, *others = others
            # Like OpenGL, from the y axis and clockwise.
            start, sweep = 90 - start, -max(-360, min(360, sweep))
        flat = others[0] / outer if others and outer else 1
        rings = [(inner, inner * flat, 0), (outer, outer * flat, 0)]
    sides = _sides(sides, 3)
    whole = abs(sweep) == 360
    around = sides if whole else sides + 1
    angles = [math.radians(start + sweep * side / sides) for side in range(around)]
    points = [(wide * math.cos(a), deep * math.sin(a), up) for wide, deep, up in rings for a in angles]
    faces = []
    for ring in range(len(rings) - 1):
        for side in range(sides):
            after = (side + 1) % around
            here, there = ring * around, (ring + 1) * around
            corners = [here + side, here + after, there + after, there + side]
            # A ring that's only a point, as at the top of a ball, makes triangles.
            if not any(rings[ring][:2]):
                del corners[1]
            elif not any(abs(size) > 1e-9 for size in rings[ring + 1][:2]):
                del corners[2]
            faces.append(tuple(corners))
    centre = solid.corners[0]
    return [tuple(a + b for a, b in zip(_turned(point, solid.turns), centre, strict=True)) for point in points], faces


def _sides(count, least):
    return max(least, min(MOST_SIDES, count))


def _turned(point, turns):
    """A point turned about x first, and then about y and z."""
    x, y, z = point
    for axis, turn in enumerate(turns):
        cos, sin = math.cos(math.radians(turn)), math.sin(math.radians(turn))
        if axis == 0:
            y, z = y * cos - z * sin, y * sin + z * cos
        elif axis == 1:
            x, z = x * cos + z * sin, z * cos - x * sin
        else:
            x, y = x * cos - y * sin, x * sin + y * cos
    return x, y, z


def ground(found):
    """The ground, which has a colour at each crossing, as a mesh for each colour."""
    down = len(found.down)
    points = [
        (x, -y, height)
        for x, column in zip(found.across, found.heights, strict=True)
        for y, height in zip(found.down, column, strict=True)
    ]
    colours = [colour & 0xFFFFFF for column in found.colours for colour in column]
    by_colour = {}
    for across in range(len(found.across) - 1):
        for low in range(down - 1):
            place = across * down + low
            corners = [place, place + 1, place + down + 1, place + down]
            # The highest corner has the colour that somebody chose for a hill.
            top = max(corners, key=lambda corner: abs(points[corner][2]))
            for face in (corners[:3], [corners[0], *corners[2:]]):
                by_colour.setdefault(colours[top], []).append(face)
    shapes = []
    for colour, faces in list(by_colour.items())[:MOST_COLOURS]:
        look = Colour(rgb=tables.rgb(colour))
        shapes.append(Mesh(points, faces, Pen(colour=look), Fill(look)))
    return shapes
