"""Reads and writes plans from FloorPlan 3D 7, for Windows."""

from oldcad.floorplan3d.convert import convert
from oldcad.floorplan3d.document import Document, accepts

NAME = "FloorPlan 3D"
EXTENSIONS = (".bmf",)
DESCRIPTION = "FloorPlan 3D plan"
PILLOW_NAME = "FLOORPLAN3D"

__all__ = ["DESCRIPTION", "EXTENSIONS", "NAME", "PILLOW_NAME", "Document", "accepts", "read"]


def read(data, tolerant=False):
    """Read a plan from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
