"""Drawings in black and white, for programs that only have those."""

from dataclasses import replace

from oldcad.shapes import Colour, Reference

PALETTE = WHITE, BLACK = (255, 255, 255), (0, 0, 0)
PAPER, INK = (Colour(number, rgb) for number, rgb in enumerate(PALETTE))


def is_plain(fill):
    """Whether a fill is all one colour."""
    return not (fill.dots or fill.lines or fill.marks or fill.shade or fill.pattern or fill.cover < 1)


def in_ink(original, greys, same=()):
    """A drawing in black and white, and whether it had any colours.

    The greys are the fills to use for the lighter colours. The objects with the numbers in `same` are left alone.
    """
    coloured = False

    def ink(colour, layer=None):
        nonlocal coloured
        rgb = original.rgb(colour, layer)
        if rgb is not None and tuple(rgb) == tuple(original.paper):
            return PAPER
        coloured |= rgb is not None and tuple(rgb) != BLACK and original.paper == WHITE
        return INK

    def filled(fill, layer):
        colour, back = ink(fill.colour, layer), fill.back and ink(fill.back, layer)
        rgb = original.rgb(fill.colour, layer)
        if colour == INK and is_plain(fill) and rgb and any(rgb) and tuple(original.paper) == WHITE:
            # A light colour is a light pattern.
            red, green, blue = rgb
            dark = 1 - (0.3 * red + 0.59 * green + 0.11 * blue) / 255
            return min(greys, key=lambda grey: abs(grey.cover - dark))
        if back == colour:
            back = PAPER if colour == INK else INK
        return replace(fill, colour=colour, back=back)

    def changed(shape, layer):
        layer = layer if shape.layer is None else shape.layer
        looks = {}
        if getattr(shape, "pen", None):
            looks["pen"] = replace(shape.pen, colour=ink(shape.pen.colour, layer))
        if getattr(shape, "fill", None):
            looks["fill"] = filled(shape.fill, layer)
        if isinstance(shape, Reference):
            looks["colour"] = INK
        return replace(shape, **looks)

    def inside(item, layer=None):
        if item.id in same:
            return item
        layer = layer if item.layer is None else item.layer
        drawn = item.drawn and [changed(shape, layer) for shape in item.drawn]
        shapes = [changed(shape, layer) for shape in item.shapes]
        return replace(item, shapes=shapes, drawn=drawn, children=[inside(child, layer) for child in item.children])

    objects = [inside(item) for item in original.objects]
    symbols = [inside(item) for item in original.symbols]
    layers = {number: replace(layer, colour=INK) for number, layer in original.layers.items()}
    plain = replace(original, objects=objects, symbols=symbols, layers=layers)
    return replace(plain, paper=WHITE, palette=PALETTE), coloured
