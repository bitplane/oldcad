"""Reads and writes drawings from TurboDraw, for DOS, which calls itself EZCAD inside."""

from oldcad.formats.turbodraw.convert import convert
from oldcad.formats.turbodraw.document import Document, accepts
from oldcad.formats.turbodraw.write import LIMITS, write

NAME = "TurboDraw"
EXTENSIONS = (".drw",)
DESCRIPTION = "TurboDraw (EZCAD) drawing"
PILLOW_NAME = "TURBODRAW"

__all__ = [
    "DESCRIPTION",
    "EXTENSIONS",
    "LIMITS",
    "NAME",
    "PILLOW_NAME",
    "Document",
    "accepts",
    "read",
    "write",
]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
