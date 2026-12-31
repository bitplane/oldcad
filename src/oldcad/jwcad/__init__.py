"""Reads drawings and figures from Jw_cad for DOS, a Japanese drafting program."""

from oldcad.jwcad.convert import convert
from oldcad.jwcad.document import Document, accepts

NAME = "Jw_cad 2"
EXTENSIONS = (".jwc", ".jwk")
DESCRIPTION = "Jw_cad drawing or figure"
PILLOW_NAME = "JWCAD"

__all__ = ["DESCRIPTION", "EXTENSIONS", "NAME", "PILLOW_NAME", "Document", "accepts", "read"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant), tolerant)
