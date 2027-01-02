"""Reads and writes drawings and symbol libraries from DeltaCad 2.4, for Windows."""

from oldcad.formats.deltacad.convert import convert
from oldcad.formats.deltacad.document import Document, Library, accepts, parse
from oldcad.formats.deltacad.write import LIMITS, write
from oldcad.shared import native

__all__ = [
    "LIMITS",
    "Document",
    "Library",
    "accepts",
    "read",
    "write",
]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return native.in_common(convert(parse(data, tolerant), tolerant))
