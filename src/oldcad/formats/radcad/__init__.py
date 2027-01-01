"""Reads and writes drawings from Rad CAD 1.01, for DOS."""

from oldcad.formats.radcad.convert import convert
from oldcad.formats.radcad.document import Document, accepts
from oldcad.formats.radcad.write import LIMITS, write

NAME = "Rad CAD 1.01"
EXTENSIONS = (".cad",)
DESCRIPTION = "Rad CAD 1.01 drawing"
PILLOW_NAME = "RADCAD"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
