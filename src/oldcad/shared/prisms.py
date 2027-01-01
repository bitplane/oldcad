"""Solids that are only an outline that goes straight up, found in the faces of any solid."""

from collections import defaultdict
from itertools import pairwise

from oldcad.shared.geometry import join_holes


def prisms(mesh, close=1e-6):
    """The separate parts of a mesh, each as its outline, bottom and top, or as None and its faces if it isn't upright."""
    for faces in _parts(mesh.faces):
        points = {number: tuple((*mesh.points[number], 0)[:3]) for face in faces for number in face}
        yield _prism(faces, points, close) or (None, faces)


def _parts(faces):
    """The faces that are joined to each other by their corners."""
    above = {}

    def top(number):
        while above.setdefault(number, number) != number:
            above[number] = above[above[number]]
            number = above[number]
        return number

    for face in faces:
        for a, b in pairwise(face):
            above[top(a)] = top(b)
    found = defaultdict(list)
    for face in faces:
        if len(face) > 2:
            found[top(face[0])].append(face)
    return found.values()


def _prism(faces, points, close):
    heights = [point[2] for point in points.values()]
    low, high = min(heights), max(heights)
    level = {n: 0 if p[2] - low <= close else 1 if high - p[2] <= close else None for n, p in points.items()}
    if None in level.values():
        return None
    spread = max(max(values) - min(values) for values in zip(*points.values(), strict=True)) or 1
    places = {n: tuple(round(value / (spread * 1e-7 + close)) for value in p[:2]) for n, p in points.items()}
    ends = [[], []]
    for face in faces:
        here = {level[number] for number in face}
        if len(here) == 1:
            ends[here.pop()].append(face)
            continue
        # A side is straight up if it has no more than one line on the plan.
        if len({places[number] for number in face}) > 2:
            return None
    if high - low <= close:
        ends[1] = ends[0]
    edges = [_edges(part, places) for part in ends]
    if not edges[1] or ends[0] and {frozenset(edge) for edge in edges[0]} != {frozenset(edge) for edge in edges[1]}:
        return None
    flat = {places[number]: points[number][:2] for number in points}
    loops = _loops(edges[1])
    if not loops:
        return None
    outlines = [[flat[place] for place in loop] for loop in loops]
    # An outline that's in none of the others is a part by itself, and one solid only has one of those.
    outlines.sort(key=lambda loop: -abs(_area(loop)))
    if any((_area(loop) > 0) == (_area(outlines[0]) > 0) for loop in outlines[1:]):
        return None
    return (join_holes(outlines) if len(outlines) > 1 else outlines[0]), low, high


def _edges(faces, places):
    """The sides of some flat faces that are only on one of them."""
    found = set()
    for face in faces:
        for a, b in pairwise([*face, face[0]]):
            a, b = places[a], places[b]
            if a == b:
                continue
            if (b, a) in found:
                found.remove((b, a))
            else:
                found.add((a, b))
    return found


def _loops(edges):
    after = {a: b for a, b in edges}
    if len(after) != len(edges):
        return None
    found = []
    while after:
        start, place = next(iter(after.items()))
        loop = [start]
        del after[start]
        while place != start:
            loop.append(place)
            if place not in after:
                return None
            place = after.pop(place)
        if len(loop) < 3:
            return None
        found.append(loop)
    return found


def _area(points):
    return sum(a[0] * b[1] - a[1] * b[0] for a, b in pairwise([*points, points[0]])) / 2
