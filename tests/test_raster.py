"""Pictures of drawings, whichever program they came from."""

import math
from dataclasses import replace

import pytest
from PIL import ImageOps

from oldcad.model import solids
from oldcad.model.drawing import Drawing, Layer, Object, Sheet, View
from oldcad.model.shapes import Arc, Area, BSpline, Cell, Colour, Fill, Line, Pen, Place, Reference, Table, Text
from oldcad.shared import accents, curves, facing, geometry, hiding, parts, raster
from oldcad.shared.ruling import Mark, marked
from oldcad.shared.ruling import ruled as rules_for

RED, GREEN, BLUE = (Colour(rgb=rgb) for rgb in ((255, 0, 0), (0, 255, 0), (0, 0, 255)))
PEN = Pen()


def box(left, bottom, right, top):
    return [(left, bottom), (right, bottom), (right, top), (left, top)]


def drawing(*shapes, **fields):
    items = [Object(number, "thing", shapes=[shape]) for number, shape in enumerate(shapes)]
    return Drawing("", items, **{"unit": "mm", **fields})


def ink(image):
    """The left, top, right and bottom of what isn't paper."""
    return image.convert("L").point(lambda level: 255 * (level < 250)).getbbox()


def test_it_fits_what_there_is():
    found = raster.frame(drawing(Line([(1000, 1000), (1100, 1050)], PEN)))
    assert found.box == pytest.approx((997, 997, 1103, 1053))
    image, missing = raster.draw(drawing(Line([(1000, 1000), (1100, 1050)], PEN)), size=(400, 400))
    assert (image.size, missing) == ((400, 212), [])


def test_a_stray_does_not_spoil_it():
    shapes = [Line([(x, 0), (x, 100)], PEN) for x in range(5)]
    found = raster.frame(drawing(*shapes, Line([(1e9, 1e9), (1e9, 1e9)], PEN)))
    assert found.strays == 1
    assert found.millimetres[1] < 120
    assert "1 shapes far away from the others" in raster.draw(drawing(*shapes, Line([(1e9, 0), (1e9, 0)], PEN)))[1]
    assert raster.frame(drawing(*shapes, Line([(300, 0), (300, 1)], PEN))).strays == 0


@pytest.mark.parametrize(
    "shapes",
    [
        [],
        [Line([], PEN)],
        [Line([(5, 5)], PEN)],
        [Line([(5, 5), (5, 5)], PEN)],
        [Area([], Fill())],
        [Area([[]], Fill())],
        [Line([(math.nan, 0), (1, math.inf)], PEN)],
        [Line([(0, 0), (1e200, 1e200)], PEN)],
        [Arc((0, 0), 0, 0, 1, PEN)],
        [BSpline([(0, 0)], PEN)],
        [Text((0, 0), "", "", 0, 0)],
        [solids.Mesh([(0, 0, 0)] * 3, [[0, 1, 2]], PEN, Fill())],
    ],
)
def test_nothing_much_to_draw(shapes):
    image, _ = raster.draw(drawing(*shapes))
    assert max(image.size) >= raster.SMALLEST - 1


def test_scales_of_layers_and_objects():
    line = Line([(0, 0), (24, 0)], PEN)
    layers = {1: Layer(1, RED, scale=24), 2: Layer(2, RED)}
    items = [Object(1, "", 1, shapes=[line]), Object(2, "", 2, shapes=[line]), Object(3, "", 1, shapes=[line], scale=2)]
    boxes = []
    for item in items:
        found = raster.frame(Drawing("", [item], "in", layers=layers))
        boxes.append(found.box[2] - found.box[0])
    assert boxes == pytest.approx([25.4 * 1.06, 24 * 25.4 * 1.06, 12 * 25.4 * 1.06])


def test_paper_sizes_stay_the_same_at_any_scale():
    text = Text((0, 0), "HHHH", "", 5, 5, on_paper=True)
    line = Line([(0, 0), (0, 0)], PEN)
    size = []
    for scale in (1, 50):
        layers = {1: Layer(1, RED, scale=scale)}
        found = raster.frame(Drawing("", [Object(1, "", 1, shapes=[text, line])], "m", layers=layers))
        size.append(found.millimetres)
    assert size[0] == pytest.approx(size[1])


