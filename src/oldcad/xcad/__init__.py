"""Reads X-CAD's 2D drawings, from the Amiga."""

from oldcad.xcad.convert import convert
from oldcad.xcad.document import Document, accepts

NAME = "X-CAD"
EXTENSIONS = (".xdr",)

__all__ = ["EXTENSIONS", "NAME", "Document", "accepts", "read"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives whatever can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
