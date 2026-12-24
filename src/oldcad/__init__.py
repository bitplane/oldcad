"""Reads drawings from old CAD programs."""

from pathlib import Path

from oldcad import xcad
from oldcad.errors import FormatError

FORMATS = (xcad,)

__all__ = ["FORMATS", "FormatError", "read"]


def read(source, tolerant=False):
    """Read a drawing from a path, a binary file or bytes, as an `oldcad.drawing.Drawing`.

    A damaged file raises FormatError. A tolerant read gives what's there before the damage.
    """
    if isinstance(source, (bytes, bytearray, memoryview)):
        data = bytes(source)
    else:
        data = source.read() if hasattr(source, "read") else Path(source).read_bytes()
    for reader in FORMATS:
        if reader.accepts(data):
            return reader.read(data, tolerant)
    raise FormatError("Not a drawing from any program that oldcad reads")
