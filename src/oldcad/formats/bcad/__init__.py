"""Reads and writes drawings and macros from bCAD 1.00."""

from oldcad.formats.bcad.convert import convert
from oldcad.formats.bcad.document import Document, accepts
from oldcad.formats.bcad.write import LIMITS, write

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
