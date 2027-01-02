"""Reads and writes X-CAD's 2D drawings, from the Amiga, and reads its symbols."""

from oldcad.formats.xcad.convert import convert, convert_symbol
from oldcad.formats.xcad.document import SYMBOL_MAGIC, Document, Symbol, accepts
from oldcad.formats.xcad.write import LIMITS, write
from oldcad.shared import native
from oldcad.shared.beside import nothing

__all__ = ["LIMITS", "Document", "Symbol", "accepts", "read", "write"]


def read(data, tolerant=False, beside=nothing):
    """Read a drawing from bytes. A tolerant one gives whatever can be read of a damaged file."""
    if data[:4] == SYMBOL_MAGIC:
        return native.in_common(convert_symbol(Symbol.parse(data, tolerant), beside))
    return native.in_common(convert(Document.parse(data, tolerant), beside))
