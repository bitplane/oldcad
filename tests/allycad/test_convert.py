"""AllyCAD's files as general drawings, next to the program's own lists of what's in them and the numbers typed into it."""

import math
import re
from pathlib import Path

import pytest

import oldcad
from oldcad.formats import allycad
from oldcad.formats.allycad import document as raw
from oldcad.formats.allycad import labels, patterns, tables
from oldcad.formats.allycad.convert import unit_of
from oldcad.model import shapes
from oldcad.shared import curves, raster
from oldcad.shared.beside import beside
from oldcad.shared.ruling import pairs

DATA = Path(__file__).parents[1] / "data" / "allycad"
FINE = DATA / "fine"
FILES = sorted(path for path in DATA.rglob("*") if path.suffix.lower() == ".drg" and path.parent.name != "dos")
DOS = sorted((FINE / "dos").glob("*.drg"))
LISTED = sorted(path.stem for path in (FINE / "dump").glob("*.txt"))
# The program put an arc in this whose end isn't as far from its middle as its start.
LISTED.remove("spline-circular")


def sample(name):
    return oldcad.read(FINE / f"{name}.drg")


def everything(objects):
    for item in objects:
        yield item
        yield from everything(item.children)


def only(name):
    """The shapes in a drawing."""
    return [shape for item in everything(sample(name).objects) for shape in item.shapes]


def near(*numbers, within=1e-6):
    return pytest.approx(numbers, abs=within)


class Facts:
    """The numbers in the program's list, and the same ones from our drawing."""

    def __init__(self, name):
        text = (FINE / "dump" / f"{name}.txt").read_text("cp1252")
        self.lines = re.sub(r"objectbox.*", "", text).splitlines()
        self.drawing = sample(name)
        source = self.drawing.source
        # The program lists a surveyor's places with the signs that were typed.
        self.sign = -1 if source.negated else 1
        self.swapped = bool(source.one(raw.PAPER).data[24])
        self.size = 1 if unit_of(source.unit) else source.unit

    def listed(self, word, count):
        """The first numbers of every line that starts like this."""
        found = []
        for line in self.lines:
            if re.match(rf"\s*{word}\s", line) and "text" not in line and "text" not in line:
                found.append([float(number) for number in re.findall(r"-?\d+(?:\.\d+)?(?:e[-+]?\d+)?", line)[:count]])
        return found

    def ours(self, *points):
        found = []
        for x, y in points:
            x, y = (value * self.sign / self.size for value in (x, y))
            found += [y, x] if self.swapped else [x, y]
        return found


def same(ours, listed, within=0.00051):
    assert len(ours) == len(listed)
    for mine, theirs in zip(ours, listed, strict=True):
        assert mine == pytest.approx(theirs, abs=within * max(1, max(map(abs, theirs)) / 1e6)), theirs


def ends(arc):
    if isinstance(arc, shapes.Arc):
        return [
            (arc.centre[0] + arc.radius * math.cos(angle), arc.centre[1] + arc.radius * math.sin(angle))
            for angle in (arc.start, arc.end)
        ]
    place = shapes.Place.at(arc.centre, angle=arc.angle)
    wide, high = arc.radii
    return [place.point((wide * math.cos(angle), high * math.sin(angle))) for angle in (arc.start, arc.end)]


@pytest.mark.parametrize("name", LISTED)
def test_has_what_the_program_lists(name):
    facts = Facts(name)
    drawing = facts.drawing
    for symbol in drawing.symbols:
        # The list has what's in a block from the block's own 0,0.
        x, y = (
            value / raw.MILLIMETRE / drawing.source.unit * drawing.source.scale
            for value in symbol.source.record.all("2d", 10)
        )
        for item in everything(symbol.children):
            item.shapes = [curves.moved(shape, shapes.Place((-x, -y, 0)), 1e-6) for shape in item.shapes]
    items = [*everything([*drawing.symbols, *drawing.objects])]
    lines, arcs, arrows, spans, inserts = [], [], [], [], []
    for item in items:
        boundaries = [edge for shape in item.shapes if isinstance(shape, shapes.Area) for edge in shape.boundaries]
        if item.word == "area":
            for edge in boundaries:
                if isinstance(edge, list):
                    lines += zip(edge, [*edge[1:], edge[0]], strict=True)
                else:
                    arcs += edge.parts if isinstance(edge, shapes.Outline) else [edge]
        elif item.word == "line":
            lines.append(item.shapes[0].points)
        elif item.word == "point":
            lines.append(item.shapes[0].points * 2)
        elif item.word == "arc":
            arcs += item.shapes
        elif item.word == "arrow":
            arrows.append(item)
        elif item.word == "dimension":
            spans.append(item.shapes[0])
        elif item.word == "insert":
            inserts.append(item.shapes[0])
    listed = facts.listed("line", 4)
    if not drawing.source.negated:
        same(sorted(facts.ours(*line) for line in lines), sorted(listed))
    found = [facts.ours(ends(arc)[0], arc.centre, ends(arc)[1]) for arc in arcs]
    same(sorted(found), sorted(facts.listed("arc", 6)))
    radii = sorted([max(arc.radii) if isinstance(arc, shapes.Ellipse) else arc.radius] for arc in arcs)
    if not any(isinstance(arc, shapes.Ellipse) for arc in arcs):
        same(radii, sorted(facts.listed("  radius", 1)))
    same(
        [facts.ours(*item.shapes[0].places[:1]) for item in arrows],
        [numbers[:2] for numbers in facts.listed("arrow", 4)],
    )
    same(
        [facts.ours(*shape.places[:3]) for shape in spans if shape.kind in ("along", "ordinate")],
        facts.listed("dim", 6),
    )
    same(
        [facts.ours(*shape.places[:3]) for shape in spans if shape.kind in ("angle", "arc length")],
        facts.listed("adim", 6),
    )
    same(
        [facts.ours(*shape.places) for shape in spans if shape.kind in ("radius", "diameter")], facts.listed("rdim", 6)
    )
    assert [shape.name for shape in inserts] == re.findall(r'^INSERT "(.*?)"', "\n".join(facts.lines), re.MULTILINE)


