"""Where the letters of a text go.

OCAD measures its fonts by the size of an m, and the space between letters in percent of how wide a space is.
Everything here is in hundredths of a millimetre, from the point of the text, before it's turned.
"""

import re
from dataclasses import dataclass

from oldcad.formats.ocad import document as raw
from oldcad.shared import typefaces

POINT = 2540 / 72 / 10  # a tenth of one
TAB = re.compile("\t")


@dataclass
class Look:
    """The measures of a font."""

    font: raw.Font

    def __post_init__(self):
        self.face = typefaces.face_of(self.font.name)
        self.size = self.font.size * POINT
        self.more = self.font.letters / 100 * self.width(" ")  # after each letter

    def width(self, text):
        return self.face.width(text, self.font.bold) / self.face.size * self.size

    def length(self, text):
        """With the space after each letter, and wider spaces."""
        wider = text.count(" ") * self.width(" ") * (self.font.words / 100 - 1)
        return self.width(text) + len(text) * self.more + wider

    @property
    def capital(self):
        return self.face.capital / self.face.size * self.size

    @property
    def above(self):
        """How far the top of a box is above the first line of text."""
        rise, high = self.face.rise / self.face.size, 1 / self.face.size
        return (rise + high - 1) * self.size

    @property
    def below(self):
        """How far the bottom of the box round a text is below its last line."""
        return (1 - self.face.rise) / self.face.size * self.size


@dataclass
class Row:
    """A piece of text on a line, and how much wider its spaces are if they fill the line."""

    text: str
    x: float
    y: float
    length: float
    more: float = 0


def rows(symbol, text, wide=None):
    """The lines of a text with the rows that its symbol says. They only wrap if there's a width."""
    look = Look(symbol.font)
    line, after, first, others = symbol.paragraphs
    step = line / 100 * look.size
    under = symbol.underline[1] + symbol.underline[2] if symbol.underline else 0
    align = symbol.font.align
    found, ends, y = [], [], 0
    for paragraph in text.split("\n"):
        pieces = _wrapped(look, paragraph, wide, first, others) if wide else [paragraph]
        for number, piece in enumerate(pieces):
            left = others if number else first
            if "\t" in piece:
                new = _tabbed(look, piece, left, y, symbol.tabs)
            else:
                size = look.length(piece)
                room = wide - left if wide else 0
                spaces = piece.count(" ")
                full = align == raw.JUSTIFIED and wide and number < len(pieces) - 1 and spaces
                x = left + {raw.MIDDLE: (room - size) / 2, raw.RIGHT: room - size}.get(align, 0)
                new = [Row(piece, x, y, room if full else size, (room - size) / spaces if full else 0)]
            found += new
            ends.append((new[0].x if new else left, max((row.x + row.length for row in new), default=left), y))
            y -= step
        y -= after + under
    return found, ends


def _wrapped(look, text, wide, first, others):
    """A paragraph as lines that fit in a width."""
    found, line = [], ""
    for word in text.split(" "):
        longer = f"{line} {word}" if line or found else word
        room = wide - (others if found else first)
        if line and look.length(longer) > room:
            found.append(line)
            line = word
        else:
            line = f"{line} {word}" if line else word
    return [*found, line]


def _tabbed(look, text, left, y, tabs):
    """What's between the tabs of a line. After the last place there's a tab each time its own width further."""
    found, x = [], left
    for number, piece in enumerate(TAB.split(text)):
        if number:
            x = next((tab for tab in tabs if tab > x + 1e-6), x + look.width("    "))
        size = look.length(piece)
        if piece:
            found.append(Row(piece, x, y, size))
        x += size
    return found


def words(look, row):
    """Each word of a row by itself with its place, as the spaces aren't the usual ones."""
    x, space = row.x, look.length(" ") + row.more
    for word in row.text.split(" "):
        size = look.length(word)
        if word:
            yield Row(word, x, row.y, size)
        x += size + space


def along(look, text, length):
    """Where each letter on a line begins, for a line of a length."""
    size = look.length(text)
    align, more = look.font.align, 0
    if align == raw.JUSTIFIED:
        size = look.width(text)
        more = (length - size) / max(len(text) - 1, 1)
    place = {raw.MIDDLE: (length - size) / 2, raw.RIGHT: length - size}.get(align, 0)
    found = []
    for letter in text:
        wide = look.width(letter)
        if letter != " ":
            found.append((letter, place, wide))
        place += wide + more if align == raw.JUSTIFIED else look.length(letter)
    return found