def test_solids_hide_what_is_behind_them():
    top = View(turn=Place())
    low = solids.Extrusion(Line(box(0, 0, 10, 10), PEN, True), (0, 0, 1), None, Fill(RED))
    high = solids.Extrusion(Line([(*p, 5) for p in box(4, 4, 6, 6)], PEN, True), (0, 0, 1), None, Fill(BLUE))
    behind = solids.Extrusion(Line([(*p, -9) for p in box(3, 3, 7, 7)], PEN, True), (0, 0, 1), None, Fill(GREEN))
    items = [Object(n, "", view=1, shapes=[shape]) for n, shape in enumerate((high, low, behind))]
    image, _ = raster.draw(Drawing("", items, "mm", views={1: top}), size=(106, 106))
    middle, edge = image.getpixel((53, 53)), image.getpixel((20, 20))
    assert middle[2] > 200 and middle[0] == middle[1] == 0
    assert edge[0] > 200 and edge[1] == edge[2] == 0


def test_solids_that_go_through_each_other():
    one = solids.Extrusion(Line(box(0, 4, 10, 6), PEN, True), (0, 0, 2), None, Fill(RED))
    two = solids.Mesh([(4, 0, -5), (6, 0, -5), (6, 10, 9), (4, 10, 9)], [[0, 1, 2, 3]], None, Fill(BLUE))
    items = [Object(n, "", view=1, shapes=[shape]) for n, shape in enumerate((two, one))]
    image, _ = raster.draw(Drawing("", items, "mm", views={1: View(turn=Place())}), size=(106, 106))
    # The slope comes up through the bar's top, which is 2 high, at 5 along.
    assert image.getpixel((53, 50))[2] > 100
    assert image.getpixel((53, 56))[0] > 100


def test_wires_stay_wires():
    cube = solids.Extrusion(Line(box(0, 0, 10, 10), PEN, True), (0, 0, 10))
    turned = raster.frame(drawing(cube))
    assert turned.turn == facing.three_quarter()
    image, _ = raster.draw(drawing(cube), size=(300, 300))
    share = image.convert("L").histogram()[255] / (image.width * image.height)
    assert share > 0.9


def test_flat_things_with_heights_are_a_plan():
    wall = solids.Extrusion(Line(box(0, 0, 10, 1), PEN, True), (0, 0, 3))
    assert raster.frame(drawing(wall, Line([(0, 0), (1, 1)], PEN))).turn == Place()


def test_a_table_and_a_symbol_that_is_missing():
    cells = {(0, 0): Cell("wood"), (1, 1): Cell(2.5), (1, 0): Cell(problem="#ERR")}
    table = Table((0, 20), [30, 20], [10, 10], cells, PEN)
    image, missing = raster.draw(drawing(table, Reference("TREE", Place.at((80, 10)))))
    assert missing == ["symbol TREE"]
    left, _, right, _ = ink(image)
    assert (right - left) / image.width == pytest.approx(1 / 1.06, abs=0.02)


def test_text_along_a_curve():
    curve = Arc((0, 0), 50, math.pi, 0, PEN)
    image, _ = raster.draw(drawing(Text((-50, 0), "ROUND THE TOP OF IT", "", 5, 5, along=curve)))
    assert image.width > image.height


def test_too_much_to_draw(monkeypatch):
    monkeypatch.setattr(raster, "MOST_POINTS", 100)
    busy = drawing(*[Arc((n, 0), 50, 0, 6, PEN) for n in range(20)])
    raster.draw(busy)
    assert "too much" in str(busy.notes[0])


def test_see_through_and_ruled_areas():
    half = Area([box(0, 0, 10, 10)], Fill(BLUE, cover=0.25))
    level = raster.draw(drawing(half), size=(100, 100))[0].getpixel((50, 50))
    assert level == (191, 191, 255)
    ruled = Area([box(0, 0, 10, 10)], Fill(BLUE, rules=rules_for(((0, 5),))))
    assert raster.draw(drawing(ruled), size=(200, 200))[0].getpixel((100, 60)) == (255, 255, 255)


