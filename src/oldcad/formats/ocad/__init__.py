"""Reads and writes maps from OCAD 6."""

from oldcad.formats.ocad.convert import convert
from oldcad.formats.ocad.document import Document, accepts
from oldcad.formats.ocad.write import LIMITS, write

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a map from bytes. A tolerant one gives whatever can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
