"""What some of the numbers in a PC-Draft-CAD file stand for."""

import codecs

# The dashes and gaps of each line style, in dots of the screen. Style 0 is in a few old files.
DASHES = {
    0: (),
    1: (),
    2: (12, 4),
    3: (2, 6),
    4: (8, 5, 2, 1),
    5: (8, 8),
    6: (8, 4, 2, 2),
    7: (4, 12),
}
CODEPAGE = "cp437"
WHITE, BLACK = (255, 255, 255), (0, 0, 0)


def decode(name):
    """A name or a text. What's after a zero in a name is left over from a longer one."""
    return codecs.decode(name.partition(b"\0")[0], CODEPAGE)


def encode(text):
    return text.encode(CODEPAGE, "replace")
