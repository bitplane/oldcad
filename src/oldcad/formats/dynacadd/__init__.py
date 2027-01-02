"""Reads and writes drawings from DynaCADD 2 for the Atari ST and the Amiga."""

from oldcad.formats.dynacadd.convert import convert
from oldcad.formats.dynacadd.files import accepts, load
from oldcad.formats.dynacadd.write import LIMITS, write, write_files
from oldcad.shared.beside import nothing

__all__ = ["LIMITS", "accepts", "read", "write", "write_files"]


def read(data, tolerant=False, beside=nothing):
    """Read a drawing from bytes. A tolerant one gives whatever can be read of a damaged file."""
    return convert(load(data, tolerant, beside))
