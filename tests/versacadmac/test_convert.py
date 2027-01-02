"""Drawings from VersaCAD, compared with what was typed into it and with its own exports and screens."""

import math
import random
import struct
from itertools import pairwise
from pathlib import Path

import pytest
from PIL import Image, ImageChops, ImageFilter

import oldcad
from oldcad.formats import versacadmac
from oldcad.model import drawing
from oldcad.model.shapes import Arc, Colour, Dimension, Lines, Place, Reference, Text
from oldcad.shared import dimensions, raster

DATA = Path(__file__).parents[1] / "data"
HERE = DATA / "versacad-mac"
FINE = HERE / "fine"
near = pytest.approx
DRAWINGS = sorted(path for path in HERE.rglob("*.vcad") if "3d" not in path.parts)
LISTED = [path for path in DRAWINGS if path.with_suffix(".versalink.txt").exists()]
# Zoomed, or with more than what's in the usual window.
OTHER_WINDOW = ("view-zoomed", "line-negative", "line-large", "circle-exploded", "rect-circular", "dim-angular-cw")
OTHER_WINDOW += ("dim-datum", "line-mirrored", "everything", "rect-scaled2")
SCREENS = [path for path in sorted((FINE / "pictures").glob("*.png")) if path.stem not in OTHER_WINDOW]
SCREENS = [path for path in SCREENS if (FINE / f"{path.stem}.vcad").exists()]


def read(name):
    return oldcad.read(FINE / f"{name}.vcad")


def only(name):
    (item,) = read(name).objects
    return item, *item.shapes


def listing(path):
    """What VersaLINK wrote about each object, but for the symbols."""
    text = path.with_suffix(".versalink.txt").read_bytes().decode("mac_roman").replace("\r", "\n")
    found, usual = [], {}
    for block in text.split("\nST:")[1:]:
        kind, *lines = block.split("\n")
        if kind.strip() == "SY":
            break
        if kind.strip() == "PD":
            pairs = (line.split(":", 1) for line in lines if ":" in line)
            facts = {name: value for name, value in reversed(list(pairs))}
            # Anything that's the same as for the object before it is left out.
            usual |= {name: facts[name] for name in ("LV", "SC", "LW") if name in facts}
            found.append(usual | facts)
    return found


def numbers(text):
    return tuple(map(float, text.split()))


@pytest.mark.parametrize("path", LISTED, ids=lambda path: path.stem)
def test_the_same_as_its_listing(path):
    made, listed = oldcad.read(path), listing(path)
    objects, step = made.objects, 25.4 / 64 / drawing.UNITS[made.unit]
    # A dimension has the text after it, which the program keeps on its own.
    objects = [part for item in objects for part in ([item, item] if isinstance(item.source, tuple) else [item])]
    assert len(objects) == len(listed)
    for item, facts in zip(objects, listed, strict=True):
        assert item.layer == (int(facts.get("LV", 0)) or None)
        (x, y), angle = numbers(facts["IN"]), float(facts.get("RT", 0))
        shape = item.shapes[0] if item.shapes else None
        kind = facts["CL"].strip()
        if kind == "WD" and isinstance(shape, Dimension):
            (shape,) = (part for part in item.drawn if isinstance(part, Text))
        if hasattr(shape, "pen") and kind != "WD":
            assert shape.pen.colour.number == int(facts["SC"])
            assert shape.pen.width == near((max(int(facts["LW"]), 1) - 1) * step, abs=1e-9)
        if kind == "LN":
            (one, other), (across, up) = shape.points, numbers(facts["DL"])
            assert (*one, *other) == near((x, y, x + across, y + up), rel=1e-9, abs=1e-9)
        elif kind == "RT":
            wide, high = numbers(facts["DL"])
            corners = [math.dist(a, b) for a, b in pairwise(shape.points)]
            assert shape.points[0] == near((x, y))
            assert corners == near([abs(wide), abs(high), abs(wide)])
        elif kind == "EL" and int(facts["PG"]):
            assert item.word == "polygon" and len(shape.points) == int(facts["SD"])
            assert math.dist(shape.points[0], (x, y)) == near(numbers(facts["AX"])[0])
        elif kind == "EL":
            assert shape.centre == near((x, y))
            radii = (shape.radius, shape.radius) if isinstance(shape, Arc) else shape.radii
            assert radii == near(numbers(facts["AX"]))
            start, end = numbers(facts["AN"])
            if start != end:
                turned = angle if isinstance(shape, Arc) else 0
                assert math.cos(shape.start - turned) == near(math.cos(start), abs=1e-9)
                assert math.sin(shape.end - turned) == near(math.sin(end), abs=1e-9)
                assert (shape.end < shape.start) == bool(int(facts["CK"]))
        elif kind == "WD":
            assert (shape.width, shape.height) == near(numbers(facts["WH"]))
            assert shape.text == facts["NT"] or int(facts["LK"]) and len(shape.text) == int(facts["TL"])
            ends = [Place.at((x, y), angle=angle).point(corner) for corner in ((0, 0), (shape.length, shape.height))]
            # It's the other way up here if the program shows it like that.
            other = math.cos(angle) < -1e-9
            assert shape.position == near(ends[other]) and math.cos(shape.angle - angle) == near(-1 if other else 1)
        elif kind == "SY":
            assert isinstance(shape, Reference) and shape.target
            assert shape.place.origin[:2] == near((x, y))


