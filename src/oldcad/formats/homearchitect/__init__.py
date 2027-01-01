"""Reads and writes house plans from 3D Home Architect, for Windows 3.1."""

from oldcad.formats.homearchitect.convert import convert
from oldcad.formats.homearchitect.document import Document, accepts
from oldcad.formats.homearchitect.write import LIMITS, write

NAME = "3D Home Architect"
EXTENSIONS = (".pl1", ".pl0", ".pl2", ".pl3", ".pl4")
DESCRIPTION = "3D Home Architect plan"
PILLOW_NAME = "HOMEARCHITECT"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a plan from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
