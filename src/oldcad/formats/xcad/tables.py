"""The letters that X-CAD's usual font has, and how wide they are."""

from dataclasses import replace

from oldcad.shared.fonts.autosketch import STANDARD
from oldcad.shared.lettering import KNOWN, lines, nearest

GAP = 0.3  # after a letter, in widths of one. It can be changed for each text
# Widths of the letters that aren't as wide as the rest, measured from a plot.
WIDTHS = {
    **dict.fromkeys("!|i", 0),
    **dict.fromkeys(".,:;", 0.12),
    "'": 0.15,
    **dict.fromkeys("()1Il¹", 0.25),
    **dict.fromkeys("[]{}°", 0.3),
    '"': 0.4,
    **dict.fromkeys(" ^±²³", 0.5),
    "÷": 0.75,
    "j": 0.87,
}
LETTERS = {chr(code) for code in range(32, 127)} - set("<>`~") | set("¡£©®°±²³¹¼½¾¿ÅÆÇØåæç÷ø")
# What looks most like some of the ones that it doesn't have.
NEAR = str.maketrans({"<": "(", ">": ")", "`": "'", "´": "'", "~": "-", "×": "x", "µ": "u", "ß": "ss", "·": "."})


def known(text):
    """The text in letters that there are lines for."""
    return "".join(letter if letter == "\n" else nearest(letter, LETTERS) for letter in text.translate(NEAR))


def length_of(text):
    """How long a text is, in widths of a letter."""
    return max(0, sum(WIDTHS.get(letter, 1) + GAP for letter in known(text)) - GAP)


def lines_of(text):
    """A text as lines. They only have to do until X-CAD draws it again, as its own letters aren't here."""
    plain = "".join(letter if letter == "\n" else nearest(letter, KNOWN[STANDARD].letters) for letter in text.text)
    return lines(replace(text, text=plain, font=STANDARD, letter_spacing=0, length=0))
