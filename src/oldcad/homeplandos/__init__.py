"""Reads and writes the plans of Home Plan 3.1, for DOS."""

from oldcad.homeplandos.convert import convert
from oldcad.homeplandos.document import Document, accepts
from oldcad.homeplandos.write import LIMITS, write

NAME = "Home Plan 3.1"
EXTENSIONS = (".pln",)
DESCRIPTION = "Home Plan 3.1 plan"
PILLOW_NAME = "HOMEPLANDOS"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a plan from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
