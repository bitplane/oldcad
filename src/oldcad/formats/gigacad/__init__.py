"""Reads and writes objects from Giga-CAD 1.0, for the Commodore 64."""

from oldcad.formats.gigacad.convert import convert
from oldcad.formats.gigacad.document import Document, accepts
from oldcad.formats.gigacad.write import LIMITS, write

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read an object from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
