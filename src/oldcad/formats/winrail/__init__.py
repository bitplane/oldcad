"""Reads and writes track plans from WinRail 5.0, for Windows."""

from oldcad.formats.winrail.convert import convert
from oldcad.formats.winrail.document import Document, accepts
from oldcad.formats.winrail.write import LIMITS, write
from oldcad.shared import native

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a plan from bytes. A tolerant one gives what can be read of a damaged file."""
    return native.in_common(convert(Document.parse(data, tolerant)))
