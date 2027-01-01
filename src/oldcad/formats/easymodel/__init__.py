"""Reads and writes models from Easymodel 2.1, for Windows."""

from oldcad.formats.easymodel.convert import convert
from oldcad.formats.easymodel.document import Document, accepts
from oldcad.formats.easymodel.write import LIMITS, write

NAME = "Easymodel 2.1"
EXTENSIONS = (".emd", ".obq")
DESCRIPTION = "Easymodel 2.1 model"
PILLOW_NAME = "EASYMODEL"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a model from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
