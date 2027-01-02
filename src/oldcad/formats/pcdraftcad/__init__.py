"""Reads and writes drawings from PC-Draft-CAD 3, for DOS. It also reads its libraries and its text form."""

from oldcad.formats.pcdraftcad import document, listing
from oldcad.formats.pcdraftcad.convert import convert
from oldcad.formats.pcdraftcad.document import Document
from oldcad.formats.pcdraftcad.write import LIMITS, write
from oldcad.shared import native

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def accepts(data):
    return document.accepts(data) or listing.accepts(data)


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    parse = listing.parse if listing.accepts(data) else Document.parse
    return native.in_common(convert(parse(data, tolerant)))