@pytest.mark.parametrize("path", FILES, ids=lambda path: path.stem)
def test_nothing_changes_when_it_isn_t_changed(path):
    data = path.read_bytes()
    drawing = oldcad.read(path)
    assert (drawing.program, drawing.problem) == ("AllyCAD", "")
    assert drawing.source.to_bytes() == data


def test_a_drawing():
    drawing = sample("layer-three")
    assert (drawing.unit, drawing.paper) == ("mm", (255, 255, 255))
    assert [layer.name for layer in drawing.layers.values()] == ["0", "WALLS", "NOTES"]
    assert drawing.layers[2].colour.number == 2


def test_what_layers_are_like():
    assert [layer.visible for layer in sample("layer-hidden").layers.values()] == [True, False]
    (line,) = only("layer-pen-type")
    layer = [*sample("layer-pen-type").layers.values()][-1]
    assert (layer.colour.number, sample("layer-pen-type").source.layers[-1].line_type) != (1, 1)
    assert line.pen.colour.by == "layer" or line.pen.colour.number


@pytest.mark.parametrize(
    ("name", "unit", "scale"),
    [
        ("line", "mm", 1),
        ("scale-1-10", "mm", 10),
        ("scale-2-1", "mm", 0.5),
        ("units-metres-1-100", "m", 100),
        ("units-inches", "in", 1),
        ("units-decimal-feet", "ft", None),
    ],
)
def test_units(name, unit, scale):
    drawing = sample(name)
    assert drawing.unit == unit
    assert scale is None or drawing.layers[0].scale == pytest.approx(scale)


def test_a_unit_that_has_no_name():
    """Bars of 300 mm."""
    assert sample("units-own").unit == "mm"
    (line,) = only("units-own")
    assert line.points[0] == near(3000, 6000)


@pytest.mark.parametrize(
    ("name", "colour", "width", "dashes"),
    [
        ("line-pen3", 3, 0, 0),
        ("line-pen200", 200, 0, 0),
        ("line-width7", 1, 0.7, 0),
        ("line-width20", 1, 2, 0),
        ("line-type2", 1, 0, 2),
        ("line-type3", 1, 0, 2),
    ],
)
def test_pens(name, colour, width, dashes):
    (line,) = only(name)
    assert line.pen.colour.number == colour
    assert line.pen.width == pytest.approx(width)
    assert len(line.pen.dashes) == dashes


def test_a_dashed_line_is_as_the_program_says():
    """It says 7.5 mm for type 2, with 66 hundredths of that on."""
    (line,) = only("line-type2")
    assert line.pen.dashes == near(4.95, 2.55)
    assert line.pen.on_paper


@pytest.mark.parametrize(
    ("name", "text", "angle"),
    [
        ("text", "ABC 123", 0),
        ("text-45deg", "ABC 123", 45),
        ("text-minus30deg", "ABC 123", -30),
        ("text-accents", "\u00c9t\u00e9 \u00e0 No\u00ebl \u00f1 \u00fc \u00df \u00b0", 0),
        ("text-lines-centred", "first line\nsecond\nthird", 0),
    ],
)
def test_text(name, text, angle):
    (shape,) = only(name)
    assert shape.text == text
    assert math.degrees(shape.angle) % 360 == pytest.approx(angle % 360)


def test_how_text_looks():
    looks = [only(f"text-{name}")[0] for name in ("bold", "italic", "times", "lines-right")]
    assert (looks[0].font, looks[2].font, looks[3].align) == ("Arial", "Times New Roman", "right")
    assert looks[1].slant > 0 and [text.bold for text in looks] == [True, False, False, False]
    assert len(sample("text-underline").objects[0].shapes) == 2


def test_fills():
    (area,) = only("solid-red")
    (corners,) = area.boundaries
    assert (area.fill.colour.rgb, area.pen, len(corners)) == ((255, 0, 0), None, 4)
    assert len(only("solid-hole")[0].boundaries) == 2
    assert only("solid-blue")[0].fill.colour.rgb == (0, 0, 255)


