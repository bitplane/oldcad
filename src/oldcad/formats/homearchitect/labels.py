"""The lengths that the program writes, and how it breaks texts into lines."""

import math

from oldcad.formats.deltacad.tables import width  # of the letters of Arial

PARTS = 16  # of an inch, that it goes down to


def length_text(inches):
    """A length in feet, inches and a fraction, such as 9'10."""
    whole, part = divmod(math.floor(abs(inches) * PARTS + 0.5), PARTS)
    feet, inches = divmod(whole, 12)
    size = math.gcd(part, PARTS)
    words = [f"{feet}'"] if feet else []
    words += [str(inches) + ("" if feet or part else '"')] if inches or not feet and not part else []
    words += [f"{part // size}/{PARTS // size}"] if part else []
    return words[0] + " ".join(words[1:])


def wrapped(words, room):
    """The lines of a text, with as many words on each as there's room for, in heights of the font."""
    lines = [""]
    for word in words.split(" "):
        longer = f"{lines[-1]} {word}" if lines[-1] else word
        if lines[-1] and width(longer) > room:
            lines.append(word)
        else:
            lines[-1] = longer
    return lines
