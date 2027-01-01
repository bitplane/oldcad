"""Reads and writes drawings and parts from MTcad 2.22, a Japanese drafting program for Windows."""

from oldcad.formats.mtcad.convert import convert
from oldcad.formats.mtcad.document import Document, accepts
from oldcad.formats.mtcad.write import LIMITS, write

NAME = "MTcad 2.22"
EXTENSIONS = (".dra", ".par")
DESCRIPTION = "MTcad drawing or part"
PILLOW_NAME = "MTCAD"
USES_FOLDER = True

__all__ = [
    "DESCRIPTION",
    "EXTENSIONS",
    "LIMITS",
    "NAME",
    "PILLOW_NAME",
    "USES_FOLDER",
    "Document",
    "accepts",
    "read",
    "write",
]


def read(data, tolerant=False, folder=None):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file.

    The drawings and texts that are linked to it are in other files, which are only looked for if there's a
    folder that it came from.
    """
    document = Document.parse(data, tolerant)
    document.folder = folder
    return convert(document)
