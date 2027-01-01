"""Micro CADAM's groups: a folder of drawings, with lists of what they're called.

A drawing's file only has a number for a name, such as MC010023.XXX, and the program finds
it in the list of the user that it belongs to. `add` puts a file that `write` made into a
group, and makes the group if there isn't one.

    data, notes = microcadam.write(drawing)
    group.add("C/MCADAM/PLANS", data, "WHEEL,2")

Then log on as `PLANS,DATA` and call `WHEEL,2`.
"""

import re
import struct
from dataclasses import dataclass
from pathlib import Path

from oldcad.errors import FormatError, UnknownFormat
from oldcad.formats.microcadam.document import accepts

ENTRY = 32  # bytes, of which the list's header has as many
CONTROL = "GROUPCTL.XXX"
MOST_USERS, MOST_DRAWINGS = 99, 9999
USED = b"\xaa\xaa"


@dataclass
class Entry:
    name: str  # with a comma before the second part
    number: str  # of its file
    mark: str  # N1, or P1 if it has plot data


def _split(name):
    """A name as the 20 bytes that it is in a list. It has a sheet as well, which is 1 if nobody says."""
    first, _, second = name.upper().partition(",")
    first, second = first.strip(), second.strip() or "1"
    if not re.fullmatch(r"[ -+\--~]{1,16}", first) or not re.fullmatch(r"[ -+\--~]{0,4}", second):
        raise FormatError(f"{name!r} can't be a name in Micro CADAM: it's up to 16 letters, a comma, and up to 4 more")
    return first.encode().ljust(16) + second.encode().ljust(4)


def listing(data):
    """The drawings in a user's list, such as DATA00.XXX, in its order."""
    if len(data) < ENTRY or data[14:16] != b"CT":
        raise FormatError("Not one of Micro CADAM's lists")
    found, seen, place = [], set(), struct.unpack_from("<H", data)[0]
    while place and place not in seen and ENTRY * (place + 1) <= len(data):
        seen.add(place)
        entry = data[ENTRY * place : ENTRY * (place + 1)]
        name, more, number, mark = (
            entry[a:b].decode("cp437").rstrip() for a, b in ((4, 20), (20, 24), (24, 30), (30, 32))
        )
        found.append(Entry(f"{name},{more}" if more else name, number, mark))
        place = struct.unpack_from("<H", entry)[0]
    return found


def names(folder):
    """What every drawing in a group is called, by the name of its file."""
    found = {}
    for path in sorted(Path(folder).iterdir()):
        if re.fullmatch(r".{1,6}00\.XXX", path.name, re.IGNORECASE) and not re.fullmatch(
            r"MC\d{6}\.XXX", path.name, re.IGNORECASE
        ):
            found |= {f"MC{entry.number}.XXX": entry.name for entry in listing(path.read_bytes())}
    return found


def users(data):
    """The users of a group, from its GROUPCTL.XXX. Their places in it are the first two digits of their files."""
    slots = range(ENTRY, len(data) - 7, 8)
    return [data[at + 2 : at + 8].decode("cp437").rstrip() for at in slots if data[at : at + 2] == USED]


def add(folder, data, name, user="DATA"):
    """Put a drawing into a group for a user to call by its name, and give the path of its file.

    One with the same name is replaced.
    """
    if not accepts(data):
        raise UnknownFormat("Not a Micro CADAM drawing")
    user = user.upper()
    if not re.fullmatch(r"[A-Z0-9]{1,6}", user):
        raise FormatError(f"{user!r} can't be a user of Micro CADAM: it's up to 6 letters")
    folder, called = Path(folder), _split(name)
    folder.mkdir(parents=True, exist_ok=True)
    control, first, second = (_find(folder, name) for name in (CONTROL, f"{user}00.XXX", f"{user}11.XXX"))
    group = control.read_bytes() if control.exists() else bytes([0, 0]) + b" " * 62
    known = users(group)
    if user not in known:
        if len(known) == MOST_USERS:
            raise FormatError("There are too many users in the group")
        known.append(user)
        slots = b"".join(USED + name.encode().ljust(6) for name in known)
        size = -(-len(slots) // ENTRY) * ENTRY
        group = struct.pack("<H", len(known)) + b" " * 30 + slots.ljust(size)
    entries = first.read_bytes() if first.exists() else struct.pack("<7H", 0, 0, 0, 0, 1, 0, 1) + b"CT" + bytes(16)
    old = {entry.name: entry.number for entry in listing(entries)}
    readable = ",".join(part.decode().rstrip() for part in (called[:16], called[16:]) if part.strip())
    number = old.get(readable)
    header, mark = bytearray(entries[:ENTRY]), data[0x32:0x34]
    if number:
        place = next(
            at for at in range(ENTRY, len(entries), ENTRY) if entries[at + 4 : at + 30] == called + number.encode()
        )
        entries = entries[: place + 30] + mark + entries[place + 32 :]
    else:
        files = [int(value[2:]) for value in old.values() if value[2:].isdigit()]
        count = max(files, default=0) + 1
        if count > MOST_DRAWINGS:
            raise FormatError("There are too many drawings in the group")
        number = f"{known.index(user) + 1:02}{count:04}"
        head, last, empty, zero, _, drawings = struct.unpack_from("<6H", header)
        place = len(entries) // ENTRY
        struct.pack_into("<6H", header, 0, head or place, place, empty, zero, place + 1, drawings + 1)
        entries = bytearray(entries)
        entries[:ENTRY] = header
        if last:
            struct.pack_into("<H", entries, ENTRY * last, place)
        entries += struct.pack("<2H", 0, last) + called + number.encode() + mark
    drawing = bytearray(data)
    drawing[2:0x12] = f"{user}00".encode().ljust(16)
    drawing[0x18:0x32] = called + number.encode()
    struct.pack_into("<H", drawing, 0x16, len(old) if readable not in old else list(old).index(readable))
    path = _find(folder, f"MC{number}.XXX")
    path.write_bytes(drawing)
    first.write_bytes(entries)
    control.write_bytes(group)
    if not second.exists():
        second.write_bytes(struct.pack("<7H", 0, 0, 0, 0, 1, 0, 1) + b"CT" + bytes(16))
    return path


def _find(folder, name):
    """A file whose name may be in small letters."""
    return next((path for path in folder.iterdir() if path.name.upper() == name.upper()), folder / name)
