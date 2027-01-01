"""Reads and writes objects from Cobra Soft's 3D Studio for the Amstrad CPC, and reads its animations.

Its `.obj` has nothing to do with Wavefront's.
"""

from oldcad.formats.cobra.convert import convert
from oldcad.formats.cobra.document import Animation, Document, accepts, parse
from oldcad.formats.cobra.write import LIMITS, write

__all__ = [
    "LIMITS",
    "Animation",
    "Document",
    "accepts",
    "read",
    "write",
]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(parse(data, tolerant))
