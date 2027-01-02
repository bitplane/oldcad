"""Reads and writes DXF files, which most CAD programs can exchange."""

from oldcad.formats.dxf.convert import convert
from oldcad.formats.dxf.document import Document, accepts
from oldcad.formats.dxf.write import DEFAULT, VERSIONS, write
from oldcad.shared import native
from oldcad.shared.beside import nothing

__all__ = [
    "DEFAULT",
    "VERSIONS",
    "Document",
    "accepts",
    "read",
    "write",
]


def read(data, tolerant=False, beside=nothing):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file.

    Its pictures are in other files.
    """
    document = Document.parse(data, tolerant)
    document.beside = beside
    return native.in_common(convert(document))
