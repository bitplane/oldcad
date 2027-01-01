"""Reads sails, their panels and rigs from Sailcut CAD 1.2, for Linux and Windows, and writes panels and rigs."""

from oldcad.formats.sailcut.convert import convert
from oldcad.formats.sailcut.document import Document, accepts
from oldcad.formats.sailcut.write import LIMITS, write

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
