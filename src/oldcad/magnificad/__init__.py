"""Reads and writes drawings and symbols from MagnifiCAD 1.2, for the Amiga."""

from oldcad.magnificad.convert import convert
from oldcad.magnificad.document import Document, accepts
from oldcad.magnificad.write import LIMITS, write

NAME = "MagnifiCAD 1.2"
EXTENSIONS = (".cd2", ".symbol")
DESCRIPTION = "MagnifiCAD 1.2 drawing or symbol"
PILLOW_NAME = "MAGNIFICAD"
USES_FOLDER = True

__all__ = [
    "DESCRIPTION",
    "EXTENSIONS",
    "LIMITS",
    "NAME",
    "PILLOW_NAME",
    "USES_FOLDER",
    "Document",
    "accepts",
    "read",
    "write",
]


def read(data, tolerant=False, folder=None):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file.

    Its symbols are in other files, which are only looked for if there's a folder that it came from.
    """
    return convert(Document.parse(data, tolerant), tolerant, folder)
