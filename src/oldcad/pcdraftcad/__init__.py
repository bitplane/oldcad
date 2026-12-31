"""Reads and writes drawings and libraries from PC-Draft-CAD 3, for DOS."""

from oldcad.pcdraftcad.convert import convert
from oldcad.pcdraftcad.document import Document, accepts

NAME = "PC-Draft-CAD 3"
EXTENSIONS = (".dwg", ".lib", ".cav")
DESCRIPTION = "PC-Draft-CAD drawing or library"
PILLOW_NAME = "PCDRAFTCAD"

__all__ = ["DESCRIPTION", "EXTENSIONS", "NAME", "PILLOW_NAME", "Document", "accepts", "read"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
