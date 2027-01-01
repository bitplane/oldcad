"""Puts the objects of a drawing in the order that they're seen, if its layers or colours decide that."""

from dataclasses import replace

from oldcad.model.shapes import BY_LAYER


def in_order(original):
    """The same drawing for a format that draws the objects one after the other.

    An object whose shapes belong at different heights, such as a road with the edges under the filling, comes
    apart. Copies of symbols and groups stay whole, at the height of whatever in them is the highest, and the shapes
    of a symbol are in order too.
    """
    if not original.layer_order and not original.colour_order:
        return original
    layers = {number: place for place, number in enumerate(original.layer_order)}
    colours = {number: place for place, number in enumerate(original.colour_order)}
    symbols = {symbol.id: symbol for symbol in original.symbols}

    def height(shape, layer, outer=BY_LAYER, deep=0):
        target = symbols.get(getattr(shape, "target", None))
        if target and deep < 10:
            return max(heights(target, layer, shape.colour, deep + 1), default=(-1, -1))
        look = getattr(shape, "fill", None) or getattr(shape, "pen", None)
        colour = look.colour if look else outer
        colour = outer if colour.by == "symbol" else colour
        if colour.by and layer in original.layers:
            colour = original.layers[layer].colour
        return layers.get(layer, -1), colours.get(colour.number, -1)

    def heights(item, layer=None, outer=BY_LAYER, deep=0):
        layer = layer if item.layer is None else item.layer
        found = [height(shape, layer if shape.layer is None else shape.layer, outer, deep) for shape in item.picture]
        for child in item.children:
            found += heights(child, layer, outer, deep)
        return found

    free = max((item.id for item in original.everything()), default=0) + 1
    placed = []
    for item in original.objects:
        found = heights(item)
        if len(set(found)) < 2 or item.children:
            placed.append((max(found, default=(-1, -1)), item))
            continue
        for number, one in enumerate(sorted(set(found))):
            shapes = [shape for shape, place in zip(item.picture, found, strict=True) if place == one]
            part = replace(item, shapes=shapes, drawn=None, exact=False, worked_out=False)
            placed.append((one, replace(part, id=free) if number else part))
            free += bool(number)
    objects = [item for _, item in sorted(placed, key=lambda pair: pair[0])]
    sorted_symbols = [_sorted(symbol, heights(symbol)) for symbol in original.symbols]
    return replace(original, objects=objects, symbols=sorted_symbols, layer_order=[], colour_order=[])


def _sorted(symbol, heights):
    """A symbol with its own shapes in order."""
    if len(set(heights)) < 2 or symbol.children:
        return symbol
    found = sorted(zip(heights, range(len(heights)), strict=True))
    return replace(symbol, shapes=[symbol.picture[number] for _, number in found], drawn=None)
