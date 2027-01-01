"""The lengths that the program writes on dimensions."""

import math

PARTS = 16  # of an inch, that it goes down to
FOOT = 12


def length_text(inches):
    """A length in feet, inches and a fraction, such as 9'10 1/8"."""
    whole, part = divmod(math.floor(inches * PARTS + 0.5), PARTS)
    feet, inches = divmod(whole, FOOT)
    size = math.gcd(part, PARTS)
    words = [str(inches)] if inches else []
    words += [f"{part // size}/{PARTS // size}"] if part else []
    return (f"{feet}'" if feet or not words else "") + (" ".join(words) + '"' if words else "")
