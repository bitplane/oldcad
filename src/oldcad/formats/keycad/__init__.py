"""Reads and writes drawings and libraries of symbols from Key CAD Complete 6.0, for DOS."""

from oldcad.formats.keycad.convert import convert
from oldcad.formats.keycad.document import Document, accepts
from oldcad.formats.keycad.write import LIMITS, write

NAME = "Key CAD Complete 6.0"
EXTENSIONS = (".kcf", ".lib")
DESCRIPTION = "Key CAD Complete drawing"
PILLOW_NAME = "KEYCAD"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
