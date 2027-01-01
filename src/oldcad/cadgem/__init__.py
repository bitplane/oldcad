"""Reads and writes drawings from CAD GEM, for the Commodore 64."""

from oldcad.cadgem.convert import convert
from oldcad.cadgem.document import Document, accepts
from oldcad.cadgem.write import LIMITS, write

NAME = "CAD GEM"
EXTENSIONS = (".seq",)
DESCRIPTION = "CAD GEM drawing"
PILLOW_NAME = "CADGEM"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
