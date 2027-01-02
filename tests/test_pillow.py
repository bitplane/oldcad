"""The Pillow plugin, mostly with drawings that have one thing in them."""

import io
import math
from pathlib import Path

import pytest
from PIL import Image, ImageFile, UnidentifiedImageError

import oldcad.pillow
from tests.xcad import build
from tests.xcad.build import entity, pack, points, strokes

DATA = Path(__file__).parent / "data" / "xcad"
LINE, POLYGON, TEXT, SYMBOL = 8, 7, 11, 14
WHITE, BLACK, RED = (255, 255, 255), (0, 0, 0), (255, 0, 0)


def open_drawing(data, **size):
    image = Image.open(io.BytesIO(data))
    image.load(**size)
    return image


def draw(*entities, scale=5, **fields):
    """Draw at a number of pixels to each millimetre."""
    return open_drawing(build.plain(*entities, **fields), size=(build.WIDTH * scale, build.HEIGHT * scale))


def at(image, x, y, scale=5):
    return image.getpixel((int(x * scale), int((build.HEIGHT - y) * scale)))


def ink(image):
    """The left, top, right and bottom of everything that isn't paper."""
    return image.convert("L").point(lambda level: 255 * (level < 128)).getbbox()


def test_opens():
    with Image.open(DATA / "lines.xdr") as image:
        assert (image.format, image.get_format_mimetype(), image.mode, image.size) == ("XCAD", None, "RGB", (842, 596))
        assert image.info == {"dpi": (72, 72)}
        assert image.drawing.front.size == (297, 210)
        image.load()
        again = image.im
        image.load()
        assert image.im is again


@pytest.mark.parametrize(
    ("size", "units", "pixels"),
    [((100, 50), 0, (640, 320)), ((11, 8.5), 4, (792, 612)), ((2, 1), 3, (2048, 1024))],
)
def test_unusual_sheets_open_at_a_sensible_size(size, units, pixels):
    image = Image.open(io.BytesIO(build.drawing(second=build.sheet(size=size, units=units))))
    assert image.size == pixels
    assert image.info["dpi"][0] == pytest.approx(pixels[0] / (size[0] * (1, 0, 0, 1e6, 25.4)[units] / 25.4))


SAMPLES = {
    "allycad": "allycad",
    "anim8or": "anim8or",
    "arcon": "arcon",
    "arcade": "arcade-atari",
    "autosketch": "autosketch",
    "autosketch2": "autosketch-acorn",
    "bcad": "bcad",
    "caddraw": "cad-draw",
    "cadgem": "cad-gem-c64",
    "cadkey": "cadkey",
    "cadstd": "cadstd-lite",
    "cadintosh": "cadintosh-classic",
    "cadm": "cad-m-c64",
    "cadprofessional": "cad-professional-atari",
    "beckercad": "beckercad-st",
    "cadvantage": "cad-vantage",
    "clariscad": "claris-cad",
    "cobra": "cpc-cobra-3d-studio",
    "cycas": "cycas",
    "cycasamiga": "cycas-amiga",
    "deltacad": "deltacad",
    "designcad": "designcad",
    "desi": "desi-iii",
    "designworkshop": "designworkshop",
    "drafix": "drafix-atari",
    "draftchoice": "draftchoice",
    "dxf": "qcad-1",
    "epanet": "epanet-2",
    "fastcad": "fastcad-32",
    "easycad": "easycad",
    "easymodel": "easymodel",
    "felixcad": "felixcad",
    "firstcadd": "first-cadd-atari",
    "floorplan3d": "floorplan-3d",
    "floorplanplus": "floorplan-plus",
    "gem": "easy-draw-atari",
    "genericcadd": "generic-cadd",
    "gigacad": "giga-cad",
    "homebuilders": "home-builders-cad",
    "homeplan": "home-plan-pro",
    "homeplandos": "home-plan-dos",
    "justcad": "justcad",
    "macdraft": "macdraft-1",
    "homearchitect": "3d-home-architect",
    "jwcad": "jw-cad",
    "keycad": "keycad",
    "landdesigner": "sierra-landdesigner",
    "landscape": "landscape-3d-btw",
    "magnificad": "magnificad",
    "malzkassner": "malz-kassner-cad-45",
    "mastercad": "master-cad",
    "mcad": "mcad-amiga",
    "megacad": "megacad",
    "metasequoia": "metasequoia-le",
    "microcad": "micro-cad",
    "microcadam": "micro-cadam",
    "minicad": "minicad-mac-1",
    "mtcad": "mtcad",
    "minidraft": "minidraft-atari",
    "maxoncad": "maxoncad-full",
    "multicad": "multicad-atari",
    "northcad": "northcad-3d",
    "ocad": "ocad",
    "pcdraftcad": "pc-draft-cad",
    "powercadd": "power-cadd",
    "protocad": "protocad-3d",
    "quikgrid": "quikgrid",
    "radcad": "rad-cad",
    "risccad": "risccad-8",
    "solvespace": "solvespace-2",
    "stcad": "st-cad-kidron",
    "stcadkrutz": "st-cad",
    "cad3d": "cad-3d",
    "campus": "campus-cad-12es",
    "aegisdraw": "aegis-draw-plus",
    "gfadraft": "gfa-draft",
    "jil2d": "jil2d",
    "dynacadd": "dynacadd-atari",
    "studentcad": "student-cad2",
    "sailcut": "sailcut-cad",
    "sunsetcad": "sunsetcad",
    "supercad": "supercad",
    "tcady": "t-cad-y-atari",
    "technobox": "technobox-cad4-win",
    "thinking2d": "thinking2d",
    "tigercad": "tigercad",
    "tsquare": "t-square",
    "turbocad": "turbocad-4",
    "turbodraw": "turbodraw",
    "versacad": "versacad",
    "versacadmac": "versacad-mac",
    "visualcadd": "visual-cadd",
    "winrail": "winrail",
    "xcad": "xcad",
    "xtrkcad": "xtrkcad",
    "zpcad": "zpcad-atari",
}


