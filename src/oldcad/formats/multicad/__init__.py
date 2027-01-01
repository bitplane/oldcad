"""Reads and writes drawings and saved blocks from MultiCAD 1.30, for the Atari ST."""

from pathlib import Path

from oldcad.formats.multicad.convert import convert
from oldcad.formats.multicad.document import Document, accepts
from oldcad.formats.multicad.write import LIMITS, write

NAME = "MultiCAD 1.30"
EXTENSIONS = (".mdf", ".blk")
DESCRIPTION = "MultiCAD drawing or block"
PILLOW_NAME = "MULTICAD"
USES_FOLDER = True
SETTINGS = "INFFILES"  # the program's folder for the files with the other settings, beside the one for drawings
MOST = 1 << 16  # bytes in one of those, which always has 746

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

    The names of its layers are in another file, which is only looked for if there's a folder that it came from.
    """
    document = Document.parse(data, tolerant)
    if folder and document.header:
        document.read_names(_settings(Path(folder), document.header.name.partition(b"\0")[0]))
    return convert(document)


def _settings(folder, name):
    """What's in the file with the other settings, if it's beside the drawing or where the program puts it."""
    wanted = name.decode("latin-1").upper()
    places = [folder, folder / SETTINGS, folder.parent / SETTINGS]
    for place in places:
        try:
            for path in place.iterdir():
                if path.name.upper() == wanted and path.is_file() and path.stat().st_size <= MOST:
                    return path.read_bytes()
        except OSError:
            continue
    return b""
