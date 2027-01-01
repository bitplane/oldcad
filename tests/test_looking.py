"""Choosing what to show of a drawing in a picture."""

import re
from pathlib import Path

import pytest
from PIL import Image

import oldcad
import oldcad.pillow
from oldcad.__main__ import FINE, main
from oldcad.errors import CannotWrite
from oldcad.model.drawing import Drawing, Layer, Object, SavedView, Sheet, View
from oldcad.model.shapes import Area, Colour, Fill, Line, Pen, Place
from oldcad.model.solids import Extrusion
from oldcad.shared import looking, raster

DATA = Path(__file__).parent / "data"
RED, BLUE = Colour(rgb=(255, 0, 0)), Colour(rgb=(0, 0, 255))


def square(x, y, colour, size=10):
    return Area([[(x, y), (x + size, y), (x + size, y + size), (x, y + size)]], fill=Fill(colour=colour))


@pytest.fixture
def plain():
    """A red and a blue square, 100 mm apart."""
    drawing = Drawing(unit="mm")
    drawing.add(square(0, 0, RED))
    drawing.add(square(100, 0, BLUE))
    drawing.saved_views = [SavedView("Blue one", (95, -5, 115, 15))]
    drawing.last_view = SavedView(box=(-5, -5, 15, 5))
    return drawing


def colours(drawing, show, size=(200, 200)):
    image, _ = raster.draw(drawing, size, show=show)
    return image, {rgb for _, rgb in image.getcolors(1 << 24)}


def svg_box(drawing, show):
    text = oldcad.dumps(drawing, "svg", show=show).decode()
    return [float(number) for number in re.search(r'viewBox="([^"]*)"', text)[1].split()]


def test_a_part_is_just_as_big_as_it_should_be(plain):
    image, seen = colours(plain, (-5, -5, 15, 5))
    assert image.size == (200, 100)
    assert RED.rgb in seen and BLUE.rgb not in seen
    assert image.getpixel((55, 45)) == RED.rgb and image.getpixel((45, 45)) == (255, 255, 255)
    assert svg_box(plain, (-5, -5, 15, 5)) == [-5, -5, 20, 10]


@pytest.mark.parametrize("name", ["Blue one", "blue ONE "])
def test_a_saved_view(plain, name):
    _, seen = colours(plain, name)
    assert BLUE.rgb in seen and RED.rgb not in seen
    assert svg_box(plain, name) == [95, -15, 20, 20]


def test_the_last_view(plain):
    _, seen = colours(plain, "last")
    assert RED.rgb in seen and BLUE.rgb not in seen


def test_the_usual_look_is_everything(plain):
    assert colours(plain, None)[0].tobytes() == colours(plain, "all")[0].tobytes()
    assert svg_box(plain, None) == svg_box(plain, "all")


def test_what_isnt_there(plain):
    plain.last_view = None
    for show in ("sheet", "last", "Kitchen", (5, 5, 5, 5), (0, 0, float("nan"), 1), (1, 2)):
        for kind in ("png", "svg"):
            with pytest.raises(CannotWrite):
                oldcad.dumps(plain, kind, show=show)
    with pytest.raises(CannotWrite, match="Blue one"):
        oldcad.dumps(plain, "png", show="Kitchen")
    with pytest.raises(CannotWrite, match="Only pictures"):
        oldcad.dumps(plain, "dxf", show="all")


@pytest.fixture
def paper():
    """A sheet with two views, at 1:10 and 1:1, and something outside it."""
    drawing = Drawing(unit="mm", sheets=[Sheet("A4", (297, 210), "mm")])
    drawing.views = {
        1: View("Small", (1000, 1000), "mm", 10, (0, 0), (10, 10)),
        2: View("Big", (100, 100), "mm", 1, (50, 50), (150, 10)),
    }
    drawing.add(square(0, 0, RED, 1000), view=1)
    drawing.add(square(-50, -50, BLUE, 100), view=2)
    drawing.add(Line([(400, 100), (410, 100)], Pen()), sheet=0)
    return drawing


def test_the_sheet_and_everything(paper):
    assert svg_box(paper, "sheet") == svg_box(paper, None) == [0, -210, 297, 210]
    assert svg_box(paper, "all")[2] > 400
    wide, high = colours(paper, "all", (400, 400))[0].size
    assert wide > 3 * high


