"""Finds the files of the symbols that a drawing uses, as it only has their names."""

from oldcad.errors import FormatError
from oldcad.formats.magnificad.document import Document
from oldcad.shared.beside import stays

DRAWER = "symbols"


def places(name):
    """Where the file of a symbol could be.

    The name is a path in the program's Symbols drawer, or from the program's own one. The drawer can be
    with the drawing, or beside the drawer that the drawing's in.
    """
    path = name.rpartition(":")[2]
    if not stays(path):
        return []
    if path.lower().startswith(f"{DRAWER}/"):
        path = path[len(DRAWER) + 1 :]
    # One that's only a name is in the Standard drawer.
    drawers = [f"{DRAWER}/{path}"] + ([f"{DRAWER}/standard/{path}"] if "/" not in path else [])
    return [*drawers, path, path.rpartition("/")[2], *(f"../{drawer}" for drawer in drawers)]


def load(beside, name):
    """What's in the file of a symbol, or None if it can't be found or read."""
    data = next(filter(None, map(beside, places(name))), None)
    try:
        document = Document.parse(data) if data else None
    except FormatError:
        return None
    return document if document and document.is_symbol else None
