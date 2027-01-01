"""Reads and writes drawings and symbols from MagnifiCAD 1.2, for the Amiga."""

from oldcad.formats.magnificad.convert import convert
from oldcad.formats.magnificad.document import Document, accepts
from oldcad.formats.magnificad.write import LIMITS, write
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

    Its symbols are in other files.
    """
    return convert(Document.parse(data, tolerant), tolerant, beside)