def test_thin_lines_are_whole_pixels():
    """However small the picture is, and wherever a line is between two pixels."""
    for place in (1, 1.3, 1.5, 1.9):
        lines = drawing(Line(box(0, 0, 10, 10), PEN, True), Line([(0, 3 + place), (10, 3 + place)], PEN))
        for size in ((20, 20), (97, 97)):
            levels = raster.draw(lines, size)[0].convert("L").histogram()
            assert levels[0] > 4 * size[0] * 0.8
            assert sum(levels[1:255]) < 0.02 * levels[0] + 4


def test_a_narrow_width_is_a_whole_pixel_too():
    thin, wide = Pen(width=0.01, colour=PEN.colour), Pen(width=1, colour=PEN.colour)
    pictures = [
        raster.draw(drawing(Line([(0, 5), (10, 5)], pen), Line(box(0, 0, 10, 10), PEN, True)), (97, 97))[0]
        for pen in (PEN, thin, wide)
    ]
    assert pictures[0].tobytes() == pictures[1].tobytes() != pictures[2].tobytes()


def test_patterns_of_dots_and_marks():
    dots = Fill(dots=(0xF0,) * 4 + (0,) * 4)
    marks = Fill(rules=marked([Mark((2, 2), (6, 2), (10, 0), (0, 10))]))
    layers = {0: Layer(0, BLUE, scale=1)}
    size = 640, 640  # which has 6 pixels to the millimetre
    image, missing = raster.draw(drawing(Area([box(0, 0, 100, 100)], dots), layers=layers), size)
    assert not missing
    assert image.convert("L").resize((1, 1)).getpixel((0, 0)) == pytest.approx(255 * (1 - 0.25 / 1.06**2), abs=5)
    image, _ = raster.draw(drawing(Area([box(0, 0, 100, 100)], marks), layers=layers), size)
    dark = sum(image.convert("L").histogram()[:128])
    assert dark == pytest.approx(100 * 4 * 6 * round(6 * 25.4 / 72 / 2.1), rel=1)
    assert ink(image)[0] == pytest.approx((3 + 2) * 6, abs=3)


def test_marks_stop_at_the_edge():
    lines = geometry.repeated_marks(
        [box(0, 0, 10, 10), box(4, 4, 6, 6)], (Mark((0, 5), (3, 5), (3, 0), (0, 50)),), 1, 9999
    )
    assert sum(math.dist(*line) for line in lines) == pytest.approx(8)
    assert all(not 4 < (a[0] + b[0]) / 2 < 6 for a, b in lines)
    assert geometry.repeated_marks([box(0, 0, 1e9, 1e9)], (Mark((0, 5), (3, 5), (3, 0), (0, 50)),), 1, 9999) == []


def test_a_mark_through_a_corner_stays_inside():
    # They're a third of the area apart, so some go right through its corners.
    marks = (Mark((-1, 0), (1, 2), (0.1, 0), (0, 0.1)),)
    lines = geometry.repeated_marks([box(0.3, 0.3, 0.6, 0.6)], marks, 1, 99999)
    assert len(lines) > 5
    assert all(0.3 - 1e-6 < value < 0.6 + 1e-6 for line in lines for point in line for value in point)


def test_a_line_that_is_all_inside():
    image, _ = raster.draw(drawing(Line(box(0, 0, 100, 100), Pen(9, inside=True), True)), (640, 640))
    assert [image.getpixel((x, 320)) for x in (16, 23, 320)] == [(255, 255, 255), (0, 0, 0), (255, 255, 255)]


def test_text_is_made_to_fit():
    for text in ("i", "WWWWWW"):
        words, line = Text((0, 0), text, "", 10, 10, length=50), Line([(-10, -5), (90, -5)], PEN)
        image, _ = raster.draw(drawing(words, line), (424, 100))
        assert ink(image.crop((0, 0, 424, 50)))[2] <= (3 + 10 + 50) * 4 + 1


