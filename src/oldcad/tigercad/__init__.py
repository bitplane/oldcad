"""Reads and writes drawings from TigerCad, for Windows."""

from oldcad.tigercad.convert import convert
from oldcad.tigercad.document import Document, accepts
from oldcad.tigercad.write import LIMITS, write

NAME = "TigerCad"
EXTENSIONS = (".tgc",)
DESCRIPTION = "TigerCad drawing"
PILLOW_NAME = "TIGERCAD"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant), tolerant)
