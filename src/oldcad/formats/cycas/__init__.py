"""Reads and writes drawings and symbols from CYCAS 2."""

from oldcad.formats.cycas.convert import convert
from oldcad.formats.cycas.document import Document, accepts
from oldcad.formats.cycas.write import write
from oldcad.shared import native

__all__ = ["Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return native.in_common(convert(Document.parse(data, tolerant)))
