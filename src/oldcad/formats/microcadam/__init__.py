"""Reads and writes drawings from Micro CADAM Cornerstone, for DOS."""

from oldcad.formats.microcadam.convert import convert
from oldcad.formats.microcadam.document import Document, accepts
from oldcad.formats.microcadam.write import LIMITS, write
from oldcad.shared import native

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives whatever can be read of a damaged file."""
    return native.in_common(convert(Document.parse(data, tolerant), tolerant))
