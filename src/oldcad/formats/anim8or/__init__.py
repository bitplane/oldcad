"""Reads and writes models from Anim8or 0.9, for Windows."""

from oldcad.formats.anim8or.convert import convert
from oldcad.formats.anim8or.document import Document, accepts
from oldcad.formats.anim8or.write import LIMITS, write
from oldcad.shared.beside import nothing

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False, beside=nothing):
    """Read a model from bytes. A tolerant one gives what can be read of a damaged file."""
    document = Document.parse(data, tolerant)
    document.beside = beside
    return convert(document)
