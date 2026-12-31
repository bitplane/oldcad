"""Reads drawings, layers and files of symbols from SuperCAD, for the Atari ST."""

from oldcad.supercad.convert import convert
from oldcad.supercad.document import Document, accepts

NAME = "SuperCAD"
EXTENSIONS = (".zng", ".bid", ".smd")
DESCRIPTION = "SuperCAD drawing, layer or symbols"
PILLOW_NAME = "SUPERCAD"

__all__ = ["DESCRIPTION", "EXTENSIONS", "NAME", "PILLOW_NAME", "Document", "accepts", "read"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
