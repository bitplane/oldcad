"""Reads and writes the plans of Home Plan 3.1, for DOS."""

from oldcad.formats.homeplandos.convert import convert
from oldcad.formats.homeplandos.document import Document, accepts
from oldcad.formats.homeplandos.write import LIMITS, write
from oldcad.shared import native

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a plan from bytes. A tolerant one gives what can be read of a damaged file."""
    return native.in_common(convert(Document.parse(data, tolerant)))