@pytest.mark.parametrize("name, rgb, box", [("Small", RED.rgb, (10, 10)), ("Big", BLUE.rgb, (150, 10))])
def test_a_view_on_the_sheet_fills_the_picture(paper, name, rgb, box):
    image, seen = colours(paper, name)
    assert image.size == (200, 200) and seen == {rgb}
    assert svg_box(paper, name) == [box[0], -box[1] - 100, 100, 100]


def test_a_part_of_the_sheet(paper):
    _, seen = colours(paper, (155, 15, 200, 60))
    assert seen == {BLUE.rgb}


def test_a_layer_with_a_scale():
    """A picture is of the paper, and an SVG is as big as the real thing."""
    drawing = Drawing(unit="m", layers={1: Layer(1, RED, scale=100)})
    drawing.add(square(0, 0, RED, 5), layer=1)
    image, seen = colours(drawing, (1, 1, 3, 2))
    assert image.size == (200, 100) and seen == {RED.rgb}
    assert svg_box(drawing, (1, 1, 3, 2)) == [1000, -2000, 2000, 1000]


def test_a_solid_from_the_side():
    """Its front is 10 by 30, and its top is 10 by 20."""
    drawing = Drawing(unit="mm")
    drawing.objects.append(
        Object(
            1,
            shapes=[
                Extrusion(Line([(0, 0), (10, 0), (10, 20), (0, 20)], closed=True), (0, 0, 30), None, Fill(colour=RED))
            ],
        )
    )
    front = Place(x=(1, 0, 0), y=(0, 0, -1), z=(0, 1, 0))
    for turn, high in ((front, 30), (Place(), 20)):
        for look in (SavedView("side", None, turn), SavedView("side", (-100, -100, 100, 100), turn)):
            image, _ = colours(drawing, look, (800, 800))
            inked = image.convert("RGB").point(lambda value: 255 - value).getbbox()
            wide, tall = inked[2] - inked[0], inked[3] - inked[1]
            assert tall / wide == pytest.approx(high / 10, rel=0.12)
            assert b"<path" in oldcad.dumps(drawing, "svg", show=look)


def test_names(paper, plain):
    assert looking.names(paper) == ["Small", "Big"] and looking.names(plain) == ["Blue one"]


def test_a_view_that_makes_no_sense_isnt_kept(plain):
    assert looking.add(plain, "flat", (0, 0, 1, 0)) is None
    assert looking.add(plain, "far", (0, 0, float("inf"), 1)) is None
    assert len(plain.saved_views) == 1


def test_pillow_and_the_command(tmp_path, capsys):
    path = next(path for path in sorted(DATA.glob("x-cad-designer/**/*.xdr")) if len(oldcad.read(path).views) > 1)
    with Image.open(path) as image:
        image.load()
        before = image.copy()
        name = looking.names(image.drawing)[-1]
        image.load(show=name)
        part = image.copy()
        image.load(show="sheet")
        assert image.size == before.size and image.tobytes() == before.tobytes() != part.tobytes()
    assert main([str(path), str(tmp_path / "part.png"), "--show", name]) == FINE
    with Image.open(tmp_path / "part.png") as image:
        assert image.tobytes() == part.tobytes()
    assert main([str(path), str(tmp_path / "corner.svg"), "--show=0,0,10,20"]) == FINE
    assert main([str(path), "--info"]) == FINE
    assert name in capsys.readouterr().out


# What we know of the views in our drawings: from the notes made with them, or from the numbers that were typed.
SAVED = {
    "felixcad-31b/fine/view-named.flx": ("CORNER", (0, 0, 6, 4)),
    "felixcad-31b/fine/view-named-flx21.flx": ("CORNER", (0, 0, 6, 4)),
    "felixcad-31b/fine/view-named.dxf": ("CORNER", (0, 0, 6, 4)),
    "fastcad-32/viewset2.fcw": ("Close up", (0, 0, 4, 3)),
    "fastcad-32/viewname.fcw": ("Left part", (0, 0, 10, 7.5)),
    "cadintosh-classic/areas.cad": ("sheet-crop", (-8, -7, 108, 66)),
    "turbocad-4/view1.tcw": ("LEFT", (0.517, 1.334, 4.539, 6.25)),
    "pc-draft-cad/layers.dwg": ("F3", (1920, -1747.5, 2080, -1627.5)),
}
LAST = {
    "northcad-3d/fine/panright.n3d": (-1000, -3000, 5000, 3000),
    "northcad-3d/fine/panup.n3d": (-3000, -1000, 3000, 5000),
    "mtcad/metre.dra": (0.146, 0.47, 5.254, 3.53),
    "mtcad/p01.dra": (146.1, 470, 5253.9, 3530),
    "fastcad-32/school-orchard-after.fcw": None,
    "fastcad-32/viewset2.fcw": (0, 0, 4, 3),
    "felixcad-31b/fine/view-iso.flx": None,
}


