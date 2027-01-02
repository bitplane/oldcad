"""Makes symbols for OCAD, which say how the objects that have their number look."""

import struct

from oldcad.formats.ocad import document as raw

HEAD = struct.Struct("<HhHBBhBB8x")
SIDE = 22  # dots each way in the small picture of a symbol
# The sixteen colours that those can have.
PICTURE = (
    *((0, 0, 0), (128, 0, 0), (0, 128, 0), (128, 128, 0), (0, 0, 128), (128, 0, 128), (0, 128, 128), (128, 128, 128)),
    *((192, 192, 192), (255, 0, 0), (0, 255, 0), (255, 255, 0), (0, 0, 255), (255, 0, 255), (0, 255, 255)),
    (255, 255, 255),
)
WHITE = 15


def symbol(number, kind, name, colours, body, extent=0, hidden=False, rgb=(0, 0, 0), words=False):
    """A symbol whose part after the head is given."""
    head = HEAD.pack(raw.SYMBOL + len(body), number, kind, words, 0, extent, 0, raw.HIDDEN * hidden)
    bits = bytearray(32)
    for colour in colours:
        bits[colour >> 3 & 31] |= 1 << (colour & 7)
    return raw.Symbol(head + bits + raw.string(name, 32) + _picture(kind, words, rgb) + body)


def _picture(kind, words, rgb):
    """What the button of a symbol shows."""
    near = min(range(WHITE), key=lambda n: sum((a - b) ** 2 for a, b in zip(PICTURE[n], rgb, strict=True)))
    if kind == raw.AREA:

        def inside(x, y):
            return 3 <= x < 19 and 3 <= y < 19
    elif kind == raw.POINT:

        def inside(x, y):
            return (x - 10.5) ** 2 + (y - 10.5) ** 2 < 20
    elif kind == raw.TEXT or words:

        def inside(x, y):
            return 4 <= y < 18 and 10 <= x < 12 or 16 <= y < 18 and 5 <= x < 17
    elif kind == raw.RECTANGLE:

        def inside(x, y):
            return 2 <= x < 20 and 4 <= y < 18 and not (3 <= x < 19 and 5 <= y < 17)
    else:

        def inside(x, y):
            return 2 <= x < 20 and 10 <= y < 12

    found = bytearray()
    for y in range(SIDE):
        dots = [near if inside(x, y) else WHITE for x in range(SIDE)]
        found += bytes(a << 4 | b for a, b in zip(dots[::2], dots[1::2], strict=True)) + b"\0"
    return bytes(found)


def _parts(parts):
    return b"".join(map(raw.part_bytes, parts))


def point(parts):
    data = _parts(parts)
    return struct.pack("<2H", len(data) // 8, 0) + data


def line(colour, width, ends=raw.FLAT, main=0, gap=0, symbols=0, apart=0, parts=(), end=None):
    """A line with dashes of one length, and the parts of a symbol that's in the middle of each gap.

    `end` is how long its first and last dashes are, if that's not the same.
    """
    data = _parts(parts)
    sizes = len(data) // 8, 0, 0, 0, 0
    return struct.pack(
        "<38h", colour, width, ends, 0, 0, main, main if end is None else end, gap, 0, 0, 0, symbols, apart, *[0] * 19, *sizes, 0
    ) + data  # fmt: skip


def area(fill=None, hatch=None, width=0, clear=0, angles=(0,)):
    """An area with a colour, lines of another one, or both."""
    hatched = len(angles) if hatch is not None else 0
    first, second = (*angles, 0)[:2]
    lines = (hatched, hatch or 0, width, clear, first, second)
    return struct.pack("<9h14x", 0, int(fill is not None), fill or 0, *lines)


def text(font, line=120):
    """How a text looks, without any of what's for paragraphs."""
    found = raw.string(font.name, 32)
    found += struct.pack("<3hBB3h", font.colour, font.size, font.weight, font.italic, 0, font.letters, font.words, font.align)  # fmt: skip
    # There's no second font, but it has a size.
    return (found + struct.pack("<h", line)).ljust(230, b"\0") + struct.pack("<2h6x", 10, 400)
