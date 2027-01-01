"""Reads and writes drawings from SunsetCAD 1.00, for Windows 3.1."""

from oldcad.formats.sunsetcad.convert import convert
from oldcad.formats.sunsetcad.document import Document, accepts
from oldcad.formats.sunsetcad.write import LIMITS, write

NAME = "SunsetCAD 1.00"
EXTENSIONS = (".ssd",)
DESCRIPTION = "SunsetCAD 1.00 drawing"
PILLOW_NAME = "SUNSETCAD"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
