"""Reads and writes drawings from FloorPlan Plus 2.0, for Windows 3.1."""

from oldcad.formats.floorplanplus.convert import convert
from oldcad.formats.floorplanplus.document import Document, accepts
from oldcad.formats.floorplanplus.write import LIMITS, write

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
