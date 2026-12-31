"""Reads drawings from old CAD programs."""

from pathlib import Path

from oldcad import xcad
from oldcad.errors import FormatError

FORMATS = (xcad,)

__all__ = ["FORMATS", "FormatError", "identify", "read"]


def _load(source):
    if isinstance(source, (bytes, bytearray, memoryview)):
        return bytes(source)
    return source.read() if hasattr(source, "read") else Path(source).read_bytes()


def identify(source):
    """The modules for the formats that a file could be in, going by what's in it. There's hardly ever more than one."""
    data = _load(source)
    return [reader for reader in FORMATS if reader.accepts(data)]


def read(source, tolerant=False):
    """Read a drawing from a path, a binary file or bytes, as an `oldcad.drawing.Drawing`.

    A damaged file raises FormatError. A tolerant read gives what's there before the damage.
    """
    data = _load(source)
    problem = FormatError("Not a drawing from any program that oldcad reads")
    for reader in identify(data):
        try:
            return reader.read(data, tolerant)
        except FormatError as error:
            problem = error
    raise problem
