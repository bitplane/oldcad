"""Reads and writes drawings and parts from mCAD 1.2.5, for the Amiga."""

from oldcad.formats.mcad.convert import convert
from oldcad.formats.mcad.document import Document, accepts
from oldcad.formats.mcad.write import LIMITS, write

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
