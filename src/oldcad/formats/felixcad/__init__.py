"""Reads and writes drawings from FelixCAD, for Windows."""

from oldcad.formats.felixcad.convert import convert
from oldcad.formats.felixcad.document import Document, accepts
from oldcad.formats.felixcad.write import LIMITS, write

NAME = "FelixCAD"
EXTENSIONS = (".flx",)
DESCRIPTION = "FelixCAD drawing"
PILLOW_NAME = "FELIXCAD"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives whatever can be read of a damaged file."""
    return convert(Document.parse(data, tolerant), tolerant)
