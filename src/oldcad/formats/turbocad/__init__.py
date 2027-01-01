"""Reads and writes drawings from TurboCAD 4, for Windows, and reads what it can of the ones from versions 3 to 7."""

from oldcad.formats.turbocad.convert import convert
from oldcad.formats.turbocad.document import Document, accepts
from oldcad.formats.turbocad.write import LIMITS, write

NAME = "TurboCAD 4"
EXTENSIONS = (".tcw", ".tct")
DESCRIPTION = "TurboCAD 4 drawing or template"
PILLOW_NAME = "TURBOCAD"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant), tolerant)
