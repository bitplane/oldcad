"""What's the same in every MicroCAD diagram, and isn't in the file: its colours, line styles and patterns."""

from oldcad.formats.microcad import document as raw

MIDDLE = 352, 240  # of the screen, which is what the program itself measures from
# The dashes and gaps of each line style, in dots of the screen.
DASHES = (
    (),
    (8, 4),
    (4, 2),
    (20, 4, 4, 4),
    (20, 4, 4, 4, 4, 4),
    (1, 4),
    (8, 4, 1, 4),
    (8, 4, 8, 4, 1, 4),
    (8, 4, 1, 4, 1, 4),
)
# The rows of each pattern, from the top left. Number 0 is no pattern.
_PATTERNS = """
0000000000000000 8080808080808080 8888888888888888 ff00000000000000 ff000000ff000000 e0e0e0e0e0e0e0e0
c0c0c0c0c0c0c0c0 ffffff0000000000 ffff000000000000 8040201008040201 8844221188442211 e070381c0e0783c1
c06030180c060381 ff80808080808080 ff888888ff888888 8244281028448201 aa44aa11aa44aa11 8000000000000000
8000000008000000 8000080080000800 8800220088002200 8822882288228822 aa55aa55aa55aa55 f0f0f0f00f0f0f0f
cccc3333cccc3333 ff808080ff080808 ff402010ff000000 ff888888ff222222 fe8282828282fe00 0cc0dedec00ceded
8888414122221414 8041221408000000
"""
PATTERNS = tuple(bytes.fromhex(rows) for rows in _PATTERNS.split())
OPPOSITE = bytes(255 - row for row in range(256))
EYE = 2048  # dots from the screen to where it's seen from
SLANT = 0.375  # how far across and down something 1 nearer is in the orthographic view
ACROSS = 0.875  # how wide something 1 wide is in the isometric one

PAPER = 0
PLANES = 1, 2, 4, 8  # the register of each of the four colours. The others are for where they cross
MIXED = bytes.fromhex("181b1209243f362d263d342f0219103f")  # the registers when the program starts


def usual(number):
    """The red, green and blue of one of the screen's 64 colours, if the user hasn't changed it."""
    return tuple(170 * (number >> bit & 1) + 85 * (number >> bit + 3 & 1) for bit in (2, 1, 0))


def rgb(levels):
    """What a colour with levels up to 63 looks like."""
    return tuple(round(level * 255 / 63) for level in levels)


def colours(document):
    """The red, green and blue of each of the screen's 64 colours."""
    found = [usual(number) for number in range(64)]
    for record in document.records:
        if record.kind == raw.COLOUR and not record.erased:
            found[record.number] = rgb(record.levels)
    return found


def patterns(document):
    """The rows of each pattern, with what the user drew."""
    found = list(PATTERNS)
    for record in document.records:
        if record.kind == raw.PATTERN and not record.erased:
            found[record.number & 31] = record.rows
    return found
