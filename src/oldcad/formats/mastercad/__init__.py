"""Reads and writes models from Master CAD 1.00 for the Atari ST, and the files that it prints from.

Its `.obj` has nothing to do with Wavefront's.
"""

from oldcad.formats.mastercad.convert import convert
from oldcad.formats.mastercad.document import Document, PrintFile, accepts, parse
from oldcad.formats.mastercad.write import LIMITS, write

NAME = "Master CAD 1.00"
EXTENSIONS = (".obj", ".prf")
DESCRIPTION = "Master CAD 1.00 model"
PILLOW_NAME = "MASTERCAD"

__all__ = [
    "DESCRIPTION",
    "EXTENSIONS",
    "LIMITS",
    "NAME",
    "PILLOW_NAME",
    "Document",
    "PrintFile",
    "accepts",
    "read",
    "write",
]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(parse(data, tolerant))
