"""Reads and writes drawings and libraries of symbols from Key CAD Complete 6.0, for DOS."""

from oldcad.keycad.convert import convert
from oldcad.keycad.document import Document, accepts

NAME = "Key CAD Complete 6.0"
EXTENSIONS = (".kcf", ".lib")
DESCRIPTION = "Key CAD Complete drawing"
PILLOW_NAME = "KEYCAD"

__all__ = ["DESCRIPTION", "EXTENSIONS", "NAME", "PILLOW_NAME", "Document", "accepts", "read"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
