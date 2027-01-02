"""Reads and writes drawings and symbols from MegaCAD, for DOS and Windows."""

from oldcad.formats.megacad.convert import convert
from oldcad.formats.megacad.document import Document, accepts
from oldcad.formats.megacad.write import LIMITS, write
from oldcad.shared import native

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing or a symbol from bytes. A tolerant one gives whatever can be read of a damaged file."""
    return native.in_common(convert(Document.parse(data, tolerant)))
