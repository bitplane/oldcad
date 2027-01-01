"""The numbers that DXF files have for colours, units and letters."""

import colorsys

BY_BLOCK, WHITE, BY_LAYER = 0, 7, 256
# What AutoCAD adds to a text style for a Windows font: its name, and a number with these bits in it.
AUTOCAD = "ACAD"
BOLD, SWISS = 0x2000000, 0x22
BOLD_FONT = "Arial"  # for a bold text that doesn't say which
FIRST = ((0, 0, 0), (255, 0, 0), (255, 255, 0), (0, 255, 0), (0, 255, 255), (0, 0, 255), (255, 0, 255))
GREYS = 51, 91, 132, 173, 214, 255
LEVELS = 255, 165, 127, 76, 38  # how bright each pair of the other colours is


def _palette():
    colours = [*FIRST, (255, 255, 255), (128, 128, 128), (192, 192, 192)]
    for number in range(10, 250):
        level = LEVELS[number % 10 // 2]
        rgb = colorsys.hsv_to_rgb((number // 10 - 1) / 24, 0.5 if number % 2 else 1, 1)
        colours.append(tuple(int(part * level + 1e-9) for part in rgb))
    return (*colours, *((grey,) * 3 for grey in GREYS))


# Number 7 is black on white paper, and white on anything else.
COLOURS = _palette()

UNITS = {"in": 1, "ft": 2, "mi": 3, "mm": 4, "cm": 5, "m": 6, "km": 7, "yd": 10}  # for $INSUNITS
UNIT_NAMES = {number: name for name, number in UNITS.items()}
LINE_WEIGHTS = (0, 5, 9, 13, 15, 18, 20, 25, 30, 35, 40, 50, 53, 60, 70, 80, 90, 100, 106, 120, 140, 158, 200, 211)

CODE_PAGES = {
    "gb2312": "gb18030",
    "big5": "big5",
    "ksc5601": "cp949",
    "johab": "johab",
    "ascii": "cp1252",
    "iso8859-1": "cp1252",
}
MULTIBYTE = {"1": "cp932", "2": "big5", "3": "cp949", "4": "johab", "5": "gb18030"}  # for \M+ in a text

# How far it is from the start of a letter to the start of the next, in heights of a capital,
# for the font that a program without the right one is likely to use.
NARROW, WIDE = "il!|.:;,'`ijI", "mwMW@%"
LETTER = 0.8  # how wide a letter is, in heights


def length_of(text):
    """How long a text is, in heights of its capitals."""
    return sum(0.5 if letter in NARROW else 1.2 if letter in WIDE else 1 for letter in text)


def codec(page):
    """Python's name for a code page, or None if it doesn't have it."""
    page = page.strip().lower()
    number = page.replace("_", "").replace("ansi", "").replace("dos", "").replace("cp", "")
    name = CODE_PAGES.get(page.replace("_", "")) or f"cp{number}"
    try:
        "".encode(name)
        b"".decode(name)
    except LookupError:
        return None
    return name
