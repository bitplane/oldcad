"""Reads and writes drawings and libraries of symbols from CAD/DRAW 1, for Windows 3.1."""

from oldcad.formats.caddraw.convert import convert
from oldcad.formats.caddraw.document import Document, Settings, accepts
from oldcad.formats.caddraw.write import LIMITS, write

NAME = "CAD/DRAW 1"
EXTENSIONS = (".mpg", ".tvl")
DESCRIPTION = "CAD/DRAW drawing"
PILLOW_NAME = "CADDRAW"
USES_PATH = True

__all__ = [
    "DESCRIPTION",
    "EXTENSIONS",
    "LIMITS",
    "NAME",
    "PILLOW_NAME",
    "USES_PATH",
    "Document",
    "accepts",
    "read",
    "write",
]


def read(data, tolerant=False, path=None):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file.

    The sheet, the unit and the names of the layers are in another file, which has the same name and ends in `.mpi`.
    It's only looked for if there's a path that the drawing came from.
    """
    return convert(Document.parse(data, tolerant, Settings.beside(path) if path else None))
