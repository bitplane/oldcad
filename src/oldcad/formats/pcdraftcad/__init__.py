"""Reads and writes drawings from PC-Draft-CAD 3, for DOS. It also reads its libraries and its text form."""

from oldcad.formats.pcdraftcad import document, listing
from oldcad.formats.pcdraftcad.convert import convert
from oldcad.formats.pcdraftcad.document import Document
from oldcad.formats.pcdraftcad.write import LIMITS, write

NAME = "PC-Draft-CAD 3.06g"
EXTENSIONS = (".dwg", ".lib", ".cav")
DESCRIPTION = "PC-Draft-CAD drawing or library"
PILLOW_NAME = "PCDRAFTCAD"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def accepts(data):
    return document.accepts(data) or listing.accepts(data)


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    parse = listing.parse if listing.accepts(data) else Document.parse
    return convert(parse(data, tolerant))
