"""Compares colours."""

import colorsys


def distance(one, other):
    """How different two colours look, roughly."""
    return sum(share * (a - b) ** 2 for share, a, b in zip((3, 6, 1), one, other, strict=True))


def apart(one, other):
    """How different two colours look, for a program that only has a few. The hue matters most, if they have one."""
    (a, b, c), (d, e, f) = (colorsys.rgb_to_hsv(*(part / 255 for part in rgb)) for rgb in (one, other))
    turn = abs(a - d)
    return 4 * min(turn, 1 - turn) * min(b, e) + abs(b - e) / 2 + abs(c - f) / 2
