"""Reads and writes drawings and clips from Home Plan Pro 5, for Windows."""

from oldcad.formats.homeplan import figures
from oldcad.formats.homeplan.convert import convert
from oldcad.formats.homeplan.document import FIGURE, PAGE, Document, accepts
from oldcad.formats.homeplan.write import LIMITS, write

NAME = "Home Plan Pro 5"
EXTENSIONS = (".pln", ".clp")
DESCRIPTION = "Home Plan Pro 5 drawing"
PILLOW_NAME = "HOMEPLAN"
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

    Its figures are in the program's own files, which are only looked for if there's a folder that it came from.
    """
    document = Document.parse(data, tolerant)
    if folder:
        pages = {record.number(PAGE) for record in document.records if record.kind == FIGURE}
        document.figures = figures.load(folder, pages)
    return convert(document)
