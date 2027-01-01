"""The sizes that MicroCAD writes beside lines, rectangles and boxes. They aren't in the file."""

import math

from oldcad.formats.microcad import document as raw

# How far across and up from the middle of a line the bottom right of its size is, in dots.
LEVEL = 5, 3
UPRIGHT = -5, -7
SLOPING = -5, -12
NARROW = " ./"  # what takes up a dot less than it does in other text


def edges(record):
    """The two ends of each line that has its size written on it, as they are in the file."""
    if record.kind == raw.LINE:
        return [(record.start, record.end)]
    left, top, near = map(min, record.start, record.end)
    right, bottom, far = map(max, record.start, record.end)
    found = [((left, top, near), (left, bottom, near)), ((left, top, near), (right, top, near))]
    if record.kind == raw.BOX:
        found.append(((left, top, near), (left, top, far)))
    return found


def written(length, units):
    """What it writes for a length in dots. It never rounds up."""
    length = int(length)
    if units == raw.TENTHS:
        return f"{length // 10}.{length % 10}"
    if units == raw.FEET:
        feet, inches = divmod(length, 12)
        return (f"{feet}'" if feet else "") + (f'{inches}"' if inches or not feet else "")
    if units == raw.SIXTEENTHS:
        whole, part = divmod(length, 16)
        size = math.gcd(part, 16)
        return " ".join(([str(whole)] if whole else []) + ([f"{part // size}/{16 // size}"] if part else [])) or "0"
    return str(length)