@pytest.mark.parametrize("path", SCREENS, ids=lambda path: path.stem)
def test_the_same_as_on_its_screen(path):
    """Everything that's drawn here is on the screen. That has a grid too, so it isn't compared the other way."""
    made = read(path.stem)
    left, right, _, top = struct.unpack_from(">4d", made.source.head, 0x82)
    unit = drawing.UNITS[made.unit]
    dots = 567 / (right - left)
    frame = raster.frame(made)
    # The window starts at 54, 57 on the screen.
    x, y = left - 54 / dots, top + 57.5 / dots
    frame.box = tuple(unit * value for value in (x, y - 480 / dots, x + 640 / dots, y))
    size = dots / unit
    ours = raster.render(made, (640, 480), (size, size), 1 / size, frame).convert("L").crop((56, 60, 620, 436))
    theirs = Image.open(path).convert("L").crop((56, 60, 620, 436)).filter(ImageFilter.MinFilter(3))
    extra = ImageChops.subtract(theirs, ours).histogram()
    assert sum(extra[200:]) <= 0.02 * sum(ours.histogram()[:55]) + 2
    assert sum(ours.histogram()[:128]) or path.stem in ("points3", "empty")


@pytest.mark.parametrize(
    "name, seen",
    [
        ("text-40chars", "1234567890" * 4),
        ("text-accents", None),
        ("text-signs", "a+b=c; 1/2 50% #7 x-y"),
    ],
)
def test_texts(name, seen):
    _, text = only(name)
    assert text.text == seen or not seen and all(letter > "~" for letter in text.text)


def test_what_is_said_about_a_line():
    assert only("line-ztop20")[0].attributes["top"].value == 20
    assert only("line-zbottom5")[0].attributes["bottom"].value == 5
    assert only("line-arrow")[1].ends == ("", "arrow")
    assert only("line-colour35")[1].pen.colour == Colour(35, (255, 0, 0))
    assert only("line-type2")[1].pen.dashes == (0.25, 0.25)
    assert only("linetype-scale2")[1].pen.dashes[0] == 2 * only("linetype-scale1")[1].pen.dashes[0]
    (group,) = read("line-name-wand").groups
    assert (group.name, len(group.members)) == ("wand", 1)


def test_hidden_levels():
    made = read("levels-2hidden")
    assert [layer.visible for layer in made.layers.values()] == [True, False]
    assert all(layer.visible for layer in read("levels-both").layers.values())


def test_symbols():
    made = read("symbol-twice")
    (symbol,) = made.symbols
    assert symbol.name == "rect-sma"
    assert [item.shapes[0].target for item in made.objects] == [symbol.id] * 2
    _, copy = only("symbol-scaled-2x1")
    assert copy.place.scale == near((2, 1))
    assert only("symbol-mirrored")[1].place.mirrored
    # The copy has its own colour and level, which are for everything in it.
    (item,) = made.objects = read("symbol-attributes").objects
    (found,) = read("symbol-attributes").walk()
    assert (item.layer, found.layer, found.shape.pen.colour.number) == (2, 2, 35)


