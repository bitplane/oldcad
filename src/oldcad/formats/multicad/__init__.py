"""Reads and writes drawings and saved blocks from MultiCAD 1.30, for the Atari ST."""

from oldcad.formats.multicad.convert import convert
from oldcad.formats.multicad.document import Document, accepts
from oldcad.formats.multicad.write import LIMITS, write
from oldcad.shared.beside import nothing, stays

SETTINGS = "INFFILES"  # the program's folder for the files with the other settings, beside the one for drawings
MOST = 1 << 16  # bytes in one of those, which always has 746

__all__ = [
    "LIMITS",
    "Document",
    "accepts",
    "read",
    "write",
]


def read(data, tolerant=False, beside=nothing):
    """Read a drawing from bytes. A tolerant one gives whatever can be read of a damaged file.

    The names of its layers are in another file.
    """
    document = Document.parse(data, tolerant)
    if document.header:
        name = document.header.name.partition(b"\0")[0].decode("latin-1")
        places = (name, f"{SETTINGS}/{name}", f"../{SETTINGS}/{name}") if stays(name) else ()
        document.read_names(next(filter(None, map(beside, places)), b"")[:MOST])
    return convert(document)
