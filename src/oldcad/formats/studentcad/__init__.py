"""Reads and writes drawings, macros and libraries from STudent-CAD2 3.5, for the Atari ST."""

from oldcad.formats.studentcad.convert import convert
from oldcad.formats.studentcad.document import Document, accepts
from oldcad.formats.studentcad.write import LIMITS, write

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
