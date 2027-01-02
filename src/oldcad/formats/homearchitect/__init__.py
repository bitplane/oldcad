"""Reads and writes house plans from 3D Home Architect, for Windows 3.1."""

from oldcad.formats.homearchitect.convert import convert
from oldcad.formats.homearchitect.document import Document, accepts
from oldcad.formats.homearchitect.write import LIMITS, write
from oldcad.shared import native

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a plan from bytes. A tolerant one gives what can be read of a damaged file."""
    return native.in_common(convert(Document.parse(data, tolerant)))
