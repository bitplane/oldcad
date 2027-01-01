"""Reads surfaces from QuikGrid, for Windows, and writes its grids."""

from oldcad.quikgrid.convert import convert
from oldcad.quikgrid.document import Document, accepts
from oldcad.quikgrid.write import write

NAME = "QuikGrid 3.1 and 5.4"
EXTENSIONS = (".qg", ".grd")
DESCRIPTION = "QuikGrid surface"
PILLOW_NAME = "QUIKGRID"

__all__ = ["DESCRIPTION", "EXTENSIONS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a grid from bytes, or the points of an `.xyz`, which `accepts` doesn't know as it could be from anything.

    A tolerant one gives what can be read of a damaged file.
    """
    return convert(Document.parse(data, tolerant))
