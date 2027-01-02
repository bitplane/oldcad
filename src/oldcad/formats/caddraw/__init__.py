"""Reads and writes drawings and libraries of symbols from CAD/DRAW 1, for Windows 3.1."""

from oldcad.formats.caddraw.convert import convert
from oldcad.formats.caddraw.document import Document, Settings, accepts
from oldcad.formats.caddraw.write import LIMITS, write
from oldcad.shared import native
from oldcad.shared.beside import nothing

__all__ = [
    "LIMITS",
    "Document",
    "accepts",
    "read",
    "write",
]


def read(data, tolerant=False, beside=nothing):
    """Read a drawing from bytes. A tolerant one gives whatever can be read of a damaged file.

    The sheet, the unit and the names of the layers are in another file, with the same name but ending in `.mpi`.
    """
    settings = beside("*.mpi")
    return native.in_common(convert(Document.parse(data, tolerant, Settings.parse(settings) if settings else None)))
