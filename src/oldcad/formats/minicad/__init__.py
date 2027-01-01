"""Reads drawings from MiniCAD+ 1.0, for the Macintosh, and writes them."""

from oldcad.formats.minicad.convert import convert
from oldcad.formats.minicad.document import Document, accepts
from oldcad.formats.minicad.write import LIMITS, write

NAME = "MiniCAD+"
EXTENSIONS = (".mcd",)
DESCRIPTION = "MiniCAD+ 1.0 drawing"
PILLOW_NAME = "MINICAD"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes, with or without a MacBinary header. A tolerant one gives what it can."""
    return convert(Document.parse(data, tolerant), tolerant)
