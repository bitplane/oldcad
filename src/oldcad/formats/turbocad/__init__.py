"""Reads and writes drawings from TurboCAD 4, for Windows, and reads what it can of the ones from versions 3 to 7."""

from oldcad.formats.turbocad.convert import convert
from oldcad.formats.turbocad.document import Document, accepts
from oldcad.formats.turbocad.write import LIMITS, write
from oldcad.shared import native

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return native.in_common(convert(Document.parse(data, tolerant), tolerant))
