"""Reads and writes drawings and symbol catalogues from FastCAD 32, for Windows."""

from oldcad.formats.fastcad.convert import convert
from oldcad.formats.fastcad.document import Document, accepts
from oldcad.formats.fastcad.write import LIMITS, write
from oldcad.shared import native
from oldcad.shared.beside import nothing

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False, beside=nothing):
    """Read a drawing from bytes. A tolerant one gives whatever can be read of a damaged file."""
    document = Document.parse(data, tolerant)
    document.beside = beside
    return native.in_common(convert(document, tolerant))
