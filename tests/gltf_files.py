"""Reads glTF files back and checks that they keep to the specification, for the tests."""

import base64
import json
import math
import struct
from dataclasses import dataclass

POINTS, LINES, TRIANGLES = 0, 1, 4


@dataclass
class Part:
    """The triangles, lines or points of one primitive, where they're seen, in metres."""

    path: tuple  # the names of its nodes, from the outside
    mode: int
    colour: tuple
    cover: float
    groups: list  # of one, two or three corners
    normals: list  # the same for triangles
    picture: dict  # where each corner is on a picture, if it has one


def load(data):
    """The JSON and the numbers of a file of either kind."""
    if data[:4] != b"glTF":
        found = json.loads(data)
        if "buffers" not in found:
            return found, b""
        start = "data:application/octet-stream;base64,"
        assert found["buffers"][0]["uri"].startswith(start)
        return found, base64.b64decode(found["buffers"][0]["uri"][len(start) :], validate=True)
    version, length = struct.unpack_from("<II", data, 4)
    assert (version, length, len(data) % 4) == (2, len(data), 0)
    chunks, place = [], 12
    while place < len(data):
        size, kind = struct.unpack_from("<I4s", data, place)
        assert size % 4 == 0
        chunks.append((kind, data[place + 8 : place + 8 + size]))
        place += 8 + size
    assert place == len(data)
    assert [kind for kind, _ in chunks] in ([b"JSON"], [b"JSON", b"BIN\0"])
    found = json.loads(chunks[0][1])
    return found, chunks[1][1] if len(chunks) > 1 else b""


def _accessors(found, data):
    views = found.get("bufferViews", [])
    if views:
        assert found["buffers"][0]["byteLength"] == len(data)
    for view in views:
        assert view["byteLength"] > 0
        assert view.get("byteOffset", 0) + view["byteLength"] <= len(data)
    lists = []
    for about in found.get("accessors", []):
        view = views[about["bufferView"]]
        place = view.get("byteOffset", 0) + about["byteOffset"]
        assert about["count"] > 0
        assert place % 4 == 0
        each, letter = {"VEC3": (3, "f"), "VEC2": (3, "f"), "SCALAR": (1, "I")}[about["type"]]  # as they share rows
        assert about["componentType"] == {"f": 5126, "I": 5125}[letter]
        assert about["byteOffset"] + 4 * each * about["count"] <= view["byteLength"]
        assert view.get("byteStride", 4) == 4 * each
        values = struct.unpack_from(f"<{each * about['count']}{letter}", data, place)
        lists.append(list(zip(*[iter(values)] * 3, strict=True)) if each == 3 else list(values))
    return lists


def _times(a, b):
    """Two matrices as lists of columns."""
    return [[sum(a[k][row] * column[k] for k in range(4)) for row in range(4)] for column in b]


def _put(matrix, point, at=1):
    return tuple(sum(matrix[k][row] * v for k, v in enumerate((*point, at))) for row in range(3))


def _minus(a, b):
    return tuple(p - q for p, q in zip(a, b, strict=True))


def dot(a, b):
    return sum(p * q for p, q in zip(a, b, strict=True))


def cross(a, b, c):
    """The way that a triangle faces, as long as twice its size."""
    (ux, uy, uz), (vx, vy, vz) = _minus(b, a), _minus(c, a)
    return uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx


def _matrix(node):
    assert not ("matrix" in node and "translation" in node)
    if "matrix" in node:
        values = node["matrix"]
        assert len(values) == 16
        assert values[3::4] == [0, 0, 0, 1]
        columns = [values[place : place + 4] for place in range(0, 16, 4)]
        for a, b in ((0, 1), (0, 2), (1, 2)):
            size = math.hypot(*columns[a]) * math.hypot(*columns[b])
            assert abs(dot(columns[a], columns[b])) <= 1e-6 * size
        return columns
    return [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [*node.get("translation", (0, 0, 0)), 1]]


