"""Pictures in drawings, and what becomes of them in every format."""

import io
import math
import re
import struct
import zlib
from pathlib import Path

import pytest
from PIL import Image

import oldcad
from oldcad.errors import CannotWrite
from oldcad.model.drawing import Drawing, Object
from oldcad.model.shapes import Colour, Fill, Line, Pen, Picture, Place, Reference
from oldcad.model.solids import Extrusion
from oldcad.shared import curves, pixels, raster
from oldcad.shared.extent import points_of
from tests import gltf_files

RED, GREEN, BLUE, WHITE = (255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 255)
near = pytest.approx


def saved(image, kind="PNG"):
    file = io.BytesIO()
    image.save(file, kind)
    return file.getvalue()


def quarters(mode="RGBA"):
    """Red and green over blue and nothing."""
    image = Image.new(mode, (4, 2))
    for x in range(4):
        image.putpixel((x, 0), RED if x < 2 else GREEN)
        if x < 2:
            image.putpixel((x, 1), BLUE)
    return image


DATA = saved(quarters())


def drawing(*shapes, **more):
    return Drawing("test", [Object(number, "", shapes=[shape]) for number, shape in enumerate(shapes, 1)], "mm", **more)


def drawn(original, size=(400, 400)):
    """A function that gives the colour at a place in the drawing, from a picture of it."""
    image, _ = raster.draw(original, size)
    left, low, right, high = raster.frame(original).box

    def at(x, y):
        return image.getpixel(
            (int((x - left) / (right - left) * image.width), int((high - y) / (high - low) * image.height))
        )

    return at


def test_where_it_goes():
    picture = Picture(Place.at((10, 20), (40, 30)), DATA)
    assert picture.corners == [(10, 20), (50, 20), (50, 50), (10, 50)]
    assert (picture.frame.points, picture.frame.closed) == (picture.corners, True)
    assert points_of(picture) == picture.corners
    assert Object(1, "", shapes=[picture]).kind == "picture"
    assert "data" not in repr(picture)


def test_moving_it():
    picture = Picture(Place.at((10, 20), (40, 30)), DATA)
    place = Place.at((1, 2), (2, 3), 0.3, mirrored=True)
    moved = curves.moved(picture, place, 1)
    assert moved.corners == [near(place.point(corner)) for corner in picture.corners]
    far = curves.moved(picture, Place((0, 0, -100), eye=(0, 0, 100)), 1)
    assert far.place.scale == near((20, 15))


def test_it_is_drawn_with_what_is_behind_it():
    behind = Line([(0, 5), (40, 5)], Pen(width=4, colour=Colour(rgb=(9, 9, 9))))
    at = drawn(drawing(behind, Picture(Place.at((0, 0), (40, 20)), DATA)))
    assert [at(*point) for point in ((5, 15), (35, 15), (5, 5), (35, 5), (35, 9))] == [
        *(RED, GREEN, BLUE, (9, 9, 9), WHITE)
    ]


def test_turned_and_mirrored():
    at = drawn(drawing(Picture(Place.at((0, 0), (40, 20), math.pi / 2), DATA)))
    assert [at(-15, 5), at(-15, 35), at(-5, 5)] == [RED, GREEN, BLUE]
    at = drawn(drawing(Picture(Place.at((0, 0), (40, 20), mirrored=True), DATA)))
    assert [at(5, -15), at(35, -15), at(5, -5)] == [RED, GREEN, BLUE]


def test_a_big_one_is_made_smaller():
    image = Image.new("RGB", (1000, 1000), WHITE)
    for x in range(0, 1000, 2):
        image.paste((0, 0, 0), (x, 0, x + 1, 1000))
    at = drawn(drawing(Picture(Place.at((0, 0), (10, 10)), saved(image))), (50, 50))
    assert 100 < at(5, 5)[0] < 155


@pytest.mark.parametrize("data", [b"", b"nothing", DATA[:60], b"BM" + bytes(60), b"%!PS-Adobe-3.0 EPSF-3.0\n"])
def test_one_that_cannot_be_shown_is_a_frame(data):
    original = drawing(Picture(Place.at((0, 0), (40, 20)), data, "lost.bmp"))
    image, missing = raster.draw(original, (400, 400))
    assert missing == ["picture lost.bmp"]
    assert image.convert("L").getextrema()[0] < 128
    assert [note.code for note in oldcad.write(original, io.BytesIO(), "svg")] == ["picture-lost"]
    assert "picture-lost" in [note.code for note in oldcad.write(original, io.BytesIO(), "gltf")]


def test_one_that_says_it_is_enormous():
    head = struct.pack(">2I5B", 100000, 100000, 8, 2, 0, 0, 0)
    parts = b"".join(
        struct.pack(">I", len(part)) + kind + part + struct.pack(">I", zlib.crc32(kind + part))
        for kind, part in ((b"IHDR", head), (b"IDAT", zlib.compress(b"")), (b"IEND", b""))
    )
    assert pixels.opened(b"\x89PNG\r\n\x1a\n" + parts) is None


