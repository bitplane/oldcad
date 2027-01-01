"""Reads and writes model railway plans from XTrkCad 1.1.2, for Windows 3.1."""

from oldcad.xtrkcad.convert import convert
from oldcad.xtrkcad.document import Document, accepts
from oldcad.xtrkcad.write import LIMITS, write

NAME = "XTrkCad 1.1.2"
EXTENSIONS = (".xtc", ".xti")
DESCRIPTION = "XTrkCad 1.1.2 track plan"
PILLOW_NAME = "XTRKCAD"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a plan from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
