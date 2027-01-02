"""Reads and writes drawings from CadStd Lite 3.6 and 3.7, and the Pro version, for Windows."""

from oldcad.formats.cadstd.convert import convert
from oldcad.formats.cadstd.document import Document, accepts
from oldcad.formats.cadstd.write import LIMITS, write

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives whatever can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
