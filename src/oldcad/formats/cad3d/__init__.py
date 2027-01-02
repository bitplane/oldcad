"""Reads and writes models from CAD-3D 1.0, for the Atari ST, and reads its animations."""

from oldcad.formats.cad3d.convert import convert
from oldcad.formats.cad3d.document import accepts, parse
from oldcad.formats.cad3d.write import LIMITS, write

__all__ = ["LIMITS", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a model or an animation from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(parse(data, tolerant))
