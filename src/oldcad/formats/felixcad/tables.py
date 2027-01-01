"""What the numbers in a FelixCAD drawing stand for."""

from pathlib import PureWindowsPath

PAPER = 0, 0, 0
FIRST = "000000 ff0000 ffff00 00ff00 00ffff 0000ff ff00ff ffffff 666666 b2b2b2"
# Ten shades for each step from red to green.
SHADES = """
ff0000 ff827f a50800 a55952 7f0c00 7f473f 4c0b00 4c2c26 260700 261713
ff3f00 ffa27f a53100 a56d52 7f2c00 7f573f 4c1e00 4c3626 261100 261c13
ff7f00 ffc27f a55b00 a58252 7f4c00 7f673f 4c3100 4c4026 261a00 262013
ffbf00 ffe27f a58400 a59752 7f6c00 7f773f 4c4400 4c4926 262400 262513
ffff00 fbff7f 9da500 9fa552 727f00 777f3f 414c00 454c26 1e2600 212613
bfff00 dbff7f 74a500 8aa552 527f00 677f3f 2d4c00 3c4c26 152600 1d2613
7fff00 bcff7f 4aa500 76a552 327f00 577f3f 1a4c00 324c26 0b2600 182613
3fff00 9cff7f 21a500 61a552 137f00 477f3f 074c00 294c26 012600 132613
"""
GREYS = "3f3f3f 666666 8c8c8c b2b2b2 d8d8d8 ffffff"


def _colours():
    """The colours as the program shows them. The ones from green to blue and back to red follow from the first ones."""
    first, shades, greys = (
        [tuple(bytes.fromhex(colour)) for colour in text.split()] for text in (FIRST, SHADES, GREYS)
    )
    turned = [(b, r, g) for r, g, b in shades]
    return (*first, *shades, *turned, *((b, r, g) for r, g, b in turned), *greys)


COLOURS = _colours()
WHITE = 7

# How far it is from the start of each letter to the next, from space to the diameter sign,
# in hundredths of the height of a capital. The program's own function for the size of a text gave these.
FONTS = {
    "TXT": """
70 58 74 90 90 90 90 74 74 74 92 92 40 92 24 90 90 90 90 90 90 90 90 90 90 90 24 40 74 90 74 74 90 90 90 90 90
90 90 90 90 58 74 90 90 90 90 90 90 90 90 90 90 90 112 124 92 90 90 74 90 74 88 90 58 90 90 84 90 90 72 90 90 24
40 72 42 90 74 90 90 90 56 90 80 84 84 90 90 84 90 56 24 56 90 56 88 84
    """,
    "SIMPLEX": """
100 32 64 88 76 88 88 36 56 56 88 88 36 88 36 88 88 88 88 88 74 88 88 88 88 88 36 36 88 88 88 76 124 100 90 96
90 90 90 96 90 24 72 90 82 100 90 100 92 100 92 92 92 92 100 120 92 90 92 56 90 56 92 90 36 82 82 82 82 82 58 82
76 24 48 72 42 124 76 86 82 82 56 76 58 76 84 100 76 84 76 48 24 48 110 48 88 76
    """,
    "COMPLEX": """
94 32 48 94 76 90 98 32 57 57 110 110 32 110 32 90 90 72 90 90 99 90 90 90 90 90 32 32 99 109 99 80 123 109 104
94 104 100 100 109 119 57 76 114 94 123 114 99 104 99 108 90 94 119 110 128 110 114 90 57 90 57 90 119 32 90 100
86 99 86 67 86 109 57 52 104 57 161 109 90 100 100 86 76 72 109 100 128 100 100 81 57 23 52 109 57 110 109
    """,
    "ISO": """
60 24 50 88 76 84 84 22 36 24 66 66 30 66 24 84 78 54 78 78 78 78 78 78 78 78 24 0 66 66 66 68 124 88 84 84 84
84 84 84 84 24 66 84 76 90 84 84 84 86 84 80 84 84 82 120 84 82 84 38 84 38 84 104 22 84 78 76 76 76 48 76 76 24
56 76 36 112 76 76 76 76 60 76 48 76 76 112 76 76 78 48 24 48 84 48 66 76
    """,
}
FONTS = {name: tuple(int(size) / 100 for size in sizes.split()) for name, sizes in FONTS.items()}
FONTS |= {"APTEXT": FONTS["TXT"], "APSIMPLX": FONTS["SIMPLEX"], "APCOMPLX": FONTS["COMPLEX"], "APNORM": FONTS["ISO"]}
OTHER_LETTER = 0.9  # which is every letter in some fonts, and most of them in the rest
GAP = 0.24  # after a letter, that isn't there after the last one
LETTER = 0.66  # the width of most capitals
UNDERLINE = 0.2  # how far below the letters it is, in heights
SIGNS = {"d": "°", "p": "±", "c": "Ø"}  # after two percent signs
SIGN_PLACES = {"°": 127, "±": 128, "Ø": 129}

# The line types that come with the program, for inches. The other set is the same in millimetres.
LINE_TYPES = {
    "CENTERLINE": (1.25, -0.25, 0.25, -0.25),
    "DOT": (0, -0.25),
    "DASHED1": (0.25, -0.125),
    "DASHED2": (0.5, -0.25),
    "DASHDOT": (0.5, -0.25, 0, -0.25),
    "DASH2DOT": (0.5, -0.25, 0, -0.25, 0, -0.25),
    "BORDER": (0.5, -0.25, 0.5, -0.25, 0, -0.25),
}
CURVES = {5: 2, 6: 3}  # the degree of each kind of spline


def font_name(path):
    return PureWindowsPath(path).stem.upper()


def length_of(text, font="TXT"):
    """How long a text is, in heights."""
    if not text:
        return 0
    sizes = FONTS.get(font, ())
    places = (SIGN_PLACES.get(letter, ord(letter)) - 32 for letter in text)
    return sum(sizes[place] if 0 <= place < len(sizes) else OTHER_LETTER for place in places) - GAP
