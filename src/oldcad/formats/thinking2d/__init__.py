"""Reads and writes drawings from Thinking2D 3.0, for Windows."""

from oldcad.formats.thinking2d.convert import convert
from oldcad.formats.thinking2d.document import Document, accepts
from oldcad.formats.thinking2d.write import LIMITS, write

NAME = "Thinking2D 3.0"
EXTENSIONS = (".2d",)
DESCRIPTION = "Thinking2D 3.0 drawing"
PILLOW_NAME = "THINKING2D"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
