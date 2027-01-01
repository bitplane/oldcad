"""The lengths that the program writes on dimensions and doors."""

FOOT = 12
MILLIMETRES = 25  # that the program counts as an inch


def length_text(dots, step, metric, spaced=True):
    """A length in millimetres, or in feet and inches."""
    if metric:
        return str(dots * step * MILLIMETRES)
    feet, inches = divmod(dots * step, FOOT)
    return f"{feet}'" + (f'{" " * spaced}{inches}"' if inches else "")
