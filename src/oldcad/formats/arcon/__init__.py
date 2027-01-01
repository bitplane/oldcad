"""Reads projects from ArCon+ 5, for Windows. They can't be written."""

from oldcad.formats.arcon.convert import convert
from oldcad.formats.arcon.document import Document, accepts

__all__ = ["Document", "accepts", "read"]


def read(data, tolerant=False):
    """Read a project from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
