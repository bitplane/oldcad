"""Reads and writes drawings from Professional Power CADD, for DOS."""

from oldcad.formats.powercadd.convert import convert
from oldcad.formats.powercadd.document import Document, accepts
from oldcad.formats.powercadd.write import LIMITS, write

NAME = "Professional Power CADD"
EXTENSIONS = (".dwg", ".prt", ".sym")
DESCRIPTION = "Professional Power CADD drawing"
PILLOW_NAME = "POWERCADD"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing, part or set of symbols from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant), tolerant)
