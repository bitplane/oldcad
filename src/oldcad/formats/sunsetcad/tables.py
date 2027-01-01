"""What's the same in every SunsetCAD drawing, and isn't in the file: colours, line styles, papers and letters."""

from oldcad.formats.cadvantage.tables import DASHES
from oldcad.shared.typefaces import SLANT, STRUCK, Face, face_of

__all__ = ["DASHES", "PALETTE", "PAPERS", "SLANT", "STRUCK", "Face", "face_of", "letters_of"]

BLACK, WHITE = (0, 0, 0), (255, 255, 255)
PALETTE = (
    *(BLACK, (0, 0, 128), (0, 128, 0), (0, 128, 128), (128, 0, 0), (128, 0, 128), (128, 128, 0), (128, 128, 128)),
    *((64, 64, 64), (0, 0, 255), (0, 255, 0), (0, 255, 255), (255, 0, 0), (255, 0, 255), (255, 255, 0), WHITE),
)
# The name, width, height and unit of each paper.
PAPERS = (
    *(("A", 11, 8.5, "in"), ("B", 17, 11, "in"), ("C", 22, 17, "in"), ("D", 34, 22, "in"), ("E", 44, 34, "in")),
    *(("A4", 297, 210, "mm"), ("A3", 420, 297, "mm"), ("A2", 594, 420, "mm")),
    *(("A1", 841, 594, "mm"), ("A0", 1189, 841, "mm")),
)
# How wide a font says its letters are on average, in the size of its letters, and when it's bold. That's what the
# width of a text is for.
AVERAGES = {
    "arial": (0.441, 0.479),
    "times new roman": (0.401, 0.427),
    "courier new": (0.6, 0.6),
    # These three are lines, and the program measured them in Windows 3.1.
    "modern": (0.55, 0.55),
    "roman": (0.57, 0.57),
    "script": (0.53, 0.53),
    "liberation sans": (0.58, 0.609),
    "liberation serif": (0.549, 0.576),
    "liberation mono": (0.6, 0.6),
    "liberation sans narrow": (0.504, 0.522),
}
_SAME = {  # fonts with letters like another's
    "liberation sans": "arial",
    "liberation serif": "times new roman",
    "liberation mono": "courier new",
}


def letters_of(name, family=0):
    """The sizes of a font's letters, or of the nearest one that's known."""
    return face_of(_SAME.get(name.lower(), name), family)


def length_of(text, width, name, family=0, bold=False):
    """How long a line of text is, when its letters are so wide on average."""
    face = letters_of(name, family)
    average = AVERAGES.get(name.lower(), (face.letter / face.size,) * 2)[bold]
    return face.widths(text, bold) * width / average
