"""Reads and writes drawings from AutoSketch 2.0 for the Acorn Archimedes, by Autodesk."""

from oldcad.formats.autosketch2.convert import convert
from oldcad.formats.autosketch2.document import Document, accepts
from oldcad.formats.autosketch2.write import LIMITS, write

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant), tolerant)
