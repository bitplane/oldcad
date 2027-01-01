"""Reads and writes drawings from RiscCAD, for Acorn's RISC OS."""

from oldcad.formats.risccad.convert import convert
from oldcad.formats.risccad.document import Document, accepts
from oldcad.formats.risccad.write import LIMITS, write

NAME = "RiscCAD"
EXTENSIONS = (",020",)  # the type that RISC OS gives its files, which is a comma and a number on other systems
DESCRIPTION = "RiscCAD drawing"
PILLOW_NAME = "RISCCAD"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing or symbol from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant), tolerant)
