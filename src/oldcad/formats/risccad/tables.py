"""What the program's numbers stand for, and the letters and symbols that it draws itself."""

import math
from dataclasses import dataclass

MICROMETRES = {"mm": 1000, "cm": 10000, "m": 1000000, "in": 25400, "ft": 304800, "yd": 914400}

# The colours of the RISC OS desktop.
COLOURS = (
    (255, 255, 255),
    (221, 221, 221),
    (187, 187, 187),
    (153, 153, 153),
    (119, 119, 119),
    (85, 85, 85),
    (51, 51, 51),
    (0, 0, 0),
    (0, 68, 153),
    (238, 238, 0),
    (0, 204, 0),
    (221, 0, 0),
    (238, 238, 187),
    (85, 136, 0),
    (255, 187, 0),
    (0, 187, 255),
)
# Dashes and gaps in millimetres on paper.
STYLES = ((), (2, 2), (6, 2, 2, 2), (6, 2, 2, 2, 2, 2), (12, 4, 4, 4), (0.5, 0.5))

LAYERS = 32
LAYER_NAME = 23
# The name, thickness in tenths of a millimetre, colour and style of each layer in a new drawing.
NAMED_LAYERS = (
    ("Drawing_border_light", 2, 5, 0),
    ("Drawing_border_heavy", 7, 7, 0),
    ("Construction_1", 0, 13, 0),
    ("Construction_2", 0, 13, 0),
    ("Hidden_lines", 3, 5, 1),
    ("Centre_lines", 3, 15, 4),
    ("Hatch_boundary", 0, 12, 0),
    ("Hatching", 3, 5, 0),
    ("Dimensions and notes", 3, 11, 0),
    ("Light_outlines", 3, 5, 0),
    ("Heavy_outlines", 7, 7, 0),
)
NEW_LAYERS = NAMED_LAYERS + tuple((f"Layer_{number}", 0, 7, 0) for number in range(len(NAMED_LAYERS), LAYERS))

SLANT = math.atan(0.5)
HANGING = frozenset("fgjpqy")  # which make a box round a text go lower


@dataclass(frozen=True)
class Symbol:
    """One of the built-in symbols, which have 8 steps in their size. A circle is its centre and its radius."""

    name: str
    lines: str
    circles: tuple = ()
    filled: str = ""  # areas
    dots: tuple = ()  # filled circles