@pytest.mark.parametrize(
    "reader", [each for each in oldcad.FORMATS.values() if each.reads], ids=lambda reader: reader.name
)
def test_opens_every_format(reader):
    """Pillow has to find the format by itself, from the start of the file or all of it."""
    folder = DATA.parent / SAMPLES[reader.name]
    paths = [path for path in sorted(folder.rglob("*")) if path.is_file() and path.stat().st_size < 100_000]
    paths = [path for path in paths if oldcad.identify(path.read_bytes()) == [reader]][:3]
    assert paths
    for path in paths:
        with Image.open(path) as image:
            assert image.format == reader.pillow


def test_sizes():
    line = entity(1025, LINE, points(0, 50, 200, 50))
    image = open_drawing(build.plain(line), dpi=254)
    assert (image.size, image.info["dpi"]) == ((2000, 1000), (254, 254))
    assert ink(image)[3] - ink(image)[1] == 3  # a dot is a pixel at the size that it opens at
    image.load(dpi=(254, 127))
    assert (image.size, image.info["dpi"]) == ((2000, 500), (254, 127))
    image.load(size=[100, 100])
    assert (image.size, "dpi" in image.info) == ((100, 100), False)


@pytest.mark.parametrize(
    "options",
    [
        {"size": (1, 1), "dpi": 1},
        {"dpi": 0},
        {"dpi": (1, 2, 3)},
        {"dpi": math.nan},
        {"size": (0, 5)},
        {"size": (5,)},
        {"size": (1.5, 2)},
    ],
)
def test_refuses_impossible_sizes(options):
    with Image.open(DATA / "lines.xdr") as image, pytest.raises(ValueError, match="must be|not both"):
        image.load(**options)


def test_refuses_huge_pictures():
    with Image.open(DATA / "lines.xdr") as image, pytest.raises(Image.DecompressionBombError):
        image.load(dpi=10000)


def test_damaged_files(monkeypatch):
    data = (DATA / "lines.xdr").read_bytes()[:-5]
    with pytest.raises(UnidentifiedImageError):
        Image.open(io.BytesIO(data))
    monkeypatch.setattr(ImageFile, "LOAD_TRUNCATED_IMAGES", True)
    image = open_drawing(data)
    assert "cut short" in image.info["problem"]
    assert ink(image)


def test_other_xdr_files_are_left_alone():
    with pytest.raises(UnidentifiedImageError):
        Image.open(io.BytesIO(b"<?xml version='1.0'?><Schema/>"))


def test_a_picture_in_bands_is_the_same(monkeypatch):
    with Image.open(DATA / "dimensions.xdr") as image:
        image.load()
        whole = image.tobytes()
        monkeypatch.setattr(oldcad.shared.raster, "BAND_PIXELS", 1 << 18)
        image.load(dpi=72)
        assert image.tobytes() == whole