def test_wide_letters_take_two_places(monkeypatch):
    """Japanese ones do in a font where the others are all as wide, whether or not there's a font here that has them."""
    for fonts in (raster.WIDE_FONTS, ()):
        monkeypatch.setattr(raster, "WIDE_FONTS", fonts)
        raster._wide_font.cache_clear()
        found = []
        for text, places in (("小屋小", 6), ("ABCDEF", 6)):
            words = Text((0, 0), text, "", 10, 10, proportional=False, length=10 * places)
            image, _ = raster.draw(drawing(words, Line([(-10, -5), (90, -5)], PEN)), (424, 100))
            found.append(ink(image.crop((0, 0, 424, 70))))
        assert found[0][2] == pytest.approx(found[1][2], abs=25)
    raster._wide_font.cache_clear()


def test_letters_that_all_take_two_places():
    """Some programs give every letter the place of a wide one, which the length of the text says."""
    for length, apart in ((40, 10), (80, 20)):
        words = Text((0, 0), "HHHH", "", 10, 10, proportional=False, length=length)
        image, _ = raster.draw(drawing(words, Line([(-10, -5), (90, -5)], PEN)), (424, 100))
        letters = image.crop((0, 0, 424, 70))
        last = max(x for x in range(424) if ink(letters.crop((x, 0, x + 1, 70))))
        first = ink(letters)[0]
        assert last - first == pytest.approx((3 * apart + 8) * 4, abs=10)


def test_underlined_text():
    text = Text((0, 0), "HH\nHH", "", 10, 10, length=50, underlined=True, line_spacing=2)
    plain, _ = raster.draw(drawing(replace(text, underlined=False)), (640, 640))
    image, _ = raster.draw(drawing(text), (640, 640))
    assert ink(image)[3] > 0
    assert sum(image.convert("L").histogram()[:128]) != sum(plain.convert("L").histogram()[:128])
    assert raster.frame(drawing(text)).box[1] < raster.frame(drawing(replace(text, underlined=False))).box[1]


def test_something_flat_from_the_side():
    """The way that it's turned counts, though nothing in it has any height."""
    turn = Place(y=(0, 0.5, 0.5), z=(0, -0.5, 0.5))
    found = raster.frame(drawing(Line([(0, 0), (10, 0), (10, 10)], Pen()), views={1: View(turn=turn)}))
    assert found.solid


def test_a_line_that_is_meant_to_be_faint():
    picture, _ = raster.draw(drawing(Line([(0, 0), (100, 0)], Pen(0.5))), dpi=72)
    solid, _ = raster.draw(drawing(Line([(0, 0), (100, 0)], Pen())), dpi=72)
    assert picture.convert("L").getextrema()[0] == pytest.approx(127, abs=2)
    assert solid.convert("L").getextrema()[0] == 0


def test_what_is_on_the_ends_of_an_arc():
    arc = Arc((0, 0), 50, 0, math.pi, PEN, ends=("bullet", "arrow"), end_sizes=(10, 20))
    circle, arrow = parts.line_ends(arc, 1)
    assert (circle.boundaries[0].centre, circle.boundaries[0].radius) == ((50, 0), 5)
    tip, *back = arrow.boundaries[0]
    assert tip == pytest.approx((-50, 0))
    middle = [sum(values) / 2 for values in zip(*back, strict=True)]
    assert math.dist(tip, middle) == pytest.approx(20)
    assert math.hypot(*middle) == pytest.approx(50)
    moved = curves.moved(arc, Place.at((0, 0), (2, 2)), 1)
    assert moved.end_sizes == (20, 40)


def test_patterns_of_sixteen_dots():
    """Only the top left quarter of each sixteen by sixteen is filled."""
    fill = Fill(dots=(0xFF, 0) * 8 + (0,) * 16)
    image, missing = raster.draw(drawing(Area([box(0, 0, 100, 100)], fill)), (400, 400))
    assert not missing
    share = sum(image.convert("L").point(lambda level: 255 * (level < 128)).histogram()[128:]) / 400**2
    assert share == pytest.approx(0.25 * (100 / 106) ** 2, abs=0.03)


