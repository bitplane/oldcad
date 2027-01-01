"""Takes one sheet out of a drawing with several, for pictures and for programs that only have one."""

from dataclasses import replace

from oldcad.model.drawing import Note, View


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
    return left, notes


def _shows_the_drawing(original):
    """Whether there's a window on the drawing itself on the sheet in front, if there's anything in that."""
    if any(view.of_drawing and view.open for view in original.views_in_front().values()):
        return True
    return next(iter(original.on(None).walk()), None) is None


def one(original):
    """The drawing with only what shows: the sheet in front or the drawing itself, without the other sheets.

    A drawing that's like that already is given back as it is.
    """
    if not original.sheets or len(original.sheets) == 1 and not original.has_model:
        return original
    if original.front is None:
        objects = _only(original.objects, {None: None})
        saved = [view for view in original.saved_views if _is_plain(view)]
        last = original.last_view
        last = last if last and _is_plain(last) else None
        return replace(original, sheets=[], in_front=0, views={}, objects=objects, saved_views=saved, last_view=last)
    views = {number: replace(view, sheet=0) for number, view in original.views_in_front().items()}
    numbers = {number: number for number in views}
    numbers |= {view.same_as: view.same_as for view in views.values() if view.same_as is not None}
    for number in numbers:
        if number not in views and number in original.views:
            # What it shows is in a view on another sheet.
            views[number] = replace(original.views[number], sheet=0, open=False, of_drawing=False)
    objects = original.objects
    windows = [number for number, view in views.items() if view.of_drawing]
    if windows:
        # The first has the objects, unless it has some of its own, and then they're in one that's closed.
        home = windows[0]
        if any(item.view in windows for item in original.everything()):
            home = max(original.views) + 1
            views[home] = View(open=False)
        for number in windows:
            views[number] = replace(views[number], of_drawing=False, same_as=None if number == home else home)
        numbers[None] = home
        # What's on the paper itself goes over what's in the windows.
        objects = sorted(objects, key=lambda item: item.view is not None)

    def here(view):
        return view and (view.sheet == original.in_front or view.sheet is None and view.view in views)

    last = original.last_view if here(original.last_view) else None
    return replace(
        original,
        sheets=[original.front],
        in_front=0,
        views=views,
        objects=_only(objects, numbers, bool(windows)),
        # How big things are on paper is up to the windows now.
        layers={key: replace(layer, scale=None) for key, layer in original.layers.items()}
        if windows
        else original.layers,
        saved_views=[_on_the_first(view) for view in original.saved_views if here(view)],
        last_view=last and _on_the_first(last),
    )


def _is_plain(view):
    return view.sheet is None and view.view is None


def _on_the_first(view):
    return view if view.sheet is None else replace(view, sheet=0)


def _only(items, numbers, resized=False):
    """The objects that are in some views, with the new numbers of those. None is for the ones that aren't in any."""
    found = []
    for item in items:
        if item.view is not None:
            if item.view in numbers:
                found.append(item)
            continue
        children = _only(item.children, numbers, resized)
        if None not in numbers:
            if children:
                found.append(replace(item, shapes=[], drawn=None, children=children))
            continue
        same = len(children) == len(item.children) and all(
            new is old for new, old in zip(children, item.children, strict=True)
        )
        scale = None if resized else item.scale
        if numbers[None] is None and same and scale == item.scale:
            found.append(item)
        else:
            found.append(replace(item, view=numbers[None], children=children, scale=scale))
    return found
