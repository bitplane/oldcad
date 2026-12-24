"""Writes small X-CAD drawings, for what the programs we have can't make."""

import struct

PALETTE = (0x000, 0xFFF, 0xF00, 0x0F0, 0x00F, 0xFF0, 0x0FF, 0xF0F, 0xF00)
SCALE = 100.0  # display units to a millimetre
WIDTH, HEIGHT = 200, 100


def pack(layout, *values):
    return struct.pack(">" + layout, *values)


def name(text, size):
    return text.encode("latin-1").ljust(size, b"\0")


def points(*numbers, sub=0):
    return 3, sub, pack(f"{len(numbers)}d", *numbers)


def text(value):
    return 12, 0, name(value, len(value) + 1 + (len(value) + 1) % 2)


def text_style(height=10, width=6, angle=0, spacing=0.3, slant=0, align=-1, flags=0, line_spacing=1.5):
    numbers = height, width, angle, spacing, slant, align, flags, line_spacing
    return 11, 0, name("STANDARD", 10) + pack("5fbBf", *numbers)


def soft_font(flags, width=0, dashes=(), weight=1, style=0, colour=0, count=None):
    padded = [*dashes, *[0] * (16 - len(dashes))]
    data = pack("BB", 1, 0) + name("", 16) + pack("BB", flags, colour) + name("", 12)
    return 4, 3, data + pack("BBfh16f", weight, style, width, len(dashes) if count is None else count, *padded)


def viewport(title="SHEET", size=(WIDTH, HEIGHT), units=0, origin=(0, 0), scale=SCALE, corner=(0, 0), is_open=1):
    x_max, y_max = (int(length * scale) for length in size)
    x_offset, y_offset = int(corner[0] * SCALE), int((HEIGHT - corner[1]) * SCALE) - y_max
    numbers = *size, units, *origin, scale, x_offset, y_offset, x_max, y_max, 0, 0, x_max, y_max, is_open, *corner
    return 1, 0, name(title, 22) + pack("ddhddd9hdd", *numbers)


def display(*numbers, height=HEIGHT):
    """Points in millimetres as they are in a stroke list."""
    return [
        int(value * SCALE if place % 2 == 0 else (height - value) * SCALE) + 16384
        for place, value in enumerate(numbers)
    ]


def strokes(kind, style, *lists, extents=(0, 0, 9, 9), pattern="", height=HEIGHT):
    words = [style]
    if pattern:
        words += struct.unpack(">6H", name(pattern, 12))
    words += extents
    if kind == 3:
        words.append(100)
    words.append(len(lists))
    for numbers in lists:
        words += [0, len(numbers) // 2 - 1, *display(*numbers, height=height)]
    return kind, pack(f"{len(words)}H", *words)


def mark(number, *numbers):
    return 4, pack(f"{len(numbers) + 2}H", number, len(numbers) // 2, *display(*numbers))


def entity(index, kind, *blocks, lists=(), layer=0, view=0, visible=1, layer_offset=0):
    """An entity, with all of its stroke lists in one group."""
    data = pack("HIHHI", index, 1, kind | visible << 6 | layer << 8, 0x1060 | view, bool(lists))
    data += pack("I4H", bool(blocks), 0, 0, 0, 0)
    for place, (number, sub, block) in enumerate(blocks, 1):
        data += pack("IBBI", place < len(blocks), number, sub, len(block)) + block
    if lists:
        data += pack("IBBI", 0, layer_offset, 0, 1)
        for place, (number, block) in enumerate(lists, 1):
            data += pack("IBBI", place < len(lists), number, 0, len(block)) + block
    return data


def settings(*blocks, palette=PALETTE, colours=bytes(0x80 | layer % 8 for layer in range(256))):
    """The drawing's own settings, with each layer in the colour of the same number."""
    return entity(1, 0, (2, 4, colours), (2, 3, pack(f"{len(palette)}H", *palette)), *blocks)


def sheet(**fields):
    return entity(2, 1, viewport(**fields))


def drawing(*entities, first=None, second=None, revision=100, flags=0, count=None):
    entities = [settings() if first is None else first, sheet() if second is None else second, *entities]
    data = b"".join(entities)
    return b"ACDR" + pack("HIIH", revision, len(entities) if count is None else count, len(data), flags) + data


def plain(*entities, **fields):
    """A drawing saved without stroke lists."""
    return drawing(*entities, flags=1, **fields)
