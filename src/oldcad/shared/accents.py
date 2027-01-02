"""Letters with accents, for a picture in a font that only has the ones without."""

import unicodedata
from functools import lru_cache

# The lines of each accent, whose points are from -1 to 1 across a letter and upwards from its top, in the same steps.
ABOVE = {
    "\u0300": ["-0.5,0.9 0.2,0.3"],
    "\u0301": ["0.5,0.9 -0.2,0.3"],
    "\u0302": ["-0.6,0.3 0,0.9 0.6,0.3"],
    "\u0303": ["-0.7,0.4 -0.3,0.7 0.3,0.4 0.7,0.7"],
    "\u0304": ["-0.6,0.5 0.6,0.5"],
    "\u0306": ["-0.6,0.9 -0.3,0.4 0.3,0.4 0.6,0.9"],
    "\u0307": ["0,0.4 0,0.6"],
    "\u0308": ["-0.5,0.4 -0.5,0.6", "0.5,0.4 0.5,0.6"],
    "\u030a": ["-0.3,0.6 0,0.9 0.3,0.6 0,0.3 -0.3,0.6"],
    "\u030b": ["-0.1,0.9 -0.5,0.3", "0.6,0.9 0.2,0.3"],
    "\u030c": ["-0.6,0.9 0,0.3 0.6,0.9"],
}
BELOW = {"\u0327": ["0,0 0.2,-0.4 -0.3,-0.6"], "\u0328": ["0.4,0 0.1,-0.4 0.5,-0.6"]}
ACROSS = "\u0338"
# Lines over a letter, from -1 to 1 across it and from its bottom at 0 to its top at 1.
OVER = {"\u0335": ["-0.9,0.5 0.3,0.5"], "\u0347": ["-1.2,0.4 0.4,0.4", "-1.2,0.6 0.4,0.6"]}
OTHERS = {
    "ß": "ss",
    "ø": "o" + ACROSS,
    "Ø": "O" + ACROSS,
    "⌀": "O" + ACROSS,
    "ı": "i",
    "µ": "u",
    "μ": "u",
    "ł": "l",
    "Ł": "L",
}
# What's near enough to these, if there's no other font on the computer that has them.
ROUGHLY = {
    "æ": "ae",
    "Æ": "AE",
    "œ": "oe",
    "Œ": "OE",
    "£": "L\u0335",
    "€": "C\u0347",
    "¼": "1/4",
    "½": "1/2",
    "¾": "3/4",
    "×": "x",
    "–": "-",
    "—": "-",
    "−": "-",
    "‚": ",",
    "„": ",,",
    "¦": "|",
}


def plain(text, font, roughly=False):
    """The text with only letters that the font has, if they're all that's missing, and the accents to put on them.

    Each accent is with the number of its letter.
    """
    found, marks = [], []
    for letter in text:
        parts = letter
        if not has(font, letter):
            parts = OTHERS.get(letter) or roughly and ROUGHLY.get(letter) or unicodedata.normalize("NFD", letter)
            bases = [part for part in parts if not unicodedata.combining(part)]
            if not all(has(font, base) for base in bases):
                parts = letter
        for part in parts:
            if part in ABOVE or part in BELOW or part in OVER or part == ACROSS:
                marks.append((max(0, len(found) - 1), part))
            elif not unicodedata.combining(part) or parts == letter:
                found.append(part)
    return "".join(found), marks


def lines(mark, box, capital):
    """An accent on a letter, given the box round that and the height of a capital. Down is more, as in a picture."""
    left, top, right, bottom = box
    middle, half = (left + right) / 2, capital / 3
    if mark == ACROSS:
        out = capital / 12
        return [[(left + out, bottom + out), (right - out, top - out)]]
    if mark in OVER:
        points = [[tuple(map(float, point.split(","))) for point in stroke.split()] for stroke in OVER[mark]]
        return [
            [(middle + x * (right - left) / 2, bottom + y * (top - bottom)) for x, y in stroke] for stroke in points
        ]
    start = top if mark in ABOVE else bottom
    strokes = ABOVE.get(mark) or BELOW[mark]
    points = [[tuple(map(float, point.split(","))) for point in stroke.split()] for stroke in strokes]
    return [[(middle + x * half, start - y * half) for x, y in stroke] for stroke in points]


@lru_cache(maxsize=4096)
def has(font, letter):
    """Whether a font has a letter, and not just the box that it has for any that it lacks."""
    return letter.isascii() or letter.isspace() or bytes(font.getmask(letter)) != bytes(font.getmask("\uffff"))
