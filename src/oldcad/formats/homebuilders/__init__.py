"""Reads and writes projects from Home Builders CAD 2.0, for the Amiga."""

from pathlib import Path

from oldcad.formats.homebuilders.convert import convert
from oldcad.formats.homebuilders.document import ENDINGS, MOST_BYTES, Document, accepts
from oldcad.formats.homebuilders.write import LIMITS, write, write_files

NAME = "Home Builders CAD 2.0"
EXTENSIONS = (".coordinates",)
DESCRIPTION = "Home Builders CAD project"
PILLOW_NAME = "HOMEBUILDERS"
USES_PATH = True

__all__ = [
    "DESCRIPTION",
    "EXTENSIONS",
    "LIMITS",
    "NAME",
    "PILLOW_NAME",
    "USES_PATH",
    "Document",
    "accepts",
    "read",
    "write",
    "write_files",
]


def read(data, tolerant=False, path=None):
    """Read a project from the bytes of its `.COORDINATES` file. A tolerant one gives what can be read of a damaged file.

    The words of its labels and the corners of some areas are in other files, which are only looked for if there's a
    path that it came from: beside that, with the same name and another ending.
    """
    return convert(Document.parse(data, tolerant, _beside(Path(path)) if path else None))


def _beside(path):
    """What's in the other files of a project, by the ends of their names. It doesn't matter what capitals they have."""
    found = {}
    try:
        for other in sorted(path.parent.iterdir()):
            ending = other.suffix.lower()
            known = ending in ENDINGS[1:] and ending not in found and other.stem.lower() == path.stem.lower()
            if known and other.is_file() and other.stat().st_size <= MOST_BYTES:
                found[ending] = other.read_bytes()
    except OSError:
        pass
    return found
