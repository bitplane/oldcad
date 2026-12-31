"""Reads the pictures that MacDraft exports, which only have the first kind of PICT in them."""

import struct
from dataclasses import dataclass, field

HEADER = 512
SAME = 8  # added to a code for the box or the shape before
VERBS = "frame", "paint", "erase", "invert", "fill"
SHAPES = {3: "rectangle", 4: "rounded", 5: "oval", 6: "arc", 7: "polygon", 8: "region"}
SKIPPED = {0x02: 8, 0x05: 2, 0x08: 2, 0x09: 8, 0x0A: 8, 0x0B: 4, 0x10: 8, 0x11: 1, 0x03: 2, 0x04: 1, 0x06: 4, 0x0D: 2}


@dataclass
class Picture:
    frames: list = field(default_factory=list)  # the kind, the box and the angles of each line around something
    lines: list = field(default_factory=list)  # with their ends down and across, and the width of the pen
    texts: list = field(default_factory=list)  # with where each line of letters starts, down and across
    bitmaps: list = field(default_factory=list)  # the boxes of letters that are turned


def read(path):
    data = path.read_bytes()
    place, found = HEADER + 10, Picture()

    def take(layout):
        nonlocal place
        values = struct.unpack_from(">" + layout, data, place)
        place += struct.calcsize(">" + layout)
        return values

    def skip(count):
        nonlocal place
        place += count

    pen, box, at, letters = 1, None, (0, 0), (0, 0)
    while (code := take("B")[0]) != 0xFF:
        kind = SHAPES.get(code >> 4)
        if kind:
            verb = VERBS[code & 7]
            if not code & SAME:
                if kind in ("polygon", "region"):
                    skip(take("H")[0] - 2)
                else:
                    box = take("4h")
            angles = take("2h") if kind == "arc" else ()
            if verb == "frame" and pen and kind != "polygon":
                found.frames.append((kind, tuple(box), angles, pen))
        elif code in SKIPPED:
            place += SKIPPED[code]
        elif code == 0x00:
            pass
        elif code == 0x01:
            skip(take("H")[0] - 2)
        elif code == 0x07:
            pen = max(take("2h"))
        elif code in (0x20, 0x21, 0x22, 0x23):
            start = take("2h") if code in (0x20, 0x22) else at
            if code < 0x22:
                at = take("2h")
            else:
                across, down = take("2b")
                at = start[0] + down, start[1] + across
            found.lines.append((start, at, pen))
        elif code in (0x28, 0x29, 0x2A, 0x2B):
            if code == 0x28:
                letters = take("2h")
            else:
                across = take("B")[0] if code in (0x29, 0x2B) else 0
                down = take("B")[0] if code in (0x2A, 0x2B) else 0
                letters = letters[0] + down, letters[1] + across
            [size] = take("B")
            found.texts.append((data[place : place + size].decode("mac_roman").rstrip("\r"), letters))
            place += size
        elif code in (0x2C, 0x2E, 0xA1):
            if code == 0xA1:
                place += 2
            skip(take("H")[0])
        elif code == 0xA0:
            place += 2
        elif code in (0x90, 0x98):
            [row], bounds, _, where, _ = take("H"), take("4h"), take("4h"), take("4h"), take("h")
            found.bitmaps.append(where)
            for _ in range(bounds[2] - bounds[0]):
                skip(take("B")[0] if code == 0x98 else row)
        else:
            raise ValueError(f"{path.name} has an unknown code, {code:#x}")
    return found
