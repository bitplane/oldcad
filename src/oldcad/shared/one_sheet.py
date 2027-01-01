"""What a program that only has one sheet gets of a drawing with several, and what it has to be told about the rest."""

from oldcad.errors import FormatError
from oldcad.model.drawing import UNITS, Note
from oldcad.model.shapes import Arc, Ellipse, Place
from oldcad.shared import curves
from oldcad.shared.extent import points_of, settled
from oldcad.shared.sheets import one

SLACK = 0.01  # of a window, that something can go past its edge


def for_one(original, program):
    """What a program that only has one sheet gets, and notes on what it doesn't."""
    if original.front and original.has_model and not _shows_the_drawing(original):
        original = original.on(None)  # as the paper has nothing of it
    left, notes = one(original), []
    if left is original:
        return original, notes
    if original.front is None:
        notes.append(Note("sheet-lost: Its sheets were left out, and it's the drawing itself", len(original.sheets)))
    elif len(original.sheets) > 1:
        text = f"sheet-lost: {program} only has one sheet, so the others were left out"
        notes.append(Note(text, len(original.sheets) - 1))
    if original.front and (count := _not_in_a_window(original)):
        notes.append(
            Note("place-lost: The sheet's windows don't show all of the drawing, so the rest was left out", count)
        )
    return left, notes


def _shows_the_drawing(original):
    """Whether there's a window on the drawing itself on the sheet in front."""
    return any(view.of_drawing and view.open for view in original.views_in_front().values())


def shows_little(original):
    """Whether the windows of the sheet in front show less than half of what's in the drawing itself."""
    try:
        there = _in_windows(original)
    except FormatError:  # as there's too much in it
        return False
    return bool(there) and 2 * sum(some for some, _ in there) < len(there)


def _not_in_a_window(original):
    """How many objects of the drawing itself aren't wholly in any of the windows of the sheet in front."""
    return sum(not every for _, every in _in_windows(original))


def _in_windows(original):
    """For each object of the drawing itself, whether some of it is in one of the windows of the sheet in front, and all.

    It's empty if there's no such window, or one without edges.
    """
    views = [view for view in original.views_in_front().values() if view.of_drawing and view.open]
    if not views or any(view.size is None for view in views):
        return []
    seen = list(original.on(None).walk())
    objects = {}
    for found, shape in zip(seen, settled(original, seen), strict=True):
        round_one = isinstance(shape, (Arc, Ellipse))
        size = (shape.radius if isinstance(shape, Arc) else max(map(abs, shape.radii))) if round_one else 0
        points = curves.flatten(shape, size / 100) if size else points_of(shape)
        objects.setdefault(found.object.id, []).extend(points)
    found = []
    for points in filter(None, objects.values()):
        each = [_in_window(view, points, original.unit) for view in views]
        found.append((any(some for some, _ in each), any(every for _, every in each)))
    return found


def _in_window(view, points, unit):
    """Whether some of what has these points is in a window, going by the box round it, and whether all of it is."""
    turn, size = view.turn or Place(), 1
    if unit and view.unit:
        size = UNITS[unit] / UNITS[view.unit]
    some = every = True
    places = [turn.point(point)[:2] for point in points]
    for values, start, long in zip(zip(*places, strict=True), view.origin, view.size, strict=True):
        low, high = min(values) * size + start, max(values) * size + start
        some = some and low <= long and high >= 0
        every = every and low >= -SLACK * long and high <= long * (1 + SLACK)
    return some, every
