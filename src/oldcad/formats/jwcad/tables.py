"""What Jw_cad's numbers stand for: its sheets, pens, line types and sizes of letters."""

from oldcad.formats.jwcad.document import LETTERS

BLACK = 0, 0, 0
PAPER = 0  # which isn't a pen of its own
RED = 243, 0, 0  # for what's only there to help, and isn't printed
PENS = (BLACK, (0, 255, 255), (255, 255, 255), (0, 255, 0), (255, 255, 0), (255, 0, 255), (0, 0, 255), RED)
USUAL_PEN = 2

# The name, and the size in millimetres. They all lie on their long side.
SHEETS = {
    0: ("A0", (1189, 841)),
    1: ("A1", (841, 594)),
    2: ("A2", (594, 420)),
    3: ("A3", (420, 297)),
    4: ("A4", (297, 210)),
    5: ("B3", (514, 364)),  # by the Japanese standard
    6: ("B4", (364, 257)),
    7: ("B5", (257, 182)),
    8: ("2A", (1682, 1189)),
    9: ("3A", (2378, 1682)),
    10: ("4A", (3364, 2378)),
    11: ("5A", (4756, 3364)),
    12: ("10m", (10000, 7071)),
    13: ("50m", (50000, 35355)),
    14: ("100m", (100000, 70711)),
}
USUAL_SHEET = 3

# Lengths of dashes and gaps, in dots of the screen.
HELPER = 9  # lines for building up a drawing, which aren't printed
STYLES = {
    1: (),
    2: (2, 2),
    3: (4, 4),
    4: (6, 2),
    5: (5, 1, 1, 1),
    6: (10, 2, 2, 2),
    7: (3, 1, 1, 1, 1, 1),
    8: (8, 2, 1, 2, 1, 2),
    HELPER: (1, 3),
    # The rest are only offered if it's started with -L.
    11: (4, 1, 1, 2),
    12: (11, 1, 1, 3),
    13: (9, 1, 1, 1, 1, 3),
    14: (7, 1, 1, 1, 1, 3, 1, 1),
    15: (5, 1, 1, 1, 1, 3, 1, 1, 1, 1),
    16: (13, 1, 1, 1),
    17: (11, 1, 1, 1, 1, 1),
    18: (15, 1),
}

ROUND = 10000  # how flat an ellipse is that's a circle

FREE = 0  # the size of letters that can be anything
# The width and height of each size and the gap between its letters, in tenths of a millimetre. A figure doesn't say.
SIZES = [(0, 0, 0), (20, 20, 0), (25, 25, 0), (30, 30, 5), (40, 40, 5), (50, 50, 5)]
SIZES += [(tenths, tenths, 10) for tenths in (60, 70, 80, 90, 100)]
SIZE_PENS = 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5  # that each of them is drawn with
CAPITAL = 0.8  # how much of a letter's height a capital fills
UNDER = 0.1  # how far above the bottom of a letter's place it stands
FONT = "Gothic"
RAISED, LOWERED = "^u", "^d"  # before a letter that's half as high


def halves(letter):
    """How many places a letter takes up, as a Japanese one is twice as wide as a Latin one."""
    return len(letter.encode(LETTERS, "replace"))


def pieces(text):
    """A text in parts that are of one kind, as pairs of what's before them, if anything, and their letters."""
    found = [["", ""]]
    place = 0
    while place < len(text):
        code = text[place : place + 2]
        if code in (RAISED, LOWERED) and place + 2 < len(text) and halves(text[place + 2]) == 1:
            letter, place = text[place + 2], place + 3
        else:
            code, letter, place = "", text[place], place + 1
        if found[-1][0] != code:
            found.append([code, ""])
        found[-1][1] += letter
    return [tuple(part) for part in found if part[1]]


def places(text):
    """How many half-width places a text takes up."""
    return sum(halves(letter) for _, letters in pieces(text) for letter in letters)


def length(text, width, gap):
    """How long a text is. The gap is the one between two Japanese letters, and it's half that between others."""
    count = places(text)
    last = halves(pieces(text)[-1][1][-1]) if count else 0
    return count * (width + gap) / 2 - last * gap / 2
