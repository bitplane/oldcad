"""Reads and writes layers, drawings and files of symbols from ARCADE 1.2, for the Atari ST."""

from dataclasses import replace
from pathlib import Path

from oldcad.arcade.convert import convert
from oldcad.arcade.document import DRAWING, LAYER, LAYERS, MOST, Document, accepts, kind_of
from oldcad.arcade.write import LIMITS, write

NAME = "ARCADE 1.2"
EXTENSIONS = (".bid", ".zng", ".smd")
DESCRIPTION = "ARCADE layer, drawing or symbols"
PILLOW_NAME = "ARCADE"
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

    A drawing only has the names of its layers. Those are in other files, which are looked for if there's a folder
    that it came from.
    """
    document = Document.parse(data, tolerant)
    if folder and document.kind == DRAWING:
        for number, link in enumerate(document.links[:LAYERS], 1):
            found = _layer(Path(folder), link.title, tolerant) if link.title else None
            if found:
                document.layers[number] = found
    return convert(document)


def _layer(folder, name, tolerant):
    """A layer from a folder, whatever capitals its name has there, or None if there isn't one."""
    try:
        for path in sorted(folder.iterdir()):
            if path.name.upper() != name.upper() or not path.is_file() or path.stat().st_size > MOST:
                continue
            data = path.read_bytes()
            if kind_of(data) != LAYER:
                continue
            found = Document.parse(data, tolerant)
            return replace(found.layers[1], problem=found.problem)
    except OSError:
        pass
    return None
