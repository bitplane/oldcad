"""What the Atari ST draws with: its colours, line styles, patterns, looks of letters and the letters that it has."""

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
# Line types, with a bit for each pixel. Number 7 is the user's own.
SOLID, OWN_LINE = 1, 7
LINES = {1: 0xFFFF, 2: 0xFFF0, 3: 0xC0C0, 4: 0xFF18, 5: 0xFF00, 6: 0xF191}
# Fills. A program can also have its own pattern.
HOLLOW, FULL, PATTERN, HATCH, OWN_PATTERN = range(5)
BLACK_STYLE = 8  # the pattern that's all dots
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
BOLD, LIGHT, ITALIC, UNDERLINED, OUTLINED, SHADOWED = 1, 2, 4, 8, 16, 32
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


PIXEL = 25.4 / 91  # millimetres on paper, on Easy-Draw's screen at its normal zoom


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


def weight_of(width):
    """How many dots across a line is. The Atari only has odd ones."""
    return max(1, width - 1 + width % 2)


def in_dots(mask):
    """The lengths of the dashes and gaps in 16 pixels, in dots of the screen."""
    return tuple(round(length / PIXEL) for length in dashes(mask))


DASHES = {number: in_dots(mask) for number, mask in LINES.items()}
# The programs that only have one number for a pattern count the hatches after the others.
NO_DOTS, ALL_DOTS, COUNT = 0, 8, 36


def dots_of(number):
    """The rows of dots of a pattern, or None for one that's all white or all black."""
    if number in (NO_DOTS, ALL_DOTS):
        return None
    return DOTS[(PATTERN, number) if number <= 24 else (HATCH, number - 24)]
