"""Reads and writes drawings, figures, fonts and libraries from JIL2D for the Atari ST."""

from oldcad.formats.jil2d.convert import convert
from oldcad.formats.jil2d.document import Document, accepts
from oldcad.formats.jil2d.write import LIMITS, write
from oldcad.shared import native

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False, beside=None):
    """Read a drawing from bytes. A tolerant one gives whatever can be read of a damaged file.

    `beside` finds the libraries and figures that have the symbols, as a drawing only has their names.
    """
    from oldcad.shared.beside import nothing

    return native.in_common(convert(Document.parse(data, tolerant), beside or nothing))
