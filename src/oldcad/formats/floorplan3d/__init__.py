"""Reads and writes plans from FloorPlan 3D 7, for Windows."""

from oldcad.formats.floorplan3d.convert import convert
from oldcad.formats.floorplan3d.document import Document, accepts
from oldcad.formats.floorplan3d.write import LIMITS, write
from oldcad.shared import native

__all__ = ["LIMITS", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a plan from bytes. A tolerant one gives what can be read of a damaged file."""
    return native.in_common(convert(Document.parse(data, tolerant)))
