"""Reads and writes DXF files, which most CAD programs can exchange."""

from oldcad.formats.dxf.convert import convert
from oldcad.formats.dxf.document import Document, accepts
from oldcad.formats.dxf.write import DEFAULT, VERSIONS, write

NAME = "DXF"
EXTENSIONS = (".dxf",)
DESCRIPTION = "Drawing exchange file"
PILLOW_NAME = "DXF"

__all__ = [
    "DEFAULT",
    "DESCRIPTION",
    "EXTENSIONS",
    "NAME",
    "PILLOW_NAME",
    "VERSIONS",
    "Document",
    "accepts",
    "read",
    "write",
]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
