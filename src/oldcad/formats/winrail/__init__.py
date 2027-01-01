"""Reads and writes track plans from WinRail 5.0, for Windows."""

from oldcad.formats.winrail.convert import convert
from oldcad.formats.winrail.document import Document, accepts
from oldcad.formats.winrail.write import LIMITS, write

NAME = "WinRail 5.0"
EXTENSIONS = (".ral",)
DESCRIPTION = "WinRail 5.0 track plan"
PILLOW_NAME = "WINRAIL"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a plan from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
