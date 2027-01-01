"""Reads and writes drawings and symbol libraries from VersaCAD 2.1, for the Macintosh, and reads its 3D models."""

from oldcad.formats.versacadmac import model
from oldcad.formats.versacadmac.convert import convert
from oldcad.formats.versacadmac.document import Document
from oldcad.formats.versacadmac.document import accepts as _flat
from oldcad.formats.versacadmac.write import LIMITS, write

NAME = "VersaCAD"
EXTENSIONS = (".vcad", ".vcadlib", ".3d")
DESCRIPTION = "VersaCAD 2.1 drawing, library or model for the Macintosh"
PILLOW_NAME = "VERSACADMAC"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def accepts(data):
    """Whether it could be a drawing, a library or a model."""
    return _flat(data) or model.accepts(data)


def read(data, tolerant=False):
    """Read a drawing from bytes, with or without a MacBinary header. A tolerant one gives what it can."""
    if model.accepts(data):
        return model.read(data, tolerant)
    return convert(Document.parse(data, tolerant), tolerant)
