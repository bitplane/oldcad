"""What DraftChoice's numbers stand for."""

import math

NAME = "DraftChoice"
COLOURS = (
    (0, 0, 0),
    (0, 0, 170),
    (0, 170, 0),
    (0, 170, 170),
    (170, 0, 0),
    (170, 0, 170),
    (170, 85, 0),
    (170, 170, 170),
    (85, 85, 85),
    (85, 85, 255),
    (85, 255, 85),
    (85, 255, 255),
    (255, 85, 85),
    (255, 85, 255),
    (255, 255, 85),
    (255, 255, 255),
)
PAPER = (85, 85, 85)  # the grey that the program draws on
WEIGHTS = (1, 3, 5)  # dots across a line of each width
NO_LINE = 255
# Lengths of dashes and gaps, before they're multiplied by the spacing. A dash of 0 is a dot.
DASHED, HIDDEN, DOTTED = (0.5, 0.25), (0.25, 0.125), (0, 0.25)
CENTRE, PHANTOM = (1.25, 0.25, 0.25, 0.25), (1.25, 0.25, 0.25, 0.25, 0.25, 0.25)
DASH_DOT, BORDER = (0.5, 0.25, 0, 0.25), (0.5, 0.25, 0.5, 0.25, 0, 0.25)
DIVIDE, FENCE_2 = (0.5, 0.25, 0, 0.25, 0, 0.25), (1, 0.25, 0.5, 0.25)
STYLES = ((), DASHED, HIDDEN, CENTRE, PHANTOM, DOTTED, DASH_DOT, BORDER, DIVIDE, (), (), (), (), FENCE_2)
STYLE_NAMES = {9: "cross", 10: "double slash", 11: "slash", 12: "fence", 13: "fence 2"}  # with marks along them
OLD_STYLES = ((), (1, 1), (1, 0.45, 0.1, 0.45), (2, 1.15, 0.1, 0.75), (), ())
OLD_STYLE_NAMES = {4: "cross", 5: "double slash"}
OLD_HIDDEN = 6  # a style that doesn't show

SOLID = 2
SEE_THROUGH = 128
PATTERNS = {
    1: "blank",
    3: "horizontal",
    4: "vertical",
    5: "cross",
    6: "right",
    7: "slash",
    8: "stitch",
    9: "waffle",
    10: "check",
}
GREYS = {
    number: share / 100 for number, share in zip(range(11, 21), (3, 6, 13, 25, 38, 50, 63, 75, 88, 93), strict=True)
}
PATTERNS |= {number: f"{share * 100:.0f}% grey" for number, share in GREYS.items()}
PATTERNS |= dict(
    enumerate(
        [
            "dash",
            "brick",
            "diamond",
            "plus",
            "box",
            "grid 1",
            "grid 2",
            "honeycomb",
            "wave 1",
            "wave 2",
            "weave",
            "cross 2",
            "dolomite",
            "horizontal 1",
            "horizontal 2",
            "honeycomb 2",
            "web",
            "dolomite 2",
            "double slash 2",
            "slash 1",
            "check 1",
            "square",
            "weave 1",
            "cross weave",
            "waves",
            "dots",
        ],
        21,
    )
)
HATCH_SOLID = 66
SPACING = 3  # millimetres on paper between the lines of a hatch
_LEVEL, _UP, _RISING, _FALLING = 0, math.pi / 2, math.pi / 4, -math.pi / 4
_SLOPING = SPACING * math.sqrt(0.5)
# The lines of each hatch. The rest of the names only have something plain in place of theirs.
HATCHES = {
    67: ("horizontal hatch", ((_LEVEL, SPACING),)),
    68: ("vertical hatch", ((_UP, SPACING),)),
    69: ("cross hatch", ((_RISING, _SLOPING), (_FALLING, _SLOPING))),
    70: ("slash hatch", ((_FALLING, _SLOPING),)),
    71: ("backslash hatch", ((_RISING, _SLOPING),)),
}
HATCHES |= {
    number: (f"{name} hatch", ((_LEVEL, SPACING), (_UP, SPACING)))
    for number, name in enumerate(["parquet", "Flemish", "plus", "diamond", "box", "brick", "double slash", "grid"], 72)
}
KNOWN_LINES = {67, 68, 69, 70, 71}

UNITS = {
    1: ("mm", "MM", 0.001),
    2: ("m", "M", 1),
    3: ("km", "KM", 1000),
    4: ("in", "IN", 0.0254),
    5: ("ft", "", 0.3048),  # with inches
    6: ("ft", "FT", 0.3048),
    7: ("yd", "YD", 0.9144),
    8: ("mi", "MI", 1609.344),
}
ARROWS = ("notch", "delta", "wire", "half", "slash")
# How far some letters move the text on, in its widths. The others are near enough to one size.
LETTERS = {**dict.fromkeys("0123456789.", 0.645), "'": 0.349, '"': 0.533, "-": 0.528, " ": 0.683, "/": 0.586}
OTHER_LETTERS = 0.85
CAPITALS = 0.75  # of the height of text
BASELINE = 0.2145
LETTER_WIDTH = 0.6  # how much of a text's width a letter takes


def length_of(text):
    """How long a text is, in its widths."""
    return sum(LETTERS.get(letter, OTHER_LETTERS) for letter in text)
