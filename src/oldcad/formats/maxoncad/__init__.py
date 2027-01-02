"""Reads and writes drawings from MaxonCAD for the Amiga, by Frank Müller, and reads its symbols."""

from oldcad.formats.maxoncad.convert import convert, find_libraries
from oldcad.formats.maxoncad.document import Document, accepts
from oldcad.formats.maxoncad.write import LIMITS, write
from oldcad.shared import native
from oldcad.shared.beside import nothing

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False, beside=nothing):
    """Read a drawing or a library from bytes. A tolerant one gives what can be read of a damaged file."""
    document = Document.parse(data, tolerant)
    find_libraries(document, beside)
    return native.in_common(convert(document))
