"""Reads and writes projects from Home Builders CAD 2.0, for the Amiga."""

from oldcad.formats.homebuilders.convert import convert
from oldcad.formats.homebuilders.document import ENDINGS, Document, accepts
from oldcad.formats.homebuilders.write import LIMITS, write, write_files
from oldcad.shared import native
from oldcad.shared.beside import nothing

__all__ = [
    "LIMITS",
    "Document",
    "accepts",
    "read",
    "write",
    "write_files",
]


def read(data, tolerant=False, beside=nothing):
    """Read a project from the bytes of its `.COORDINATES` file. A tolerant one gives what can be read of a damaged file.

    The words of its labels and the corners of some areas are in other files, with the same name and another ending.
    """
    others = {ending: beside(f"*{ending}") for ending in ENDINGS[1:]}
    found = {ending: body for ending, body in others.items() if body is not None}
    return native.in_common(convert(Document.parse(data, tolerant, found)))