def test_spaced_letters_keep_their_width():
    """The same length can be filled by wider letters, or by the space between them."""
    text = Text((0, 0), "II", "Swiss", 10, 6, pen=PEN, length=100)
    edge = Line([(0, 20), (100, 20)], PEN)

    def widths(spacing):
        image, _ = raster.draw(drawing(edge, replace(text, letter_spacing=spacing)), (1060, 400))
        image = image.crop((0, image.height // 2, image.width, image.height)).convert("L")
        columns = [min(image.crop((x, 0, x + 1, image.height)).tobytes()) < 128 for x in range(image.width)]
        return sum(columns)

    assert 0 < widths(14) < widths(0) / 3


def test_letters_with_accents():
    """The font for these has none, so the accents are drawn on the plain ones."""
    font = raster.ImageFont.load_default(raster.STAND_IN_SIZE)
    assert accents.plain("Höhe", font) == ("Hohe", [(1, "\u0308")])
    assert accents.plain("ßø", font) == ("sso", [(2, "\u0338")])
    assert accents.plain("½ \u0301", font)[0] == "½ "
    for spaced in (False, True):
        pictures = [
            raster.draw(drawing(Text((0, 0), text, "", 10, 10, proportional=not spaced)), (300, 300))[0]
            for text in ("aou", "äöü", "aöu", "çøÅ")
        ]
        assert len({picture.tobytes() for picture in pictures}) == len(pictures)
    pair = [Text((x, 0), text, "", 10, 10) for x, text in ((0, "A"), (30, "Ä"))]
    image, _ = raster.draw(drawing(*pair), (600, 300))
    halves = [ink(image.crop(part)) for part in ((0, 0, 300, 300), (300, 0, 600, 300))]
    assert halves[1][1] < halves[0][1]  # the dots are above
    assert halves[1][3] == halves[0][3]


def test_patterns_with_heights():
    stripes = Fill(RED, cover=0.5, dots=(255, 255, 255, 255, 0, 0, 0, 0))
    area = Area([[(x, y, 3) for x, y in box(0, 0, 10, 10)]], stripes)
    items = [Object(1, "", view=1, shapes=[area])]
    image, _ = raster.draw(Drawing("", items, "mm", views={1: View(turn=Place())}), size=(106, 106))
    assert {image.getpixel((53, y)) for y in range(30, 80)} == {(255, 0, 0), (255, 255, 255)}


def test_near_things_are_bigger_in_a_view_with_an_eye():
    views = {1: View(turn=Place(eye=(0, 0, 10)))}
    lines = [Line([(-1, side, high), (1, side, high)], PEN) for side, high in ((-1, -10), (1, 5))]
    items = [Object(n, "", view=1, shapes=[line]) for n, line in enumerate(lines)]
    image, _ = raster.draw(Drawing("", items, "mm", views=views), size=(400, 400))
    near, far = (ink(image.crop((0, *span))) for span in ((0, 400, 100), (image.height - 100, 400, image.height)))
    assert near[2] - near[0] == pytest.approx(4 * (far[2] - far[0]), rel=0.1)


def test_a_wide_line_keeps_its_dashes():
    """They're in dots of the screen, and its width isn't."""

    def drawn(pen):
        line = Line(points=[(0, 0), (80, 0)], pen=pen)
        return raster.draw(drawing(line), (600, 100))[0].convert("L").histogram()[0]

    solid, dashed = (drawn(Pen(width=2, on_paper=True, dots=dots)) for dots in ((), (10, 10)))
    assert solid * 0.4 < dashed < solid * 0.6


def test_a_wide_line_that_goes_nowhere_is_a_dot():
    for round_ends in (False, True):
        pen = Pen(width=20, round=round_ends, colour=Colour(rgb=(0, 0, 0)))
        image, _ = raster.draw(drawing(Line([(0, 0), (100, 0)], Pen()), Line([(50, 50), (50, 50)], pen)), (400, 400))
        dark = sum(image.convert("L").crop((0, 0, 400, 250)).histogram()[:128])
        assert dark > 100


def test_a_wide_line_can_have_round_ends():
    """They go half its width further, but not into the corners."""
    line = [(0, 0), (100, 0)]
    frame = Line([(-30, -30), (130, 30)], Pen(colour=Colour(rgb=(255, 255, 255))))
    found = []
    for round_ends in (False, True):
        pen = Pen(width=20, round=round_ends, colour=Colour(rgb=(0, 0, 0)))
        objects = [Object(1, "", shapes=[frame]), Object(2, "", shapes=[Line(line, pen)])]
        picture, _ = raster.draw(Drawing("test", objects, "mm"), size=(1000, 1000))
        box = ImageOps.invert(picture.convert("L")).getbbox()
        found.append((box[2] - box[0], box[3] - box[1]))
        corner = picture.getpixel((box[0] + 2, box[1] + 2))
        assert corner == ((255, 255, 255) if round_ends else (0, 0, 0))
    (square, high), (rounded, same) = found
    assert abs(rounded - square * 1.2) < 4 and abs(high - same) < 3


def test_a_cut_through_a_corner_is_not_an_edge():
    """A face that's cut in two right through one of its corners only keeps the lines that it had."""
    square = hiding.Piece([(0, 0, 0), (2, 0, 2), (2, 2, 2), (0, 2, 0)], [True] * 4, None)
    triangle = hiding.Piece([(0, 0, 0), (2, 0, 2), (1, 2, 0)], [True] * 3, None)
    for piece, normal, away in ((square, (1, -1, 0), 0), (triangle, (0, 1, -1), 0)):
        for half in hiding._split(piece, normal, away):
            for a, b, side in zip(half.points, [*half.points[1:], half.points[0]], half.sides, strict=True):
                along = all(
                    abs(sum(p * q for p, q in zip(normal, point, strict=True)) - away) < 1e-9 for point in (a, b)
                )
                assert side != along


@pytest.mark.parametrize("size", [(300, 300), (400, 400), (200, 100), (210, 110), (77, 77)])
def test_a_frame_on_the_edge_of_the_sheet(size):
    """Each side is in the last pixel, and not in the one after that."""
    sides = Line([(0, 0), (200, 0), (200, 100), (0, 100)], Pen(colour=Colour(rgb=(0, 0, 0))), closed=True)
    image, _ = raster.draw(drawing(sides, unit="mm", sheets=[Sheet("", (200, 100), "mm")]), size)
    wide, high = image.size
    middles = [(0, high // 2), (wide - 1, high // 2), (wide // 2, 0), (wide // 2, high - 1)]
    assert [image.getpixel(place) for place in middles] == [(0, 0, 0)] * 4


def test_common_signs_on_a_computer_without_a_font_for_them(monkeypatch):
    """Pillow's own font doesn't have these, and would show a box for each."""
    monkeypatch.setattr(raster, "_wide_font", lambda: None)
    seen = []
    for text in ("€", "C", "£", "L", "½ æ – ×", "1/2 ae - x"):
        words = Text((0, 0), text, "", 10, 10)
        image, _ = raster.draw(drawing(words, Line([(-10, -5), (90, -5)], PEN)), (424, 100))
        seen.append(image.crop((0, 0, 424, 70)).tobytes())
    assert seen[0] != seen[1] and seen[2] != seen[3] and seen[4] == seen[5]


def test_solids_stay_inside_their_window():
    corners = [(x, y, z) for z in (0, 10) for y in (0, 10) for x in (0, 10)]
    sides = [[0, 2, 3, 1], [4, 5, 7, 6], [0, 1, 5, 4], [2, 6, 7, 3], [0, 4, 6, 2], [1, 3, 7, 5]]
    cubes = [Object(n, "", view=n, shapes=[solids.Mesh(corners, sides, PEN, Fill(RED))]) for n in (1, 2)]
    views = {1: View(size=(5, 5), turn=Place()), 2: View(corner=(20, 0), turn=Place())}
    page = Drawing("", cubes, "mm", sheets=[Sheet("", (40, 20), "mm")], views=views)
    image, _ = raster.draw(page, (400, 200))
    left, right = image.crop((0, 0, 190, 149)), image.crop((190, 0, 400, 149))
    assert ink(left) == pytest.approx((11, 75, 74, 138), abs=2)
    assert ink(right) == pytest.approx((72, 11, 199, 138), abs=2)
