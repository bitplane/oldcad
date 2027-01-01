"""How maps look, compared with the metafiles that the program exported of them."""

import itertools
import struct
from pathlib import Path

import pytest

import oldcad
from oldcad.formats.epanet.convert import dot_of
from oldcad.model.shapes import Arc, Area, Line, Text
from oldcad.shared import raster

MINE = Path(__file__).parents[1] / "data" / "epanet-2"
MOVE, LINE_TO, ELLIPSE, CLIP, TEXT, POLYGON = 27, 54, 42, 75, 84, 86
OUT = 2.01  # dots, as the program cuts every number to a whole one, and some of them twice


def metafile(path):
    """The polygons, circles, lines and texts of one that the program exported, in dots."""
    data, at, pen = path.read_bytes(), 0, (0, 0)
    found = {kind: [] for kind in (POLYGON, ELLIPSE, LINE_TO, CLIP, TEXT)}
    while at < len(data):
        kind, size = struct.unpack_from("<2I", data, at)
        if kind == POLYGON:
            (count,) = struct.unpack_from("<I", data, at + 24)
            values = struct.unpack_from(f"<{2 * count}h", data, at + 28)
            found[kind].append(list(zip(values[::2], values[1::2], strict=True)))
        elif kind == ELLIPSE:
            found[kind].append(struct.unpack_from("<4i", data, at + 8))
        elif kind == CLIP:
            found[kind].append(struct.unpack_from("<2i", data, at + size - 8))
        elif kind in (MOVE, LINE_TO):
            place = struct.unpack_from("<2i", data, at + 8)
            if kind == LINE_TO:
                found[kind].append((pen, place))
            pen = place
        elif kind == TEXT:
            x, y, count, start = struct.unpack_from("<2i2I", data, at + 36)
            found[kind].append((data[at + start : at + start + 2 * count].decode("utf-16-le"), (x, y)))
        at += size
    return found


def ours(path):
    """The same from a drawing, with its top left corner anywhere."""
    drawing = oldcad.read(path)
    dot = dot_of(drawing.source.network.size)
    found = {kind: [] for kind in (POLYGON, ELLIPSE, LINE_TO, TEXT)}

    def put(point):
        return point[0] / dot, -point[1] / dot

    for seen in drawing.walk():
        shape = seen.shape
        if isinstance(shape, Area) and isinstance(shape.boundaries[0], Arc):
            edge = shape.boundaries[0]
            (x, y), size = put(edge.centre), edge.radius / dot
            found[ELLIPSE].append((x - size, y - size, x + size, y + size))
        elif isinstance(shape, Area):
            found[POLYGON].append([put(point) for point in shape.boundaries[0]])
        elif isinstance(shape, Line):
            points = [put(point) for point in shape.points]
            found[LINE_TO] += itertools.pairwise(points)
        elif isinstance(shape, Text):
            x, y = put(shape.position)
            found[TEXT].append((shape.text, (x, y - shape.height / dot / 0.716 * 0.905)))
    return found


@pytest.mark.parametrize("name", ["signs", "wide", "names", "barn"])
def test_the_program_draws_the_same(name, monkeypatch):
    its = metafile(MINE / f"written/{name}.emf")
    # Its window was a little lower than usual.
    monkeypatch.setattr("oldcad.formats.epanet.tables.WINDOW", its[CLIP][0])
    mine = ours(MINE / f"written/{name}.net")
    (left, top), (x, y) = mine[LINE_TO][0][0], its[LINE_TO][0][0]
    across, down = x - left, y - top

    def close(points, others):
        for (a, b), (c, d) in zip(points, others, strict=True):
            assert (a + across, b + down) == pytest.approx((c, d), abs=OUT)

    assert len(mine[LINE_TO]) == len(its[LINE_TO])
    for line, other in zip(mine[LINE_TO], its[LINE_TO], strict=True):
        close(line, other)
    assert len(mine[POLYGON]) == len(its[POLYGON])
    for corners, others in zip(mine[POLYGON], its[POLYGON], strict=True):
        for corner in corners:
            assert min(abs(corner[0] + across - c) + abs(corner[1] + down - d) for c, d in others) < 2 * OUT
    assert len(mine[ELLIPSE]) == len(its[ELLIPSE])
    for box in mine[ELLIPSE]:
        place = [box[0] + across, box[1] + down, box[2] + across, box[3] + down]
        assert any(place == pytest.approx(other, abs=OUT) for other in its[ELLIPSE])
    words, others = dict(mine[TEXT]), dict(its[TEXT])
    assert words.keys() == others.keys()
    for word, place in words.items():
        close([place], [others[word]])


def test_every_map_shows_something():
    for name in ("demo.net", "demo.inp", "demo.map", "farm-water/water.net", "written/changed.inp"):
        picture, _ = raster.draw(oldcad.read(MINE / name), (300, 300))
        assert picture.convert("L").getextrema() == (0, 255)


def test_nothing_and_one_thing():
    for name in ("fine/empty.net", "fine/junction.net", "fine/coords-large.net", "fine/coords-small.net"):
        raster.draw(oldcad.read(MINE / name), (100, 100))
