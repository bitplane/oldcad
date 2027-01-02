"""Reads and writes drawings and libraries of symbols from Technobox CAD4 (bhv Edition 4.1), for Windows."""

from oldcad.formats.technobox.convert import convert
from oldcad.formats.technobox.document import Document, accepts
from oldcad.formats.technobox.write import LIMITS, write
from oldcad.shared import native

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return native.in_common(convert(Document.parse(data, tolerant)))
