"""Reads and writes gardens from 3D Landscape 1.0, for Windows 3.1."""

from oldcad.formats.landscape.convert import convert
from oldcad.formats.landscape.document import Document, accepts
from oldcad.formats.landscape.write import LIMITS, write

NAME = "3D Landscape 1.0"
EXTENSIONS = (".lnd",)
DESCRIPTION = "3D Landscape 1.0 garden"
PILLOW_NAME = "LANDSCAPE"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
