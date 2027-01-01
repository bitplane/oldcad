"""Reads and writes drawings from AutoSketch 2.0 for the Acorn Archimedes, by Autodesk."""

from oldcad.formats.autosketch2.convert import convert
from oldcad.formats.autosketch2.document import Document, accepts
from oldcad.formats.autosketch2.write import LIMITS, write

NAME = "AutoSketch 2.0"
EXTENSIONS = (",de9",)  # the type that RISC OS gives its files, after a comma on other systems
DESCRIPTION = "AutoSketch 2.0 drawing"
PILLOW_NAME = "AUTOSKETCH2"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant), tolerant)
