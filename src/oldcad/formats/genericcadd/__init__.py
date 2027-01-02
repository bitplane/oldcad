"""Reads and writes drawings and components from Generic CADD 5 and 6, for DOS."""

from oldcad.formats.genericcadd.convert import convert
from oldcad.formats.genericcadd.document import Document, accepts
from oldcad.formats.genericcadd.write import LIMITS, write
from oldcad.shared import native

__all__ = [
    "LIMITS",
    "Document",
    "accepts",
    "read",
    "write",
]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return native.in_common(convert(Document.parse(data, tolerant)))
