"""Reads and writes drawings and symbol catalogues from FastCAD 32, for Windows."""

from oldcad.formats.fastcad.convert import convert
from oldcad.formats.fastcad.document import Document, accepts
from oldcad.formats.fastcad.write import LIMITS, write

NAME = "FastCAD 32"
EXTENSIONS = (".fcw", ".fsc", ".fct")
DESCRIPTION = "FastCAD 32 drawing or symbol catalogue"
PILLOW_NAME = "FASTCAD"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives whatever can be read of a damaged file."""
    return convert(Document.parse(data, tolerant), tolerant)
