"""Reads and writes maps of water pipes from EPANET 2, for Windows."""

from oldcad.formats.epanet.convert import convert
from oldcad.formats.epanet.document import Document, accepts
from oldcad.formats.epanet.write import LIMITS, VERSIONS, write

NAME = "EPANET 2"
EXTENSIONS = WRITES = (".net", ".inp", ".map")
DESCRIPTION = "EPANET 2 map of water pipes"
PILLOW_NAME = "EPANET"

__all__ = [
    "DESCRIPTION",
    "EXTENSIONS",
    "LIMITS",
    "NAME",
    "PILLOW_NAME",
    "VERSIONS",
    "WRITES",
    "Document",
    "accepts",
    "read",
    "write",
]


def read(data, tolerant=False):
    """Read a map from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