def test_colours_and_order():
    square = points(20, 20, 60, 20, 60, 60, 20, 60, sub=2)
    corner = points(40, 40, 80, 40, 80, 80, 40, 80, sub=2)
    image = draw(entity(1025, POLYGON, square, layer=2), entity(1026, POLYGON, corner, layer=3))
    assert (at(image, 30, 30), at(image, 50, 50), at(image, 5, 5)) == (RED, (0, 255, 0), WHITE)


@pytest.mark.parametrize("corners", [(50, 50), (50, 50, 60, 60)])
def test_areas_without_enough_corners(corners):
    image = open_drawing(build.drawing(entity(1025, POLYGON, lists=[strokes(2, 0, corners)])))
    assert image.size == (640, 320)


def test_holes():
    outer, inner = points(20, 20, 80, 20, 80, 80, 20, 80, sub=2), points(40, 40, 90, 40, 90, 60, 40, 60, sub=3)
    image = draw(entity(1025, POLYGON, outer, inner))
    assert [at(image, x, 50) for x in (30, 50, 85, 95)] == [BLACK, WHITE, BLACK, WHITE]


@pytest.mark.parametrize(
    ("flags", "inside", "edge"),
    [(0x20, BLACK, BLACK), (0x60, RED, RED), (0x68, (255, 128, 128), (255, 128, 128)), (0xE0, RED, BLACK)],
)
def test_fills(flags, inside, edge):
    font = 4, 4, pack("BxBB", 1, flags, 2) + build.name("", 12)
    image = draw(entity(1025, POLYGON, font, points(20, 20, 60, 20, 60, 60, 20, 60, sub=2)))
    assert at(image, 40, 40) == pytest.approx(inside, abs=1)
    assert at(image, 20.05, 40) == pytest.approx(edge, abs=1)


def test_what_is_not_shown():
    line = points(20, 20, 60, 20)
    hidden, nowhere = entity(1025, LINE, line, visible=0), entity(1026, LINE, line, view=9)
    closed = entity(3, 1, build.viewport("SHUT", (50, 50), is_open=0))
    image = draw(closed, hidden, nowhere, entity(1027, LINE, line, view=1), entity(1028, 6, points(30, 30)))
    assert ink(image) is None


def test_objects_stay_inside_their_view():
    view = entity(3, 1, build.viewport("SMALL", (40, 40), corner=(50, 20)))
    wide = entity(1025, LINE, points(-100, 20, 100, 20), view=1)
    away = entity(1026, LINE, points(100, 100, 200, 100), view=1)
    area = entity(1027, POLYGON, points(-10, -10, 10, -10, 10, 10, -10, 10, sub=2), view=1)
    left, top, right, bottom = ink(draw(view, wide, away, area))
    assert (left, right) == (250, 450)
    assert (top, bottom) == (pytest.approx(300, abs=2), 400)
    # There's nothing to see of a view that isn't on the sheet.
    outside = entity(3, 1, build.viewport("AWAY", (40, 40), corner=(250, 20)))
    assert ink(draw(outside, wide)) is None


def test_dots_and_dashes():
    image = draw(entity(1025, LINE, points(20, 50, 180, 50), build.soft_font(33, 4, (10, 6))))
    assert [at(image, x, 50) for x in (25, 33, 40, 49)] == [BLACK, WHITE, BLACK, WHITE]
    assert (at(image, 25, 51.5), at(image, 25, 53)) == (BLACK, WHITE)
    # An odd number of lengths goes round twice before it repeats.
    image = draw(entity(1025, LINE, points(20, 50, 180, 50), build.soft_font(33, 4, (10,))))
    assert [at(image, x, 50) for x in (25, 35, 45)] == [BLACK, WHITE, BLACK]
    # Dots are a pixel long at the size that it opens at, which is 3.2 to a millimetre here.
    image = draw(entity(1025, LINE, points(0, 50, 200, 50), (4, 1, b"\5\4")), scale=8)
    assert [at(image, x, 50, 8) for x in (1, 3.7, 6)] == [BLACK, WHITE, BLACK]


def test_outlines_of_wide_lines():
    image = draw(entity(1025, LINE, points(20, 50, 180, 50), build.soft_font(1, 10)))
    assert ink(image.crop((450, 200, 550, 240)))
    assert ink(image.crop((450, 240, 550, 260))) is None
    assert ink(image.crop((450, 260, 550, 300)))


