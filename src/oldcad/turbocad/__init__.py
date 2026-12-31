"""Reads drawings from TurboCAD 4, for Windows, and what it can of the ones from versions 3 to 7."""

from oldcad.turbocad.convert import convert
from oldcad.turbocad.document import Document, accepts

NAME = "TurboCAD 4"
EXTENSIONS = (".tcw", ".tct")
DESCRIPTION = "TurboCAD 4 drawing or template"
PILLOW_NAME = "TURBOCAD"

__all__ = ["DESCRIPTION", "EXTENSIONS", "NAME", "PILLOW_NAME", "Document", "accepts", "read"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant), tolerant)
