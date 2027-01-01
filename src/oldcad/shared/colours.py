"""Compares colours."""


def distance(one, other):
    """How different two colours look, roughly."""
    return sum(share * (a - b) ** 2 for share, a, b in zip((3, 6, 1), one, other, strict=True))