def parts(data):
    """Check a file, and give everything in it."""
    found, numbers = load(data)
    assert found["asset"]["version"] == "2.0"
    lists = _accessors(found, numbers)
    for mesh in found.get("meshes", []):
        for primitive in mesh["primitives"]:
            _check(primitive, found, lists)
    shown, seen = [], set()

    def visit(number, outer, path):
        assert number not in seen  # as a node can only be in one other
        seen.add(number)
        node = found["nodes"][number]
        matrix, path = _times(outer, _matrix(node)), (*path, node["name"])
        for primitive in found["meshes"][node["mesh"]]["primitives"] if "mesh" in node else ():
            shown.append(_part(primitive, matrix, path, found, lists))
        for child in node.get("children", ()):
            visit(child, matrix, path)

    for root in found["scenes"][found["scene"]]["nodes"]:
        visit(root, _matrix({}), ())
    assert len(seen) == len(found["nodes"])
    return shown


def _check(primitive, found, lists):
    about, points = (lot[primitive["attributes"]["POSITION"]] for lot in (found["accessors"], lists))
    for name, pick in (("min", min), ("max", max)):
        assert about[name] == [pick(values) for values in zip(*points, strict=True)]
    assert all(math.isfinite(value) for point in points for value in point)
    indices = lists[primitive["indices"]]
    assert max(indices) < len(points)
    assert len(indices) % {POINTS: 1, LINES: 2, TRIANGLES: 3}[primitive["mode"]] == 0
    assert 0 <= primitive["material"] < len(found["materials"])
    if primitive["mode"] != TRIANGLES:
        return
    normals = lists[primitive["attributes"]["NORMAL"]]
    assert len(normals) == len(points)
    assert all(abs(math.hypot(*normal) - 1) < 1e-5 for normal in normals)
    for corners in zip(*[iter(indices)] * 3, strict=True):
        assert len(set(corners)) == 3


def _part(primitive, matrix, path, found, lists):
    points = [_put(matrix, point) for point in lists[primitive["attributes"]["POSITION"]]]
    indices, each = lists[primitive["indices"]], {POINTS: 1, LINES: 2, TRIANGLES: 3}[primitive["mode"]]
    groups = [[points[number] for number in some] for some in zip(*[iter(indices)] * each, strict=True)]
    normals = []
    if primitive["mode"] == TRIANGLES:
        # A normal is turned by the inverse of the matrix, on its side.
        sizes = [dot(column[:3], column[:3]) for column in matrix[:3]]
        straight = [[value / size for value in column[:3]] + [0] for column, size in zip(matrix, sizes, strict=False)]
        straight.append([0, 0, 0, 1])
        ways = [_put(straight, way, 0) for way in lists[primitive["attributes"]["NORMAL"]]]
        ways = [tuple(value / math.hypot(*way) for value in way) for way in ways]
        # A mirror turns triangles over, and a viewer turns them back.
        x, y, z = (column[:3] for column in matrix[:3])
        if dot(cross((0, 0, 0), x, y), z) < 0:
            groups = [[a, c, b] for a, b, c in groups]
            ways_of = [[ways[a], ways[c], ways[b]] for a, b, c in zip(*[iter(indices)] * 3, strict=True)]
        else:
            ways_of = [[ways[number] for number in some] for some in zip(*[iter(indices)] * 3, strict=True)]
        normals = ways_of
    material = found["materials"][primitive["material"]]
    *colour, cover = material["pbrMetallicRoughness"]["baseColorFactor"]
    picture = ()
    if "TEXCOORD_0" in primitive["attributes"]:
        where = [(u, v) for u, v, _ in lists[primitive["attributes"]["TEXCOORD_0"]]]
        picture = {points[number]: where[number] for number in indices}
    return Part(path, primitive["mode"], tuple(colour), cover, groups, normals, picture)
