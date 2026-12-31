"""Reads and writes CADintosh drawings and symbol libraries, for the Macintosh."""

from oldcad.cadintosh.convert import convert
from oldcad.cadintosh.document import Document, accepts
from oldcad.cadintosh.write import LIMITS, write

NAME = "CADintosh"
EXTENSIONS = (".cad", ".bib")
DESCRIPTION = "CADintosh drawing"
PILLOW_NAME = "CADINTOSH"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant), tolerant)
