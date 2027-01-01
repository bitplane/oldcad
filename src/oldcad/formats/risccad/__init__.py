"""Reads and writes drawings from RiscCAD, for Acorn's RISC OS."""

from oldcad.formats.risccad.convert import convert
from oldcad.formats.risccad.document import Document, accepts
from oldcad.formats.risccad.write import LIMITS, write

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing or symbol from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant), tolerant)
