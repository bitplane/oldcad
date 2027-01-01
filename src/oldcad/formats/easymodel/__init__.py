"""Reads and writes models from Easymodel 2.1, for Windows."""

from oldcad.formats.easymodel.convert import convert
from oldcad.formats.easymodel.document import Document, accepts
from oldcad.formats.easymodel.write import LIMITS, write
from oldcad.shared.beside import nothing

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False, beside=nothing):
    """Read a model from bytes. A tolerant one gives what can be read of a damaged file."""
    document = Document.parse(data, tolerant)
    document.beside = beside
    return convert(document)
