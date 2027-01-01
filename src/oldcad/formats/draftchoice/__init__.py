"""Reads and writes drawings from DraftChoice, for DOS."""

from oldcad.formats.draftchoice.convert import convert
from oldcad.formats.draftchoice.document import Document, accepts
from oldcad.formats.draftchoice.write import LIMITS, write

NAME = "DraftChoice"
EXTENSIONS = (".dch", ".dcw", ".sym")
DESCRIPTION = "DraftChoice drawing"
PILLOW_NAME = "DRAFTCHOICE"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives whatever can be read of a damaged file."""
    return convert(Document.parse(data, tolerant), tolerant)
