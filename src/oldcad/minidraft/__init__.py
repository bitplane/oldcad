"""Reads and writes drawings and blocks from MiniDraft 1.10, for the Atari ST."""

from oldcad.minidraft.convert import convert
from oldcad.minidraft.document import Document, accepts
from oldcad.minidraft.write import LIMITS, write

NAME = "MiniDraft 1.10"
EXTENSIONS = (".dbd", ".blk")
DESCRIPTION = "MiniDraft drawing"
PILLOW_NAME = "MINIDRAFT"

__all__ = ["DESCRIPTION", "EXTENSIONS", "LIMITS", "NAME", "PILLOW_NAME", "Document", "accepts", "read", "write"]


def read(data, tolerant=False):
    """Read a drawing from bytes. A tolerant one gives what can be read of a damaged file."""
    return convert(Document.parse(data, tolerant))
