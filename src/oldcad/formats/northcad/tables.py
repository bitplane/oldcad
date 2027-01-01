"""The colours of NorthCAD-3D on a VGA screen, which were read off that."""

from functools import lru_cache

from oldcad.formats.northcad.document import PALETTE

BLACK = 0, 0, 0
_LEVELS = bytes.fromhex("""
    000000 0000a2 00a200 20b6b6 a2202c b600b6 b6ae00 a2a2a2
    380055 0000f7 59ba59 3ca2ff b62055 b649ff a2a200 b68eff
    285530 0000b6 00b600 00f3a2 a25100 a200a2 b6ff3c a2ffb6
    285151 0000df 00df00 3ccbff b65155 a251f3 a2ff00 a2ffff
    5d2020 3000a2 006500 20b6d3 ff1400 e7288e e78e00 f3a2a2
    510051 0000ff 51aa51 3c8eff f33c4d ff00ff f3a200 ffa2ff
    515528 6500cb 00cb00 00ff9a ff5100 ff51b6 ffff00 f3f3a2
    515151 0000eb 00f300 3cb6ff f35151 d73cd7 dfcf00 ffffff
""")
COLOURS = tuple(tuple(_LEVELS[place : place + 3]) for place in range(0, len(_LEVELS), 3))


def shown(numbers):
    """The red, green and blue of each colour of a drawing, given the numbers for all but the first."""
    return (BLACK, *(COLOURS[number % PALETTE] for number in numbers))


def apart(one, other):
    """How different two colours look, roughly."""
    return sum(share * (a - b) ** 2 for share, a, b in zip((3, 6, 1), one, other, strict=True))


@lru_cache(maxsize=4096)
def nearest(rgb):
    """The colour of the program's that's most like another one."""
    return min(COLOURS, key=lambda other: apart(other, rgb))
