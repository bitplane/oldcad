"""Makes the texts of a MegaCAD file."""

import math

from oldcad.formats.megacad import document as raw
from oldcad.formats.megacad import letters
from oldcad.model.shapes import Line, Text

LEAN = math.radians(12)  # of a font of Windows that's in italics
BETWEEN = 1.6  # heights of a capital from one line to the next, if nobody changed it


def plain(value, version=raw.NEWEST):
    """A number with only as many figures as the file has room for."""
    return value if version == raw.LONG else float(f"{value:.7g}")


def is_own(font):
    """Whether a font is one of the program's, and not one of Windows."""
    return font.lower().endswith(".vft")


def shapes(words, size, pen):
    """A text, and a line through it if it has one."""
    lines = [letters.said(line).rstrip() for line in words.lines]
    if not any(line.strip() for line in lines):
        return []
    text = made(words, lines, size, pen)
    found = [text]
    if words.bits & raw.STRUCK:
        cos, sin = math.cos(text.angle), math.sin(text.angle)
        for number, _ in enumerate(lines):
            up = (letters.STRUCK - number * text.line_spacing) * text.height
            x, y = text.position[0] - up * sin, text.position[1] + up * cos
            found.append(Line([(x, y), (x + text.length * cos, y + text.length * sin)], pen))
    return found


def made(words, lines, size, pen):
    """A `Text` with some lines."""
    lean, angle, wide, high, gap, between, x, y, *_ = words.numbers
    wide, high, gap = wide * size, high * size, gap * size
    own = is_own(words.font)
    text = "\n".join(lines)
    if words.bits & raw.DOWN:
        text = "\n".join("".join(lines))
    longest = max(map(len, text.split("\n")))
    up = letters.UNDER * high
    x, y = x * size - up * math.sin(angle), y * size + up * math.cos(angle)
    slant = math.pi / 2 - lean
    long = longest * wide + (longest - 1) * gap
    if not own:
        slant += LEAN * bool(words.bits & raw.ITALIC)
        long = 0 if words.bits & raw.DOWN else math.hypot(*words.numbers[8:10]) * size
    spacing = gap - wide * letters.GAP / letters.ACROSS if own else gap
    spacing = 0 if not wide or abs(spacing) < 1e-5 * wide else plain(spacing / wide)
    if spacing and len(lines) > 1:
        long = 0  # or the gaps of each line would fill it
    return Text(
        (plain(x), plain(y)),
        text,
        words.font.lower() if own else words.font,
        plain(high),
        plain(wide),
        plain(angle),
        0 if abs(slant) < 1e-6 else plain(slant),
        letter_spacing=spacing,
        line_spacing=plain(BETWEEN * (between or 1)),
        proportional=not own,
        underlined=bool(words.bits & raw.UNDERLINED),
        bold=bool(words.bits & raw.BOLD),
        pen=pen,
        length=max(plain(long), 0),
    )
