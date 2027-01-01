"""Reads projects from ArCon+ 5, for Windows. They can't be written."""

from oldcad.formats.arcon.convert import convert
from oldcad.formats.arcon.document import Document, accepts

NAME = "ArCon+ 5"
EXTENSIONS = (".acp",)
DESCRIPTION = "ArCon+ 5 project"
PILLOW_NAME = "ARCON"

__all__ = ["DESCRIPTION", "EXTENSIONS", "NAME", "PILLOW_NAME", "Document", "accepts", "read"]


def read(data, tolerant=False):
    """Read a project from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
