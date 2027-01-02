"""Reads and writes drawings, symbols and parts from CYCAS 1.78 for the Amiga."""

from oldcad.formats.cycasamiga.convert import convert
from oldcad.formats.cycasamiga.document import Document, accepts
from oldcad.formats.cycasamiga.write import write
from oldcad.shared import native

__all__ = ["Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return native.in_common(convert(Document.parse(data, tolerant)))
