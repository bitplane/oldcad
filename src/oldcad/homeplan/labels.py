"""The lengths that the program writes on dimensions, walls and doors."""

import math

STEPS = 32  # to an inch
FOOT = 12


def length_text(steps, metric):
    """A length in millimetres, or in feet and inches with a fraction."""
    whole = math.floor(steps + 1e-6)
    if metric:
        return f"{whole}mm"
    inches, part = divmod(whole, STEPS)
    feet, inches = divmod(inches, FOOT)
    fraction = ""
    if part:
        size = math.gcd(part, STEPS)
        fraction = f" {part // size}/{STEPS // size}"
    return f"{feet}' {inches}{fraction}\"" if feet else f'{inches}{fraction}"'


def door_text(steps, metric):
    """The width of a door, which doesn't have fractions."""
    return length_text(steps if metric else math.floor(steps / STEPS + 1e-6) * STEPS, metric)


def level(angle):
    """The angle of a text along a line, so that it isn't upside down. One that goes straight up is read from the right."""
    turned = math.remainder(angle, math.pi)
    return math.pi / 2 if math.isclose(abs(turned), math.pi / 2, abs_tol=1e-9) else turned
