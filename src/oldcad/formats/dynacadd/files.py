"""Finds out which of DynaCADD's files something is, and puts together the ones that belong to each other.

A part has a file with what's in space, such as `HOUSE.PRT`, and a folder with the same name. Each drawing of it has two
files in there: what's flat in `SHEET.DPT`, and everything about the sheet in `SHEET.DWG`.
"""

from dataclasses import replace

from oldcad.errors import FormatError, UnknownFormat
from oldcad.formats.dynacadd import document as raw
from oldcad.formats.dynacadd import exchange, settings
from oldcad.formats.dynacadd.convert import Part, usual_colours
from oldcad.shared.beside import nothing

EXCHANGE, FLAT, MODEL, FIGURE = "def", "dpt", "prt", "fig"


def accepts(data):
    return raw.accepts(data) or exchange.accepts(data) or settings.is_settings(data)


def moved(entity, across, up):
    """A flat object somewhere else."""
    if not across and not up:
        return entity
    numbers = list(entity.numbers)
    places = len(numbers) if entity.kind in (raw.LINE, raw.SOLID, *raw.CURVES) else 2
    for place in range(0, places, 2):
        numbers[place] = raw.clean(numbers[place] + across)
        numbers[place + 1] = raw.clean(numbers[place + 1] + up)
    return replace(entity, numbers=tuple(numbers))


def load(data, tolerant=False, beside=nothing):
    """Everything about a drawing, from any of its files."""
    if exchange.accepts(data):
        return _from_exchange(data, tolerant)
    sheet = None
    if settings.is_settings(data):
        sheet, data = data, beside("*.dpt")
        if data is None:
            raise UnknownFormat("It's only the sheet of a DynaCADD drawing, whose .DPT isn't beside it")
        if not raw.accepts(data):
            raise FormatError("The .DPT beside it isn't from DynaCADD 2")
    found = raw.Objects.parse(data, tolerant=tolerant)
    solid = any(entity.in_space for entity in found.entities)
    sheet = sheet or (None if solid else beside("*.dwg"))
    new = Part(amiga=found.layout is raw.AMIGA, files={"data": data})
    if sheet is None or not settings.is_settings(sheet):
        new.missing = not solid and bool(found.entities)
        new.document = found
        new.kind = MODEL if solid or not found.entities else FIGURE
        new.solid = [entity for entity in found.entities if entity.in_space]
        new.flat = [entity for entity in found.entities if not entity.in_space]
        new.paper, new.problem = False, found.problem
        new.settings.colours = usual_colours(new.amiga)
        return new
    plan = new.settings = settings.read(sheet)
    found = raw.Objects.parse(data, plan.inch, tolerant)
    new.kind, new.document, new.problem = FLAT, found, found.problem
    new.files["sheet"] = sheet
    x, y = plan.origin
    new.flat = [moved(entity, -x, -y) for entity in found.entities if not entity.in_space]
    new.solid = [entity for entity in found.entities if entity.in_space]
    plan.windows = [window and _from_origin(window, x, y) for window in plan.windows]
    plan.images = [(index, name, _moved(box, -x, -y)) for index, name, box in plan.images]
    if not plan.colours:
        plan.colours = usual_colours(new.amiga)
    model = beside("../*.prt")
    if model and raw.accepts(model):
        model = raw.Objects.parse(model, plan.inch, tolerant=True)
        new.solid += [entity for entity in model.entities if entity.in_space]
        new.problem = new.problem or model.problem
    return new


def _moved(box, across, up):
    return tuple(raw.clean(value + by) for value, by in zip(box, (across, up) * 2, strict=False))


def _from_origin(window, x, y):
    return replace(
        window,
        box=_moved(window.box, -x, -y),
        origin=_moved(window.origin, -x, -y),
        scroll=_moved(window.scroll, -x, -y),
    )


def from_corner(plan):
    """The settings with their places from the corner of the sheet, as a `.DWG` has them."""
    x, y = plan.origin
    return replace(
        plan,
        windows=[window and _from_origin(window, -x, -y) for window in plan.windows],
        images=[(index, name, _moved(box, x, y)) for index, name, box in plan.images],
    )


def _from_exchange(data, tolerant):
    found = exchange.Exchange.parse(data, tolerant)
    new = Part(found.settings, amiga=found.encoding != "atarist", document=found, files={"data": data})
    new.kind, new.problem = EXCHANGE, found.problem
    new.flat = [entity for entity in found.entities if not entity.in_space]
    new.solid = [entity for entity in found.entities if entity.in_space]
    return new
