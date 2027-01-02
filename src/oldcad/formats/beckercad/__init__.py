"""Reads and writes drawings from BeckerCAD for the Atari ST, by Jürgen Meyer, and reads its symbols."""

from oldcad.formats.beckercad.convert import convert
from oldcad.formats.beckercad.document import Document, accepts
from oldcad.formats.beckercad.write import LIMITS, write
from oldcad.shared import native

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return native.in_common(convert(Document.parse(data, tolerant)))
