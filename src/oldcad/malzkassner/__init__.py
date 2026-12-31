"""Reads drawings and libraries of symbols from Malz++Kassner CAD 4 (TVG 4.x), for Windows."""

from oldcad.errors import FormatError
from oldcad.malzkassner.convert import convert
from oldcad.malzkassner.document import Document, accepts

NAME = "Malz++Kassner CAD"
EXTENSIONS = (".t4g", ".t4l")
DESCRIPTION = "Malz++Kassner CAD drawing"
PILLOW_NAME = "MALZKASSNER"

__all__ = ["DESCRIPTION", "EXTENSIONS", "NAME", "PILLOW_NAME", "Document", "accepts", "read"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    found = convert(Document.parse(data, tolerant))
    if found.problem and not tolerant:
        raise FormatError(found.problem)
    return found