def box_of(view):
    return pytest.approx(view.box, abs=1e-3)


@pytest.mark.parametrize("name", SAVED)
def test_the_saved_views_of_real_drawings(name):
    found = {view.name: view for view in oldcad.read(DATA / name).saved_views}
    wanted, box = SAVED[name]
    assert box == box_of(found[wanted])


def test_autosketch_has_scenes():
    (path,) = DATA.glob("autosketch/**/view-saved.skf")
    (view,) = oldcad.read(path).saved_views
    assert view.name == "DETAIL" and view.box[0] < 0 < view.box[2]


@pytest.mark.parametrize("name", LAST)
def test_what_was_on_the_screen(name):
    view = oldcad.read(DATA / name).last_view
    assert view.box[0] < view.box[2]
    if LAST[name]:
        assert LAST[name] == box_of(view)


def test_deltacad_opens_where_it_was_told_to():
    """X 1.5, Y 0.5 was typed for the middle, and a scale of 2."""
    left, low, right, high = oldcad.read(DATA / "deltacad" / "fine" / "INIT-VIEW.DC").last_view.box
    assert ((left + right) / 2, (low + high) / 2) == pytest.approx((1.5, 0.5))


def test_versacad_was_zoomed_out():
    (path,) = DATA.glob("versacad-mac/fine/view-zoomed.vcad")
    left, _, right, _ = oldcad.read(path).last_view.box
    assert (left, right) == pytest.approx((0, 600))


def test_a_camera():
    """It's seen in perspective, and not from above."""
    paths = [path for path in sorted(DATA.glob("cycas/**/110-camera*")) if path.suffix not in (".png", ".dxf", ".txt")]
    drawing = oldcad.read(paths[0])
    (view,) = drawing.saved_views
    assert view.turn.eye and view.turn.eye[2] > 0
    image, seen = colours(drawing, view.name)
    assert image.size[0] / image.size[1] == pytest.approx(4 / 3, rel=0.01) and len(seen) > 1


def same_look(first, second):
    """Whether two views are of the same box from the same side, wherever they have their 0."""
    a, b = (view.turn or Place() for view in (first, second))
    axes = [(*turn.x, *turn.y, *turn.z) for turn in (a, b)]
    boxes = [
        [length - turn.origin[place % 2] for place, length in enumerate(view.box)]
        for view, turn in ((first, a), (second, b))
    ]
    return axes[0] == pytest.approx(axes[1], abs=1e-6) and boxes[0] == pytest.approx(boxes[1], rel=1e-5, abs=1e-5)


@pytest.mark.parametrize("version", ["r12", "2007"])
def test_views_go_into_a_dxf(plain, version):
    plain.saved_views.append(SavedView("Blue one", (0, 0, 10, 5)))
    new = oldcad.read(oldcad.dumps(plain, "dxf", version))
    assert [view.name for view in new.saved_views] == ["BLUE_ONE", "BLUE_ONE_2"]
    assert all(map(same_look, new.saved_views, plain.saved_views)) and same_look(new.last_view, plain.last_view)


@pytest.mark.parametrize("name", ["northcad-3d/boat.n3d", "northcad-3d/fine/panup.n3d"])
def test_a_model_keeps_the_way_it_was_looked_at_in_a_dxf(name):
    old = oldcad.read(DATA / name)
    new = oldcad.read(oldcad.dumps(old, "dxf"))
    assert same_look(new.last_view, SavedView(box=old.last_view.box, turn=old.views[old.last_view.view].turn))


def test_other_formats_say_that_views_are_lost(plain):
    _, notes = oldcad.FORMATS["deltacad"].write(plain)
    assert [note.code for note in notes if note.about == "view"] == ["view-lost"]


@pytest.mark.parametrize("name", [*SAVED, *LAST])
def test_every_kind_can_be_shown(name):
    drawing = oldcad.read(DATA / name)
    shows = [view.name for view in drawing.saved_views] + ["last"] * bool(drawing.last_view)
    for show in shows:
        assert min(raster.draw(drawing, (80, 80), show=show)[0].size) > 1
        assert min(svg_box(drawing, show)[2:]) > 0
