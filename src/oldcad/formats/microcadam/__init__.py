"""Reads and writes drawings from Micro CADAM Cornerstone, for DOS."""

from oldcad.formats.microcadam.convert import convert
from oldcad.formats.microcadam.document import Document, accepts
from oldcad.formats.microcadam.write import LIMITS, write

NAME = "Micro CADAM"
EXTENSIONS = (".xxx",)
DESCRIPTION = "Micro CADAM drawing"
PILLOW_NAME = "MICROCADAM"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives whatever can be read of a damaged file."""
    return convert(Document.parse(data, tolerant), tolerant)
