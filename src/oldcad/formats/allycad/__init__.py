"""Reads and writes drawings from AllyCAD 3, for Windows."""

from oldcad.formats.allycad.convert import convert
from oldcad.formats.allycad.document import Document, accepts
from oldcad.formats.allycad.write import LIMITS, write

NAME = "AllyCAD"
EXTENSIONS = (".drg",)
DESCRIPTION = "AllyCAD drawing"
PILLOW_NAME = "ALLYCAD"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives whatever can be read of a damaged file."""
    return convert(Document.parse(data, tolerant), tolerant)
