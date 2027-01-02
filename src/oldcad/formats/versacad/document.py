"""Files from VersaCAD for DOS. They have the same records as those from a Macintosh, with the numbers the other way."""

import struct
from dataclasses import dataclass

from oldcad.errors import UnknownFormat
from oldcad.formats.versacad import tables
from oldcad.formats.versacad.swap import swapped
from oldcad.formats.versacadmac import document as raw

VERSIONS = 50, 52, 53, 54, 60, 70, 80  # 5.3 writes 52
BLOCK = 512  # a drawing is a number of these


@dataclass
class Document(raw.Document):
    tables = tables

    @staticmethod
    def opened(content):
        if not accepts(content):
            raise UnknownFormat("Not a VersaCAD drawing")
        return tables.DosFile(swapped(content, True))

    def to_bytes(self):
        data = super().to_bytes()
        return data if self.library else data + bytes(-len(data) % BLOCK)


def accepts(content):
    """Whether it could be a drawing or a library. Its first record is always of kind 1, and has the version."""
    if len(content) < raw.PREFIX or content[:2] != b"\0\x08":
        return False
    version, start, _, symbols, records, slots = struct.unpack_from("<6H", content, 2)
    if version not in VERSIONS:
        return False
    if start:
        codes = content[raw.SIZE + 1 : raw.SETTINGS * raw.SIZE : raw.SIZE]
        return start >= raw.SETTINGS and all(code >> 3 == kind for kind, code in enumerate(codes, 2))
    first = content[raw.LIBRARY_START * raw.SIZE :][:2]
    empty = not any(content[raw.SIZE : raw.LIBRARY_START * raw.SIZE])
    return 0 < slots and symbols <= records and empty and (not any(first) or first[1:] == b"\x58")