def test_a_wide_line_that_goes_nowhere():
    assert ink(draw(entity(1025, LINE, points(20, 50, 20, 50), build.soft_font(33, 10)))) is None


def test_dashes_without_a_length_are_dots():
    image = draw(entity(1025, LINE, points(20, 50, 180, 50), build.soft_font(32, dashes=(0, 40))))
    assert ink(image.crop((90, 0, 110, 500)))
    assert ink(image.crop((150, 0, 250, 500))) is None


def test_text_in_another_font():
    places = {}
    for align, flags in ((-1, 0), (0, 0), (1, 0), (-1, 1), (-1, 4)):
        blocks = points(100, 50), build.text_style(align=align, flags=flags), build.text("HHHH")
        image = draw(entity(1025, TEXT, *blocks))
        assert image.info["missing"] == ["font STANDARD"]
        places[align, flags] = [round(place / 5) for place in ink(image)]
    left, top, right, bottom = places[-1, 0]
    assert (left, top, bottom) == (pytest.approx(100, abs=2), 40, 50)
    width = right - left
    assert places[0, 0][0] == pytest.approx(100 - width / 2, abs=2)
    assert places[1, 0][2] == pytest.approx(100, abs=2)
    assert places[-1, 1][2] == pytest.approx(100 + 4 * 6 * 1.3 - 6 * 0.3, abs=2)
    # It's upside down, below the line that it'd usually be above.
    assert places[-1, 4] == [left, 50, right, pytest.approx(60, abs=1)]


def test_lines_of_text():
    blocks = points(100, 50), build.text_style(line_spacing=3), build.text("HH\n\nHH")
    image = draw(entity(1025, TEXT, *blocks))
    assert ink(image.crop((0, 200, 1000, 250)))
    assert ink(image.crop((0, 255, 1000, 495))) is None
    # It's the same upside down.
    turned = points(100, 50), build.text_style(angle=math.pi), build.text("HH")
    assert ink(draw(entity(1025, TEXT, *turned)))[2:] == (pytest.approx(500, abs=9), pytest.approx(300, abs=2))


@pytest.mark.parametrize("style", [{"height": 0}, {"width": 0}, {"width": 1e-6}])
def test_text_without_a_size(style):
    blocks = points(100, 50), build.text_style(**style), build.text("HH")
    assert ink(draw(entity(1025, TEXT, *blocks))) is None


def test_areas_that_leave_the_sheet_before_the_next_band(monkeypatch):
    monkeypatch.setattr(oldcad.shared.raster, "BAND_PIXELS", 1000 * 4 * 200 * 4)
    slope, font = points(150, 95, 300, 95, 300, 5, sub=2), (4, 4, pack("BxBB", 1, 0x28, 0) + build.name("", 12))
    image = draw(entity(1025, POLYGON, slope, font))
    assert (at(image, 199, 90)[0], at(image, 199, 60)) == (pytest.approx(128, abs=1), WHITE)


def test_text_off_the_sheet():
    blocks = points(500, 50), build.text_style(), build.text("HH")
    assert ink(draw(entity(1025, TEXT, *blocks))) is None


def test_lists_what_is_missing():
    line, place = points(0, 0, 9, 9), (16, 0, pack("3dH", 1, 1, 0, 0))
    details = 19, 0, pack("BB11dBB", 0, 0, *range(11), 0, 3)
    pattern = 4, 4, pack("BxBB", 8, 0x20, 0) + build.name("BRICK", 12)
    data = build.plain(
        entity(1025, SYMBOL, line, place, build.text("TREE")),
        entity(1026, 13, details),
        entity(1027, POLYGON, line, pattern),
        entity(1028, LINE, line, (4, 2, build.name("FENCE", 16) + pack("f", 1))),
        entity(1029, SYMBOL, line, place, build.text("BUSH"), visible=0),
    )
    assert open_drawing(data).info["missing"] == ["dimensions", "line style FENCE", "pattern BRICK", "symbol TREE"]


def test_strokes_are_drawn_in_their_own_layer():
    box = strokes(2, 0, (20, 20, 60, 20, 60, 60, 20, 60, 20, 20))
    image = open_drawing(build.drawing(entity(1025, SYMBOL, lists=[box], layer=1, layer_offset=1)), size=(1000, 500))
    assert at(image, 40, 40) == RED
    assert "missing" not in image.info


def test_there_is_no_saving():
    with Image.open(DATA / "lines.xdr") as image, pytest.raises(KeyError):
        image.save(io.BytesIO(), "XCAD")
