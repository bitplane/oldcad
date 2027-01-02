"""Turns a drawing black and white, for the Atari's programs that have nothing else."""

from dataclasses import replace

from oldcad.model.shapes import Colour, Reference
from oldcad.shared import atari
from oldcad.shared.ruling import is_ruled

PALETTE = atari.WHITE, atari.BLACK
PAPER, INK = (Colour(number, rgb) for number, rgb in enumerate(PALETTE))
GREYS = [atari.fill(atari.PATTERN, style, INK, PAPER) for style in range(1, 9)]  # the ones that are only even dots


def is_plain(fill):
    """Whether it's one colour all over."""
    return not (fill.dots or is_ruled(fill) or fill.shade or fill.pattern or fill.cover < 1)


def in_black_and_white(original, same=()):
    """The drawing in black on white, and whether it had any colours. The objects with the numbers in `same` stay."""
    coloured = False

    def ink(colour, layer=None):
        nonlocal coloured
        rgb = original.rgb(colour, layer)
        if rgb is not None and tuple(rgb) == tuple(original.paper):
            return PAPER
        coloured |= rgb is not None and tuple(rgb) != atari.BLACK and tuple(original.paper) == atari.WHITE
        return INK

    def filled(fill, layer):
        colour, back = ink(fill.colour, layer), fill.back and ink(fill.back, layer)
        rgb = original.rgb(fill.colour, layer)
        if colour == INK and is_plain(fill) and rgb and any(rgb) and tuple(original.paper) == atari.WHITE:
            # A light colour is a light pattern.
            red, green, blue = rgb
            dark = 1 - (0.3 * red + 0.59 * green + 0.11 * blue) / 255
            return min(GREYS, key=lambda grey: abs(grey.cover - dark))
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
    return replace(plain, paper=atari.WHITE, palette=PALETTE), coloured
