"""Reads and writes drawings and templates from AutoSketch 5, for Windows."""

from oldcad.autosketch.convert import convert
from oldcad.autosketch.document import Document, accepts

NAME = "AutoSketch 5"
EXTENSIONS = (".skf", ".skt")
DESCRIPTION = "AutoSketch 5 drawing or template"
PILLOW_NAME = "AUTOSKETCH"

__all__ = ["DESCRIPTION", "EXTENSIONS", "NAME", "PILLOW_NAME", "Document", "accepts", "read"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant), tolerant)
