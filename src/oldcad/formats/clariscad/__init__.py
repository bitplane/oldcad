"""Reads and writes drawings from Claris CAD 2, for the Macintosh."""

from oldcad.formats.clariscad.convert import convert
from oldcad.formats.clariscad.document import Document, accepts
from oldcad.formats.clariscad.write import LIMITS, write

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes, with or without a MacBinary header. A tolerant one gives what it can."""
    return convert(Document.parse(data, tolerant), tolerant)
