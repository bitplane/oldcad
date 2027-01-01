"""Reads and writes GEM metafiles, which many Atari and PC programs made and Easy-Draw keeps its drawings in."""

from oldcad.formats.gem.convert import convert
from oldcad.formats.gem.document import Document, accepts
from oldcad.formats.gem.write import LIMITS, write

NAME = "GEM metafile"
EXTENSIONS = (".gem",)
DESCRIPTION = "GEM metafile or Easy-Draw drawing"
PILLOW_NAME = "GEM"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant), tolerant)
