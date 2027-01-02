"""Reads and writes drawings and libraries of symbols from Key CAD Complete 6.0, for DOS."""

from oldcad.formats.keycad.convert import convert
from oldcad.formats.keycad.document import Document, accepts
from oldcad.formats.keycad.write import LIMITS, write
from oldcad.shared import native

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return native.in_common(convert(Document.parse(data, tolerant)))
