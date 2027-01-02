"""Reads and writes drawings from Aegis Draw, Draw Plus and Draw 2000 for the Amiga, and reads their parts."""

from oldcad.formats.aegisdraw.convert import convert
from oldcad.formats.aegisdraw.document import Document, is_ours
from oldcad.formats.aegisdraw.write import LIMITS, write
from oldcad.shared import native

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def accepts(data):
    return is_ours(data)


def read(data, tolerant=False):
    """Read a drawing or a part from bytes. A tolerant one gives whatever can be read of a damaged file."""
    return native.in_common(convert(Document.parse(data, tolerant)))
