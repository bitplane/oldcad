"""What the program's numbers stand for."""

import math

PAPER = 0, 0, 0
COLOURS = (
    (0, 0, 0),
    (0, 0, 170),
    (0, 170, 0),
    (0, 170, 170),
    (170, 0, 0),
    (170, 0, 170),
    (170, 85, 0),
    (170, 170, 170),
    (85, 85, 85),
    (85, 85, 255),
    (85, 255, 85),
    (85, 255, 255),
    (255, 85, 85),
    (255, 85, 255),
    (255, 255, 85),
    (255, 255, 255),
)
WHITE = 15
# The line structures that it starts with, in dots of the screen. Each is a 20th of an inch on paper.
STYLES = ((), (2, 2), (4, 4), (3, 2, 1, 2), (2, 2, 2, 2, 6, 2), (8, 8), (6, 2), (7, 1))
WIDTHS = 8
LAYERS = 120

# The units that a drawing can be shown in: mm, cm, m, km, inches, and feet with inches. Its numbers are
# always in centimetres for the first four and inches for the others, and the program takes any other for the last.
METRIC = 1, 2, 3, 4
CENTIMETRES, FEET_AND_INCHES = 2, 6

NORMAL, BOLD, ITALIC, UNDERLINED = range(4)
ALIGNS = "left", "centre", "right"
SLANT = math.atan(0.4)
GAP = 0.25  # after each letter, in heights. They're all as wide as they're tall, with this
