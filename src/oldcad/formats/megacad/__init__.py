"""Reads and writes drawings and symbols from MegaCAD, for DOS and Windows."""

from oldcad.formats.megacad.convert import convert
from oldcad.formats.megacad.document import Document, accepts

__all__ = ["Document", "accepts", "read"]


def read(data, tolerant=False):
    """Read a drawing or a symbol from bytes. A tolerant one gives whatever can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
