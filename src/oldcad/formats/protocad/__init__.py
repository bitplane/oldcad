"""Reads and writes drawings from ProtoCAD 3D 2.0, for MS-DOS."""

from oldcad.formats.protocad.convert import convert
from oldcad.formats.protocad.document import Document, accepts
from oldcad.formats.protocad.write import LIMITS, write

NAME = "ProtoCAD 3D 2.0"
EXTENSIONS = (".pcf",)
DESCRIPTION = "ProtoCAD 3D drawing"
PILLOW_NAME = "PROTOCAD"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
