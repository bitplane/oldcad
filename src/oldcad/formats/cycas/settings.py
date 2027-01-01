"""What a new drawing starts with, which is the same as in a new one from the program."""

import struct

from oldcad.formats.cycas.document import Chunk

NUMBER = 208  # of the version
PENS = (  # the width in millimetres and the colour of each
    (0.13, (0, 0, 0)),
    (0.18, (1, 0.91875, 0.35)),
    (0.25, (0.666667, 0.0754717, 0.0754717)),
    (0.35, (0.06, 0.06, 0.8)),
    (0.5, (0.399131, 0.226544, 0.477273)),
    (0.7, (0.0795851, 0.439394, 0.0232817)),
    (1, (0.590909, 0.358494, 0.199873)),
    (1.4, (0.242291, 0.405793, 0.424242)),
)
LINES = (
    ("CONTINUOUS", ()),
    ("SHORTDASH", (2.5, 1.5)),
    ("LONGDASH", (4, 1.5)),
    ("DASHDOT", (3.8, 1.5, 0.2, 1.5)),
    ("DOT", (0.2, 2)),
    ("DASHDOTDOT", (3.8, 1.5, 0.2, 1.5, 0.2, 1.5)),
    ("DASHDASHDOT", (3.8, 1.5, 3.8, 1.5, 0.2, 1.5)),
    ("AXIS", (5.8, 1.5, 0.2, 1.5)),
)
CHOSEN, GUIDE = (1, 1, 1), (1, 0.0900002, 1)
SHEET = 20.999999046325684, 29.700000762939453  # centimetres


def pen(number, name, width, colour):
    return Chunk.made("PPEN", number=number, name=name, width=width, colour=colour)


def line(number, name, dashes):
    pairs = [dashes[at : at + 2] for at in range(0, len(dashes), 2)]
    full = [*pairs, *[(0, 0)] * (3 - len(pairs))]
    return Chunk.made("PLIN", number=number, name=name, total=sum(dashes), count=len(pairs), dashes=full)


def start(scale, paper, pens, lines):
    """Every setting, given the pens and the types of line."""
    fixed = {
        "CYCV": struct.pack(">I", NUMBER),
        "PSNP": struct.pack(">10I", 8, *[1] * 9),
        "PPO2": struct.pack(">7I80s256s3dI", 2, 0, 0, 1, 1, 1, 0, b"x-povray", b"cycas.tga", 0.5, 0.5, 0.8, 2),
        "PPR2": struct.pack(">7d2I128s", *SHEET, scale, 0.25, 0.25, 0.25, 1.75, 0, 1, b"lpr"),
        "PHPG": struct.pack(
            *(">3I4d256s256s256s256s", 0, 0, 2, 21, SHEET[1], scale, 0.0025, b"cycas.hpgl"),
            *(b"LT; SP0;", b"LT; SP0; PU 0,0;", b"./plot_lp"),
        ),
        "PDXF": bytes(16),
        "PFLT": bytes(12),
    }
    return [
        *(Chunk(tag, {}, fixed[tag]) for tag in ("CYCV", "PSNP")),
        *(pen(number, *look) for number, look in enumerate(pens)),
        *(line(number, *look) for number, look in enumerate(lines)),
        *(Chunk(tag, {}, fixed[tag]) for tag in ("PPO2", "PPR2", "PHPG", "PDXF", "PFLT")),
        Chunk.made("PVIW", widths=1, black=0, patterns=1, points=0, rooms=1),
        Chunk.made("PROD", area_unit=0, area="QM", volume_unit=0, volume="CBM"),
        Chunk.made("PMSC", scale=scale, unknown=0, view=0, degrees=1, unit=0, linked=1, moves_figures=1),
        Chunk.made("PCOL", background=paper, chosen=CHOSEN, guide=GUIDE),
    ]
