"""Reads and writes drawings from CAD Vantage 1.00, for Windows 3.1. Their `.dwg` has nothing to do with AutoCAD's."""

from oldcad.formats.cadvantage.convert import convert
from oldcad.formats.cadvantage.document import Document, accepts
from oldcad.formats.cadvantage.write import LIMITS, write

NAME = "CAD Vantage 1.00"
EXTENSIONS = (".dwg",)
DESCRIPTION = "CAD Vantage 1.00 drawing"
PILLOW_NAME = "CADVANTAGE"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
