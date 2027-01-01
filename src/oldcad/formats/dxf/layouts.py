"""The sheets of paper in a DXF, and the windows on them.

Until R13 there's only one sheet, whose entities have a 67. From R2000 on there can be any number. The `LAYOUT`s say
how big they are, and what's on each is in a block. But what's on the one that was open last is with the rest.
"""

import math
from dataclasses import dataclass, field

from oldcad.formats.dxf.document import Entity, real
from oldcad.shared.facing import from_direction

MODEL, PAPER = ("*MODEL_SPACE", "$MODEL_SPACE"), ("*PAPER_SPACE", "$PAPER_SPACE")
OFF = 0x20000
INCH = 25.4
SIDEWAYS = 1, 3  # quarters of a turn


@dataclass
class Layout:
    name: str
    about: Entity | None  # which says how big it is
    entities: list = field(default_factory=list)
    active: bool = True


@dataclass
class Window:
    entity: Entity
    centre: tuple
    size: tuple
    shown: float  # the height of what it shows
    middle: tuple
    turn: object
    open: bool = True
    itself: bool = False  # it's the paper, and not a window on it


def layouts(document, on_paper):
    """Every sheet with something on it, in their order."""
    blocks = {block.text(2).upper(): block.parts for block in document.blocks}
    active = [*on_paper, *(part for name in PAPER for part in blocks.get(name, ()))]
    found = []
    for entity in document.layouts:
        about = _own_part(entity)
        name = document.records.get(about.text(330).upper(), "").upper()
        if name in MODEL:
            continue
        if name in PAPER:
            found.append(Layout(about.text(1), about, active))
        elif name:
            found.append(Layout(about.text(1), about, blocks.get(name, []), False))
    found.sort(key=lambda layout: layout.about.whole(71))
    if not any(layout.active for layout in found):
        found.insert(0, Layout("", None, active))
    return [layout for layout in found if any(not _is_itself(part, layout) for part in layout.entities)]


def _own_part(entity):
    """What a layout says itself, after how it's plotted. A few of the codes are in both."""
    place = next((at for at, tag in enumerate(entity.tags) if tag[0] == 100 and tag[1].strip() == "AcDbLayout"), 0)
    plot = [(code + 1000, value) for code, value in entity.tags[:place]]
    return Entity(entity.kind, entity.tags[place:] + plot)


def _is_itself(entity, layout):
    window = window_of(entity, layout)
    return window is not None and window.itself


def window_of(entity, layout):
    """What a VIEWPORT says, or None if it's something else or makes no sense."""
    if entity.kind != "VIEWPORT":
        return None
    first = next(part for part in layout.entities if part.kind == "VIEWPORT")
    numbered = any(part.whole(69) == 1 for part in layout.entities if part.kind == "VIEWPORT")
    itself = entity.whole(69) == 1 if numbered else entity is first
    size = entity.number(40), entity.number(41)
    if entity.has(45):
        shown, middle, twist = entity.number(45), entity.point(12)[:2], math.radians(entity.number(51))
        target, towards = entity.point(17), entity.point(16, (0.0, 0.0, 1.0))
    else:
        place = next((at for at, tag in enumerate(entity.tags) if tag[0] == 1000 and tag[1].strip() == "MVIEW"), None)
        own = entity.tags[place:] if place is not None else []
        numbers = [real(value) for code, value in own if code == 1040]
        points = Entity("", own).points(1010)
        if len(numbers) < 4 or len(points) < 2:
            return Window(entity, (0, 0), size, 0, (0, 0), None, False, itself)
        # The twist is in radians here, unlike everywhere else.
        (target, towards), (twist, shown, *middle) = points[:2], numbers[:4]
    opened = not entity.whole(90) & OFF if entity.has(90) else entity.whole(68, 1) != 0
    turn = from_direction(towards if any(towards) else (0, 0, 1), twist, target)
    good = all(length > 0 for length in (*size, shown))
    return Window(entity, entity.point(10)[:2], size, shown, tuple(middle), turn, opened and good, itself)


def paper_of(document, layout):
    """The left and bottom of a sheet, its size and its unit, which is empty if the file doesn't say."""
    about = layout.about
    if about:
        unit = "in" if about.whole(1072) == 0 else "mm"
        size = tuple(about.number(code) / (INCH if unit == "in" else 1) for code in (1044, 1045))
        size = size[::-1] if about.whole(1073) in SIDEWAYS else size
        low, high = about.point(10)[:2], about.point(11)[:2]
        limits = tuple(b - a for a, b in zip(low, high, strict=True))
        if min(size) <= 0:
            return (low, limits, unit) if min(limits) > 0 else (*_round(layout), unit)
        if not all(math.isclose(a, b, rel_tol=0.01) for a, b in zip(limits, size, strict=True)):
            edges = (about.number(code) / (INCH if unit == "in" else 1) for code in (1040, 1041))
            low = tuple(-edge for edge in edges)
        return low, size, unit
    for names in (("$PLIMMIN", "$PLIMMAX"), ("$LIMMIN", "$LIMMAX")):
        low, high = (tuple(real(document.setting(name, code, 0)) for code in (10, 20)) for name in names)
        size = tuple(b - a for a, b in zip(low, high, strict=True))
        if min(size) > 0 and _holds(layout, low, high):
            return low, size, ""
    return *_round(layout), ""


def _holds(layout, low, high):
    windows = [found for part in layout.entities if (found := window_of(part, layout)) and not found.itself]
    return all(a <= middle <= b for found in windows for a, middle, b in zip(low, found.centre, high, strict=True))


def _round(layout):
    """The corner and size of what the window for the paper itself shows."""
    for part in layout.entities:
        found = window_of(part, layout)
        if found and found.itself and min(found.size) > 0:
            return tuple(at - length / 2 for at, length in zip(found.centre, found.size, strict=True)), found.size
    return (0.0, 0.0), (12.0, 9.0)
