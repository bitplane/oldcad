"""How wide the letters of Arial are, for the programs that write with it and don't say how long a text is."""

import unicodedata

CAPITAL = 0.716  # how high one is, in sizes of the font
LETTER = 0.556  # how wide a figure is
SLANT = 0.2126  # radians, of an italic letter
# How wide each letter of Arial is, from the space to the tilde, for a size of 2048.
_PLAIN = """
2392392d747347371d5561872aa2aa31d4ac2392aa2392394734734734734734734734734734732392394ac4ac4ac473
81f5565565c75c75564e36395c72394005564736aa5c76395566395c75564e35c755678d5565564e32392392393c1473
2aa4734734004734732394734731c71c74001c76aa4734734734732aa4002394734005c74004004002ac2142ac4ac
"""
_BOLD = """
2392aa3cb47347371d5c71e72aa2aa31d4ac2392aa2392394734734734734734734734734734732aa2aa4ac4ac4ac4e3
7cd5c75c75c75c75564e36395c72394735c74e36aa5c76395566395c75564e35c755678d5565564e32aa2392aa4ac473
2aa4734e34734e34732aa4e34e323923947323971d4e34e34e34e331d4732aa4e347363947347340031d23d31d4ac
"""


def _table(rows):
    text = "".join(rows.split())
    return [int(text[place : place + 3], 16) for place in range(0, len(text), 3)]


_WIDTHS = {False: _table(_PLAIN), True: _table(_BOLD)}


def width(text, bold=False):
    """How long a line of text is in Arial, in sizes of the font."""
    widths, found = _WIDTHS[bold], 0
    for letter in unicodedata.normalize("NFD", text):
        if not unicodedata.combining(letter):
            found += widths[ord(letter) - 32] if " " <= letter <= "~" else widths[ord("0") - 32]
    return found / 2048
