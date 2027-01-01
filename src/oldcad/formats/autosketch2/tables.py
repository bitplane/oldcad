"""What the numbers in an AutoSketch 2.0 file stand for, and what its letters look like."""

import itertools
import re

from oldcad.formats.autosketch2 import letters
from oldcad.shared import lettering

LAYERS = 10
BLACK = 7
# Any number up to 255 can be typed for a colour, but the menu only has these and the rest are black.
COLOURS = (
    (0, 0, 0),
    (255, 0, 0),
    (255, 255, 0),
    (0, 255, 0),
    (0, 255, 255),
    (0, 0, 255),
    (255, 0, 255),
    (0, 0, 0),
)

# The lengths of the dashes and gaps, for a style that's at its real size.
STYLES = (
    (),
    (0.5, 0.25),
    (0.25, 0.125),
    (1.25, 0.25, 0.25, 0.25),
    (1.25, 0.25, 0.25, 0.25, 0.25, 0.25),
    (0, 0.25),
    (0.5, 0.25, 0, 0.25),
    (0.5, 0.25, 0.5, 0.25, 0, 0.25),
    (0.5, 0.25, 0, 0.25, 0, 0.25),
    (0.05, 0.05),
)

# The settings of an empty drawing, by their place in the header: small and large whole numbers, and real ones.
SETTINGS = (
    (0x20, "I", 0x49, 6, 0, 1),
    (0x50, "f", 0.5),
    (0x54, "I", 1, BLACK),
    (0x6C, "d", 0.3, 1),
    (0x94, "f", 1, 1),
    (0x9C, "I", 10, 8),
    (0xAC, "H", 0xFFFF),
    (0xB8, "d", 10.151811949069538, 7.798237022526934),
    (0xCC, "I", 1),
    (0xD4, "d", 1, 1),
    (0x128, "I", 6, 5, *[1] * 9, *[5] * 7, 0xFFFFFFFF),
    (0x174, "d", 0.5, 0.5, 0.5),
    (0x190, "I", 3, 2),
    (0x1A0, "I", 1, 4),
    (0x1A8, "d", 360),
    (0x1B0, "I", 1),
    (0x1C8, "I", 1),
    (0x1D0, "I", 2, 2),
    (0x1D8, "d", 1, 1),
    (0x1E8, "I", 1, 1),
    (0x200, "I", 0x3F),
    (0x248, "I", 0xFFFFFFFF),
    (0x24C, "I", 11),
    (0x270, "H", 0xFB8C),
    (0x286, "f", 1, 1),
)

LETTER = 2 / 3  # how wide a letter usually is, in heights
SIGNS = {"d": "°", "p": "±", "c": "Ø"}
CODES = {sign: f"%%{letter}" for letter, sign in SIGNS.items()} | {"⌀": "%%c"}


def plain(text):
    """A text as it's shown, where the file has codes for a few signs, and whether it's underlined."""
    underlined = False

    def sign(match):
        nonlocal underlined
        code = match[1].lower()
        underlined |= code == "u"
        return chr(int(code) & 255) if len(code) == 3 else SIGNS.get(code, "%" if code == "%" else "")

    return re.sub(r"%%(\d{3}|.|$)", sign, text), underlined


def coded(text, underlined=False):
    """The bytes for a text, with codes for its signs. A letter that there's none for is a question mark."""
    # Only a pair of % is a problem, as it starts a code.
    text = re.sub("%%+", lambda match: "%%%" * len(match[0]), text)
    text = "".join(CODES.get(letter, letter if " " <= letter <= "~" else "?") for letter in text)
    return ("%%u" * underlined + text).encode("ascii")


def _lettering(height, width, *codes):
    """A font from the lines about its letters, where a later one can change some."""
    shapes, steps = {}, {}
    for line in itertools.chain(*(code.strip("\n").split("\n") for code in codes)):
        step, _, code = line[1:].partition(" ")
        shapes[line[0]], steps[line[0]] = lettering.strokes(code), int(step)
    return lettering.Lettering(shapes, height, width, height, height / 5, height / 6, steps)


STANDARD = "AutoSketch txt"
# What the fonts are called here, by their names in a file. The last ones are signs for maps, sums and music.
FONTS = {
    "txt": STANDARD,
    "monotxt": "AutoSketch monotxt",
    "romans": "AutoSketch romans",
    "romanc": "AutoSketch romanc",
    "italicc": "AutoSketch italicc",
    "scriptc": "AutoSketch scriptc",
    "symap": "symap",
    "symath": "symath",
    "symusic": "symusic",
}
lettering.KNOWN[STANDARD] = _lettering(6, 4, letters.TXT)
lettering.KNOWN[FONTS["monotxt"]] = _lettering(
    6, 4, letters.TXT, "\n".join(f"{line[0]}6{line[2:]}" for line in letters.TXT.strip().split("\n")), letters.MONOTXT
)
lettering.KNOWN[FONTS["romans"]] = _lettering(21, 14, letters.ROMANS)
lettering.KNOWN[FONTS["romanc"]] = _lettering(21, 16, letters.ROMANC)
lettering.KNOWN[FONTS["italicc"]] = _lettering(21, 16, letters.ITALICC)
lettering.KNOWN[FONTS["scriptc"]] = _lettering(21, 16, letters.SCRIPTC)
