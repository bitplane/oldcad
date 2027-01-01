"""Reads and writes drawings and figures from Jw_cad for DOS, a Japanese drafting program."""

from oldcad.formats.jwcad.convert import convert
from oldcad.formats.jwcad.document import Document, accepts
from oldcad.formats.jwcad.write import LIMITS, write

NAME = "Jw_cad 2"
EXTENSIONS = (".jwc", ".jwk")
DESCRIPTION = "Jw_cad drawing or figure"
PILLOW_NAME = "JWCAD"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant), tolerant)
