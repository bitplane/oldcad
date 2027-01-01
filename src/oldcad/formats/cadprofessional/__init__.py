"""Reads and writes drawings from CAD project 1.3, the "CAD Professional" for the Atari ST."""

from oldcad.formats.cadprofessional.convert import convert
from oldcad.formats.cadprofessional.document import Document, accepts
from oldcad.formats.cadprofessional.write import LIMITS, write

NAME = "CAD project 1.3"
EXTENSIONS = (".cad",)
DESCRIPTION = "CAD project drawing"
PILLOW_NAME = "CADPROFESSIONAL"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
