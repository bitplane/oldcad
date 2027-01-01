"""Reads and writes objects from Cobra Soft's 3D Studio for the Amstrad CPC, and reads its animations.

Its `.obj` has nothing to do with Wavefront's.
"""

from oldcad.cobra.convert import convert
from oldcad.cobra.document import Animation, Document, accepts, parse
from oldcad.cobra.write import LIMITS, write

NAME = "3D Studio (Cobra Soft)"
EXTENSIONS = (".obj", ".ani")
DESCRIPTION = "3D Studio (Cobra Soft, Amstrad CPC) object"
PILLOW_NAME = "COBRA3DSTUDIO"

__all__ = [
    "DESCRIPTION",
    "EXTENSIONS",
    "LIMITS",
    "NAME",
    "PILLOW_NAME",
    "Animation",
    "Document",
    "accepts",
    "read",
    "write",
]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(parse(data, tolerant))
