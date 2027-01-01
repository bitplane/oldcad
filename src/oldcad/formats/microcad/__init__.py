"""Reads and writes diagrams from MicroCAD 2.0, by David R. Allaway, for DOS."""

from oldcad.formats.microcad.convert import convert
from oldcad.formats.microcad.document import Document, accepts
from oldcad.formats.microcad.write import LIMITS, write

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
