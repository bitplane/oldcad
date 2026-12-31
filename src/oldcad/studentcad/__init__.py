"""Reads and writes drawings, macros and libraries from STudent-CAD2 3.5, for the Atari ST."""

from oldcad.studentcad.convert import convert
from oldcad.studentcad.document import Document, accepts

NAME = "STudent-CAD2 3.5"
EXTENSIONS = (".zei",)
DESCRIPTION = "STudent-CAD2 drawing"
PILLOW_NAME = "STUDENTCAD"

__all__ = ["DESCRIPTION", "EXTENSIONS", "NAME", "PILLOW_NAME", "Document", "accepts", "read"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
