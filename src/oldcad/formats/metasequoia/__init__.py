"""Reads and writes models from Metasequoia LE 2.1, for Windows."""

from oldcad.formats.metasequoia.convert import convert
from oldcad.formats.metasequoia.document import Document, accepts
from oldcad.formats.metasequoia.write import LIMITS, write
from oldcad.shared.beside import nothing

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False, beside=nothing):
    """Read a model from bytes. A tolerant one gives what can be read of a damaged file."""
    document = Document.parse(data, tolerant)
    document.beside = beside
    return convert(document)
