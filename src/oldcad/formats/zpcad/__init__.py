"""Reads and writes drawings from ZPCAD 1.00, for the Atari ST."""

from oldcad.formats.zpcad.convert import convert
from oldcad.formats.zpcad.document import Document, accepts
from oldcad.formats.zpcad.write import LIMITS, write

NAME = "ZPCAD 1.00"
EXTENSIONS = (".zng",)
DESCRIPTION = "ZPCAD drawing"
PILLOW_NAME = "ZPCAD"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
