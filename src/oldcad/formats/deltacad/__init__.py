"""Reads and writes drawings and symbol libraries from DeltaCad 2.4, for Windows."""

from oldcad.formats.deltacad.convert import convert
from oldcad.formats.deltacad.document import Document, Library, accepts, parse
from oldcad.formats.deltacad.write import LIMITS, write

NAME = "DeltaCad 2.4"
EXTENSIONS = (".dc", ".sym")
DESCRIPTION = "DeltaCad 2.4 drawing or symbols"
PILLOW_NAME = "DELTACAD"

__all__ = [
    "DESCRIPTION",
    "EXTENSIONS",
    "LIMITS",
    "NAME",
    "PILLOW_NAME",
    "Document",
    "Library",
    "accepts",
    "read",
    "write",
]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(parse(data, tolerant), tolerant)