@pytest.mark.parametrize("kind", ["PNG", "BMP", "GIF", "JPEG", "PCX", "TIFF"])
def test_how_big_it_is(kind):
    data = saved(Image.new("RGB", (70, 30), RED), kind)
    assert pixels.size_of(data) == (70, 30)
    assert pixels.size_of(data[:7]) is None
    assert pixels.as_one_of(data, ("png", "jpeg"))[1] in ("png", "jpeg")


def test_what_shows_through_is_white_in_a_bmp():
    data, kind = pixels.as_one_of(DATA, ("bmp",))
    assert (kind, pixels.has_gaps(DATA), pixels.has_gaps(data)) == ("bmp", True, False)
    assert pixels.opened(data).getpixel((3, 1)) == (*WHITE, 255)


def box():
    edge = Line([(10, 5), (30, 5), (30, 15), (10, 15)], closed=True)
    return Extrusion(edge, (2, 0, 10), Pen(), Fill(Colour(rgb=(9, 99, 9))))


def test_a_solid_stands_on_it():
    """What's under the box is hidden, and the picture hides none of it."""
    flat = Picture(Place.at((0, 0), (40, 20)), saved(Image.new("RGB", (4, 2), RED)))
    for shapes in ((flat, box()), (box(), flat)):
        both, _ = raster.draw(drawing(*shapes), (300, 300))
        colours = [count for count, colour in both.getcolors(1 << 20) if colour[1] > 2 * colour[0]]
        assert sum(colours) > 2000
        assert any(colour == RED for _, colour in both.getcolors(1 << 20))
        text = oldcad.dumps(drawing(*shapes), "svg").decode()
        assert "clipPath" in text
        assert text.index("<image") < text.rindex("<path")


def test_svg():
    text = oldcad.dumps(drawing(Picture(Place.at((10, 20), (40, 30)), DATA)), "svg").decode()
    assert re.search(r'<image [^>]*transform="matrix\(40 0 0 30 10 -50\)"', text)
    assert "data:image/png;base64," in text


def test_gltf():
    picture = Picture(Place.at((0, 0), (40, 30)), DATA)
    for original in (drawing(picture), drawing(Picture(Place.at((0, 30), (40, 30), mirrored=True), DATA))):
        data = oldcad.dumps(original, "gltf")
        (part,) = (part for part in gltf_files.parts(data) if part.picture)
        found = sorted(((round(x * 1000), round(y * 1000)), spot) for (x, y, _), spot in part.picture.items())
        up = [spot[1] for _, spot in found]
        assert [spot[0] for _, spot in found] == [0, 0, 1, 1]
        assert up == ([1, 0, 1, 0] if original.objects[0].shapes[0] is picture else [0, 1, 0, 1])
        about, numbers = gltf_files.load(data)
        view = about["bufferViews"][about["images"][0]["bufferView"]]
        assert numbers[view["byteOffset"] : view["byteOffset"] + view["byteLength"]] == DATA
        assert about["images"][0]["mimeType"] == "image/png"


def test_dxf():
    name = "C:\\maps\\site.png"
    original = drawing(
        Picture(Place.at((10, 20), (40, 30), 0.3), DATA, name), Picture(Place.at((0, 0), (4, 2)), DATA, name)
    )
    data = oldcad.dumps(original, "dxf", version="2007")
    assert data.count(b"\r\nIMAGEDEF\r\n") == 1  # for both
    again = oldcad.read(data, beside={"site.png": DATA}.get)
    for was, found in zip(original.find(), again.find(), strict=True):
        assert [near(point) for point in was.corners] == [point[:2] for point in found.corners]
        assert (found.name, found.data) == (name, DATA)
    notes = oldcad.write(original, io.BytesIO(), "dxf")
    assert "picture-lost" in [note.code for note in notes]


@pytest.mark.parametrize("solid", [False, True], ids=["flat", "solid"])
@pytest.mark.parametrize("name", [name for name, found in oldcad.FORMATS.items() if found.writes])
def test_every_format_has_it_or_says_so(name, solid):
    picture = Picture(Place.at((0, 0), (40, 20), 0.2), DATA, "a.png")
    original = drawing(Line([(0, 0), (100, 50)]), picture, *([box()] if solid else []))
    original.symbols = [Object(8, "symbol", name="Photo", shapes=[picture])]
    original.objects.append(Object(9, "", shapes=[Reference("Photo", Place.at((50, 50), (2, 2)), 8)]))
    for version in oldcad.FORMATS[name].versions or (None,):
        try:
            _, notes = oldcad.FORMATS[name].write_files(original, version)
        except CannotWrite:
            assert name == "quikgrid"  # which only has surfaces
            continue
        if (name, version) not in (
            ("svg", None),
            ("gltf", "glb"),
            ("gltf", "gltf"),
            ("dxf", "2007"),
            ("quikgrid", None),
        ):
            assert "picture-lost" in [note.code for note in notes]


@pytest.mark.parametrize(
    "name", ["home-plan-pro/picture.pln", "mtcad/extras.dra", "a9cad/image.dxf", "epanet-2/fine/backdrop.net"]
)
def test_a_note_if_its_file_is_not_there(name):
    path = Path(__file__).parent / "data" / name
    assert "picture-lost" not in [note.code for note in oldcad.read(path).notes]
    assert "picture-lost" in [note.code for note in oldcad.read(path.read_bytes()).notes]
