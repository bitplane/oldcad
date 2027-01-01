"""Reads and writes drawings and parts from MTcad 2.22, a Japanese drafting program for Windows."""

from oldcad.formats.mtcad.convert import convert
from oldcad.formats.mtcad.document import Document, accepts
from oldcad.formats.mtcad.write import LIMITS, write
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

    The drawings and texts that are linked to it are in other files.
    """
    document = Document.parse(data, tolerant)
    document.beside = beside
    return convert(document)
