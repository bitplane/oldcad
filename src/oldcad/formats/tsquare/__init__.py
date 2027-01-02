"""Reads and writes drawings from T-Square 2.3 for DOS, and the symbols that it keeps in files of their own."""

from oldcad.formats.tsquare.convert import convert
from oldcad.formats.tsquare.document import Document, accepts
from oldcad.formats.tsquare.write import LIMITS, write
from oldcad.shared import native
from oldcad.shared.beside import nothing

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False, beside=nothing):
    """Read a drawing or a symbol from bytes. A tolerant one gives whatever can be read of a damaged file.

    A drawing only says which symbols go where, and the symbols are in other files.
    """
    return native.in_common(convert(Document.parse(data, tolerant), beside))
