"""Reads and writes drawings from EasyCAD for Windows."""

from oldcad.formats.easycad.convert import convert
from oldcad.formats.easycad.document import Document, accepts
from oldcad.formats.easycad.write import LIMITS, write

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives whatever can be read of a damaged file."""
    return convert(Document.parse(data, tolerant), tolerant)
