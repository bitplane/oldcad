"""Reads and writes drawings and libraries of symbols from Technobox CAD4 (bhv Edition 4.1), for Windows."""

from oldcad.formats.technobox.convert import convert
from oldcad.formats.technobox.document import Document, accepts
from oldcad.formats.technobox.write import LIMITS, write

NAME = "Technobox CAD4"
EXTENSIONS = (".tcd", ".tcb")
DESCRIPTION = "Technobox CAD4 drawing"
PILLOW_NAME = "TECHNOBOX"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
