"""Reads and writes maps of water pipes from EPANET 2, for Windows."""

from oldcad.formats.epanet.convert import convert
from oldcad.formats.epanet.document import Document, accepts
from oldcad.formats.epanet.write import LIMITS, VERSIONS, write
from oldcad.shared.beside import nothing

__all__ = [
    "LIMITS",
    "VERSIONS",
    "Document",
    "accepts",
    "read",
    "write",
]


def read(data, tolerant=False, beside=nothing):
    """Read a map from bytes. A tolerant one gives what can be read of a damaged file.

    The picture behind it is in another file.
    """
    document = Document.parse(data, tolerant)
    document.beside = beside
    return convert(document)
