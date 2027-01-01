"""Reads X-CAD's 2D drawings, from the Amiga."""

from oldcad.formats.xcad.convert import convert
from oldcad.formats.xcad.document import Document, accepts

__all__ = ["Document", "accepts", "read"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives whatever can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