def test_a_library():
    made = oldcad.read(FINE / "library.vcadlib")
    assert [(symbol.name, len(symbol.children)) for symbol in made.symbols] == [("rect-sma", 1), ("chamfer1", 3)]
    assert [item.shapes[0].name for item in made.objects] == ["rect-sma", "chamfer1"]
    assert made.unit == "mm"


def test_units():
    names = {"units-cm": "cm", "units-metre": "m", "units-inch": "in", "units-foot": "ft", "units-foot-inch": "ft"}
    assert {name: read(name).unit for name in names} == names


def test_macbinary():
    for path in FINE.glob("*.macbin"):
        assert oldcad.read(path).objects == oldcad.read(path.with_suffix("")).objects
        assert oldcad.identify(path) == [oldcad.FORMATS["versacadmac"]]


def test_only_its_own_files():
    others = [path for path in DATA.rglob("*") if path.is_file() and HERE not in path.parents]
    for path in others:
        with path.open("rb") as file:
            start = file.read(1 << 16)
        assert not versacadmac.accepts(start), path
    for path in (*DRAWINGS, FINE / "library.vcadlib"):
        assert versacadmac.accepts(path.read_bytes()[:16])


def test_only_the_start_of_a_file():
    data = (FINE / "symbol.vcad.macbin").read_bytes()
    for size in (0, 1, 2, 7, 16, 60, 128, 140, 200, 300):
        for start in (data[:size], data[128 : 128 + size]):
            with pytest.raises(oldcad.FormatError):
                versacadmac.read(start)


def test_damaged_files():
    random.seed(1)
    for name in ("everything", "symbol-two-kinds", "library", "text-40chars"):
        path = next(path for path in FINE.glob(f"{name}.vcad*") if path.suffix != ".macbin")
        data = path.read_bytes()
        for cut in range(130, len(data), 301):
            if versacadmac.accepts(data[:cut]):
                assert versacadmac.read(data[:cut], tolerant=True).problem
        for _ in range(300):
            broken = bytearray(data)
            for _ in range(4):
                broken[random.randrange(len(data))] = random.choice((0, 1, 127, 128, 255, random.randrange(256)))
            try:
                versacadmac.write(versacadmac.read(bytes(broken), tolerant=True))
            except oldcad.FormatError:
                pass


def test_what_a_dimension_measures():
    measured = {
        "dim-linear": ("100", "100.0000"),
        "dim-linear-slant": ("116.619", "116.6190"),
        "dim-linear-vertical": ("60", "60.0000"),
        "dim-units-inch": ("100", "100.0000"),
        "dim-angular": ("90°", "90.0000"),
        "dim-angular-cw": ("270°", "270.0000"),
    }
    for name, values in measured.items():
        item, shape = only(name)
        assert isinstance(shape, Dimension) and shape.text == ""
        assert (dimensions.written(dimensions.measure_of(shape)), dimensions.wording(item.drawn)) == values


@pytest.mark.parametrize("start, size", [(40, 70), (120, 40), (200, 90), (260, 20), (300, 90)])
def test_where_an_angle_starts(start, size):
    """They were typed in with the corner at (150, 120), the points 30 from there, and the line 70."""
    item, shape = only(f"dim-angular-from-{start}")
    arcs = [part for part in item.drawn if isinstance(part, Arc)]
    assert all(arc.centre == near((150, 120), abs=0.001) and arc.radius == near(70, abs=0.001) for arc in arcs)
    ends = [math.degrees(way) % 360 for way in (arcs[0].start, arcs[-1].end)]
    assert ends == near([start, (start + size) % 360], abs=0.01)
    *_, first, second = next(part for part in item.drawn if isinstance(part, Lines)).lines
    for line, way in ((first, start), (second, start + size)):
        points = [dimensions.towards((150, 120), math.radians(way), long) for long in (30, 70)]
        assert line == [near(point, abs=0.01) for point in points]
    assert math.degrees(dimensions.measure_of(shape).value) == near(size, abs=0.01)
