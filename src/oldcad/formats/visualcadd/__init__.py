"""Reads and writes drawings and symbols from Visual CADD, for Windows."""

from oldcad.formats.visualcadd.convert import convert
from oldcad.formats.visualcadd.document import Document, accepts
from oldcad.formats.visualcadd.write import LIMITS, write

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