SYMBOLS = {
    0: Symbol("Dot", "", (), "", ((0, 0, 2**0.5),)),
    1: Symbol("Resistor 1", "0,0 1,0/1,-2 1,2 9,2 9,-2 1,-2/9,0 10,0"),
    2: Symbol("Resistor 2", "0,0 1.5,0 2,2 3,-2 4,2 5,-2 6,2 7,-2 8,2 8.5,0 10,0"),
    3: Symbol("Shunt", "0,0 1,0 1,2 3,2 3,-2 5,-2 5,2 7,2 7,-2 9,-2 9,0 10,0"),
    4: Symbol("Capacitor 1", "0,0 2,0/2,-2 2,2/4,2 4,-2/4,0 6,0"),
    5: Symbol("Capacitor 2", "0,0 1,0/1,-2 1,2/4,0 6,0/5,3 7,3/6,2 6,4", (), "3,-2 3,2 4,2 4,-2"),
    6: Symbol("Diode", "0,0 1,0/1,-2 1,2 4,0 1,-2/4,-2 4,2/4,0 6,0"),
    7: Symbol("Zener", "0,0 1,0/1,-2 1,2 4,0 1,-2/3,-3 4,-2 4,2 5,3/4,0 6,0"),
    8: Symbol("LED", "0,0 1,0/1,-2 1,2 4,0 1,-2/4,-2 4,2/4,0 6,0/3,2.5 4,4/2,2.5 3,4"),
    9: Symbol("Thyristor", "0,0 1,0/1,-2 1,2 4,0 1,-2/4,-2 4,2/4,0 6,0/2.5,-5 2.5,-2 2,-3/3,-3 2.5,-2"),
    10: Symbol("Transistor 1", "0,0 4,0/4,-3 4,3/4,-1 8,-4 8,-6/4,1 8,4 8,6/7,-2.5 6,-2.5 6,-3.5", ((6, 0, 5),)),
    11: Symbol("Transistor 2", "0,0 4,0/4,-3 4,3/4,-1 8,-4 8,-6/4,1 8,4 8,6/5,-2.5 6,-2.5 6,-1.5", ((6, 0, 5),)),
    12: Symbol("FET 1", "0,0 4,0/4,-3 4,3/4,2 6,2 6,6/4,-2 6,-2 6,-6/5,-1 6,-2 5,-3", ((6, 0, 29**0.5),)),
    13: Symbol("FET 2", "0,0 4,0/4,-3 4,3/4,2 6,2 6,6/4,-2 6,-2 6,-6/5,-1 4,-2 5,-3", ((6, 0, 29**0.5),)),
    14: Symbol("Coil 1", "0,0 1,0 1,1 2,2 3,1 3,0 3,1 4,2 5,1 5,0 5,1 6,2 7,1 7,0 8,0"),
    15: Symbol(
        "Coil 2", "0,0 1,0 1,1 2,2 3,1 3,0 3,1 4,2 5,1 5,0 5,1 6,2 7,1 7,0 7,1 8,2 9,1 9,0 9,1 10,2 11,1 11,0 12,0"
    ),
    16: Symbol("Terminal 1", "", ((0, 0, 2),), "", ((0, 0, 1),)),
    17: Symbol("Terminal 2", "-2,-2 -2,2 2,2 2,-2 -2,-2", (), "-1,-1 -1,1 1,1 1,-1"),
    18: Symbol(
        "Chassis", "0,0 0,-2/-3,-2 3,-2 2,-4/2,-2 1,-4/1,-2 0,-4/0,-2 -1,-4/-1,-2 -2,-4/-2,-2 -3,-4/-3,-2 -4,-4"
    ),
    19: Symbol("Earth", "0,0 0,-6/-3,-6 3,-6/-2,-7 2,-7/-1,-8 1,-8", ((0, -6, 4),)),
    20: Symbol("N link", "0,0 10,0/1,-2 1,2 9,2 9,-2 1,-2"),
    21: Symbol("Fuse", "0,0 1,0/1,-2 1,2 9,2 9,-2 1,-2/9,0 10,0", (), "1,-2 1,2 2,2 2,-2"),
    22: Symbol("Voltmeter", "2,2 0,-2 -2,2", ((0, 0, 5),)),
    23: Symbol("Ammeter", "-2,-2 0,2 2,-2/1,0 -1,0", ((0, 0, 5),)),
    24: Symbol("Op-amp", "0,5 1,5/0,-5 1,-5/1,-8 1,8 15,0 1,-8/15,0 16,0/2,4 4,4/3,5 3,3/2,-4 4,-4"),
    25: Symbol("Motor", "", ((0, 0, 5),), "-5,-2 -5,2 -6,2 -6,-2/5,-2 5,2 6,2 6,-2"),
    26: Symbol("Crystal", "0,0 2,0/2,-2 2,2/7,2 7,-2/7,0 9,0", (), "3,-2 3,2 6,2 6,-2"),
    50: Symbol("Contact N/O", "0,4 8,4", ((0, 0, 1), (8, 0, 1))),
    51: Symbol("Contact N/C", "0,1 8,1", ((0, 0, 1), (8, 0, 1))),
    52: Symbol("Button N/O", "0,4 8,4", ((0, 0, 1), (8, 0, 1)), "2,4 2,6 6,6 6,4"),
    53: Symbol("Button N/C", "0,-1 8,-1/4,-1 4,4/0,4 8,4", ((0, 0, 1), (8, 0, 1)), "2,4 2,6 6,6 6,4"),
    54: Symbol("Switch N/O", "1,0 8,4", ((0, 0, 1), (8, 0, 1))),
    55: Symbol("Switch N/C", "1,0 8,1", ((0, 0, 1), (8, 0, 1))),
    56: Symbol("Relay", "0,0 1.5,0/1.5,-4 1.5,4 8.5,4 8.5,-4 1.5,-4/8.5,0 10,0"),
    57: Symbol("Lamp", "-3,4 3,-4/3,4 -3,-4", ((0, 0, 5),)),
}
