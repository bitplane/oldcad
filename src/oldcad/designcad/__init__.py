"""Reads drawings from DesignCAD, for MS-DOS and Windows, and writes its text files."""

from oldcad.designcad.convert import convert
from oldcad.designcad.document import Document, accepts

NAME = "DesignCAD"
EXTENSIONS = (".dc3", ".dc2", ".dcd", ".dc")
DESCRIPTION = "DesignCAD drawing"
PILLOW_NAME = "DESIGNCAD"

__all__ = ["DESCRIPTION", "EXTENSIONS", "NAME", "PILLOW_NAME", "Document", "accepts", "read"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives whatever can be read of a damaged file."""
    return convert(Document.parse(data, tolerant), tolerant)