def test_hatches():
    (area,) = only("hatch-2")
    ((angle, gap),) = pairs(area.fill)
    assert (math.degrees(angle), gap) == near(45, 1.25)
    ((_, wider),) = pairs(only("hatch-scale2")[0].fill)
    assert wider == pytest.approx(2.5)
    assert only("hatch-pen8")[0].fill.colour.number == 8


def test_curves():
    (bulged,) = only("polyline-bulged")
    assert [type(part).__name__ for part in bulged.parts] == ["Line", "Arc", "Line"]
    assert bulged.parts[1].radius == pytest.approx(10)
    (area,) = only("polyline-hatched")
    assert area.pen.colour.number == 1
    assert area.fill.colour.number == 8


def test_blocks():
    drawing = sample("block-nested")
    assert [symbol.name for symbol in drawing.symbols] == ["FLAG", "OUTER"]
    box = raster.frame(drawing).box
    middle = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
    # The program's list has 95 45 120 60.
    assert middle == near(107.5, 52.5)


def test_data():
    (item,) = sample("data-item-hidden").objects[:1]
    assert {name: value.value for name, value in item.attributes.items()} == {"colour": "green"}
    assert not item.shapes
    assert sample("data-item").objects[0].shapes[0].text == "colour=green"


def test_the_parts_of_a_dimension():
    """They're in the program's DXF file."""
    item = next(item for item in everything(sample("dim-horizontal").objects) if item.word == "dimension")
    lines = [shape.points for shape in item.drawn if isinstance(shape, shapes.Line)]
    corners = [corner for shape in item.drawn if isinstance(shape, shapes.Area) for corner in shape.boundaries[0]]
    text = (FINE / "dxf" / "dim-horizontal.dxf").read_text("cp1252")
    block = text[text.index("*D1") :]
    pairs = [line.strip() for line in block[: block.index("ENDBLK")].splitlines()]
    theirs = []
    for kind in ("LINE", "SOLID"):
        for place in [place for place, word in enumerate(pairs) if word == kind]:
            codes = pairs[place + 1 : place + 40]
            values = {}
            for code, value in zip(codes[::2], codes[1::2], strict=False):
                if code == "0":
                    break
                values.setdefault(code, value)
            theirs += [(float(values[f"1{n}"]), float(values[f"2{n}"])) for n in range(2 if kind == "LINE" else 3)]
    ours = [point for line in lines for point in line] + corners
    assert len(theirs) >= 6
    for point in theirs:
        assert min(math.dist(point, mine) for mine in ours) < 0.01, point


@pytest.mark.parametrize("path", DOS[:3], ids=lambda path: path.stem)
def test_files_for_dos_are_something_else(path):
    assert not allycad.accepts(path.read_bytes())


def test_damaged_files():
    data = (FINE / "everything.drg").read_bytes()
    whole = len([*everything(oldcad.read(data).objects)])
    counts = []
    for size in range(len(data) - 7, 0, -997):
        with pytest.raises(oldcad.FormatError):
            allycad.read(data[:size])
        try:
            drawing = allycad.read(data[:size], tolerant=True)
        except oldcad.FormatError:
            continue
        assert drawing.problem
        assert drawing.source.to_bytes() == data[:size]
        counts.append(len([*everything(drawing.objects)]))
    assert whole >= counts[0] > counts[-1] == 0


def test_nonsense_in_a_file():
    data = (FINE / "everything.drg").read_bytes()
    for place in range(12, len(data), 211):
        broken = data[:place] + b"\xff" * 6 + data[place + 6 :]
        try:
            drawing = allycad.read(broken, tolerant=True)
        except oldcad.FormatError:
            continue
        raster.frame(drawing)


def test_settings():
    sizes = labels.Sizes.parse(sample("dim-horizontal").source.one(raw.DIMENSION_STYLE))
    assert (sizes.gap, sizes.over, sizes.length, sizes.width) == near(2.5, 2.5, 3, 1)
    assert sizes.style.font == "Arial"
    assert len(tables.PENS) == 256
    assert patterns.rules(0) == ()


def test_a_picture():
    """It's 32 by 24 dots, with 1 millimetre for each, from its top left corner."""
    path = FINE / "bitmap.drg"
    alone = oldcad.read(path)
    (picture,) = alone.objects[0].shapes
    assert picture.corners == [pytest.approx(point) for point in ((10, 36), (42, 36), (42, 60), (10, 60))]
    assert (picture.name, picture.data) == ("C:\\in\\tiles.bmp", b"")
    assert raster.missing_parts(alone) == ["picture C:\\in\\tiles.bmp"]
    assert [note.code for note in alone.notes] == ["picture-lost"]
    drawing = oldcad.read(path.read_bytes(), beside=beside(FINE / "picture-in" / "bitmap.drg"))
    assert drawing.objects[0].shapes[0].data == (FINE / "picture-in" / "tiles.bmp").read_bytes()
