"""Reads and writes T-CAD-Y's sheets, parts of sheets and polygons, and reads its lists of materials, for the Atari ST."""

from oldcad.formats.tcady.convert import convert
from oldcad.formats.tcady.document import accepts, parse
from oldcad.formats.tcady.write import LIMITS, VERSIONS, write

NAME = "T-CAD-Y"
EXTENSIONS = (".tex", ".pex", ".pol", ".mat")
DESCRIPTION = "T-CAD-Y sheet"
PILLOW_NAME = "TCADY"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "VERSIONS", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(parse(data, tolerant))
