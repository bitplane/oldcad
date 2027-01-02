"""Reads and writes parts of CADKEY 7, for DOS, and reads its patterns."""

from oldcad.formats.cadkey.convert import convert
from oldcad.formats.cadkey.document import Document, accepts
from oldcad.formats.cadkey.write import LIMITS, write
from oldcad.shared import native

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a part or a pattern from bytes. A tolerant one gives whatever can be read of a damaged file."""
    return native.in_common(convert(Document.parse(data, tolerant)))
