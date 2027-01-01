"""Reads and writes drawings from DESI-III, a flat CAD program for DOS by Hugo Mariën."""

from oldcad.desi.convert import convert
from oldcad.desi.document import Document, accepts


NAME = "DESI-III 6.03"
EXTENSIONS = (".din", ".bin")
DESCRIPTION = "DESI-III drawing"
PILLOW_NAME = "DESI3"

__all__ = ["DESCRIPTION", "EXTENSIONS", "NAME", "PILLOW_NAME", "Document", "accepts", "read"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
