"""Reads and writes drawings and templates from AutoSketch 5, for Windows."""

from oldcad.formats.autosketch.convert import convert
from oldcad.formats.autosketch.document import Document, accepts
from oldcad.formats.autosketch.write import LIMITS, write

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant), tolerant)
