"""What DraftChoice's numbers stand for."""

import math

from oldcad.shared.ruling import Mark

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
# The dots of the patterns that are in our test drawings, traced from the screen. The other two are only grey.
DOTS = {
    3: "00ff000000ff0000",
    4: "2222222222222222",
    5: "0c0c1221c0c02112",
    6: "4488112244881122",
    7: "0804020180402010",
    8: "0800800102442010",
    9: "0018181818f9f900",
    10: "7887877878878778",
    11: "0000010000001000",
    12: "0001001000040040",
    13: "4001100440011004",
    14: "8822882288228822",
    15: "8855225588552255",
    16: "aa66aa66aa66aa66",
    17: "77aaddaa77aaddaa",
    18: "77dd77dd77dd77dd",
    19: "bffeeffbbffeeffb",
    20: "fffffeffffffefff",
    21: "0087000000780000",
    22: "1010ff020202ff10",
    23: "0040e0f1fbf1e040",
    24: "00008080e3808000",
    25: "00f71414141414f7",
    26: "ff444444ff444444",
    27: "80808080ff808080",
    28: "11ff444444ff1111",
    29: "a044440a0a1111a0",
    30: "00040a11a0400000",
    31: "0330b7b730037b7b",
    32: "0814224180412214",
    33: "0000ff018040ff00",
    34: "00ffff0000000000",
    35: "00ffffffff000000",
    36: "1111aa444444aa11",
    37: "80808041221c2241",
    38: "01ff010204ff4080",
    39: "2448902142840912",
    41: "7887878787787878",
    42: "000000e3e3e3e3e3",
    44: "0488402010880102",
    45: "000c12e100c0211e",
    46: "0000838300003838",
}
DOTS = {number: tuple(bytes.fromhex(rows)) for number, rows in DOTS.items()}

HATCH_SOLID = 66
STEP = 25.4 / 8  # millimetres on paper that the size of dashes and hatches starts as
SPACING = STEP / 2  # between the lines of a hatch on the screen. Plots have them twice as far apart
_LEVEL, _UP, _RISING, _FALLING = 0, math.pi / 2, math.pi / 4, -math.pi / 4


def _marks(*marks):
    """Some short lines, given in spacings."""
    return tuple(Mark(*(tuple(value * SPACING for value in pair) for pair in mark)) for mark in marks)


def _flemish():
    """Long and short bricks in turn, with a gap between them."""
    sides = [(x + 2 * row, row) for row in (0, 1) for x in (0.42, 0.61, 1.82, 2.01)]
    return _marks(*(((x, y - 0.41), (x, y + 0.41), (4, 0), (0, 2)) for x, y in sides))


_SQUARE = (0, 2), (2, 0)
_SLOPE = math.sqrt(0.5)
# The lines of each hatch, and any short ones. They're from the screen and the plot of the same drawing.
HATCHES = {
    67: ("horizontal", ((_LEVEL, SPACING),), ()),
    68: ("vertical", ((_UP, SPACING),), ()),
    69: ("cross", ((_RISING, SPACING), (_FALLING, SPACING)), ()),
    70: ("slash", ((_FALLING, SPACING),), ()),
    71: ("backslash", ((_RISING, SPACING),), ()),
    72: (
        "parquet",
        (),
        _marks(
            ((0, 0.1), (1.78, 1.88), (4 * _SLOPE, 4 * _SLOPE), (0, 2)),
            ((1.28, 0.62), (-0.5, 2.4), (-4 * _SLOPE, 4 * _SLOPE), (0, 2)),
        ),
    ),
    73: ("Flemish", ((_LEVEL, SPACING),), _flemish()),
    74: ("plus", (), _marks(((0.5, 0), (1.5, 0), *_SQUARE), ((1, 0), (1, 1), *_SQUARE))),
    75: (
        "diamond",
        (),
        _marks(
            *(
                ((0.25 + a, 1.27 + b), (0.25 + b, 1.27 - a), (_SLOPE, _SLOPE), (0, 4 * _SLOPE))
                for a, b in ((0.255, 0), (0, -0.255), (-0.255, 0), (0, 0.255))
            )
        ),
    ),
    76: (
        "box",
        (),
        _marks(
            ((1, 0), (2, 0), *_SQUARE),
            ((1, 1), (2, 1), *_SQUARE),
            ((1, 0), (1, 1), *_SQUARE),
            ((2, 0), (2, 1), *_SQUARE),
        ),
    ),
    77: ("brick", ((_LEVEL, SPACING),), _marks(((0, 0), (0, 1), *_SQUARE), ((1, 1), (1, 2), *_SQUARE))),
    78: ("double slash", ((_RISING, SPACING),), ()),
    79: ("grid", ((_LEVEL, SPACING), (_UP, SPACING)), ()),
}
BOX = 4  # a kind of polyline, whose width is all inside it
WIDEST = 31  # dots across the line that the program gives a box that was drawn without one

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
# How far each letter moves the text on, in thousandths of its width.
_LETTERS = """
I292 l294 !312 i312 ,314 |326 `347 '349 :367 ;410 j413 ]438 [445 (476 {480 )485 }485 *511 r524 -528 "533 f563 t566
?582 /586 +644 .645 0645 1645 2645 3645 4645 5645 6645 7645 8645 9645 ^669 J675 $718 n730 &733 h735 c746 k750 e753
d755 g755 s755 b758 p758 q758 u758 x758 ~761 y766 o773 L781 =786 P790 z790 _801 v813 >813 <821 E844 F848 H848 \\856
R861 U862 #864 B867 Z874 a879 S884 D894 N902 T910 X922 Y925 K929 V929 C930 Q968 G970 O972 W973 m977 A980 M980 %980
@980 w982
"""
LETTERS = {" ": 0.683} | {letter[0]: int(letter[1:]) / 1000 for letter in _LETTERS.split()}
OTHER_LETTERS = 0.85
CAPITALS = 0.75  # of the height of text
BASELINE = 0.2145
LETTER_WIDTH = 0.6  # how much of a text's width a letter takes


def length_of(text):
    """How long a text is, in its widths."""
    return sum(LETTERS.get(letter, OTHER_LETTERS) for letter in text)


# Dots of the usual screen that the drawing is shown in, going by drawings that were saved with all of it in view.
WINDOW = 585, 405
