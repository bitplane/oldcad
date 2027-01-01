"""Reads and writes drawings, components and fonts from First CADD 1.0, for the Atari ST."""

from oldcad.formats.firstcadd.convert import convert
from oldcad.formats.firstcadd.document import Document, accepts
from oldcad.formats.firstcadd.write import LIMITS, write

NAME = "First CADD 1.0"
EXTENSIONS = (".dwg", ".cmp", ".fnt")
DESCRIPTION = "First CADD 1.0 drawing, component or font"
PILLOW_NAME = "FIRSTCADD"

__all__ = [
    "DESCRIPTION",
    "EXTENSIONS",
    "LIMITS",
    "NAME",
    "PILLOW_NAME",
    "Document",
    "accepts",
    "read",
    "write",
]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
