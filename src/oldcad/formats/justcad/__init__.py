"""Reads and writes drawings, associates, hatches and multiple lines from JustCad 4.00, for Windows."""

from oldcad.formats.justcad.convert import convert
from oldcad.formats.justcad.document import Document, accepts
from oldcad.formats.justcad.write import LIMITS, write
from oldcad.shared import native

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return native.in_common(convert(Document.parse(data, tolerant), tolerant))
