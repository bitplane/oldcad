"""Reads and writes drawings and clips from Home Plan Pro 5, for Windows."""

from oldcad.formats.homeplan import figures
from oldcad.formats.homeplan.convert import convert
from oldcad.formats.homeplan.document import FIGURE, PAGE, Document, accepts
from oldcad.formats.homeplan.write import LIMITS, write
from oldcad.shared import native
from oldcad.shared.beside import nothing

__all__ = [
    "LIMITS",
    "Document",
    "accepts",
    "read",
    "write",
]


def read(data, tolerant=False, beside=nothing):
    """Read a drawing from bytes. A tolerant one gives whatever can be read of a damaged file.

    Its figures are in the program's own files, and its pictures in others.
    """
    document = Document.parse(data, tolerant)
    pages = {record.number(PAGE) for record in document.records if record.kind == FIGURE}
    document.figures = figures.load(beside, pages)
    document.beside = beside
    return native.in_common(convert(document))
