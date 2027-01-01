"""Reads and writes drawings from NorthCAD-3D, for DOS."""

from oldcad.formats.northcad.convert import convert
from oldcad.formats.northcad.document import Document, accepts
from oldcad.formats.northcad.write import LIMITS, write

NAME = "NorthCAD-3D"
EXTENSIONS = (".n3d",)
DESCRIPTION = "NorthCAD-3D drawing"
PILLOW_NAME = "NORTHCAD"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
