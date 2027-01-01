"""Copies of symbols as groups, for files that have groups but no symbols."""

import itertools
from dataclasses import replace

from oldcad.model.drawing import DEEPEST, Object
from oldcad.model.shapes import Reference

MOST_COPIES = 20000  # objects that the copies of symbols can become before they're left to come apart


def copies_as_groups(original):
    """The drawing with groups in the place of copies of symbols."""
    symbols = {item.id: item for item in original.everything()}
    numbers = itertools.count(max(symbols, default=0) + 1)
    room = MOST_COPIES

    def copied(item, deep):
        nonlocal room
        room -= 1
        return inside(replace(item, id=next(numbers), visible=True, view=None, place=None), deep + 1)

    def inside(item, deep=0):
        children = [copied(child, deep) if deep else inside(child) for child in item.children]
        loose, copies = [], []
        for shape in item.picture:
            target = symbols.get(shape.target) if isinstance(shape, Reference) else None
            if target is None or room <= 0 or deep > DEEPEST:
                loose.append(shape)
                continue
            inner = copied(target, deep)
            inner = inner.children if inner.children and not inner.shapes else [inner]
            layer = item.layer if shape.layer is None else shape.layer
            copies.append(Object(next(numbers), "symbol", layer, name=shape.name, children=inner, place=shape.place))
        if not copies:
            same = all(new is old for new, old in zip(children, item.children, strict=True))
            return item if same else replace(item, children=children)
        if len(copies) == 1 and not loose and not children:
            (copy,) = copies
            place = copy.place.inside(item.place) if item.place else copy.place
            return replace(
                item, name=copy.name, layer=copy.layer, shapes=[], drawn=None, children=copy.children, place=place
            )
        return replace(item, shapes=loose, drawn=None, children=[*children, *copies])

    return replace(original, objects=[inside(item) for item in original.objects])
