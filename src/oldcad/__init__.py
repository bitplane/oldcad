"""Reads drawings from old CAD programs."""

from pathlib import Path

from oldcad import clariscad, draftchoice, minicad, xcad
from oldcad.errors import FormatError

FORMATS = (xcad, draftchoice, minicad, clariscad)

__all__ = ["FORMATS", "FormatError", "identify", "read", "write", "writer"]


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


def writer(path):
    """The module that writes files with a name like this, or None. It's the first of a format's extensions."""
    found = Path(path).suffix.lower()
    return next((format for format in FORMATS if hasattr(format, "write") and format.EXTENSIONS[0] == found), None)


def write(drawing, path):
    """Save a drawing in the format that the name says, and give a list of notes on what it couldn't hold."""
    format = writer(path)
    if not format:
        raise FormatError(f"There's nothing here that writes {Path(path).suffix or 'files without an extension'}")
    data, notes = format.write(drawing)
    Path(path).write_bytes(data)
    return notes
