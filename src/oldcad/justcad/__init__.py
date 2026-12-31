"""Reads and writes drawings, associates, hatches and multiple lines from JustCad 4.00, for Windows."""

from oldcad.justcad.convert import convert
from oldcad.justcad.document import Document, accepts
from oldcad.justcad.write import LIMITS, write

NAME = "JustCad 4.00"
EXTENSIONS = (".jcd", ".jca", ".jch", ".jcm")
DESCRIPTION = "JustCad 4.00 drawing"
PILLOW_NAME = "JUSTCAD"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant), tolerant)
