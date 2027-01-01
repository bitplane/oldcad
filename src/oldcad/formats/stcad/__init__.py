"""Reads and writes drawings from ST CAD 1.2 by Yaron Kidron, for the Atari ST. It isn't the German ST-CAD."""

from oldcad.formats.stcad.convert import convert
from oldcad.formats.stcad.document import Document, accepts
from oldcad.formats.stcad.write import LIMITS, write

NAME = "ST CAD 1.2 (Kidron)"
EXTENSIONS = (".cad",)
DESCRIPTION = "ST CAD drawing by Yaron Kidron's program"
PILLOW_NAME = "STCAD"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
