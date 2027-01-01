"""What isn't in a metafile: the pages that Easy-Draw has and the widths of its letters."""

from oldcad.shared.atari import LIGHT, OUTLINED, PIXEL, SHADOWED, encode

CORNER = 10 * PIXEL  # the radius of a rounded box's corners


# Easy-Draw's pages: the part that can be printed in tenths of a millimetre, the numbers of its right and bottom
# edges, as 0 is in the middle, and the whole paper in millimetres. The number of each is in its settings.
PAGES = (
    ((2032, 2540), (3640, 4550), (215.9, 279.4)),
    ((2032, 3302), (3640, 5915), (203.2, 330.2)),
    ((2794, 4318), (5005, 7735), (279.4, 431.8)),
    ((2540, 2032), (4550, 3640), (279.4, 215.9)),
    ((3302, 2032), (5915, 3640), (330.2, 203.2)),
    ((4318, 2794), (7735, 5005), (431.8, 279.4)),
    ((1700, 2460), (3060, 4428), (182, 257)),
    ((1960, 2840), (3528, 5112), (210, 297)),
    ((2840, 4200), (5112, 7560), (297, 420)),
    ((2460, 1700), (4428, 3060), (257, 182)),
    ((2840, 1960), (5112, 3528), (297, 210)),
    ((4200, 2840), (7560, 5112), (420, 297)),
)
WHOLE_STEPS = 910 / 25.4  # units in a millimetre on the first ones
METRIC_PAGES = 6  # the first of them
WRONG_SIZE = 4297, 2780  # what the program says that the sixth page's is


FONTS = {1: "System", 2: "Swiss", 14: "Dutch", 15: "Typewriter"}
SWISS, DUTCH, TYPEWRITER = 2, 14, 15
# The points that Easy-Draw has fonts for, how far the first line is from the top of its box, and from there to the next.
SIZES = {7: (50, 90), 10: (90, 130), 12: (110, 150), 18: (170, 230), 24: (220, 300)}
CAPITALS = 0.72  # how tall a capital is, in sizes of the letters
SLANT = 0.27  # radians
UNDER = 0.23  # how far down the lowest letters go, in sizes
STEP = 1.02  # from one line to the next, in sizes
# How wide the letters are at 24 points, in pixels, from the space on.
_SWISS = """
08090c111418150609090f120610070f11111111111111111111090912121112191414161614121717080f1411191617141716141216141c
141412090f090f110a11110f111109111106080f0619101111110a0f08100f190f0f100e060f1015161010111111110f1010100b0a081414
141b1e11111110100f1716101313140e1108111010140e0d111e1e131307131311111c111e1e1414170d0c0c141717150c12100f0c0e0f07
081011070d0e110910100e100e0d1611080d100d100f121d171311131313100f12111b111212151511100f0f161611100d0d091e0c0c0c
"""
_DUTCH = """
09080d11141717080a0a0c0e070c070f0f0f0f0f0f0f0f0f0f0f07070e100f0d181414161614121817090d1411191617141815141216141d
1414120a0c0a0f0f0911100f10100a111007080f071a101111100a0f09100f180f0f0f0d060d0f1a16100f101010100e0f0f0f0a0c091414
14181e10101010101118160e101612101009101010160d0d101e1e15150a141410101a101a1e1414180c080c121313190f17100e0c0e1007
081011070d0e10080f0e0d100e0d1510070d100d110d131e181211141312100f110f1511111214150e0e0e0e11110d0f0b0b081e0c0c0c
"""
_WIDTHS = {number: bytes.fromhex("".join(rows.split())) for number, rows in ((SWISS, _SWISS), (DUTCH, _DUTCH))}
_EM = 24 / 72 * 91
_TYPED = 0.6  # the width of a typewriter's letter, in sizes

NAMED = {LIGHT: "light", OUTLINED: "outlined", SHADOWED: "shadowed"}  # looks that only the font's name can say


def width(text, font=SWISS):
    """How long a line is, in sizes of its letters."""
    widths = _WIDTHS.get(font)
    if not widths:
        return _TYPED * len(text)
    return sum(widths[code - 32] if code - 32 < len(widths) else widths[0] for code in encode(text)) / _EM
