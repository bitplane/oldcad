"""What isn't in a metafile: colours, patterns, line styles and the widths of letters. The patterns are as Easy-Draw shows them."""

import functools

from oldcad.model.shapes import Fill

BLACK, WHITE = (0, 0, 0), (255, 255, 255)
_LOW, _HALF = 170, 85
PENS = (
    WHITE,
    BLACK,
    (255, 0, 0),
    (0, 255, 0),
    (0, 0, 255),
    (0, 255, 255),
    (255, 255, 0),
    (255, 0, 255),
    (_LOW, _LOW, _LOW),
    (_HALF, _HALF, _HALF),
    (_LOW, 0, 0),
    (0, _LOW, 0),
    (0, 0, _LOW),
    (0, _LOW, _LOW),
    (_LOW, _LOW, 0),
    (_LOW, 0, _LOW),
)
PIXEL = 25.4 / 91  # millimetres on paper, on Easy-Draw's screen at its normal zoom
CORNER = 10 * PIXEL  # the radius of a rounded box's corners

# Line types, with a bit for each pixel. Number 7 is the user's own.
SOLID, OWN_LINE = 1, 7
LINES = {1: 0xFFFF, 2: 0xFFF0, 3: 0xC0C0, 4: 0xFF18, 5: 0xFF00, 6: 0xF191}
# Fills. A program can also have its own pattern.
HOLLOW, FULL, PATTERN, HATCH, OWN_PATTERN = range(5)
BLACK_STYLE = 8  # the pattern that's all dots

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

_PATTERNS = """
0044001100440011 0055005500550055 8855225588552255 aa55aa55aa55aa55 aaddaa77aaddaa77 aaffaaffaaffaaff
eeffbbffeeffbbff ffffffffffffffff ff808080ff080808 2040804122140810 0000102800000182 0202aa502020aa05
4080000804020020 6606c6c6d8d8181881818db10c3360006606c6c6d8d8181881818db10c336000
0000000004000000001000008000000000000000040000000010000080000000 f86cc68f1f3663f1 aa00881422418800
0800aa0008008800 7798f8f877898f8f 8080413e080814e3 8142241806018080 f0f0f0f00f0f0f0f 081c3e7fff7f3e1c
112244ff884422ff
"""
_HATCHES = """
0102040810204080 60c08103060c1830 4281814224181824 8080808080808080 ff00000000000000 ff80808080808080
0001000200040008001000200040008001000200040008001000200040008000
80030007000e001c0038007000e001c0038007000e001c0038007000e000c001
8001400220041008081004200240018001800240042008101008200440028001
8000800080008000800080008000800080008000800080008000800080008000
ffff000000000000000000000000000000000000000000000000000000000000 ff80808080808080
"""
# The usual one that's the user's own, until a program sets another.
DIAGONAL = bytes.fromhex("0180402010080402")
DOTS = {
    (interior, number): bytes.fromhex(rows)
    for interior, all_rows in ((PATTERN, _PATTERNS), (HATCH, _HATCHES))
    for number, rows in enumerate(all_rows.split(), 1)
}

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

BOLD, LIGHT, ITALIC, UNDERLINED, OUTLINED, SHADOWED = 1, 2, 4, 8, 16, 32
NAMED = {LIGHT: "light", OUTLINED: "outlined", SHADOWED: "shadowed"}  # looks that only the font's name can say

# The Atari's letters from 128 on.
_UPPER = (
    "ÇüéâäàåçêëèïîìÄÅÉæÆôöòûùÿÖÜ¢£¥ßƒáíóúñÑªº¿⌐¬½¼¡«»ãõØøœŒÀÃÕ¨´†¶©®™ĳĲ"
    "אבגדהוזחטיכלמנסעפצקרשתןךםףץ§∧∞αβΓπΣσµτΦΘΩδ∮ϕ∈∩≡±≥≤⌠⌡÷≈°•·√ⁿ²³¯"
)
_NUMBERS = {letter: 128 + place for place, letter in enumerate(_UPPER)}


def decode(numbers):
    """The letters for some of a file's numbers. The ones that don't show are left out."""
    codes = [number & 255 for number in numbers]
    return "".join(chr(code) if code < 128 else _UPPER[code - 128] for code in codes if code >= 32 and code != 127)


def encode(text):
    """The numbers of the letters, with a question mark for what the Atari doesn't have."""
    return tuple(ord(letter) if " " <= letter <= "~" else _NUMBERS.get(letter, ord("?")) for letter in text)


def width(text, font=SWISS):
    """How long a line is, in sizes of its letters."""
    widths = _WIDTHS.get(font)
    if not widths:
        return _TYPED * len(text)
    return sum(widths[code - 32] if code - 32 < len(widths) else widths[0] for code in encode(text)) / _EM


def dashes(mask):
    """The lengths of the dashes and gaps in 16 pixels, starting with a dash."""
    bits = f"{mask & 0xFFFF:016b}"
    if "0" not in bits or "1" not in bits:
        return ()
    # It has to end with a gap to repeat as it should.
    first = next(place for place in range(16) if bits[place] == "1" and bits[place - 1] == "0")
    bits = bits[first:] + bits[:first]
    found, last = [], None
    for bit in bits:
        if bit != last:
            found.append(0)
        found[-1] += 1
        last = bit
    return tuple(length * PIXEL for length in found)


@functools.lru_cache
def pattern(rows):
    """The dots for 16 rows of 16 bits, or for the 8 by 8 that they repeat."""
    if len(rows) == 16:
        data = b"".join((row & 0xFFFF).to_bytes(2, "big") for row in rows)
        if data[::2] == data[1::2] and data[:16] == data[16:]:
            return data[:16:2]
        return data
    return DIAGONAL


def rows_of(dots):
    """The 16 rows for some dots, as numbers with a sign."""
    if len(dots) == 8:
        dots = bytes(row for row in (*dots, *dots) for _ in range(2))
    return tuple(int.from_bytes(dots[place : place + 2], "big", signed=True) for place in range(0, 32, 2))


def fill(interior, style, colour, back, own=None):
    """What an area is filled with. A pattern has nothing behind it if there's no colour for that."""
    if interior == FULL or (interior, style) == (PATTERN, BLACK_STYLE):
        return Fill(colour)
    dots = pattern(own) if interior == OWN_PATTERN and own else DOTS.get((interior, style), DIAGONAL)
    share = sum(row.bit_count() for row in dots) / (8 * len(dots))
    if not share:
        return back and Fill(back)
    return Fill(colour, cover=share, back=back, dots=dots)
