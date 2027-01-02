"""Reads and writes drawings from AllyCAD 3, for Windows."""

from oldcad.formats.allycad.convert import convert
from oldcad.formats.allycad.document import Document, accepts
from oldcad.formats.allycad.write import LIMITS, write
from oldcad.shared import native
from oldcad.shared.beside import nothing

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False, beside=nothing):
    """Read a drawing from bytes. A tolerant one gives whatever can be read of a damaged file.

    Its pictures are in other files.
    """
    document = Document.parse(data, tolerant)
    document.beside = beside
    return native.in_common(convert(document, tolerant))
