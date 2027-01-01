"""Reads and writes drawings from ProtoCAD 3D 2.0, for MS-DOS."""

from oldcad.formats.protocad.convert import convert
from oldcad.formats.protocad.document import Document, accepts
from oldcad.formats.protocad.write import LIMITS, write

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
