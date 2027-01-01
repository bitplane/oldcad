"""Reads and writes drawings and libraries of symbols from Malz++Kassner CAD 4 (TVG 4.x), for Windows."""

from oldcad.errors import FormatError
from oldcad.formats.malzkassner.convert import convert
from oldcad.formats.malzkassner.document import Document, accepts
from oldcad.formats.malzkassner.write import LIMITS, write

NAME = "Malz++Kassner CAD"
EXTENSIONS = (".t4g", ".t4l")
DESCRIPTION = "Malz++Kassner CAD drawing"
PILLOW_NAME = "MALZKASSNER"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    found = convert(Document.parse(data, tolerant))
    if found.problem and not tolerant:
        raise FormatError(found.problem)
    return found
