"""Reads and writes drawings and symbols from Drafix 1, for the Atari ST."""

from oldcad.formats.drafix.convert import convert
from oldcad.formats.drafix.document import Document, accepts
from oldcad.formats.drafix.write import LIMITS, write

NAME = "Drafix 1"
EXTENSIONS = (".dwg", ".sym")
DESCRIPTION = "Drafix 1 drawing or symbol"
PILLOW_NAME = "DRAFIX"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant), tolerant)
