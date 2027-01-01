"""What's the same in every CAD Vantage drawing, and isn't in the file: line types and the sizes of Windows' letters."""

import unicodedata
from dataclasses import dataclass

from oldcad.deltacad.tables import width as arial

BLACK, WHITE = (0, 0, 0), (255, 255, 255)
# The dashes and gaps of each line type, in dots of the screen.
DASHES = (), (18, 6), (3, 3), (9, 6, 3, 6), (9, 3, 3, 3, 3, 3)
INVISIBLE = 5  # a line type that Windows has, though the program never offers it
BOLD = 600  # how heavy the letters of a bold font are, at least
PLAIN_WEIGHT, BOLD_WEIGHT = 400, 700
BOLD_NAME = " Bold"  # after the name of a font
SLANT = 0.2126  # radians, of an italic letter
STRUCK = 0.36  # how far up a capital the line through a text is
SYSTEM = "System"  # what a text without a font is in
SYSTEM_DOTS = 16  # how high its letters are, which are always the same size on the screen
WINDOW_DOTS = 483  # how high the drawing is on the screen, in the program's window as it opens
INCH = 25.4

# How wide the letters from a space to a ~ are, in thousandths of the font's size.
_TIMES = [
    *(250, 333, 408, 500, 500, 833, 778, 180, 333, 333, 500, 564, 250, 333, 250, 278),
    *(500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 278, 278, 564, 564, 564, 444),
    *(921, 722, 667, 667, 722, 611, 556, 722, 722, 333, 389, 722, 611, 889, 722, 722),
    *(556, 722, 667, 556, 611, 722, 722, 944, 722, 722, 611, 333, 278, 333, 469, 500),
    *(333, 444, 500, 444, 500, 444, 333, 500, 500, 278, 278, 500, 278, 778, 500, 500),
    *(500, 500, 333, 389, 278, 500, 500, 722, 500, 500, 444, 480, 200, 480, 541),
]
_TIMES_BOLD = [
    *(250, 333, 555, 500, 500, 1000, 833, 278, 333, 333, 500, 570, 250, 333, 250, 278),
    *(500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 333, 333, 570, 570, 570, 500),
    *(930, 722, 667, 722, 722, 667, 611, 778, 778, 389, 500, 778, 667, 944, 722, 778),
    *(611, 778, 722, 556, 667, 722, 722, 1000, 722, 722, 667, 333, 278, 333, 581, 500),
    *(333, 500, 556, 444, 556, 444, 333, 500, 556, 278, 333, 556, 278, 833, 556, 500),
    *(556, 556, 444, 389, 333, 556, 500, 722, 500, 500, 444, 394, 220, 394, 520),
]


def _times(text, bold):
    widths, found = _TIMES_BOLD if bold else _TIMES, 0
    for letter in unicodedata.normalize("NFD", text):
        if not unicodedata.combining(letter):
            found += widths[ord(letter) - 32] if " " <= letter <= "~" else 500
    return found / 1000


def _courier(text, bold):
    return 0.6 * len(text)


def _with_wide_small_letters(widths):
    def found(text, bold):
        return sum(widths(letter, bold) * (1.3 if letter.islower() else 1) for letter in text)

    return found


@dataclass(frozen=True)
class Face:
    """The sizes of a font, in what Windows calls its height, which has room for accents and tails."""

    rise: float  # from the line that the letters stand on to the top of that
    capital: float
    size: float  # what the font's own widths have to be multiplied by
    widths: object
    fixed: bool = False

    def width(self, text, bold=False):
        return self.size * self.widths(text, bold)

    @property
    def letter(self):
        """How wide a figure is."""
        return self.width("0")


def _face(ascent, descent, capital, widths, fixed=False):
    whole = ascent + descent
    return Face(ascent / whole, capital / whole, 1 / whole, widths, fixed)


# On a screen the letters can be a tenth smaller than this, as Windows rounds them down to whole dots.
ARIAL = _face(0.905, 0.212, 0.716, arial)
TIMES = _face(0.891, 0.216, 0.662, _times)
COURIER = _face(0.833, 0.3, 0.571, _courier, True)
FACES = {
    "arial": ARIAL,
    "times new roman": TIMES,
    "courier new": COURIER,
    # Windows 3.1 has these three as lines. Their sizes are from its screen, by the widths of a font like each.
    "roman": Face(0.78, 0.67, 0.61, _with_wide_small_letters(_times)),
    "modern": Face(0.78, 0.67, 0.57, _with_wide_small_letters(arial)),
    "script": Face(0.78, 0.58, 0.53, _with_wide_small_letters(arial)),
}
IN_LINES = "modern", "roman", "script"
LIFT = (
    0.37  # of its height, that Windows lifts a text like that off its line if it goes straight up and is on a baseline
)
IN_DOTS = "courier", "fixedsys", "ms sans serif", "ms serif", "small fonts", "system", "terminal"
ONE_SIZE = "fixedsys", "system", "terminal"
FAMILIES = {1: TIMES, 3: COURIER}  # by the high half of the last of a font's looks
# What Windows' Symbol font has in the place of each letter.
GREEK = dict(
    zip(
        "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz",
        "ΑΒΧΔΕΦΓΗΙϑΚΛΜΝΟΠΘΡΣΤΥςΩΞΨΖαβχδεφγηιϕκλμνοπθρστυϖωξψζ",
        strict=True,
    )
)


def face_of(name, family=0):
    """The sizes of a font, or of the nearest one that's known."""
    return FACES.get(name.lower()) or FAMILIES.get(family >> 4, ARIAL)


def rgb(colour):
    """The red, green and blue of a colour as it's stored."""
    return colour & 255, colour >> 8 & 255, colour >> 16 & 255


def stored(rgb):
    return rgb[0] | rgb[1] << 8 | rgb[2] << 16
