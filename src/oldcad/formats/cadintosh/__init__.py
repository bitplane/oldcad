"""Reads and writes CADintosh drawings and symbol libraries, for the Macintosh."""

from oldcad.formats.cadintosh.convert import convert
from oldcad.formats.cadintosh.document import Document, accepts
from oldcad.formats.cadintosh.write import LIMITS, write
from oldcad.shared import native

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return native.in_common(convert(Document.parse(data, tolerant), tolerant))
