"""The sheets that FastCAD puts its prints together on. Each window on one shows a drawing from a file."""

import math
from dataclasses import replace

from oldcad.errors import FormatError
from oldcad.formats.fastcad import document as raw
from oldcad.model import drawing
from oldcad.model.shapes import Line, Pen, Reference

HEAD, WINDOW = 105, 362  # bytes
NAME, COUNT = slice(2, 33), 103
DIRECTION, SIZE = 38, 42  # of the paper, as Windows has them for a printer
SIDEWAYS = 2
TENTHS = 10  # of a millimetre
EVERYTHING, NAMED, ON_SCREEN = range(3)  # what of the drawing a window shows
FITTED = 0
FRAMED = 1
VIEW, FILE = slice(38, 70), slice(70, 330)


def add(new, entity, numbers, read):
    """Add a sheet to a drawing. `read` gives the drawing that's in a file, or None if it isn't there."""
    data = entity.body
    (direction,), (long, wide) = raw.numbers("H", data, DIRECTION), raw.numbers("2H", data, SIZE)
    (count,) = raw.numbers("H", data, COUNT)
    if not long or not wide:
        raise FormatError("A sheet has no size")
    size = (long / TENTHS, wide / TENTHS) if direction == SIDEWAYS else (wide / TENTHS, long / TENTHS)
    place = len(new.sheets)
    new.sheets.append(drawing.Sheet(raw.string(data[NAME]), size, "mm"))
    frames = []
    for start in range(HEAD, HEAD + count * WINDOW, WINDOW):
        _, left, low, right, high, shows, scaling = raw.numbers("I4f2I", data, start)
        on_paper, in_drawing = raw.numbers("2f", data, start + 28)
        (flags,) = raw.numbers("H", data, start + 36)
        if not (left < right and low < high):
            continue
        name = raw.string(data[start:][FILE]).lstrip("$")
        other = read(name)
        box = _shown(other, shows, raw.string(data[start:][VIEW])) if other else None
        scale = None if scaling == FITTED else in_drawing / on_paper if on_paper else 0
        window = drawing.View(size=(right - left, high - low), unit="mm", corner=(left, low), sheet=place, open=False)
        if box:
            _look_at(new, window, other, box, scale, numbers)
        else:
            what = "there's nothing there" if other else "that's in another file"
            new.note(f"view-lost: What a window on the paper shows isn't drawn, as {what}")
        new.views[max(new.views, default=0) + 1] = window
        if flags & FRAMED:
            frames.append(Line([(left, low), (right, low), (right, high), (left, high)], Pen(), True))
    paper = max(new.views, default=0) + 1
    new.views[paper] = drawing.View(unit="mm", sheet=place)
    if frames:
        new.objects.append(drawing.Object(next(numbers), "frame", view=paper, shapes=frames))


def _shown(other, shows, name):
    """The part of a drawing that a window shows."""
    if shows == NAMED:
        return next((view.box for view in reversed(other.saved_views) if view.name.lower() == name.lower()), None)
    if shows == ON_SCREEN:
        return other.last_view and other.last_view.box
    corners = other.extent() if shows == EVERYTHING else None
    return corners and (*corners[0][:2], *corners[1][:2])


def _look_at(new, window, other, box, scale, numbers):
    """Point a window at a part of a drawing, which goes in the middle. Without a scale it's as big as fits."""
    left, low, right, high = box
    size, paper = drawing.UNITS.get(other.unit, drawing.UNITS["in"]), window.size
    if scale is None:
        scale = max(length * size / room for length, room in zip((right - left, high - low), paper, strict=True))
    if not 0 < scale < math.inf:
        return
    window.unit, window.scale, window.ratio = other.unit, scale, scale
    window.size = tuple(length * scale / size for length in paper)
    window.origin = tuple(
        room / 2 - middle for room, middle in zip(window.size, ((left + right) / 2, (low + high) / 2), strict=True)
    )
    window.open = True
    if _looks(new) == _looks(other):
        window.of_drawing = True  # as it was made from this one, before that got another name
    else:
        _put_in(new, max(new.views, default=0) + 1, other, numbers)


def _looks(one):
    objects = [item for item in one.objects if item.view is None]
    return one.unit, [(item.word, item.shapes, item.children) for item in objects if item.picture or item.children]


def _put_in(new, view, other, numbers):
    """Put what's in another drawing into a view of this one."""
    layers, known = {}, {layer.name.lower(): number for number, layer in new.layers.items()}
    for number, layer in other.layers.items():
        if layer.name.lower() not in known:
            known[layer.name.lower()] = free = max(new.layers, default=0) + 1
            new.layers[free] = replace(layer, number=free)
        layers[number] = known[layer.name.lower()]
    symbols = {symbol.id: next(numbers) for symbol in other.symbols}

    def copy(item):
        shapes = [
            replace(shape, target=symbols.get(shape.target)) if isinstance(shape, Reference) else shape
            for shape in item.picture
        ]
        return replace(
            item,
            id=symbols.get(item.id) or next(numbers),
            layer=layers.get(item.layer),
            shapes=shapes,
            drawn=None,
            children=[copy(child) for child in item.children],
            source=None,
        )

    new.symbols += [copy(symbol) for symbol in other.symbols]
    new.objects += [replace(copy(item), view=view) for item in other.objects if item.view is None]
