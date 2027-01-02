"""Reads and writes drawings and symbols from GFA-Draft and GFA-Draft plus for the Atari ST."""

from oldcad.formats.gfadraft.convert import convert
from oldcad.formats.gfadraft.document import Document, kind_of
from oldcad.formats.gfadraft.write import LIMITS, write, write_files
from oldcad.shared import native

__all__ = ["LIMITS", "Document", "accepts", "read", "write", "write_files"]


def accepts(data):
    return kind_of(data) is not None


def read(data, tolerant=False, beside=None):
    """Read a drawing from bytes. A tolerant one gives whatever can be read of a damaged file.

    `beside` finds the file with its settings, which says what other levels it has.
    """
    from oldcad.shared.beside import nothing

    return native.in_common(convert(Document.parse(data, tolerant, beside or nothing)))
