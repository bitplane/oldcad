"""Reads and writes drawings and symbol libraries from VersaCAD Design 5.3, for DOS."""

from dataclasses import replace

from oldcad.formats.versacad import tables
from oldcad.formats.versacad.document import Document, accepts
from oldcad.formats.versacadmac.convert import convert
from oldcad.formats.versacadmac.write import LIMITS as MAC
from oldcad.formats.versacadmac.write import write as general
from oldcad.shared import native

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]

LIMITS = replace(
    MAC,
    styles=tuple(tuple(length * tables.DOTS for length in style) for style in tables.STYLES),
    palette=tables.COLOURS,
    paper=tables.PAPER,
    letters="ascii",
    in_dots=True,
)


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what it can."""
    return native.in_common(convert(Document.parse(data, tolerant), tolerant))


def write(original):
    """The bytes of a file, and notes on what it couldn't hold."""
    return general(original, Document, LIMITS)
