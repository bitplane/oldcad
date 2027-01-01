"""Reads and writes gardens from Sierra LandDesigner 3D 7.0, for Windows 95."""

from oldcad.formats.landdesigner.convert import convert
from oldcad.formats.landdesigner.document import Document, accepts
from oldcad.formats.landdesigner.write import LIMITS, write

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
