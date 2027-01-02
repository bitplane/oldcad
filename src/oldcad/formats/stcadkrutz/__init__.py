"""Reads and writes drawings from ST-CAD 1.63, by Matthias Krutz, for the Atari ST."""

from oldcad.formats.stcadkrutz.convert import convert
from oldcad.formats.stcadkrutz.document import Document, accepts
from oldcad.formats.stcadkrutz.write import LIMITS, write
from oldcad.shared import native

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives whatever can be read of a damaged file."""
    return native.in_common(convert(Document.parse(data, tolerant)))
