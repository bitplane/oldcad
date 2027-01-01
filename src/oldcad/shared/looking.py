"""Which part of a drawing to show in a picture, and from where."""

import math
from dataclasses import dataclass, replace

from oldcad.errors import CannotWrite
from oldcad.model.drawing import UNITS, SavedView
from oldcad.model.shapes import Place
from oldcad.shared.facing import has_depth, seen_from

WORDS = "sheet", "all", "last"


@dataclass
class Aim:
    """What to show. Without a box, it's the sheet if that's asked for, or else everything."""

    view: SavedView | None = None
    sheet: bool = False

    @property
    def box(self):
        return self.view and self.view.box

    @property
    def turn(self):
        return self.view and self.view.turn


def add(drawing, name, box, last=False, **more):
    """Keep a view that a file has, unless its box makes no sense."""
    if box is not None and not _sane(box):
        return None
    view = SavedView(name, box and tuple(box), **more)
    if last:
        drawing.last_view = view
    else:
        drawing.saved_views.append(view)
    return view


def camera(drawing, name, eye, look, angle, last=False):
    """Keep what a camera sees, given where it is, what it points at and how wide it sees, in degrees."""
    if not all(map(math.isfinite, (*eye, *look, angle))) or not 0 < angle < 180:
        return None
    turn = seen_from(eye, look)
    wide = 2 * math.dist(eye, look) * math.tan(math.radians(angle) / 2)
    return add(drawing, name, round_middle((0, 0), (wide, wide * 3 / 4)), last, turn=turn) if turn else None


def round_middle(middle, size):
    """A box from its middle, width and height."""
    (x, y), (wide, high) = middle[:2], size
    return x - wide / 2, y - high / 2, x + wide / 2, y + high / 2


def _sane(box):
    return len(box) == 4 and all(map(math.isfinite, box)) and box[0] < box[2] and box[1] < box[3]


def at(drawing, show):
    """The drawing with only what `show` lets be seen, and an `Aim`, or None for the usual look."""
    if show is None:
        return drawing, None
    if isinstance(show, str):
        word = show.strip().lower()
        if word == "sheet" and not drawing.sheet:
            raise CannotWrite("The drawing has no sheet to show")
        if word == "last" and not drawing.last_view:
            raise CannotWrite("The file doesn't say what was on the screen when it was saved")
        if word in ("sheet", "all"):
            return drawing, Aim(sheet=word == "sheet")
        if word == "last":
            return _through(drawing, drawing.last_view)
        return _named(drawing, show)
    if isinstance(show, SavedView):
        return _through(drawing, show)
    box = tuple(show)
    if not _sane(box):
        raise CannotWrite("What to show has to be its left, bottom, right and top")
    number = next(iter(drawing.views)) if len(drawing.views) == 1 else None
    return drawing, Aim(SavedView(box=box, view=number, on_sheet=len(drawing.views) > 1 and bool(drawing.sheet)))


def names(drawing):
    """What the views that can be asked for are called."""
    found = [view.name for view in (*drawing.views.values(), *drawing.saved_views) if view.name]
    return list(dict.fromkeys(found))


def _named(drawing, name):
    wanted = name.strip().casefold()
    for view in drawing.saved_views:
        if view.name.strip().casefold() == wanted:
            return _through(drawing, view)
    for number, view in drawing.views.items():
        if view.name.strip().casefold() == wanted:
            views = {key: replace(other, open=key == number) for key, other in drawing.views.items()}
            inside = {number, view.same_as} - {None}
            objects = [part for item in drawing.objects if (part := _only(item, inside))]
            drawing, box = replace(drawing, views=views, objects=objects), None
            if view.size:
                left, low = (-start for start in view.origin)
                box = left, low, left + view.size[0], low + view.size[1]
            return drawing, Aim(SavedView(view.name, box, view=number))
    there = names(drawing)
    has = f"It has {', '.join(there)}" if there else "It has none with a name"
    raise CannotWrite(f"The drawing has no view called {name}. {has}")


def _only(item, views):
    """An object without what isn't in some views, or None if nothing of it is."""
    if item.view is not None:
        return item if item.view in views else None
    children = [part for child in item.children if (part := _only(child, views))]
    return replace(item, shapes=[], drawn=None, children=children) if children else None


def _through(drawing, view):
    """The drawing turned the way that a view looks at it."""
    view = replace(view, turn=way_of(drawing, view))
    if view.turn and drawing.views:
        turned = {
            key: replace(other, turn=view.turn) if view.view in (None, key) else other
            for key, other in drawing.views.items()
        }
        drawing = replace(drawing, views=turned)
    return drawing, Aim(view)


def way_of(drawing, view):
    """Which way a view looks at something with depth, or None if it doesn't matter."""
    window = drawing.views.get(view.view)
    if view.turn or window and window.turn or not view.box:
        return view.turn
    return Place() if any(map(has_depth, drawing.walk())) else None


def on_paper(drawing, view):
    """The box of a view on paper, in millimetres, for a drawing whose views have places there."""
    if view.on_sheet:
        sheet = UNITS[drawing.sheet.unit] if drawing.sheet else 1
        return tuple(length * sheet for length in view.box)
    window = drawing.views.get(view.view)
    zoom = UNITS.get(window and window.unit or drawing.unit, 1)
    scales = [layer.scale for layer in drawing.layers.values() if layer.scale]
    if window is None:
        return tuple(length * zoom / (scales[0] if scales else 1) for length in view.box)
    sheet = UNITS[drawing.sheet.unit] if drawing.sheet else 1
    zoom /= window.scale or 1
    places = zip(view.box, (*window.origin, *window.origin), (*window.corner, *window.corner), strict=True)
    return tuple((length + start) * zoom + corner * sheet for length, start, corner in places)


def at_size(drawing, view):
    """The same for a drawing that `simplify` made: it's on paper if its views are on a sheet, or else at its real size."""
    if drawing.sheet and drawing.views:
        return on_paper(drawing, view)
    if view.on_sheet:
        scale = next((layer.scale for layer in drawing.layers.values() if layer.scale), 1)
        return tuple(length * scale for length in on_paper(drawing, view))
    window = drawing.views.get(view.view)
    return tuple(length * UNITS.get(window and window.unit or drawing.unit, 1) for length in view.box)
