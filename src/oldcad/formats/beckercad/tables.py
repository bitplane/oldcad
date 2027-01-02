"""What BeckerCAD has: its units, pens, dashes, sheets of paper and looks of letters."""

MILLIMETRES = 1000  # steps in one, on the paper
STEP = 1e-6  # the length in metres of a step, in a drawing at 1:1

# The name of a unit, how many of them the program has in a metre, and ours, with how many of those each is.
UNITS = {
    "mm": (1000, "mm", 1),
    "cm": (100, "cm", 1),
    "dm": (10, "cm", 10),
    "m": (1, "m", 1),
    "inches": (39.37, "in", 1),
    "feet": (3.2786, "ft", 1),
    "yard": (1.094, "yd", 1),
    "fathom": (0.54645, "yd", 2),
}
FRACTIONS = "in", "ft", "yd"  # the ones of ours whose numbers have those

WIDTHS = 0, 0.25, 0.35, 0.5, 0.7  # millimetres, and the first is as thin as it gets
USUAL, BOLDER = 2, 3  # the numbers of those for letters
STYLES = 100  # times the number of a pattern is added to that of a width
# Dashes and gaps in dots of the screen, which don't get bigger with the drawing.
DASHES = (
    (),
    (8, 8),
    (4, 4),
    (1, 15),
    (12, 4),
    (11, 2, 1, 2),
    (10, 2, 2, 2),
    (9, 1, 2, 1, 2, 1),
)

ENDS = ARROW, SLASH, RING = 0, 1, 2  # on the lines of every dimension
BOLD, ITALIC, UNDERLINED, MIRRORED, PROPORTIONAL = 1, 2, 4, 8, 16
NORMAL = 2  # the width of a letter, in halves of its height

# The paper, lying down, in millimetres: the German sizes, the big ones, and the American ones for engineers and
# architects. The program stops if a file has another number.
SHEETS = (
    (1189, 841),
    (841, 594),
    (594, 420),
    (420, 297),
    (297, 210),
    (210, 148),
    (1000, 707),
    (330, 240),
    (450, 330),
    (625, 450),
    (880, 625),
    (1230, 880),
    (279, 216),
    (432, 279),
    (559, 432),
    (864, 559),
    (1118, 864),
    (305, 229),
    (457, 305),
    (610, 457),
    (914, 610),
    (1219, 914),
    (1016, 711),
    (1067, 762),
)
