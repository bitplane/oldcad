"""Reads drawings from DesignCAD, for MS-DOS and Windows, and writes its text files."""

from oldcad.formats.designcad.convert import convert
from oldcad.formats.designcad.document import Document, accepts
from oldcad.formats.designcad.write import LIMITS, VERSIONS, write

NAME = "DesignCAD"
EXTENSIONS = (".dc3", ".dc2", ".dcd", ".dc")
DESCRIPTION = "DesignCAD drawing"
PILLOW_NAME = "DESIGNCAD"

__all__ = [
    "DESCRIPTION",
    "EXTENSIONS",
    "LIMITS",
    "NAME",
    "PILLOW_NAME",
    "VERSIONS",
    "Document",
    "accepts",
    "read",
    "write",
]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives whatever can be read of a damaged file."""
    return convert(Document.parse(data, tolerant), tolerant)
