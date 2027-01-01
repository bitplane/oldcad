"""The windows on a drawing that AutoCAD puts on its paper, which several programs have too."""

from dataclasses import dataclass, field, replace

from oldcad.model.drawing import UNITS, View
from oldcad.model.shapes import Line, Place
from oldcad.shared.facing import has_depth, way_to_face
from oldcad.shared.sheets import one

INCHES = 50  # that a sheet can be long, when nothing says what unit it's in


def paper_unit(unit, size):
    """What a sheet's numbers are in, if all there is to go by is the unit of the drawing and how big they are."""
    return unit if unit in ("mm", "in") else "in" if max(size) <= INCHES else "mm"


def window(drawing, place, centre, size, shown, middle, turn, **more):
    """A view of the drawing itself, on the sheet with a place.

    Its centre is measured from the sheet's corner. `shown` is how high the part of the drawing is that it shows,
    and `middle` is where the middle of that is, once the drawing is turned.
    """
    sheet = drawing.sheets[place]
    unit = drawing.unit or sheet.unit
    bigger = shown / size[1]
    wide, high = (length * bigger for length in size)
    scale = bigger * UNITS[unit] / UNITS[sheet.unit]
    return View(
        size=(wide, high),
        unit=unit,
        scale=scale,
        ratio=scale,
        origin=(wide / 2 - middle[0], high / 2 - middle[1]),
        corner=(centre[0] - size[0] / 2, centre[1] - size[1] / 2),
        turn=turn,
        sheet=place,
        of_drawing=True,
        **more,
    )


@dataclass
class Window:
    """Numbers for one on a sheet, in the sheet's unit from its bottom left corner."""

    centre: tuple
    size: tuple
    shown: float  # how high the part of the drawing is that it shows, in the drawing's own unit
    box: tuple  # that part, once the drawing is turned
    turn: Place | None
    frame: object = None  # the object that's its edge, if there is one


@dataclass
class Paper:
    """A sheet by itself."""

    sheet: object
    drawing: object  # only what's on the paper, and not what shows in its windows
    windows: list = field(default_factory=list)


def apart(original):
    """The drawing itself, and a `Paper` for each sheet, for a file that keeps those apart."""
    itself = one(original.on(None))
    seen = list(itself.walk())
    facing = way_to_face(itself, seen) if any(map(has_depth, seen)) else None
    extent = itself.extent()
    papers = []
    for place, sheet in enumerate(original.sheets):
        here = original.on(place).views_in_front()
        found = Paper(sheet, None)
        for view in here.values():
            if view.of_drawing and view.open and (made := _numbers(original, sheet, view, extent, facing)):
                found.windows.append(made)
        views = {number: replace(view, sheet=0, of_drawing=False) for number, view in here.items()}
        objects = [item for item in original.objects if any(one.view in views for one in _tree(item))]
        for window in found.windows:
            window.frame = next((item for item in objects if _is_edge(item, views, window)), None)
        edges = [id(window.frame) for window in found.windows]
        objects = [item for item in objects if id(item) not in edges]
        left = replace(
            original, sheets=[sheet], in_front=0, views=views, objects=objects, saved_views=[], last_view=None
        )
        found.drawing = replace(left, groups=[])
        papers.append(found)
    return itself, papers


def _tree(item):
    yield item
    for child in item.children:
        yield from _tree(child)


def _numbers(original, sheet, view, extent, facing):
    unit = UNITS.get(view.unit or original.unit or sheet.unit, 1)
    own = UNITS.get(original.unit, unit)
    turn = view.turn or facing
    size, origin = view.size, view.origin
    if not size:
        if not extent:
            return None
        corners = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
        low, high = ((*point, 0)[:3] for point in extent)
        points = [tuple((low, high)[pick][axis] for axis, pick in enumerate(corner)) for corner in corners]
        points = [tuple(value * own / unit for value in point) for point in points]
        xs, ys = list(zip(*(turn.point(point) if turn else point for point in points), strict=True))[:2]
        low = min(xs), min(ys)
        size = max(xs) - low[0], max(ys) - low[1]
        corner = tuple(
            a + (b + c) * unit / view.scale / UNITS[sheet.unit]
            for a, b, c in zip(view.corner, origin, low, strict=True)
        )
        origin = tuple(-value for value in low)
    else:
        corner = view.corner
    if min(size) <= 0:
        return None
    paper = tuple(length * unit / view.scale / UNITS[sheet.unit] for length in size)
    box = (-origin[0], -origin[1], size[0] - origin[0], size[1] - origin[1])
    box = tuple(value * unit / own for value in box)
    centre = tuple(at + length / 2 for at, length in zip(corner, paper, strict=True))
    return Window(centre, paper, size[1] * unit / own, box, turn)


def _is_edge(item, views, window):
    """Whether an object is only a line round a window."""
    view = views.get(item.view)
    if not view or view.size or view.turn or view.scale != 1 or len(item.shapes) != 1 or item.children or item.place:
        return False
    (line,) = item.shapes
    if not isinstance(line, Line) or not line.closed or len(line.points) != 4:
        return False
    points = {tuple(at + by for at, by in zip(point, view.origin, strict=False)) for point in line.points}
    near = max(window.size) * 1e-4
    return all(
        any(all(abs(a - b) < near for a, b in zip(point, corner, strict=True)) for point in points)
        for corner in (
            tuple(at + side * length / 2 for at, side, length in zip(window.centre, sides, window.size, strict=True))
            for sides in ((-1, -1), (1, -1), (1, 1), (-1, 1))
        )
    )
