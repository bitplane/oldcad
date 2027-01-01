"""Reads and writes models from DesignWorkshop, for the Macintosh and Windows. Version 1.8 was the last Lite one."""

from oldcad.formats.designworkshop.convert import convert
from oldcad.formats.designworkshop.document import Document, accepts
from oldcad.formats.designworkshop.write import LIMITS, write

NAME = "DesignWorkshop 1.8"
EXTENSIONS = (".dw",)
DESCRIPTION = "DesignWorkshop model"
PILLOW_NAME = "DESIGNWORKSHOP"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a model from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
