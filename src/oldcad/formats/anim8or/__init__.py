"""Reads and writes models from Anim8or 0.9, for Windows."""

from oldcad.formats.anim8or.convert import convert
from oldcad.formats.anim8or.document import Document, accepts
from oldcad.formats.anim8or.write import LIMITS, write

NAME = "Anim8or 0.9"
EXTENSIONS = (".an8",)
DESCRIPTION = "Anim8or 0.9 model"
PILLOW_NAME = "ANIM8OR"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a model from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
