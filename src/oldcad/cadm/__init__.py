"""Reads and writes drawings from CAD-M, for the Commodore 64."""

from oldcad.cadm.convert import convert
from oldcad.cadm.document import Document, accepts
from oldcad.cadm.write import LIMITS, write

NAME = "CAD-M"
EXTENSIONS = (".seq",)
DESCRIPTION = "CAD-M drawing"
PILLOW_NAME = "CADM"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
