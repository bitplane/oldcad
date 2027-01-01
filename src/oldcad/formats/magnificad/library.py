"""Finds the files of the symbols that a drawing uses, as it only has their names."""

from pathlib import Path

from oldcad.errors import FormatError
from oldcad.formats.magnificad.document import Document

DRAWER = "symbols"
BIGGEST = 10_000_000  # bytes, which is far more than a symbol needs


def find(folder, name):
    """The file of a symbol, or None.

    The name is a path in the program's Symbols drawer, or from the program's own one. The drawer can be
    with the drawing, or beside the drawer that the drawing's in. The Amiga doesn't care about capitals.
    """
    parts = name.rpartition(":")[2].split("/")
    if not all(parts) or {".", ".."} & {*parts} or any("\\" in part or "\0" in part for part in parts):
        return None
    if len(parts) > 1 and parts[0].lower() == DRAWER:
        parts = parts[1:]
    folder = Path(folder).absolute()
    # One that's only a name is in the Standard drawer.
    drawers = [[DRAWER, *parts]] + ([[DRAWER, "standard", *parts]] if len(parts) == 1 else [])
    places = [(folder, path) for path in (*drawers, parts, parts[-1:])] + [(folder.parent, path) for path in drawers]
    return next(filter(None, (_inside(*place) for place in places)), None)


def load(folder, name):
    """What's in the file of a symbol, or None if it can't be found or read."""
    try:
        path = find(folder, name)
        if not path or path.stat().st_size > BIGGEST:
            return None
        document = Document.parse(path.read_bytes())
    except (OSError, FormatError):
        return None
    return document if document.is_symbol else None


def _inside(folder, parts):
    """The file with a path in a folder, whatever capitals it has."""
    for number, part in enumerate(parts, 1):
        there = (path for path in sorted(folder.iterdir()) if path.name.lower() == part.lower())
        folder = next((path for path in there if (path.is_file() if number == len(parts) else path.is_dir())), None)
        if folder is None:
            return None
    return folder
