"""Pictures that fill things, and things that can be seen through, in every format."""

import io
import re
from dataclasses import replace
from pathlib import Path

import pytest
from PIL import Image

import oldcad
from oldcad.model.drawing import Drawing, Object, View
from oldcad.model.shapes import Area, Colour, Fill, Pen, Place, Texture
from oldcad.model.solids import Mesh
from oldcad.shared import pixels, raster, textures
from tests import gltf_files

DATA = Path(__file__).parent / "data"
RED, GREEN, BLUE, YELLOW = (220, 40, 40), (40, 180, 60), (40, 60, 220), (250, 220, 40)
WHITE = Colour(rgb=(255, 255, 255))
FRONT = {1: View("Front", turn=Place())}
near = pytest.approx


def quarters(size=1):
    """Red and green over blue and yellow."""
    image = Image.new("RGB", (8, 4))
    for x in range(8):
        for y in range(4):
            image.putpixel((x, y), ((RED, GREEN), (BLUE, YELLOW))[y // 2][x // 4])
    file = io.BytesIO()
    image = image.resize((8 * size, 4 * size), Image.Resampling.NEAREST)
    image.save(file, "BMP")
    return file.getvalue()


PICTURE = quarters()
TEXTURE = Texture(PICTURE, "QUARTERS.BMP")
SQUARE = [(0, 0, 0), (40, 0, 0), (40, 40, 0), (0, 40, 0)]


def sheet(copies=1, up=0, **fill):
    """A flat square with so many copies of the picture each way."""
    points = [(x, y, up) for x, y, _ in SQUARE]
    spots = [(0, 0), (copies, 0), (copies, copies), (0, copies)]
    look = Fill(**{"colour": WHITE, "texture": TEXTURE, **fill})
    return Mesh(points, [[0, 1, 2, 3]], None, look, on_texture=[spots] if look.texture else [])


def drawing(*shapes, **more):
    return Drawing(
        "test",
        [Object(number, "", view=1, shapes=[shape]) for number, shape in enumerate(shapes, 1)],
        "mm",
        views=FRONT,
        **more,
    )


def drawn(original, size=(400, 400)):
    """A function that gives the colour at a place in the drawing, from a picture of it."""
    image, _ = raster.draw(original, size)
    left, low, right, high = raster.frame(original).box

    def at(x, y):
        return image.getpixel(
            (int((x - left) / (right - left) * image.width), int((high - y) / (high - low) * image.height))
        )[:3]

    return at


def meshes_of(original):
    found = []
    items = [*original.symbols, *original.objects]
    while items:
        item = items.pop(0)
        items += item.children
        found += [shape for shape in item.shapes if isinstance(shape, Mesh)]
    return found


def likeness(a, b):
    """How far apart two colours are, when the light on them doesn't count."""
    a, b = ([value / max(1, *colour) for value in colour] for colour in (a, b))
    return max(abs(p - q) for p, q in zip(a, b, strict=True))


def test_a_fill_with_a_texture_is_like_any_other():
    fill = Fill(WHITE, texture=TEXTURE)
    assert fill == Fill(WHITE, texture=Texture(PICTURE, "QUARTERS.BMP")) != Fill(WHITE)
    assert len({TEXTURE, Texture(PICTURE, "QUARTERS.BMP"), Texture(PICTURE)}) == 2
    assert "data" not in repr(fill)
    assert Fill().texture is None


def test_the_picture_goes_where_the_corners_say():
    at = drawn(drawing(sheet()))
    for place, colour in (((10, 30), RED), ((30, 30), GREEN), ((10, 10), BLUE), ((30, 10), YELLOW)):
        assert likeness(at(*place), colour) < 0.05


def test_it_repeats():
    at = drawn(drawing(sheet(2)))
    for x in (5, 25):
        for y in (5, 25):
            assert likeness(at(x, y), BLUE) < 0.05
            assert likeness(at(x + 10, y + 10), GREEN) < 0.05


def test_the_colour_of_the_fill_tints_it():
    at = drawn(drawing(sheet(colour=Colour(rgb=(255, 0, 0)))))
    assert at(30, 30)[1:] == (0, 0) and at(30, 30)[0] < at(30, 10)[0]


def test_solids_can_be_seen_through():
    behind, clear = sheet(texture=None, colour=Colour(rgb=(255, 0, 0))), sheet(up=10, texture=None, cover=0.25)
    solid, through = (
        drawn(drawing(behind, replace(clear, fill=replace(clear.fill, cover=cover))))(20, 20) for cover in (1, 0.25)
    )
    assert solid[0] == solid[1]
    assert through[0] > through[1] > 0


def test_on_an_area_it_starts_at_the_top_left_dot_for_dot():
    area = Area([[(0, 0), (40, 0), (40, 40), (0, 40)]], Fill(WHITE, texture=Texture(quarters(8), "")))
    image, _ = raster.draw(drawing(area), (600, 600))
    image = image.convert("RGB")
    left, top, _, _ = Image.eval(image, lambda value: 255 - value).getbbox()
    row = [image.getpixel((left + x, top + 2)) for x in range(2, 200)]
    column = [image.getpixel((left + 2, top + y)) for y in range(2, 200)]
    assert row[0] == RED
    # Each dot is as big as the next, so the picture is twice as wide as it's high.
    wide, high = row.index(GREEN), column.index(BLUE)
    assert wide == near(2 * high, abs=2)
    assert row[2 * wide + 3] == RED and column[2 * high + 3] == RED


def test_a_picture_that_is_not_here_leaves_the_plain_colour():
    fill = Fill(Colour(rgb=(255, 0, 0)), texture=Texture(b"", "GONE.BMP"))
    original = drawing(replace(sheet(), fill=fill))
    assert likeness(drawn(original)(20, 20), (255, 0, 0)) < 0.05
    assert raster.missing_parts(original) == ["texture GONE.BMP"]


@pytest.mark.parametrize("data", [b"BM", b"nothing like a picture", PICTURE[:60]])
def test_a_damaged_picture_does_no_harm(data, tmp_path):
    original = drawing(replace(sheet(), fill=Fill(Colour(rgb=(255, 0, 0)), texture=Texture(data, "BAD.BMP"))))
    for ending in ("png", "svg", "glb", "an8", "emd", "mqo", "dxf"):
        oldcad.write(original, tmp_path / f"bad.{ending}")


def test_formats_without_textures_get_the_average_colour():
    average = tuple(sum(colour[part] for colour in (RED, GREEN, BLUE, YELLOW)) / 4 for part in range(3))
    assert pixels.average(PICTURE) == near(average, abs=1)
    for shape in (sheet(), Area([[(0, 0), (40, 0), (40, 40)]], Fill(WHITE, texture=TEXTURE))):
        plain, count = textures.without(drawing(shape))
        fill = plain.objects[0].shapes[0].fill
        assert (count, fill.texture) == (1, None) and fill.colour.rgb == near(average, abs=1)


def test_writers_say_that_a_picture_is_gone(tmp_path):
    area = Area([[(0, 0), (40, 0), (40, 40)]], Fill(WHITE, texture=TEXTURE))
    for shape in (sheet(), area):
        assert "fill-changed" in {note.code for note in oldcad.write(drawing(shape), tmp_path / "plain.dch")}


@pytest.mark.parametrize("ending", ["an8", "emd", "mqo"])
def test_models_keep_them(ending, tmp_path):
    path = tmp_path / f"model.{ending}"
    (tmp_path / "QUARTERS.BMP").write_bytes(PICTURE)
    original = drawing(sheet(2))
    notes = oldcad.write(original, path)
    assert "picture-info" in {note.code for note in notes}
    again = oldcad.read(path)
    meshes = meshes_of(again)
    assert {shape.fill.texture.data for shape in meshes} == {PICTURE}
    assert {shape.fill.colour.rgb for shape in meshes} == {(255, 255, 255)}
    found = {
        (round(shape.points[number][0]), round(shape.points[number][1]), *(round(value, 3) for value in spot))
        for shape in meshes
        for face, spots in zip(shape.faces, shape.on_texture, strict=True)
        for number, spot in zip(face, spots, strict=True)
    }
    size = max(x for x, *_ in found) - min(x for x, *_ in found)
    left, low = min(x for x, *_ in found), min(y for _, y, *_ in found)
    assert {((x - left) / size, (y - low) / size, a, b) for x, y, a, b in found} == {
        (0, 0, 0, 0),
        (1, 0, 2, 0),
        (1, 1, 2, 2),
        (0, 1, 0, 2),
    }
    alone = oldcad.read(io.BytesIO(path.read_bytes()))
    assert "picture-lost" in {note.code for note in alone.notes}


@pytest.mark.parametrize("ending", ["an8", "mqo"])
def test_models_keep_what_can_be_seen_through(ending, tmp_path):
    path = tmp_path / f"model.{ending}"
    oldcad.write(drawing(sheet(texture=None, colour=Colour(rgb=(200, 200, 40)), cover=0.4)), path)
    assert meshes_of(oldcad.read(path))[0].fill.cover == near(0.4, abs=0.01)


def test_fastcad_keeps_them_by_their_whole_path(tmp_path):
    (tmp_path / "QUARTERS.BMP").write_bytes(PICTURE)
    for name, about in (("C:\\ART\\QUARTERS.BMP", "files of their own"), ("QUARTERS.BMP", "whole path")):
        area = Area([[(0, 0), (4, 0), (4, 4), (0, 4)]], Fill(WHITE, texture=Texture(PICTURE, name)), Pen())
        notes = oldcad.write(drawing(area), tmp_path / "areas.fcw")
        assert any(about in note.text for note in notes)
        again = [shape for item in oldcad.read(tmp_path / "areas.fcw").objects for shape in item.shapes]
        assert [shape.fill.texture for shape in again if isinstance(shape, Area)] == [Texture(PICTURE, name)]


@pytest.mark.parametrize(
    "name", ["anim8or/written/textures.an8", "easymodel/written/textures.emd", "metasequoia-le/written/textures.mqo"]
)
def test_ones_that_the_programs_opened(name):
    original = oldcad.read(DATA / name)
    shapes = meshes_of(original)
    assert not original.notes
    assert sum(bool(shape.fill.texture and shape.fill.texture.data and shape.on_texture) for shape in shapes) >= 3
    assert raster.missing_parts(original) == []


def test_gltf_has_the_picture_and_its_places():
    data = oldcad.dumps(drawing(sheet(2), sheet(up=5, texture=None, cover=0.5)), "gltf")
    gltf_files.parts(data)
    assert b'"baseColorTexture"' in data and b'"TEXCOORD_0"' in data and b'"BLEND"' in data


def test_svg_has_a_pattern_and_can_be_seen_through():
    text = oldcad.dumps(drawing(sheet(2), sheet(up=5, texture=None, cover=0.5)), "svg").decode()
    assert "<pattern" in text and re.search(r'fill="url\(#', text)
    assert re.search(r'opacity="0?\.5"', text)
