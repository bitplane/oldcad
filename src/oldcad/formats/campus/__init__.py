"""Reads and writes drawings from Campus CAD and Campus Draft for the Atari ST, and from Technobox's Drafter."""

from oldcad.formats.campus.convert import convert
from oldcad.formats.campus.document import Document, accepts
from oldcad.formats.campus.write import LIMITS, write
from oldcad.shared import native

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives whatever can be read of a damaged file."""
    return native.in_common(convert(Document.parse(data, tolerant)))
